"""`Session`: turns AoE4's log lines into Agent launches and IPC messages.

It does no I/O of its own, so it runs on sample text in tests; `watcher.Watcher` tails the file and
owns the Agent processes.
"""
from __future__ import annotations

import re
from dataclasses import dataclass, field
from typing import Any, Callable, Dict, List, Optional

from aoe4ai.watcher.session_state import Player
from aoe4ai.watcher.ipc import Message

# The recorder mod's win condition. A game run under another one has no recorder, so no Agent.
RECORDER_WIN_CONDITION = "aoe4ai2"

# Documents/.../warnings.log prefixes lines with `(I) [hh:mm:ss.mmm] [thread]: `; the session's
# LogFiles/AoE4_<session>/warnings.*.txt with `hh:mm:ss.mmm   `, or blanks for some lines.
_LINE = re.compile(r"^(?:\(\w\) )?\[?(?P<at>\d\d:\d\d:\d\d\.\d+)?\]?(?: \[\d+\]:)?\s*(?P<msg>.*?)\s*$")


###
# DataCRCNNN.txt
###

_KV = re.compile(r"^\s*(\w+): \[ (.*?) \]")
_WIN_CONDITION = "option_win_condition_"
_ROSTER = ('slotindex', 'setupindex', 'simid')


@dataclass
class DataCrc:
    state: Dict[str, Any]
    # Lobby slot, from 1, of each of the log's players, `Player 1` first; empty when the file doesn't tell
    player_slots: List[int]
    # Every lobby option, optionkey to optionvalue
    options: Dict[str, str] = field(default_factory=dict)


def read_datacrc(text: str) -> DataCrc:
    """Reads the SessionState, player slots and lobby options from a DataCRCNNN.txt dump."""
    options: Dict[str, str] = {}
    roster: Dict[str, List[int]] = {name: [] for name in _ROSTER}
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
        elif name in roster and value.isdecimal():
            roster[name].append(int(value))
    found = {}
    if 'option_gamespeed' in options:
        found['game_speed'] = int(options['option_gamespeed'])
    if 'option_fow' in options:
        found['fog_of_war'] = int(options['option_fow'])
    wins = [k.removeprefix(_WIN_CONDITION) for k, v in options.items() if k.startswith(_WIN_CONDITION) and v == "1"]
    if wins:
        found['win_conditions'] = wins
    return DataCrc(state=found, player_slots=_player_slots(**roster), options=options)


def _player_slots(slotindex: List[int], setupindex: List[int], simid: List[int]) -> List[int]:
    """`playermap` gives each player's ID (`simid`) and its entry in `playersetuparray`, whose
    `slotindex` is the lobby slot from 0. The log numbers the players by ascending ID."""
    if not setupindex or len(setupindex) != len(simid) or max(setupindex) >= len(slotindex):
        return []
    return [slotindex[setup] + 1 for _, setup in sorted(zip(simid, setupindex))]


###
# Session
###

_NULL_ONLY = "launching only the null agent, with the players numbered as in the log"
_MAPGEN_KEYS = {'biome': 'map_biome', 'layout': 'map_layout', 'size': 'map_size'}


@dataclass
class _Game:
    at: Optional[str]
    state: Dict[str, Any] = field(default_factory=dict)
    player_count: Optional[int] = None
    generated: bool = False  # the MapGen block is complete; the next MapGen line is a new game
    launched: bool = False  # its Agents are launched
    skipped: bool = False
    started: bool = False  # GAME -- Starting mission seen
    slots: Dict[int, int] = field(default_factory=dict)  # the log's player number to lobby slot; empty when unknown
    seats: List[int] = field(default_factory=list)  # the lobby slots given an Agent
    no_seats: str = ""  # why it has no agent seats
    winners: List[int] = field(default_factory=list)
    losers: List[int] = field(default_factory=list)
    kill_slot: Optional[int] = None
    over: bool = False

    @property
    def players(self) -> List[Player]:
        return self.state.setdefault('player', [])

    @property
    def live(self) -> bool:
        """Whether this game's Agent gets messages."""
        return self.launched and not self.skipped


class Session:
    """One client session's log, fed a line at a time.

    Args:
        launch: called with a game's SessionState, the log timestamp of its first `MapGen` line and its
            agent seats, to launch an Agent per seat.
        emit: called with each IPC message for the current game's Agents.
        datacrc: given that timestamp, returns the game's DataCRCNNN.txt text, or None if it isn't there.
        seats: given the game's lobby options, returns the lobby slots given an Agent (`GameBackend.seats`).
    """

    def __init__(self, launch: Callable[[Dict[str, Any], Optional[str], List[int]], None],
                 emit: Callable[[Message], None], datacrc: Callable[[Optional[str]], Optional[str]],
                 seats: Callable[[Dict[str, str]], List[int]]):
        self._launch = launch
        self._seats = seats
        self._emit = emit
        self._datacrc = datacrc
        self.steam_name: Optional[str] = None
        self.win_condition: Optional[str] = None
        self.game: Optional[_Game] = None
        self._priming = False  # replaying: launches are the replay's, not real, so they aren't logged

    def prime(self, text: str) -> None:
        """Replays a log the Watcher starts in the middle of, launching and sending nothing, then
        launches the last game's Agents if it has started and hasn't ended, with all the SessionState read so
        far. Its later lines arrive through `feed` as usual. Logs what the search found."""
        launch, emit = self._launch, self._emit
        self._launch, self._emit = (lambda state, at, seats: None), (lambda msg: None)
        self._priming = True
        try:
            for line in text.splitlines():
                self.feed(line)
        finally:
            self._launch, self._emit = launch, emit
            self._priming = False
        game = self.game
        if game is None or not game.live or game.over:
            print("[Session] Search done: no active game")
            return
        if game.no_seats:
            print(f"[Session] {game.no_seats}")
        print(f"[Session] Search done: active game at={game.at} layout={game.state.get('map_layout')} seats={game.seats}")
        self._launch(dict(game.state), game.at, game.seats)

    def feed(self, line: str) -> None:
        m = _LINE.match(line)
        at, msg = m.group('at'), m.group('msg')
        for pattern, handler in _HANDLERS:
            found = pattern.match(msg)
            if found:
                handler(self, at, found)
                return

    def restart(self) -> None:
        """A new client session began, ending any game in the last one."""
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
        if self.game is None or self.game.generated:
            self.game = _Game(at=at)
        game = self.game
        if key == 'player count':
            game.player_count = int(value)
        else:
            game.state[_MAPGEN_KEYS[key]] = value
        if game.player_count is not None and all(k in game.state for k in _MAPGEN_KEYS.values()):
            self._generated(game)

    def _generated(self, game: _Game) -> None:
        game.generated = True
        win_condition, self.win_condition = self.win_condition, None
        if win_condition != RECORDER_WIN_CONDITION:
            game.skipped = True
            print(f"[Session] Skipped game without the recorder win_condition={win_condition}")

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
        game.state |= found  # sent in the launch

    def _on_starting_mission(self, at: Optional[str], m: re.Match) -> None:
        """Launches an Agent for each agent seat the lobby turned on that has a player, and the
        Watcher's null agent, which every recorder game gets, seats or not. The seats are lobby
        options and the players' slots are in `playermap`, which the game writes to DataCRC by now.
        Without the slots no seat gets an Agent, as it could be the wrong player's."""
        game = self.game
        if game is None or not game.generated or game.started:
            return
        game.started = True
        if game.skipped:
            return
        text = self._datacrc(game.at)
        if text is None:
            game.no_seats = f"No DataCRC for this game, so no agent seats; {_NULL_ONLY}"
        else:
            crc = read_datacrc(text)
            game.state |= crc.state
            seats = self._seats(crc.options)
            slots = crc.player_slots
            if len(set(slots)) != game.player_count:
                game.no_seats = (f"Can't tell the players' lobby slots from DataCRC, so no agent seats seats={seats} "
                                 f"slots={slots} players={game.player_count}; {_NULL_ONLY}")
            else:
                self._number_by_slot(game, slots)
                game.seats = [n for n in seats if n in slots]
                if not game.seats:
                    game.no_seats = (f"No agent seats among the game's players seats={seats} slots={sorted(slots)}; "
                                     "launching only the null agent")
        if game.no_seats and not self._priming:
            print(f"[Session] {game.no_seats}")
        game.launched = True
        if not self._priming:
            print(f"[Session] Game started at={game.at} layout={game.state['map_layout']} seats={game.seats}")
        self._launch(dict(game.state), game.at, game.seats)

    def _number_by_slot(self, game: _Game, slots: List[int]) -> None:
        """Turns the log's player numbers in the game's SessionState into lobby slots."""
        game.slots = dict(enumerate(slots, start=1))
        for player in game.players:
            player.id = self._player_id(player.id)
        if 'local_player' in game.state:
            game.state['local_player'] = self._player_id(game.state['local_player'])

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
        player = slot if slot in game.slots.values() else next((p.id for p in game.players if p.name == name), None)
        if player is None:
            print(f"[Session] Skipped kill of unknown player name={name} slot={slot}")
            return
        self._emit({'type': 'player_killed', 'at': at, 'player': player, 'game_tick': int(tick), 'reason': reason})

    def _on_victorious(self, at: Optional[str], m: re.Match) -> None:
        if self._in_game():
            self.game.winners.append(self._player_id(int(m.group(1))))

    def _on_defeated(self, at: Optional[str], m: re.Match) -> None:
        if self._in_game():
            self.game.losers.append(self._player_id(int(m.group(1))))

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

    def _player_id(self, number: int) -> int:
        """The `Player.id` of the log's `Player <number>`."""
        return self.game.slots.get(number, number)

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
