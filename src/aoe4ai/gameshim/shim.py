"""`Gameshim`: one object an agent reads the game from and sends its commands through.

`Gameshim` is both a `TickProvider` and a `CommandSender`, plus `ready()`. `CombinationGameShim`
joins any provider and sender; `FileBasedGameShim` is the one for the recorder mod. `AgentMode` says
how much of the agent runs.
"""
from __future__ import annotations

import argparse
import json
import threading
from abc import abstractmethod
from contextlib import contextmanager
from datetime import datetime
from enum import StrEnum
from pathlib import Path
from typing import Any, Callable, Dict, Iterator, List, Optional

from aoe4ai.gameshim.command_scripts import CommandScriptWriter
from aoe4ai.gameshim.commands import Aoe4Command, CommandBatch, CommandSender
from aoe4ai.gameshim.provider import TickCallback, TickProvider, TickSnapshot
from aoe4ai.gameshim.terrain import Terrain, add_explored, load_terrain
from aoe4ai.gameshim.tick_file_reader import TickFileReader, game_log_line
from aoe4ai.gameshim.visibility import VisibilityFilter
from aoe4ai.observability.component import Component, ComponentDetails
from aoe4ai.observability.manager import ObservabilityManager


# The seat reserved for the Watcher's null agent: no player. It runs in AgentMode.SHIM_ONLY, unfiltered
NULL_SEAT = 0


class AgentMode(StrEnum):
    """How much of an agent runs. `UNSPECIFIED`, until a mode is given, runs as `FULL`. `FULL` runs
    the agent's callbacks and sends its commands; `SEND_DISABLED` runs them and traces its
    batches without sending them, for an agent watching a seat a human plays (the Watcher's
    `--observer-mode`); `SHIM_ONLY` only reads and logs the game: its own tick and caught-up callbacks
    aren't called and its batches go nowhere, for the Watcher's null agent.

    Separate from `disable_command_send`, which stops sending because the mod won't run command
    scripts, whatever the agent's mode."""
    UNSPECIFIED = "unspecified"
    FULL = "full"
    SEND_DISABLED = "send_disabled"
    SHIM_ONLY = "shim_only"


class Gameshim(TickProvider, CommandSender):
    """A `TickProvider` and a `CommandSender` for one agent's seat."""

    @abstractmethod
    def ready(self) -> None:
        """Tells the game this agent decides from the next tick; the game holds until every agent seat is ready."""
        pass


class CombinationGameShim(Gameshim):
    """Forwards the `TickProvider` calls to `ticks` and the `CommandSender` calls to `commands`.
    `ready()` calls `ready` once, or does nothing without one.

    `mode` is fixed for the game: it takes a new value only while `UNSPECIFIED`. In
    `AgentMode.SHIM_ONLY` the callbacks registered here are skipped, but for `observer` ones, and a
    batch goes nowhere; in `SEND_DISABLED` a batch is traced, not sent."""

    def __init__(self, ticks: TickProvider, commands: CommandSender, ready: Optional[Callable[[], None]] = None,
                 mode: AgentMode = AgentMode.UNSPECIFIED):
        self._ticks = ticks
        self._commands = commands
        self._ready = ready
        self._ready_once = threading.Lock()
        self._is_ready = False
        self._mode = AgentMode(mode)

    @property
    def mode(self) -> AgentMode:
        return self._mode

    @mode.setter
    def mode(self, mode: AgentMode) -> None:
        """Takes `mode` while the mode is `UNSPECIFIED`; any other change is logged and ignored."""
        mode = AgentMode(mode)
        if self._mode != AgentMode.UNSPECIFIED and mode != self._mode:
            print(f"[Gameshim] Mode is fixed for the game; ignored mode={mode} kept={self._mode}")
            return
        self._mode = mode

    def on_new_tick(self, callback: TickCallback, observer: bool = False) -> None:
        if observer:
            self._ticks.on_new_tick(callback, observer=True)
        else:
            self._ticks.on_new_tick(lambda snapshot: self.mode != AgentMode.SHIM_ONLY and callback(snapshot))

    def on_caught_up(self, callback: Callable[[], None]) -> None:
        self._ticks.on_caught_up(lambda: self.mode != AgentMode.SHIM_ONLY and callback())

    def start(self) -> None:
        self._ticks.start()

    def stop(self) -> None:
        self._ticks.stop()

    @property
    def disable_command_send(self) -> bool:
        return self._commands.disable_command_send

    @disable_command_send.setter
    def disable_command_send(self, disabled: bool) -> None:
        self._commands.disable_command_send = disabled

    @contextmanager
    def new_batch(self) -> Iterator[CommandBatch]:
        if self.mode == AgentMode.SHIM_ONLY:
            yield CommandBatch()  # neither sent nor traced: a null agent has no commands
            return
        with self._commands.new_batch(hold=self.mode == AgentMode.SEND_DISABLED) as batch:
            yield batch

    def _send(self, commands: List[Aoe4Command]) -> Optional[str]:
        return self._commands._send(commands)

    def ready(self) -> None:
        with self._ready_once:
            if self._is_ready:
                return
            self._is_ready = True
        if self._ready:
            self._ready()


class FileBasedGameShim(CombinationGameShim, Component):
    """The recorder mod's `Gameshim`: a `TickFileReader` and a `CommandScriptWriter` on one game
    folder (`--game-dir`, which the Watcher creates before launch) for one seat.

    Each tick's `executed_script` goes to `CommandScriptWriter.confirm` before the tick reaches the
    agent's callbacks. `ready()` writes `agent_<seat>.json` to the game folder, which the mod's
    `agent_wait.scar` waits for. Traces (`gamestate.jsonl`, `commands.jsonl`) come from
    `observability`, which the caller builds and stops after the shim; a command batch is traced
    with the highest tick delivered so far. A change to `mode` or `disable_command_send` is recorded
    as a config change.

    Every snapshot is narrowed to the seat's view by a `VisibilityFilter` before the game log and
    the agent's callbacks see it, except for `NULL_SEAT`: the Watcher's null agent, which plays no
    seat, always runs in `AgentMode.SHIM_ONLY` and logs the whole game. It also copies the game's
    `terrain.json` into its trace folder once, so a saved run holds its map."""
    NAME = "gameshim"
    VERSION = "1.3.0"

    def __init__(self, game_dir: Optional[Path], seat: int, observability: ObservabilityManager,
                 agent_id: Optional[str] = None, started_at: Optional[datetime] = None,
                 disable_command_send: bool = False, mode: AgentMode = AgentMode.UNSPECIFIED):
        if game_dir is None:
            raise ValueError("FileBasedGameShim needs the game folder: the Watcher passes it as --game-dir "
                             "when it runs the recorder mod's backend")
        self._game_dir = game_dir
        self._seat = seat
        self._agent_id = agent_id or f"agent_{seat}"
        if seat == NULL_SEAT:
            mode = AgentMode.SHIM_ONLY
        self._observability = observability
        # config() reads the live shim, which isn't built until its traces exist
        details = ComponentDetails(self.NAME, self.VERSION, type(self).__module__,
                                   _config(seat, AgentMode(mode), disable_command_send),
                                   implementation=type(self).__name__)
        self._last_tick: Optional[int] = None
        self._writer = CommandScriptWriter(game_dir, str(seat), self._observability.get_trace_writer(details, "commands"),
                                           lambda: self._last_tick, disable_command_send)
        reader = TickFileReader(game_dir, self._observability.get_trace_writer(details, "gamestate", game_log_line),
                                started_at, None if seat == NULL_SEAT else VisibilityFilter(seat).filter)
        reader.on_new_tick(self._confirm)  # registered first, so it runs before the agent's callbacks
        self._ready_written = False
        self._terrain: Optional[Terrain] = None  # the whole map's
        self._terrain_saved = False
        self._explored: Dict[int, int] = {}  # what the seat's team has explored, as add_explored keeps it
        super().__init__(reader, self._writer, mode=mode)

    @staticmethod
    def from_args(args: argparse.Namespace, observability: ObservabilityManager) -> FileBasedGameShim:
        """The shim for arguments parsed with `aoe4ai.client.add_watcher_args`, tracing through
        `observability`, usually `ObservabilityManager.from_args(args)`."""
        return FileBasedGameShim(args.game_dir, args.seat, observability, args.agent_id, args.started_at,
                                 bool(args.disable_command_send), args.agent_mode or AgentMode.UNSPECIFIED)

    def config(self) -> Dict[str, Any]:
        return _config(self._seat, self.mode, self.disable_command_send)

    @CombinationGameShim.mode.setter
    def mode(self, mode: AgentMode) -> None:
        CombinationGameShim.mode.fset(self, mode)
        self._record_config()

    @CombinationGameShim.disable_command_send.setter
    def disable_command_send(self, disabled: bool) -> None:
        CombinationGameShim.disable_command_send.fset(self, disabled)
        self._record_config()

    def _record_config(self) -> None:
        self._observability.record_config(self.NAME, self.config(), self._last_tick)

    def _confirm(self, snapshot: TickSnapshot) -> None:
        if snapshot.tick is None:
            return
        if self._last_tick is None or snapshot.tick > self._last_tick:
            self._last_tick = snapshot.tick
        # the filter leaves no other team's
        for player in snapshot.data.get('players', {}).values():
            add_explored(self._explored, player.get('explored', {}))
        self._writer.confirm(snapshot.data.get('executed_script', []))
        # only the null agent: a seated one's folder mustn't hold the whole map
        if self._seat == NULL_SEAT and not self._terrain_saved:
            self._save_terrain()

    def _save_terrain(self) -> None:
        """Copies this game's terrain file once it loads whole; one that fails is tried again next tick."""
        if self.terrain() is None:
            return
        try:
            self._observability.save_copy(self._game_dir / "terrain.json")
        except OSError as exc:
            print(f"[Gameshim] Terrain not saved error={exc}")
            return
        self._terrain_saved = True

    def terrain(self) -> Optional[Terrain]:
        """The map's terrain as far as the seat's team has explored it by the last snapshot, and the
        rest unknown; the null agent gets all of it. None until the recorder has written it, some
        ticks into the game; ask only once a snapshot has arrived, as a reused folder still holds
        the last game's before."""
        terrain = self._terrain or load_terrain(self._game_dir / "terrain.json")
        if self._last_tick is not None:
            self._terrain = terrain  # this game's, so it won't change
        if terrain is None or self._seat == NULL_SEAT:
            return terrain
        return terrain.only(self._explored)

    def ready(self) -> None:
        """Writes the ready file once; a write that fails is tried again on the next call."""
        with self._ready_once:
            if self._ready_written:
                return
            path = self._game_dir / f"agent_{self._seat}.json"
            try:
                path.write_text(json.dumps({'agent': self._agent_id}), encoding="utf-8")
            except OSError as exc:
                print(f"[Gameshim] Ready file not written path={path} error={exc}")
                return
            self._ready_written = True
        print(f"[Gameshim] Wrote ready file path={path}")


def _config(seat: int, mode: AgentMode, disable_command_send: bool) -> Dict[str, Any]:
    return {'seat': seat, 'mode': mode.value, 'disable_command_send': disable_command_send}
