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
from typing import Any, Callable, Dict, Iterator, List, Optional, Tuple, Union

from aoe4ai.observability.writers.trace import TraceWriter

CommandData = Dict[str, Any]
# What an order is aimed at: an ID from the ticks, of a unit, building, resource or animal, or a
# position (x, z). The command script finds out what an ID names, so the agent never says.
Target = Union[int, Tuple[float, float]]


@dataclass
class Aoe4Command:
    """A command for the game. How it reaches the game is up to each `CommandSender`."""

    def to_dict(self) -> CommandData:
        """The command as a trace entry: its class name as `type`, then its fields."""
        return {'type': type(self).__name__} | dataclasses.asdict(self)


###
# Commands
###

# `units` are squad IDs. With `queued`, an order follows the ones the units have instead of replacing
# them. What only the script can find wrong, such as a target of the wrong kind, it reports in the
# tick's errors, and nothing of that command is sent.

@dataclass
class Move(Aoe4Command):
    """The squads walk to the position, or to `target` when that is given instead: they follow a unit,
    and go to where a building or object stands."""
    squads: List[int]
    x: Optional[float] = None
    z: Optional[float] = None
    y: float = 0.0
    queued: bool = False
    target: Optional[Target] = None

    def __post_init__(self) -> None:
        coordinates = [v for v in (self.x, self.z) if v is not None]
        if len(coordinates) != (2 if self.target is None else 0):
            raise ValueError("Move takes either x and z, or target=")


@dataclass
class Attack(Aoe4Command):
    """The attackers, units or buildings, attack the unit, animal or building, or fire at the ground at
    a position. A building can't be aimed at the ground, nor take a queued attack."""
    attackers: List[int]
    target: Target
    queued: bool = False


@dataclass
class AttackMove(Aoe4Command):
    """The units walk to the position, fighting what they meet."""
    units: List[int]
    x: float
    z: float
    queued: bool = False


@dataclass
class Patrol(Aoe4Command):
    """The units patrol between where they are and the position."""
    units: List[int]
    x: float
    z: float
    queued: bool = False


@dataclass
class Stop(Aoe4Command):
    """The units drop their orders and stand still."""
    units: List[int]
    queued: bool = False


@dataclass
class HoldPosition(Aoe4Command):
    """The units stay where they are and fight only what they can reach."""
    units: List[int]
    queued: bool = False


@dataclass
class Gather(Aoe4Command):
    """Villagers gather a tree, mine, bush, farm, animal or carcass; monks pick up a relic."""
    units: List[int]
    target: int
    queued: bool = False


@dataclass
class DropOff(Aoe4Command):
    """The units leave what they carry or lead at the building: villagers their resources, monks a
    relic, scouts the sheep that follow them. Monks can put a relic on the ground at a position too.
    With `resume` and no target, villagers go to the nearest drop-off, then back to what they gathered.

    Sent to a building, villagers stand idle there afterwards."""
    units: List[int]
    target: Optional[Target] = None
    resume: bool = False
    queued: bool = False

    def __post_init__(self) -> None:
        # The game's own drop-off at the nearest building always goes back to work, and nothing
        # known does so after a chosen one
        if self.resume != (self.target is None):
            raise ValueError("DropOff takes either a target, or resume=True for the nearest drop-off")


@dataclass
class Repair(Aoe4Command):
    """The villagers repair a building or a siege engine, which should stand still."""
    villagers: List[int]
    target: int
    queued: bool = False


@dataclass
class Garrison(Aoe4Command):
    """The units go inside the building or carrier, such as a ram. With no target, villagers go into
    the nearest buildings that can hold them."""
    units: List[int]
    target: Optional[int] = None
    queued: bool = False


@dataclass
class Ungarrison(Aoe4Command):
    """The buildings and carriers, such as rams, let everyone out toward the position; a building
    can't take it queued. With no position, `sources` are villagers, who come out and go back to work."""
    sources: List[int]
    x: Optional[float] = None
    z: Optional[float] = None
    queued: bool = False

    def __post_init__(self) -> None:
        if (self.x is None) != (self.z is None):
            raise ValueError("Ungarrison takes both x and z, or neither")


@dataclass
class Delete(Aoe4Command):
    """Destroys the player's own units and buildings. A building can't take it queued."""
    targets: List[int]
    queued: bool = False


@dataclass
class Surrender(Aoe4Command):
    """The player gives up, which ends their game. Only for the player of the machine the game runs on."""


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
    """Sends the agent's commands in batches. Given `trace`, an `ObservabilityManager`'s
    `TraceWriter`, appends each closed batch to it as
    `{"tick", "file", "send_disabled", "commands"}`, `tick` being `tick()` when the batch closes and
    `file` the name it was sent under.

    While `disable_command_send` is set, a closed batch is traced with `"send_disabled": true` and
    `"file": null` and never reaches the game: for a game where a human plays the seat and the agent
    only writes down what it would do."""

    def __init__(self, trace: Optional[TraceWriter], tick: Callable[[], Optional[int]],
                 disable_command_send: bool = False):
        self._tick = tick
        self._trace = trace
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

    @abstractmethod
    def _send(self, commands: List[Aoe4Command]) -> Optional[str]:
        """Sends one batch; returns the name it went out under, or None when it wasn't sent."""
        pass
