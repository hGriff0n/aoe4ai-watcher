"""The Simulator: an engine over the World that advances game state tick by tick.

    sim = Simulator(world, mechanics=["production", "accounting"])
    sim.command(player=1, name="train", building=100, squad="unit_villager_1_abb")
    events = sim.step(ticks=160)

Mechanics are modules of `modtest.sim`, one per mechanic, registered by name in `MECHANICS`.
A Simulator runs only the ones a test turns on; with none on it changes nothing. Commands
reach it as Input stream entries (`Command`), one engine-level command each, stamped with the
tick they're applied on, whether a test issued them or the mod did through the Runner.

This package reads and changes the World and the blueprint data only. It never imports
`env`, `fakes` or lupa, so the Arena can run it without a mod or a Lua runtime.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Callable, Dict, Iterable, List, Optional

from modtest.world import TICK, World


@dataclass
class Command:
    """One Input stream entry. `tick` is the tick it's applied on: the one after it was
    issued, so a command issued between steps lands at the start of the next step."""

    tick: int
    player: int
    name: str  # a mechanic's command name ('train', 'research', 'cancel', ...)
    args: Dict[str, Any] = field(default_factory=dict)
    refused: Optional[str] = None  # why the World refused it, as the game would (silently) have


@dataclass
class Event:
    """A GE_* event the Simulator emitted. Payload values are plain: an object is a tagged
    tuple `('squad', id)`, `('entity', id)`, `('player', id)` or `('blueprint', kind, name)`,
    which the Runner turns into handles for the mod."""

    tick: int
    name: str
    payload: Dict[str, Any] = field(default_factory=dict)


# A command handler: `handler(sim, command)`. A mod-command translator:
# `translate(sim, player_id, args) -> iterable of (name, args)` for one captured
# `LocalCommand_*`/`Command_*` call with the capture's plain arguments.
CommandHandler = Callable[["Simulator", Command], None]
ModCommandTranslator = Callable[["Simulator", int, tuple], Iterable[tuple]]


@dataclass
class Mechanic:
    """One mechanic's hooks. `tick` runs once per tick after that tick's commands."""

    name: str
    tick: Callable[["Simulator"], None]
    commands: Dict[str, CommandHandler] = field(default_factory=dict)
    mod_commands: Dict[str, ModCommandTranslator] = field(default_factory=dict)


MECHANICS: Dict[str, Mechanic] = {}


def register(mechanic: Mechanic) -> Mechanic:
    MECHANICS[mechanic.name] = mechanic
    return mechanic


class SimError(Exception):
    """A test's mistake: no mechanic handles the command, or an unknown mechanic name."""


class Refused(SimError):
    """A handler refuses a command the game would have ignored (an unknown or foreign
    building, a squad the building can't produce, not enough resources). The Simulator
    records the reason on the entry and carries on; a test asserts on `Command.refused`."""


class Simulator:
    def __init__(self, world: World, mechanics: Iterable[str] = ()) -> None:
        self.world = world
        self.tick = 0  # ticks run so far; the Runner's tick numbering starts at 1 too
        self.mechanics: List[Mechanic] = []  # enabled, in registration order (the tick order)
        self.pending: List[Command] = []  # issued, not yet applied, in issue order
        self.applied: List[Command] = []  # the Input stream so far
        self.events: List[Event] = []  # every event emitted so far
        for name in mechanics:
            self.enable(name)

    def enable(self, name: str) -> Mechanic:
        """Turns a mechanic on. Mechanics tick in registration order (`MECHANICS`), whatever
        the order they were enabled in, so accounting always runs before production."""
        mechanic = MECHANICS.get(name)
        if mechanic is None:
            raise SimError(f"no mechanic named {name!r}; registered: {sorted(MECHANICS)}")
        if mechanic not in self.mechanics:
            self.mechanics.append(mechanic)
            self.mechanics.sort(key=lambda m: list(MECHANICS).index(m.name))
        return mechanic

    def enabled(self, name: str) -> bool:
        return any(m.name == name for m in self.mechanics)

    ###
    # Commands
    ###

    def command(self, player: int, name: str, **args: Any) -> Command:
        """Issues one command from a test; it's applied at the start of the next tick."""
        command = Command(self.tick + 1, player, name, args)
        self.pending.append(command)
        return command

    def mod_command(self, scar_name: str, args: tuple) -> List[Command]:
        """Turns one captured `LocalCommand_*`/`Command_*` call (plain arguments, as the
        capture records them) into Input stream entries, if an enabled mechanic handles that
        SCAR function; otherwise none. The player is the call's `('player', id)` argument,
        else the owner of its first `('entity', id)` argument."""
        for mechanic in self.mechanics:
            translate = mechanic.mod_commands.get(scar_name)
            if translate is None:
                continue
            player = self._player_of(args)
            if player is None:
                return []
            return [self.command(player, name, **cmd_args) for name, cmd_args in translate(self, player, args)]
        return []

    def _player_of(self, args: tuple) -> Optional[int]:
        for arg in args:
            if isinstance(arg, tuple) and arg and arg[0] == 'player':
                return arg[1]
        for arg in args:
            if isinstance(arg, tuple) and arg and arg[0] == 'entity' and arg[1] in self.world.entities:
                return self.world.entities[arg[1]].owner
        return None

    ###
    # Ticks
    ###

    def step(self, ticks: int = 1) -> List[Event]:
        """Advances game time by `ticks` ticks on its own, returning the events emitted."""
        first = len(self.events)
        for _ in range(ticks):
            self.world.game_time += TICK
            self.run_tick()
        return self.events[first:]

    def run_tick(self) -> List[Event]:
        """One tick without touching game time (the Runner advances it): applies the
        commands due, then runs every enabled mechanic in enabling order."""
        self.tick += 1
        first = len(self.events)
        due = [c for c in self.pending if c.tick <= self.tick]
        self.pending = [c for c in self.pending if c.tick > self.tick]
        for command in due:
            self._apply(command)
        for mechanic in self.mechanics:
            mechanic.tick(self)
        return self.events[first:]

    def events_at(self, tick: int) -> List[Event]:
        return [e for e in self.events if e.tick == tick]

    def emit(self, name: str, **payload: Any) -> Event:
        event = Event(self.tick, name, payload)
        self.events.append(event)
        return event

    def _apply(self, command: Command) -> None:
        for mechanic in self.mechanics:
            handler = mechanic.commands.get(command.name)
            if handler is not None:
                try:
                    handler(self, command)
                except Refused as refusal:
                    command.refused = str(refusal)
                self.applied.append(command)
                return
        raise SimError(f"no enabled mechanic handles command {command.name!r} (enabled: {[m.name for m in self.mechanics]})")
