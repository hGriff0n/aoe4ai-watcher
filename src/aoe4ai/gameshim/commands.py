"""`CommandSender`: sends the agent's commands to the game.

`Aoe4Command` is the base of every command and `CommandSender` the interface that sends them in
batches and traces each batch. `command_scripts.CommandScriptWriter` sends them as the mod's
command scripts; a Simulator Backend can replace it behind the same interface.
"""
from __future__ import annotations

import dataclasses
from abc import ABC, abstractmethod
from contextlib import contextmanager
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Callable, Dict, Iterator, List, Optional, Union

from aoe4ai.observability.writers.trace import TraceWriter

CommandData = Dict[str, Any]


@dataclass
class Aoe4Command:
    """A command for the game. How it reaches the game is up to each `CommandSender`."""

    def to_dict(self) -> CommandData:
        """The command as a trace entry: its class name as `type`, then its fields."""
        return {'type': type(self).__name__} | dataclasses.asdict(self)


###
# Commands
###

# TODO: Move is the only command until the command probe's results merge (PR #23); it is here to
# test the channel end to end.
@dataclass
class Move(Aoe4Command):
    """The squads walk to the position."""
    squads: List[int]
    x: float
    z: float
    y: float = 0.0


###
# Sending
###

@dataclass
class CommandBatch:
    """The commands one `new_batch` block adds, sent together when it closes."""
    commands: List[Aoe4Command] = field(default_factory=list)

    def add(self, command: Aoe4Command) -> None:
        self.commands.append(command)


class CommandSender(ABC):
    """Sends the agent's commands in batches. Given a trace, a path or an `ObservabilityManager`'s
    `TraceWriter`, appends each closed batch to it as
    `{"tick", "file", "send_disabled", "commands"}`, `tick` being `tick()` when the batch closes and
    `file` the name it was sent under.

    While `disable_command_send` is set, a closed batch is traced with `"send_disabled": true` and
    `"file": null` and never reaches the game: for a game where a human plays the seat and the agent
    only writes down what it would do."""

    def __init__(self, trace: Union[Path, TraceWriter, None], tick: Callable[[], Optional[int]],
                 disable_command_send: bool = False):
        self._tick = tick
        self._owns_trace = isinstance(trace, Path)
        self._trace = TraceWriter(trace, "[CommandSender] Command trace") if self._owns_trace else trace
        self._disabled = disable_command_send

    @property
    def disable_command_send(self) -> bool:
        return self._disabled

    @disable_command_send.setter
    def disable_command_send(self, disabled: bool) -> None:
        self._disabled = disabled

    @contextmanager
    def new_batch(self, hold: bool = False) -> Iterator[CommandBatch]:
        """Sends the block's commands when it closes. A block that raises sends nothing, and an
        empty one sends nothing either. With `hold`, the batch is traced as `disable_command_send`
        traces it, without sending: how a `Gameshim` in `AgentMode.SEND_DISABLED` holds its batches."""
        batch = CommandBatch()
        yield batch
        if not batch.commands:
            return
        disabled = self._disabled or hold
        name = None if disabled else self._send(batch.commands)
        if (name is not None or disabled) and self._trace:
            self._trace.record_trace({'tick': self._tick(), 'file': name, 'send_disabled': disabled,
                             'commands': [c.to_dict() for c in batch.commands]})

    def stop(self) -> None:
        """Flushes the trace given as a path; a manager's writer is flushed by its manager."""
        if self._owns_trace:
            self._trace.stop()

    @abstractmethod
    def _send(self, commands: List[Aoe4Command]) -> Optional[str]:
        """Sends one batch; returns the name it went out under, or None when it wasn't sent."""
        pass
