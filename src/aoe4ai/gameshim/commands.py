"""`CommandSender`: sends the agent's commands to the game.

`Aoe4Command` is the base of every command and `CommandSender` the interface that sends them in
batches and traces each batch. `command_scripts.CommandScriptWriter` sends them as the mod's
command scripts; a Simulator Backend can replace it behind the same interface.
"""
from __future__ import annotations

import dataclasses
import re
from abc import ABC, abstractmethod
from contextlib import contextmanager
from dataclasses import dataclass, field
from typing import Any, Callable, Dict, Iterator, List, Optional, Tuple, Union

from aoe4ai.observability.writers.trace import TraceWriter

CommandData = Dict[str, Any]
# What an order is aimed at: an ID from the ticks, of a unit, building, resource or animal, or a
# position (x, z). The command script finds out what an ID names, so the agent never says.
Target = Union[int, Tuple[float, float]]

_WALL = re.compile(r"building_defense_(palisade|(stone_)?wall)(?!_(gate|bastion))")
_GATE = re.compile(r"building_defense_(palisade|(stone_)?wall)_gate")
_AGE_UPGRADE = re.compile(r"upgrade_(age_|tent_|add_[a-z]+_wing)")

# The abilities known to need a target, with what it can be: "squads" a unit or animal, "entities" a
# building or object, "pos" a position, and nothing for the units themselves. Sent without it, they
# fire and do nothing. `UseAbility` sends any other ability as it was asked to.
ABILITY_TARGETS: Dict[str, Tuple[str, ...]] = {
    "force_dropoff": (),
    "monk_conversion": (),
    "villager_return_to_work": (),
    "villager_town_bell": (),
    "monk_capture_holy_site": ("entities",),
    "monk_shinto_deposit_sacred_object_jpn": ("entities",),
    "monk_statetree_deposit_relic": ("entities",),
    "pickup_relic": ("entities",),
    "scout_drop_off_herd_at_entity": ("entities",),
    "monk_heal_target": ("squads",),
    "pickup_carcass": ("squads",),
    "villager_repair": ("squads", "entities"),
    "deploy_palings": ("pos",),
    "deploy_palings_elite": ("pos",),
    "deploy_palings_veteran": ("pos",),
    "monk_statetree_drop_relic": ("pos",),
}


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
# them. Units and buildings given an order that are gone or not the player's are left out and reported
# in the tick's errors; the rest still get it. An order to units inside a building or another unit is kept there
# until they are out, and has to name every unit of a blueprint in there; a `Build` that places something can't wait.
# The game takes a `Garrison` only as the first or the last order of a unit. One with orders before and behind it is
# skipped. What is queued behind the first, in its batch or later, is held until the unit is in, which drops it, or
# turned away, such as from a full building, which sends it. Both come with a `warning: `.
# Whatever else only the script can find wrong, such as a target that is gone, inside something or of the wrong kind,
# it reports there too, and nothing of that command is sent.
# `Train` and `Research` without the resources are reported too, but sent. Units, upgrades and abilities
# go by their blueprint's full name.
#
# In one batch, a unit gets only one of the orders without `queued` that would replace each other: the one to
# that unit alone, whichever comes first, or else the last. The others go out without it, or not at all when
# nobody is left, and the tick's errors say so in a line starting with `warning: `. That is settled before the
# game is asked, so when the order a unit keeps turns out to fail, the unit gets none of them.

@dataclass
class Move(Aoe4Command):
    """The squads walk to the position, or to `target` when that is given instead: they follow a unit,
    and go to where a building or object stands. Onto a building, as `target` or by its exact position, each does
    what a player's click there has it do: a `Garrison` in an own one that has room for it, a `Build` of an own
    unfinished one for villagers, an `Attack` on an enemy's. Only the others walk there."""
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
    Sent to a building, villagers stand idle there afterwards. With no target, they go to the nearest
    drop-off, then back to what they gathered."""
    units: List[int]
    target: Optional[Target] = None
    queued: bool = False


@dataclass
class Repair(Aoe4Command):
    """The villagers repair a building or a siege engine, which should stand still."""
    villagers: List[int]
    target: int
    queued: bool = False


@dataclass
class Garrison(Aoe4Command):
    """The units go inside the building or carrier, such as a ram. With no target, villagers go into
    the nearest buildings that can hold them. The game takes it only as a unit's first or last order: as the first, what
    is queued behind it is done only by units that don't get in, and between other orders it is skipped itself."""
    units: List[int]
    target: Optional[int] = None
    queued: bool = False


@dataclass
class Ungarrison(Aoe4Command):
    """Each of these lets everyone out. From a building they do what a unit made there does: go to its
    `Rally`, then follow its `SetUnitOrders`; with neither, they stand beside it. A unit that holds others,
    such as a ram, lets them out where it stands, or walks to the position first; a building takes none."""
    holders: List[int]
    x: Optional[float] = None
    z: Optional[float] = None

    def __post_init__(self) -> None:
        if (self.x is None) != (self.z is None):
            raise ValueError("Ungarrison takes both x and z, or neither")


@dataclass
class ReturnToWork(Aoe4Command):
    """The villagers inside each of these buildings or units come out, and each goes back to what it
    gathered before, whatever the rally. Other units stay inside. An order queued behind it waits until they are on
    their way back; one that isn't queued replaces that."""
    holders: List[int]


@dataclass
class Delete(Aoe4Command):
    """Destroys the player's own units and buildings. A building can't take it queued. One still being
    built is cancelled instead, as by `Cancel`, which gives its cost back."""
    targets: List[int]
    queued: bool = False


@dataclass
class Build(Aoe4Command):
    """Places a building at the position, pays for it at once, and sends the builders. With no builders it
    waits for a later `Build` on it. `building` is the blueprint's full name.

    - `to`, for a wall only: the position the wall goes to from `x`, `z`. Each piece is paid for.
    - `target` with a gate, such as "building_defense_palisade_gate_eng": the finished piece of a wall it
      goes over, which stands until the gate is done. For an unfinished piece, use the ability
      "core_convert_to_palisade_gate" or "core_convert_to_gate" on it.
    - `target` alone: the builders help with that foundation, or that siege of the player's put up in the
      field, for free.
    - Military units build siege in the field the same way, such as "unit_ram_3_fre".

    When the resources are short, the site is blocked or the game places nothing, nothing is paid."""
    builders: List[int]
    building: Optional[str] = None
    x: Optional[float] = None
    z: Optional[float] = None
    to: Optional[Tuple[float, float]] = None
    target: Optional[int] = None
    queued: bool = False

    def __post_init__(self) -> None:
        site = (self.building, self.x, self.z)
        if self.building is not None and _GATE.match(self.building):
            if not self.builders or self.target is None or (self.x, self.z, self.to) != (None, None, None):
                raise ValueError("Build takes builders and target=, a finished piece of a wall, for a gate")
            return
        if self.target is not None and (site != (None, None, None) or self.to is not None):
            raise ValueError("Build takes either a building with x and z, or target=")
        if self.target is None and None in site:
            raise ValueError("Build takes a building with both x and z, or target=")
        if not self.builders and (self.target is not None or self.queued):
            raise ValueError("Build needs builders to help with a foundation or to queue it")
        if self.building is not None:
            if bool(_WALL.match(self.building)) != (self.to is not None):
                raise ValueError("Build takes to= for a wall, and only for one")


@dataclass
class AgeUp(Aoe4Command):
    """The player moves to the next age: `Build` of a landmark, with builders and a position, or `Research`
    of an upgrade at the `building` that offers it (a wing, a commandery, a Golden Tent upgrade)."""
    option: str
    builders: List[int] = field(default_factory=list)
    x: Optional[float] = None
    z: Optional[float] = None
    building: Optional[int] = None
    queued: bool = False

    def __post_init__(self) -> None:
        if self.option.startswith("building_landmark_"):
            if self.building is not None:
                raise ValueError("A landmark takes builders, x and z, not a building")
        elif not _AGE_UPGRADE.match(self.option):
            raise ValueError(f"{self.option} is no known way to age up")
        elif self.building is None or self.builders or (self.x, self.z) != (None, None) or self.queued:
            raise ValueError("An age-up upgrade takes only the building that offers it")
        self.forwarded()  # raises what Build would

    def forwarded(self) -> Union[Build, Research]:
        """The command that does it."""
        if self.building is not None:
            return Research(self.building, self.option)
        return Build(self.builders, self.option, self.x, self.z, queued=self.queued)


@dataclass
class Train(Aoe4Command):
    """The building adds one unit, such as "unit_spearman_2_eng", to its queue, which holds 15. The game
    ignores one the building can't make now, such as a variant of another age, and says nothing: it is then
    missing from `queue`."""
    building: int
    unit: str


@dataclass
class Research(Aoe4Command):
    """The building adds the upgrade to its queue. As with `Train`, the game ignores one it can't have."""
    building: int
    upgrade: str


@dataclass
class Rally(Aoe4Command):
    """The building's new units go to the target: they gather a resource and follow a unit. Clears the
    building's `SetUnitOrders`."""
    building: int
    target: Target


@dataclass
class SetUnitOrders(Aoe4Command):
    """Every unit the building makes or lets out (`Ungarrison`) from now on gets these orders, queued behind
    its walk to the rally point. Replaces the ones set before; `[]` clears them, and so does a new rally: set the rally first.

    Each is a `Move` to a position, or a `Gather`, `Attack` or `Garrison` with a target, naming no units:
    `Move([], x, z)`. A `Gather` of a relic is for monks. Their `queued` changes nothing. A `Garrison` comes last:
    the game skips one with orders behind it."""
    building: int
    orders: List[Union[Move, Gather, Attack, Garrison]]

    def __post_init__(self) -> None:
        if any(isinstance(order, Garrison) for order in self.orders[:-1]):
            raise ValueError("A Garrison in SetUnitOrders comes last: the game skips one with orders behind it")
        for order in self.orders:
            if not isinstance(order, (Move, Gather, Attack, Garrison)):
                raise ValueError(f"SetUnitOrders takes Move, Gather, Attack and Garrison, not {type(order).__name__}")
            if getattr(order, {Move: 'squads', Attack: 'attackers'}.get(type(order), 'units')):
                raise ValueError("SetUnitOrders is for units not made yet: give its orders no units")
            if isinstance(order, Attack) and not isinstance(order.target, int):
                raise ValueError("An Attack in SetUnitOrders takes a unit or building")
            if isinstance(order, Move) and isinstance(order.target, int):
                raise ValueError("A Move in SetUnitOrders takes a position")
            if isinstance(order, Garrison) and order.target is None:
                raise ValueError("A Garrison in SetUnitOrders takes a target")

    def to_dict(self) -> CommandData:
        return super().to_dict() | {'orders': [order.to_dict() for order in self.orders]}


@dataclass
class Cancel(Aoe4Command):
    """With an index, the building drops one unit or upgrade from its `queue`, by its place there: 0 is
    the one in production. The items behind it move up at once, also for a second `Cancel` in the batch.
    With none, the building itself, still being built, is given up. The whole cost comes back."""
    building: int
    index: Optional[int] = None

    def __post_init__(self) -> None:
        if self.index is not None and self.index < 0:
            raise ValueError("Cancel counts places in the queue from 0")


@dataclass
class UseAbility(Aoe4Command):
    """The units or buildings use an ability, such as "core_market_buy_wood", on the target when it takes
    one. An ability used on the units themselves, such as "monk_conversion", takes none here. Buildings have
    no order queue, so theirs goes out at once. A campfire ("deploy_campfire_eng") goes at the unit's feet,
    wherever it is aimed.

    The game may drop a repeat of the same ability in one batch."""
    actors: List[int]
    ability: str
    target: Optional[Target] = None
    queued: bool = False

    def __post_init__(self) -> None:
        kinds = ABILITY_TARGETS.get(self.ability)
        if kinds is not None and bool(kinds) != (self.target is not None):
            raise ValueError(f"{self.ability} {'needs a' if kinds else 'takes no'} target")


@dataclass
class PlayerAbility(Aoe4Command):
    """The player uses a civ special that no unit or building offers, an upgrade or an ability, such as
    the Ottoman vizier point "upgrade_timariots_ott"."""
    name: str


@dataclass
class Surrender(Aoe4Command):
    """The player gives up: they are defeated and lose everything, while the others play on."""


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
