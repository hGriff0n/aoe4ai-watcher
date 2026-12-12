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
from aoe4ai.gameshim.tick_file_reader import TickFileReader
from aoe4ai.gameshim.visibility import VisibilityFilter


class AgentMode(StrEnum):
    """How much of an agent runs. `FULL` decides and sends its commands; `SEND_DISABLED` decides
    and traces its commands without sending them, for a seat a human plays (what
    `disable_command_send` sets); `NULL` only reads and logs the game: its own tick and caught-up
    callbacks aren't called and it sends nothing, for the Watcher's null agent."""
    FULL = "full"
    SEND_DISABLED = "send_disabled"
    NULL = "null"

    @staticmethod
    def from_session_state(state: Dict[str, Any]) -> AgentMode:
        """The mode SessionState gives: `agent_mode`, or without it `disable_command_send`."""
        if state.get('agent_mode') is not None:
            return AgentMode(state['agent_mode'])
        return AgentMode.SEND_DISABLED if state.get('disable_command_send') else AgentMode.FULL


class Gameshim(TickProvider, CommandSender):
    """A `TickProvider` and a `CommandSender` for one agent's seat."""

    @abstractmethod
    def ready(self) -> None:
        """Tells the game this agent decides from the next tick; the game holds until every agent seat is ready."""
        pass


class CombinationGameShim(Gameshim):
    """Forwards the `TickProvider` calls to `ticks` and the `CommandSender` calls to `commands`.
    `ready()` calls `ready` once, or does nothing without one.

    `mode` is checked at each delivery, so a change applies from the next snapshot. In
    `AgentMode.NULL` the callbacks registered here are skipped, but for `observer` ones."""

    def __init__(self, ticks: TickProvider, commands: CommandSender, ready: Optional[Callable[[], None]] = None,
                 mode: AgentMode = AgentMode.FULL):
        self._ticks = ticks
        self._commands = commands
        self._ready = ready
        self._ready_once = threading.Lock()
        self._is_ready = False
        self.mode = mode

    @property
    def mode(self) -> AgentMode:
        return self._mode

    @mode.setter
    def mode(self, mode: AgentMode) -> None:
        self._mode = AgentMode(mode)
        self._commands.disable_command_send = self._mode != AgentMode.FULL

    def on_new_tick(self, callback: TickCallback, observer: bool = False) -> None:
        if observer:
            self._ticks.on_new_tick(callback, observer=True)
        else:
            self._ticks.on_new_tick(lambda snapshot: self._mode != AgentMode.NULL and callback(snapshot))

    def on_caught_up(self, callback: Callable[[], None]) -> None:
        self._ticks.on_caught_up(lambda: self._mode != AgentMode.NULL and callback())

    def start(self) -> None:
        self._ticks.start()

    def stop(self) -> None:
        """Stops delivery, then flushes the command trace."""
        self._ticks.stop()
        self._commands.stop()

    @property
    def disable_command_send(self) -> bool:
        return self._commands.disable_command_send

    @disable_command_send.setter
    def disable_command_send(self, disabled: bool) -> None:
        """The older form of `mode`: switches between `FULL` and `SEND_DISABLED`; a `NULL` agent stays `NULL`."""
        if self._mode != AgentMode.NULL:
            self.mode = AgentMode.SEND_DISABLED if disabled else AgentMode.FULL

    @contextmanager
    def new_batch(self) -> Iterator[CommandBatch]:
        with self._commands.new_batch() as batch:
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


class FileBasedGameShim(CombinationGameShim):
    """The recorder mod's `Gameshim`: a `TickFileReader` and a `CommandScriptWriter` on one game
    folder (`--game-dir`, which the Watcher creates before launch) for one seat.

    Each tick's `executed_script` goes to `CommandScriptWriter.confirm` before the tick reaches the
    agent's callbacks. `ready()` writes `agent_<seat>.json` to the game folder, which the mod's
    `agent_wait.scar` waits for. Traces (`gamestate.jsonl`, `commands.jsonl`) go to `trace_dir`,
    or `<game_dir>/agent_<seat>/` without one; a command batch is traced with the highest tick
    delivered so far.

    With `filter_gamestate`, every snapshot is narrowed to the seat's view by a `VisibilityFilter`
    before the game log and the agent's callbacks see it. `mode` defaults to what
    `disable_command_send` gives. Seat 0, the Watcher's null agent, is no player, so it always runs
    in `AgentMode.NULL` without the filter, even for a script that passes neither."""

    def __init__(self, game_dir: Optional[Path], seat: int, agent_id: Optional[str] = None, trace_dir: Optional[Path] = None,
                 started_at: Optional[datetime] = None, disable_command_send: bool = False,
                 mode: Optional[AgentMode] = None, filter_gamestate: bool = True):
        if game_dir is None:
            raise ValueError("FileBasedGameShim needs the game folder: the Watcher passes it as --game-dir "
                             "when it runs the recorder mod's backend")
        self._game_dir = game_dir
        self._seat = seat
        self._agent_id = agent_id or f"agent_{seat}"
        if seat == 0:
            mode, filter_gamestate = AgentMode.NULL, False
        trace_dir = trace_dir or game_dir / f"agent_{seat}"
        trace_dir.mkdir(parents=True, exist_ok=True)
        self._last_tick: Optional[int] = None
        self._writer = CommandScriptWriter(game_dir, str(seat), trace_dir / "commands.jsonl", lambda: self._last_tick)
        reader = TickFileReader(game_dir, trace_dir / "gamestate.jsonl", started_at,
                                VisibilityFilter(seat).filter if filter_gamestate else None)
        reader.on_new_tick(self._confirm)  # registered first, so it runs before the agent's callbacks
        self._ready_written = False
        if mode is None:
            mode = AgentMode.SEND_DISABLED if disable_command_send else AgentMode.FULL
        super().__init__(reader, self._writer, mode=mode)

    @staticmethod
    def from_args(args: argparse.Namespace) -> FileBasedGameShim:
        """The shim for arguments parsed with `aoe4ai.client.add_watcher_args`, with the mode they give."""
        return FileBasedGameShim(args.game_dir, args.seat, args.agent_id, args.trace_dir, args.started_at,
                                 mode=AgentMode.from_session_state(vars(args)), filter_gamestate=args.filter_gamestate)

    def _confirm(self, snapshot: TickSnapshot) -> None:
        if snapshot.tick is None:
            return
        if self._last_tick is None or snapshot.tick > self._last_tick:
            self._last_tick = snapshot.tick
        self._writer.confirm(snapshot.data.get('executed_script', []))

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
