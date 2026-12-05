"""Command channel: sends the Agent's commands to the game.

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
from typing import Any, Callable, Dict, Iterator, List, Optional

from harness.gameshim.trace import TraceWriter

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
    """Sends the Agent's commands in batches. Given a trace path, appends each sent batch to it as
    `{"tick", "file", "commands"}`, `tick` being `tick()` when the batch closes."""

    def __init__(self, trace: Optional[Path], tick: Callable[[], Optional[int]]):
        self._tick = tick
        self._trace = TraceWriter(trace, "[CommandSender] Command trace") if trace else None

    @contextmanager
    def new_batch(self) -> Iterator[CommandBatch]:
        """Sends the block's commands when it closes. A block that raises sends nothing, and an
        empty one sends nothing either."""
        batch = CommandBatch()
        yield batch
        if not batch.commands:
            return
        name = self._send(batch.commands)
        if name is not None and self._trace:
            self._trace.put({'tick': self._tick(), 'file': name,
                             'commands': [c.to_dict() for c in batch.commands]})

    def stop(self) -> None:
        """Flushes the trace."""
        if self._trace:
            self._trace.stop()

    @abstractmethod
    def _send(self, commands: List[Aoe4Command]) -> Optional[str]:
        """Sends one batch; returns the name it went out under, or None when it wasn't sent."""
        pass
