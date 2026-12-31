"""Sends the library's commands and those of commands.py into the running game, and shows what to aim them at.

usage: inject.py status                             the game, its newest tick and the selection
       inject.py find gold                          matching items, nearest to the selection first
       inject.py send "DropOff([50012, 50013])"     sends the commands, all in one script

Reads the game from the null agent's gamestate.jsonl, so the Watcher must run from before the game starts.
"""
from __future__ import annotations

import argparse
import contextlib
import io
import json
import math
import os
import re
import signal
import subprocess
import sys
import time
from dataclasses import dataclass
from datetime import datetime
from pathlib import Path
from typing import Any, Callable, Dict, List, Optional, Set, Tuple

import commands as cmdlib
from aoe4ai import config
from aoe4ai.gameshim import commands as library
from aoe4ai.gameshim.command_scripts import _EXECUTED, _TRANSLATORS, CommandScriptWriter, _script
from aoe4ai.gameshim.commands import Aoe4Command
from aoe4ai.gameshim.visibility import merge_patch
from aoe4ai.watcher.session import Session
from aoe4ai.watcher.watcher import started_at_from

POLL_SECONDS = 0.03
STALL_SECONDS = 1.5  # without a new tick, the game is taken as paused; a tick is 0.125 s
UNREAD_TICKS = 6  # the mod reads the next script within a tick; the recording lags a tick or two
SETTLE_TICKS = 3  # after deleting a script, ticks to wait for one saying it ran after all
SEND_SECONDS = 20.0
FIND_ROWS = 15

Item = Dict[str, Any]


class InjectError(Exception):
    """Ends the run with a message for the user."""


###
# Recording
###

class Recording:
    """The game's whole state, followed from the null agent's gamestate.jsonl."""

    def __init__(self, path: Path):
        self._file = open(path, "rb")
        self._partial = b""
        self._ticks: Set[int] = set()
        self.state: Dict[str, Any] = {}
        self.tick = 0
        self.executed: Dict[str, Tuple[int, List[str]]] = {}  # script -> the tick that names it, its errors
        self.poll()

    def poll(self) -> bool:
        """Reads the lines written since the last poll; returns whether the game moved on."""
        *lines, self._partial = (self._partial + self._file.read()).split(b"\n")
        before = self.tick
        for line in lines:
            data = json.loads(line)
            if any(key.startswith("$") for key in data):  # a meta line, not game state
                continue
            merge_patch(self.state, data)
            if 'tick' not in data:
                continue
            self._ticks.add(data['tick'])
            self.tick = max(self.tick, data['tick'])
            for name in data.get('executed_script', []):
                errors = [e.removeprefix(f"{name}: ") for e in data.get('errors', []) if e.startswith(f"{name}: ")]
                self.executed.setdefault(name, (data['tick'], errors))
        return self.tick > before

    def advances(self) -> bool:
        """Waits for a new tick, up to STALL_SECONDS."""
        deadline = time.monotonic() + STALL_SECONDS
        while not self.poll():
            if time.monotonic() > deadline:
                return False
            time.sleep(POLL_SECONDS)
        return True

    @property
    def age(self) -> float:
        """Seconds since the newest tick was written."""
        # Through the open handle: Windows can leave a path's mtime stale while the writer holds the file
        return max(0.0, time.time() - os.fstat(self._file.fileno()).st_mtime)

    @property
    def missing(self) -> int:
        return self.tick - len(self._ticks)

    @property
    def items(self) -> Dict[str, Item]:
        return self.state.get('entities', {})


###
# Finding the game
###

@dataclass
class Game:
    folder: Path
    seat: int
    local_seat: Optional[int]
    player: str  # the seat's player ID
    recording: Recording

    @property
    def players(self) -> Dict[str, Any]:
        return self.recording.state.get('players', {})

    @property
    def selection(self) -> Dict[str, Item]:
        return {i: e for i, e in self.recording.items.items() if e.get('selected', {}).get(self.player)}


def default_data_dir() -> Path:
    """The data/ of the main checkout of the repo this one is a submodule of, where its launcher has the
    Watcher write; the Watcher's own default when this is no submodule."""
    def git(cwd: Path, *args: str) -> str:
        return subprocess.run(["git", "rev-parse", "--path-format=absolute", *args], cwd=cwd,
                              capture_output=True, text=True).stdout.strip()

    superproject = git(Path(__file__).parent, "--show-superproject-working-tree")
    if not superproject:
        return config.DATA_DIR
    return Path(git(Path(superproject), "--git-common-dir")).parent / "data"


def _live_game_start(documents: Path) -> datetime:
    """The running game's start, from the newest client log."""
    log = max((documents / "LogFiles").glob("AoE4_*/warnings*.txt"), key=lambda p: p.stat().st_mtime, default=None)
    if log is None:
        raise InjectError(f"No live game: no AoE4 log in {documents / 'LogFiles'}")
    launches = []
    session = Session(launch=lambda state, at, seats: launches.append(at), emit=lambda msg: None,
                      datacrc=lambda at: None, seats=lambda options: [])
    with contextlib.redirect_stdout(io.StringIO()):
        session.prime(log.read_text(encoding="utf-8", errors="replace"))
    if not launches:
        raise InjectError(f"No live game: no recorder game has started and not ended in {log}")
    return started_at_from(launches[0])


def _game_folder(documents: Path, started_at: datetime) -> Path:
    """The recorder's folder for the game: the number it wrote to last_game.txt as the game started."""
    root = documents / "Scratch" / "aoe4ai"
    counter = root / "last_game.txt"
    try:
        folder = root / f"game_{int(counter.read_text(encoding='utf-8')):04d}"
        current = datetime.fromtimestamp(counter.stat().st_mtime) >= started_at
    except (OSError, ValueError) as exc:
        raise InjectError(f"Can't read the recorder's game number: {exc}") from exc
    if not (current and folder.is_dir()):
        raise InjectError(f"The recorder has no folder for the game started at {started_at:%H:%M:%S} (newest: {folder})")
    return folder


def _player_id(recording: Recording, seat: int) -> str:
    """The seat's player ID, from the lobby's `seats`."""
    seats = recording.state.get('seats')
    if not seats:
        raise InjectError("The recording's lobby has no `seats`. Either the mod is an old build (rebuild it and start a "
                          "new game), or it couldn't read the lobby: see errors_lobby.json in the game folder, or "
                          "\"try failed\" with \"seat players\" in the scarlog")
    if str(seat) not in seats:
        raise InjectError(f"No player on seat {seat}; the seats are {', '.join(sorted(seats, key=int))}")
    return seats[str(seat)]


def find_game(documents: Path, data_dir: Path, seat: Optional[int]) -> Game:
    started_at = _live_game_start(documents)
    path = data_dir / "runs" / f"{started_at:%Y-%m-%d}" / f"{started_at:%H-%M-%S}" / "agent_null" / "gamestate.jsonl"
    if not path.exists():
        raise InjectError(f"The log shows a game started at {started_at:%H:%M:%S}, but it has no recording. The Watcher "
                          f"must be running from before the game starts, writing to this data dir. Looked for {path}")
    recording = Recording(path)
    if not recording.tick:
        raise InjectError(f"No tick recorded yet in {path}")
    lobby = recording.state
    # The lobby's own numbers, so a recording of an older mod build works too
    local_seat = next((int(s) for s, p in (lobby.get('seats') or {}).items() if p == lobby.get('local_player')), None)
    seat = seat or local_seat
    if seat is None and lobby.get('seats'):
        raise InjectError("The recording's lobby doesn't say which player is you; pass --seat")
    return Game(_game_folder(documents, started_at), seat, local_seat, _player_id(recording, seat), recording)


###
# Showing items
###

def _is_tree(item: Item) -> bool:
    # Trees are named by species; they are the only items recorded with a resource and no hp
    return 'resource' in item and 'hp' not in item


def _named(pattern: str) -> Callable[[Item], bool]:
    return lambda item: re.search(pattern, item.get('blueprint', "")) is not None


# English words whose blueprints are named otherwise, or that match too much
WORDS = {
    'gold': _named("^resource_gold"), 'stone': _named("^resource_stone"),
    'wood': _is_tree, 'tree': _is_tree,
    'berries': _named("forage_berry"),
    'food': _named("^resource_food|^gaia_|_farm"),
    'mill': _named("econ_food_control"), 'lumber camp': _named("econ_wood_control"),
    'barracks': _named("building_unit_infantry"), 'archery range': _named("building_unit_ranged"),
    'stable': _named("building_unit_cavalry"), 'blacksmith': _named("building_tech_unit_infantry"),
}


def _matches(items: Dict[str, Item], text: str) -> Dict[str, Item]:
    text = text.lower().strip()
    for word in (text, text.removesuffix("s")):
        match = WORDS.get(word) or _named(re.escape(word.replace(" ", "_")))
        if found := {i: e for i, e in items.items() if match(e)}:
            return found
    return {}


def _xz(item: Item) -> Optional[Tuple[float, float]]:
    pos = item.get('position', {})
    return (pos['x'], pos['z']) if 'x' in pos and 'z' in pos else None


def _anchor(game: Game) -> Tuple[str, Optional[Tuple[float, float]]]:
    """What `find` measures from: the middle of the selection, else the seat's town center."""
    selected = [xz for e in game.selection.values() if (xz := _xz(e))]
    if selected:
        return "the selection", (sum(x for x, _ in selected) / len(selected), sum(z for _, z in selected) / len(selected))
    for e in game.recording.items.values():
        if e.get('owner') == game.player and "town_center" in e.get('blueprint', "") and _xz(e):
            return "your town center", _xz(e)
    return "nothing: no selection or town center", None


def _row(game: Game, item_id: str, item: Item) -> str:
    items = game.recording.items
    owner = item.get('owner')
    who = "mine" if owner == game.player else game.players.get(owner, {}).get('name', owner) if owner else "world"
    xz = _xz(item)
    parts = [item_id, "squad" if 'members' in item else "entity", item.get('blueprint', "?"), who,
             f"({xz[0]:g}, {xz[1]:g})" if xz else "(no position)"]
    resource, hp = item.get('resource', {}), item.get('hp', {})
    if resource.get('max'):
        parts.append(f"{resource.get('current', 0)} left")
    if hp.get('current', 0) < hp.get('max', 0):
        parts.append(f"hp {hp.get('current', 0)}/{hp['max']}")
    target = item.get('gather_target')
    if target:
        parts.append(f"gathering {target} {items.get(str(target), {}).get('blueprint', '(gone)')}")
    elif "unit_villager" in item.get('blueprint', ""):
        parts.append("not gathering")
    if item.get('garrison'):
        parts.append(f"garrisoned in {item['garrison']}")
    if not item.get('visible', {}).get(game.player):
        parts.append("NOT VISIBLE to the seat")
    return "  " + "  ".join(parts)


def show_status(game: Game) -> None:
    rec = game.recording
    advancing = rec.advances()
    print(f"game {game.folder}")
    print(f"seat {game.seat} {game.players.get(game.player, {}).get('name', '?')} (player ID {game.player})")
    print(f"tick {rec.tick}, {rec.age:.1f} s old, "
          + ("advancing" if advancing else "NOT advancing: the game is paused, or its client or the Watcher has stopped"))
    _warn(game)
    selection = game.selection
    print(f"selection: {len(selection)}")
    for item_id, item in selection.items():
        print(_row(game, item_id, item))


def _warn(game: Game) -> None:
    if game.local_seat and game.seat != game.local_seat:
        print(f"warning: seat {game.seat} isn't the local player's ({game.local_seat}), so its selection isn't recorded")
    if (game.folder / f"agent_{game.seat}.json").exists():
        print(f"warning: an agent is connected to seat {game.seat}: its commands would clash with these, unless the "
              "Watcher runs with --observer-mode")
    if game.recording.missing:
        print(f"warning: {game.recording.missing} ticks missing from the recording, so the state may be wrong")


def show_found(game: Game, text: str) -> None:
    name, anchor = _anchor(game)

    def order(entry: Tuple[str, Item]) -> Tuple[bool, float]:
        resource, xz = entry[1].get('resource', {}), _xz(entry[1])
        used_up = bool(resource.get('max')) and not resource.get('current')
        return used_up, math.dist(anchor, xz) if anchor and xz else math.inf

    found = sorted(_matches(game.recording.items, text).items(), key=order)
    print(f"{len(found)} match '{text}' on tick {game.recording.tick}, nearest to {name} first")
    for item_id, item in found[:FIND_ROWS]:
        away = order((item_id, item))[1]
        print(_row(game, item_id, item) + (f"  {away:.0f} m away" if away < math.inf else ""))
    if len(found) > FIND_ROWS:
        print(f"  {len(found) - FIND_ROWS} more left out")


###
# Commands
###

def parse_commands(expressions: List[str]) -> List[Aoe4Command]:
    """Evaluates each expression with only the library's and commands.py's commands, and checks that it translates."""
    names = {k: v for k, v in (vars(library) | vars(cmdlib)).items()
             if isinstance(v, type) and issubclass(v, Aoe4Command) and v is not Aoe4Command}
    parsed = []
    for text in expressions:
        try:
            cmd = eval(text, {'__builtins__': {}}, names)
        except Exception as exc:
            raise InjectError(f"Not sent: bad expression {text!r}: {exc}. Commands: {', '.join(sorted(names))}") from exc
        if not isinstance(cmd, Aoe4Command):
            raise InjectError(f"Not sent: {text!r} is not a command. Commands: {', '.join(sorted(names))}")
        if type(cmd) not in _TRANSLATORS:
            raise InjectError(f"Not sent: {type(cmd).__name__} has no translation")
        try:
            _script("check", [cmd])
        except Exception as exc:
            raise InjectError(f"Not sent: {text!r} doesn't translate: {exc}") from exc
        # An order to nobody is a mistake, but a building can be placed without builders, and SetUnitOrders
        # clears a building's orders with an empty list
        empty = [name for name, value in vars(cmd).items() if value == [] and name not in ('orders', 'builders')]
        if empty:
            raise InjectError(f"Not sent: {text!r} has an empty {empty[0]}")
        parsed.append(cmd)
    return parsed


def show_commands(commands: List[Aoe4Command], errors: List[str]) -> None:
    """Each command with its SCAR call and the errors the mod reported for it (`#<n> <name>: ...`)."""
    for n, cmd in enumerate(commands, 1):
        print(f"- {cmd} [{'library' if type(cmd).__module__ == library.__name__ else 'probe'}]")
        for line in cmdlib.scar_call(cmd).splitlines():
            print(f"    {line.strip()}")
        mine = [e for e in errors if re.match(rf"(warning: )?(skipped )?#{n} ", e)]
        for error in mine:
            print(f"    ERROR {error}")
        errors = [e for e in errors if e not in mine]
    for error in errors:
        print(f"ERROR in the script: {error}")


###
# Sending
###

def _delete(path: Path) -> bool:
    """Deletes a script the mod hasn't taken. False when it's gone already, which means it ran."""
    path.with_suffix(".tmp").unlink(missing_ok=True)  # left by an interrupted write
    for _ in range(50):
        try:
            path.unlink()
            return True
        except FileNotFoundError:
            return False
        except PermissionError:  # Windows: the mod has it open
            time.sleep(0.02)
    raise InjectError(f"Couldn't delete {path}: delete it by hand, or the game may still run it")


def _wait_unread(rec: Recording, name: str, path: Path, deadline: float) -> Optional[str]:
    """Waits until a tick names the script or the mod takes its file (None), or returns why to give up."""
    start, moved = rec.tick, time.monotonic()
    while name not in rec.executed and path.exists():
        if rec.poll():
            moved = time.monotonic()
        elif time.monotonic() - moved > STALL_SECONDS:
            return "the game stopped advancing (paused?)"
        if time.monotonic() > deadline:
            return f"no tick ran it within {SEND_SECONDS:g} s"
        if rec.tick - start >= UNREAD_TICKS:
            return "unread"
        time.sleep(POLL_SECONDS)
    return None


def _wait_named(rec: Recording, name: str, ticks: float, seconds: float) -> bool:
    """Whether a tick names the script within this many more ticks and seconds."""
    start, deadline = rec.tick, time.monotonic() + seconds
    while name not in rec.executed and rec.tick - start < ticks and time.monotonic() < deadline:
        time.sleep(POLL_SECONDS)
        rec.poll()
    return name in rec.executed


def send(game: Game, commands: List[Aoe4Command]) -> str:
    """Sends the commands as one script and returns its name once a tick says it ran. The mod runs only
    the seat's exact next seq, so a script left unread is deleted and sent again under the next one."""
    rec = game.recording
    if not rec.advances():
        raise InjectError(f"Not sent: no new tick since tick {rec.tick}, {rec.age:.0f} s ago. The game is paused, or its "
                          "client or the Watcher has stopped")
    # One a killed run left behind would run once its seq comes up
    waiting = list(game.folder.glob(f"cmd_*_{game.seat}.scar"))
    if waiting:
        raise InjectError(f"Not sent: a script from another sender is waiting: {waiting[0]}. If no agent plays this "
                          "seat, delete it and send again")
    writer = CommandScriptWriter(game.folder, str(game.seat))
    ran = [int(m[1]) for m in map(_EXECUTED.fullmatch, rec.executed) if m and m[2] == str(game.seat)]
    writer._seq = max(ran, default=-1) + 1
    deadline = time.monotonic() + SEND_SECONDS
    while True:
        seq = writer._seq
        name = writer._name(seq)
        path = game.folder / f"{name}.scar"
        why = "interrupted"
        try:
            with writer.new_batch() as batch:
                batch.commands.extend(commands)
            if writer._seq == seq:  # it goes up only after a write
                raise InjectError(f"Not sent: couldn't write {path}")
            why = _wait_unread(rec, name, path, deadline)
        except KeyboardInterrupt:
            pass
        finally:
            deleted = _delete(path)
        if deleted:
            # The mod deletes a script after running it, so this one may have run just before the delete
            if _wait_named(rec, name, SETTLE_TICKS, STALL_SECONDS):
                return name
            if why == "unread" and time.monotonic() < deadline:
                continue
            raise InjectError(f"Not sent: {'the mod read no script; is process_command_scripts on?' if why == 'unread' else why}. "
                              "Its file is deleted, so it can't run later")
        if _wait_named(rec, name, math.inf, STALL_SECONDS if why == "interrupted" else SEND_SECONDS):
            return name
        raise InjectError(f"{name} was taken by the mod, so it ran, but no tick has reported it. Don't send it again")


###
# Command line
###

def _game(args: argparse.Namespace) -> Game:
    return find_game(args.documents_root, args.data_dir or default_data_dir(), args.seat)


def _status(args: argparse.Namespace) -> int:
    show_status(_game(args))
    return 0


def _find(args: argparse.Namespace) -> int:
    show_found(_game(args), args.text)
    return 0


def _send(args: argparse.Namespace) -> int:
    commands = parse_commands(args.commands)
    if args.dry_run:
        show_commands(commands, [])
        return 0
    game = _game(args)
    _warn(game)
    name = send(game, commands)
    tick, errors = game.recording.executed[name]
    print(f"Ran {name} on tick {tick}" + (f" with {len(errors)} error(s)" if errors else ""))
    show_commands(commands, errors)
    return 1 if errors else 0


def _parser() -> argparse.ArgumentParser:
    shared = argparse.ArgumentParser(add_help=False)
    shared.add_argument("--seat", type=int, help="The lobby slot to act for (default: yours, from the recording)")
    shared.add_argument("--data-dir", type=Path, help="The Watcher's --data-dir (default: the main checkout's data/)")
    shared.add_argument("--documents-root", type=Path, default=config.DOCUMENTS_ROOT,
                        help="The game's Documents folder, holding LogFiles/ and Scratch/")
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(required=True)
    status = sub.add_parser("status", parents=[shared], help="Show the game, its newest tick and the selection")
    status.set_defaults(func=_status)
    find = sub.add_parser("find", parents=[shared], help="List items, nearest to the selection first")
    find.add_argument("text", help="Part of a blueprint name, or a word such as wood")
    find.set_defaults(func=_find)
    sender = sub.add_parser("send", parents=[shared], help="Send commands, all in one script")
    sender.add_argument("commands", nargs="+", help="Expressions such as \"DropOff([50012, 50013])\"")
    sender.add_argument("--dry-run", action="store_true", help="Show the SCAR calls without a game or sending")
    sender.set_defaults(func=_send)
    return parser


def main(argv: Optional[List[str]] = None) -> int:
    args = _parser().parse_args(argv)
    try:
        return args.func(args)
    except InjectError as exc:
        print(exc)
        return 1
    except KeyboardInterrupt:
        print("Interrupted")
        return 130


if __name__ == "__main__":
    # Blueprints and player names can hold characters the console's code page lacks
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    for name in ("SIGTERM", "SIGBREAK"):  # as Ctrl+C, so a waiting script is deleted
        if hasattr(signal, name):
            signal.signal(getattr(signal, name), signal.default_int_handler)
    sys.exit(main())
