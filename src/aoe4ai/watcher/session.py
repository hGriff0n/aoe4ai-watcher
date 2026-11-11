"""The Watcher: follows the game session in AoE4's logs, launches an Agent per game and relays
game-level signals to it.

`Session` turns `warnings.log` lines into launches and IPC messages and does no I/O of its own, so
it runs on sample text in tests. `Watcher` tails the file, reads `DataCRCNNN.txt` and owns the
Agent processes.
"""
from __future__ import annotations

import re
import subprocess
import sys
import time
from dataclasses import dataclass, field
from datetime import datetime, timedelta
from pathlib import Path
from typing import Any, Callable, Dict, List, Optional

from harness.gameshim import facts as factlib
from harness.gameshim.facts import Player
from harness.gameshim.ipc import AgentHandle, AgentServer, Message, Registry, format_address

# The recorder mod's win condition. A game run under another one has no recorder, so no Agent.
RECORDER_WIN_CONDITION = "aoe4ai2"

# The live warnings.log prefixes lines with `(I) [hh:mm:ss.mmm] [thread]: `; the archived
# warnings.*.txt copies with `hh:mm:ss.mmm   `, or blanks for some lines.
_LINE = re.compile(r"^(?:\(\w\) )?\[?(?P<at>\d\d:\d\d:\d\d\.\d+)?\]?(?: \[\d+\]:)?\s*(?P<msg>.*?)\s*$")


###
# DataCRCNNN.txt
###

_KV = re.compile(r"^\s*(\w+): \[ (.*?) \]")
_WIN_CONDITION = "option_win_condition_"


@dataclass
class DataCrc:
    facts: Dict[str, Any]
    # Team of each lobby slot, in playersetuparray order. The log's team is this plus one.
    slot_teams: List[int]


def read_datacrc(text: str) -> DataCrc:
    """Reads the Facts and slot teams from a DataCRCNNN.txt dump."""
    options: Dict[str, str] = {}
    slot_teams = []
    key = None
    for line in text.splitlines():
        m = _KV.match(line)
        if not m:
            continue
        name, value = m.groups()
        if name == 'optionkey':
            key = value
        elif name == 'optionvalue' and key:
            options[key] = value
        elif name == 'option_gamespeed':
            options[name] = value
        elif name == 'team':
            slot_teams.append(int(value))
    found = {}
    if 'option_gamespeed' in options:
        found['game_speed'] = int(options['option_gamespeed'])
    if 'option_fow' in options:
        found['fog_of_war'] = int(options['option_fow'])
    wins = [k.removeprefix(_WIN_CONDITION) for k, v in options.items() if k.startswith(_WIN_CONDITION) and v == "1"]
    if wins:
        found['win_conditions'] = wins
    return DataCrc(facts=found, slot_teams=slot_teams)


###
# Session
###

_MAPGEN_KEYS = {'biome': 'map_biome', 'layout': 'map_layout', 'size': 'map_size'}


@dataclass
class _Game:
    at: Optional[str]
    facts: Dict[str, Any] = field(default_factory=dict)
    player_count: Optional[int] = None
    launched: bool = False
    skipped: bool = False
    started: bool = False  # GAME -- Starting mission seen
    slot_teams: List[int] = field(default_factory=list)
    winners: List[int] = field(default_factory=list)
    losers: List[int] = field(default_factory=list)
    kill_slot: Optional[int] = None
    over: bool = False

    @property
    def players(self) -> List[Player]:
        return self.facts.setdefault('player', [])

    @property
    def live(self) -> bool:
        """Whether this game's Agent gets messages."""
        return self.launched and not self.skipped


class Session:
    """One game process's `warnings.log`, fed a line at a time.

    Args:
        launch: called with a game's Facts and the log timestamp of its first `MapGen` line.
        emit: called with each IPC message for the current game's Agent.
        datacrc: returns the current game's DataCRCNNN.txt text, or None if it isn't there.
    """

    def __init__(self, launch: Callable[[Dict[str, Any], Optional[str]], None],
                 emit: Callable[[Message], None], datacrc: Callable[[], Optional[str]]):
        self._launch = launch
        self._emit = emit
        self._datacrc = datacrc
        self.steam_name: Optional[str] = None
        self.win_condition: Optional[str] = None
        self.game: Optional[_Game] = None

    def prime(self, text: str) -> None:
        """Reads what later games need from a log the Watcher starts in the middle of."""
        names = re.findall(r"GAME -- Current Steam name is \[(.*)\]", text)
        if names:
            self.steam_name = names[-1]

    def feed(self, line: str) -> None:
        m = _LINE.match(line)
        at, msg = m.group('at'), m.group('msg')
        for pattern, handler in _HANDLERS:
            found = pattern.match(msg)
            if found:
                handler(self, at, found)
                return

    def restart(self) -> None:
        """The log was replaced: the game process restarted, ending any game in it."""
        self._end(None, 'shutdown')
        self.game = None
        self.steam_name = None
        self.win_condition = None

    ###
    # Line handlers
    ###

    def _on_steam_name(self, at: Optional[str], m: re.Match) -> None:
        self.steam_name = m.group(1)

    def _on_win_condition(self, at: Optional[str], m: re.Match) -> None:
        self.win_condition = m.group(1)

    def _on_mapgen(self, at: Optional[str], m: re.Match) -> None:
        key, value = m.groups()
        if self.game is None or self.game.launched:
            if self.game and self.game.live and not self.game.over:
                self._send_over(at, 'superseded')
            self.game = _Game(at=at)
        game = self.game
        if key == 'player count':
            game.player_count = int(value)
        else:
            game.facts[_MAPGEN_KEYS[key]] = value
        if game.player_count is not None and all(k in game.facts for k in _MAPGEN_KEYS.values()):
            self._start(game)

    def _start(self, game: _Game) -> None:
        game.launched = True
        win_condition, self.win_condition = self.win_condition, None
        # A Watcher started mid-load misses the name too, and skips that game
        if win_condition != RECORDER_WIN_CONDITION:
            game.skipped = True
            print(f"[Session] Skipped game without the recorder win_condition={win_condition}")
            return
        print(f"[Session] Launching agent at={game.at} layout={game.facts['map_layout']}")
        self._launch(dict(game.facts), game.at)

    def _on_player(self, at: Optional[str], m: re.Match) -> None:
        game = self.game
        if game is None or game.started:
            return
        n, team, name, civ = m.groups()
        game.players.append(Player(id=int(n), name=name, civ=civ, team=int(team)))
        if len(game.players) != game.player_count:
            return
        found = {'player': game.players}
        local = [p.id for p in game.players if p.name == self.steam_name]
        if local:
            found['local_player'] = local[0]
        else:
            print(f"[Session] No player matches steam_name={self.steam_name}")
        game.facts |= found
        if game.live:
            self._emit({'type': 'facts'} | factlib.to_message(found))

    def _on_starting_mission(self, at: Optional[str], m: re.Match) -> None:
        game = self.game
        if game is None:
            return
        game.started = True
        if not game.live:
            return
        text = self._datacrc()
        if text is None:
            print("[Session] No DataCRC for this game; game Facts and slot kills unavailable")
            return
        crc = read_datacrc(text)
        game.slot_teams = crc.slot_teams
        if crc.facts:
            game.facts |= crc.facts
            self._emit({'type': 'facts'} | factlib.to_message(crc.facts))

    def _on_pause(self, at: Optional[str], m: re.Match) -> None:
        if self._in_game():
            self._emit({'type': 'paused' if m.group(1) == "1" else 'resumed', 'at': at})

    def _on_world_kill(self, at: Optional[str], m: re.Match) -> None:
        if self._in_game():
            self.game.kill_slot = int(m.group(1))

    def _on_named_kill(self, at: Optional[str], m: re.Match) -> None:
        # Kills before Starting mission are the tick-0 `unused player` slots
        if not self._in_game():
            return
        game = self.game
        name, tick, reason = m.groups()
        slot, game.kill_slot = game.kill_slot, None
        player = self._player_in_slot(slot) if slot is not None else None
        if player is None:
            player = next((p.id for p in game.players if p.name == name), None)
        if player is None:
            print(f"[Session] Skipped kill of unknown player name={name} slot={slot}")
            return
        self._emit({'type': 'player_killed', 'at': at, 'player': player, 'game_tick': int(tick), 'reason': reason})

    def _player_in_slot(self, slot: int) -> Optional[int]:
        """The player in a lobby slot, joined by team. Only unique in a 1v1; see the spec's open
        question on slot numbering."""
        teams = self.game.slot_teams
        if not 0 < slot <= len(teams):
            return None
        matches = [p.id for p in self.game.players if p.team == teams[slot - 1] + 1]
        return matches[0] if len(matches) == 1 else None

    def _on_victorious(self, at: Optional[str], m: re.Match) -> None:
        if self._in_game():
            self.game.winners.append(int(m.group(1)))

    def _on_defeated(self, at: Optional[str], m: re.Match) -> None:
        if self._in_game():
            self.game.losers.append(int(m.group(1)))

    def _on_game_over(self, at: Optional[str], m: re.Match) -> None:
        if self._in_game():
            game = self.game
            self._send_over(at, 'match_end', winners=game.winners, losers=game.losers)

    def _on_shutdown(self, at: Optional[str], m: re.Match) -> None:
        self._end(at, 'shutdown')
        self.game = None

    ###
    # Helpers
    ###

    def _in_game(self) -> bool:
        return self.game is not None and self.game.started and self.game.live

    def _end(self, at: Optional[str], reason: str) -> None:
        if self.game and self.game.live and not self.game.over:
            self._send_over(at, reason)

    def _send_over(self, at: Optional[str], reason: str, **extra: Any) -> None:
        self.game.over = True
        self._emit({'type': 'game_over', 'at': at, 'reason': reason} | extra)


_HANDLERS = [
    (re.compile(r"GAME -- Current Steam name is \[(.*)\]"), Session._on_steam_name),
    (re.compile(r"GAME -- Win Condition Name: (\S+)"), Session._on_win_condition),
    (re.compile(r"MapGen -- Generating with (biome|layout|size|player count) (\S+)"), Session._on_mapgen),
    (re.compile(r"Player (\d+) \(team (\d+)\): (.*), ([^,]+)$"), Session._on_player),
    (re.compile(r"GAME -- Starting mission"), Session._on_starting_mission),
    (re.compile(r"(?:GAME -- )?SimulationController::Pause ([01])"), Session._on_pause),
    (re.compile(r"World_KillPlayer - Player \[(\d+)\] killed"), Session._on_world_kill),
    (re.compile(r"Player \[(.*)\] killed on game tick \[(\d+)\] due to \[(.*)\]"), Session._on_named_kill),
    (re.compile(r"Core_SetPlayerVictorious\(\) - Player (\d+) wins"), Session._on_victorious),
    (re.compile(r"Core_SetPlayerDefeated\(\) - Player (\d+) defeated"), Session._on_defeated),
    (re.compile(r"GAME OVER$"), Session._on_game_over),
    (re.compile(r"GameObj::ShutdownGameObj"), Session._on_shutdown),
]


###
# Watcher
###

POLL_SECONDS = 0.25
HARNESS_SCRIPT = Path(__file__).resolve().parents[2] / "harness.py"


def _detached() -> Dict[str, Any]:
    if sys.platform == "win32":
        return {'creationflags': subprocess.DETACHED_PROCESS | subprocess.CREATE_NEW_PROCESS_GROUP}
    return {'start_new_session': True}


def started_at_from(at: Optional[str], now: Optional[datetime] = None) -> datetime:
    """A log timestamp (time of day only) as the latest datetime at or before now.

    The Watcher reads lines as they are written, so a time later than now was logged yesterday,
    before midnight."""
    now = now or datetime.now()
    if at is None:
        return now
    started = datetime.combine(now.date(), datetime.strptime(at, "%H:%M:%S.%f").time())
    return started - timedelta(days=1) if started > now else started


class Watcher:
    def __init__(self, documents_root: Path, runs_dir: Path):
        self._log = documents_root / "warnings.log"
        self._logfiles = documents_root / "LogFiles"
        self._recorder_root = documents_root / "Scratch" / "aoe4ai"
        self._runs_dir = runs_dir
        registry = Registry("Watcher")
        registry.on('game_over', self._on_agent_game_over)
        self._server = AgentServer(registry)
        self.session = Session(launch=self._launch, emit=self._send, datacrc=self._read_datacrc)
        self._started_at: Optional[datetime] = None
        self._pos = 0
        self._ino: Optional[int] = None
        self._partial = b""

    def run(self) -> None:
        print(f"[Watcher] Watching log={self._log} ipc={format_address(self._server.address)}")
        while True:
            for line in self._read_lines():
                self.session.feed(line)
            self._check_agent()
            time.sleep(POLL_SECONDS)

    ###
    # Tailing
    ###

    def _read_lines(self) -> List[str]:
        # Opened per poll rather than held, so the game can replace the file on restart
        try:
            st = self._log.stat()
        except FileNotFoundError:
            return []
        if self._ino is None:
            print("[Watcher] Tailing from the end")
            self.session.prime(self._log.read_text(encoding="utf-8", errors="replace"))
            self._ino, self._pos = st.st_ino, st.st_size
            return []
        if st.st_ino != self._ino or st.st_size < self._pos:
            print("[Watcher] Log replaced; game restarted")
            self.session.restart()
            self._ino, self._pos, self._partial = st.st_ino, 0, b""
        if st.st_size == self._pos:
            return []
        with open(self._log, "rb") as f:
            f.seek(self._pos)
            data = self._partial + f.read()
            self._pos = f.tell()
        *lines, self._partial = data.split(b"\n")
        return [line.decode("utf-8", errors="replace") for line in lines]

    def _read_datacrc(self) -> Optional[str]:
        """The newest DataCRCNNN.txt, if it was written for the current game."""
        files = list(self._logfiles.glob("*/DataCRC*.txt"))
        if not files:
            return None
        newest = max(files, key=lambda p: p.stat().st_mtime)
        if self._started_at and datetime.fromtimestamp(newest.stat().st_mtime) < self._started_at:
            return None
        return newest.read_text(encoding="utf-8", errors="replace")

    ###
    # Agents
    ###

    def _launch(self, facts: Dict[str, Any], at: Optional[str]) -> None:
        started_at = started_at_from(at)
        self._started_at = started_at
        argv = [sys.executable, "-u", str(HARNESS_SCRIPT), "play",
                "--recorder-root", str(self._recorder_root),
                "--started-at", started_at.isoformat(),
                "--ipc", format_address(self._server.address)] + factlib.to_args(facts)
        self._runs_dir.mkdir(parents=True, exist_ok=True)
        log_path = self._runs_dir / f"{started_at:%Y-%m-%d_%H-%M-%S}.log"
        with open(log_path, "ab") as out:
            process = subprocess.Popen(argv, stdout=out, stderr=subprocess.STDOUT, stdin=subprocess.DEVNULL,
                                       close_fds=True, **_detached())
        print(f"[Watcher] Launched agent pid={process.pid} log={log_path}")
        self._server.track(AgentHandle(started_at=started_at.isoformat(), process=process))

    def _send(self, msg: Message) -> None:
        agent = self._server.agent
        if msg['type'] == 'game_over' and agent is not None:
            agent.over = True
            print(f"[Watcher] game_over reason={msg['reason']} started_at={agent.started_at}")
        self._server.send(msg)

    def _on_agent_game_over(self, msg: Message) -> None:
        agent = self._server.agent
        if agent is not None:
            agent.over = True
        print(f"[Watcher] Agent sent game_over reason={msg.get('reason')}")

    def _check_agent(self) -> None:
        agent = self._server.agent
        if agent is None or agent.over or agent.process is None or agent.process.poll() is None:
            return
        # An Agent that exits mid-game is its player disconnecting, which ends the game. Ending
        # the match in AoE4 belongs to the Command channel.
        agent.over = True
        print(f"[Watcher] game_over reason=agent_exit started_at={agent.started_at} code={agent.process.returncode}")
