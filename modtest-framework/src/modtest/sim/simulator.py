"""The Simulator: the game engine every run is built on. It owns the World's clock and the
tick loop; the mod test runner's Lua host and the Arena are clients of it.

    sim = Simulator(world, mechanics=["production", "accounting"])
    sim.command(player=1, name="train", building=100, squad="unit_villager_1_abb")
    events = sim.step(ticks=160)

Each tick: time advances, the tick's commands are applied, the enabled mechanics run, the
events they emitted go to every subscriber, then every after-tick hook runs (the Lua host
fires the mod's rules there). Mechanics are modules of `modtest.sim`, one per mechanic,
registered by name in `MECHANICS`; with none on, a tick only advances time. Commands reach
the Simulator as Input stream entries (`Command`), whether a test, the mod or an Agent
issued them.

This package reads and changes the World and the blueprint data only. It never imports
`env`, `fakes` or lupa: clients build on it, never the other way round.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Callable, Dict, Iterable, List, Optional, Tuple

from modtest.world import TICK, World


@dataclass(frozen=True)
class Ref:
    """An ID typed as a squad or an entity, for a primitive given an ID that both a squad and
    an entity use (tests pick IDs freely). Build with `squad(id)` or `entity(id)`."""

    kind: str  # 'squad' or 'entity'
    id: int


def squad(id: int) -> Ref:
    return Ref('squad', id)


def entity(id: int) -> Ref:
    return Ref('entity', id)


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
    # the commands a mod's call carries out before it returns: a placed building is there for the recorder
    # in the same step as the script (game_0091, game_0092), and an item's cost is gone (game_0095)
    at_once: Tuple[str, ...] = ()
    requires: Tuple[str, ...] = ()  # mechanics enabled along with this one (construction needs movement)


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


# An event subscriber: called with each Event as it's delivered.
Subscriber = Callable[[Event], None]


class Simulator:
    def __init__(self, world: World, mechanics: Iterable[str] = ()) -> None:
        self.world = world
        self.tick = 0  # ticks run so far; the first tick is 1
        self.mechanics: List[Mechanic] = []  # enabled, in registration order (the tick order)
        self.pending: List[Command] = []  # issued, not yet applied, in issue order
        self.applied: List[Command] = []  # the Input stream so far
        self.events: List[Event] = []  # every event emitted or fired so far
        self.subscribers: List[Subscriber] = []  # get every event, in subscription order
        self.after_tick: List[Callable[[], None]] = []  # run at the end of every tick, in order
        for name in mechanics:
            self.enable(name)

    def resolve(self, id: "int | Ref", fn: str) -> Ref:
        """The squad or entity an ID names. A bare ID must name exactly one live record;
        wrap it in `squad()`/`entity()` when it names both."""
        if isinstance(id, Ref):
            records = self.world.squads if id.kind == 'squad' else self.world.entities
            if id.id not in records:
                raise SimError(f"{fn}: no {id.kind} {id.id} (destroyed or never added)")
            return id
        kinds = [k for k, records in (('squad', self.world.squads), ('entity', self.world.entities)) if id in records]
        if not kinds:
            raise SimError(f"{fn}: no squad or entity {id} (destroyed or never added)")
        if len(kinds) > 1:
            raise SimError(f"{fn}: {id} is both a squad and an entity; pass squad({id}) or entity({id})")
        return Ref(kinds[0], id)

    def subscribe(self, subscriber: Subscriber) -> None:
        self.subscribers.append(subscriber)

    def enable(self, name: str) -> Mechanic:
        """Turns a mechanic on, with the ones it requires. Mechanics tick in registration
        order (`MECHANICS`), whatever the order they were enabled in, so accounting always
        runs before production."""
        mechanic = MECHANICS.get(name)
        if mechanic is None:
            raise SimError(f"no mechanic named {name!r}; registered: {sorted(MECHANICS)}")
        for required in mechanic.requires:
            self.enable(required)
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

    def apply_now(self, player: int, name: str, **args: Any) -> Command:
        """Applies one command at once, between ticks, and delivers its events. It counts as the next
        tick's, whose start is when a replay of `applied` applies it."""
        command = Command(self.tick + 1, player, name, args)
        first = len(self.events)
        self._apply(command)
        for event in self.events[first:]:
            self._deliver(event)
        return command

    def _apply_pending(self) -> None:
        """`apply_now` for every command issued for the next tick."""
        due = [c for c in self.pending if c.tick <= self.tick + 1]
        self.pending = [c for c in self.pending if c.tick > self.tick + 1]
        first = len(self.events)
        for command in due:
            self._apply(command)
        for event in self.events[first:]:
            self._deliver(event)

    def replay(self, commands: Iterable[Command]) -> List[Command]:
        """Queues copies of recorded Input stream entries at their own ticks (a TAS, or another
        run's `applied`), for a test that replays a game. Entries for ticks already run are
        applied on the next tick."""
        copies = [Command(c.tick, c.player, c.name, dict(c.args)) for c in commands]
        self.pending.extend(copies)
        return copies

    def mod_command(self, scar_name: str, args: tuple) -> List[Command]:
        """Turns one captured `LocalCommand_*`/`Command_*` call (plain arguments, as the
        capture records them) into Input stream entries, if an enabled mechanic handles that
        SCAR function; otherwise none. The player is the call's `('player', id)` argument,
        else the owner of its first `('entity', id)` argument."""
        tried = []  # two mechanics may share a translator, and one that acts by itself returns nothing
        for mechanic in self.mechanics:
            translate = mechanic.mod_commands.get(scar_name)
            if translate is None or translate in tried:
                continue
            tried.append(translate)
            player = self._player_of(args)
            if player is None:
                return []
            entries = [self.command(player, name, **cmd_args) for name, cmd_args in translate(self, player, args)]
            if not entries:
                continue
            if any(entry.name in mechanic.at_once for entry in entries):
                self._apply_pending()  # with those before it, so a unit's last order still wins
            return entries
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
        """Runs `ticks` ticks, returning the events emitted during them. This is the only
        thing that advances `world.game_time`."""
        first = len(self.events)
        for _ in range(ticks):
            self._tick()
        return self.events[first:]

    def _tick(self) -> None:
        self.world.game_time += TICK
        self.tick += 1
        first = len(self.events)
        due = [c for c in self.pending if c.tick <= self.tick]
        self.pending = [c for c in self.pending if c.tick > self.tick]
        for command in due:
            self._apply(command)
        for mechanic in self.mechanics:
            mechanic.tick(self)
        # delivered after every mechanic has run, so a subscriber sees the tick's whole state
        for event in self.events[first:]:
            self._deliver(event)
        for hook in list(self.after_tick):
            hook()

    def events_at(self, tick: int) -> List[Event]:
        return [e for e in self.events if e.tick == tick]

    def emit(self, name: str, **payload: Any) -> Event:
        """Records an event from a mechanic; subscribers get it once every mechanic of the
        tick has run."""
        event = Event(self.tick, name, payload)
        self.events.append(event)
        return event

    def fire(self, name: str, payload: Any = None) -> Event:
        """Records an event a test injects and delivers it at once, without advancing time.
        `payload` is passed to subscribers as given (the Lua host turns dicts into tables)."""
        event = Event(self.tick, name, payload if payload is not None else {})
        self.events.append(event)
        self._deliver(event)
        return event

    def _deliver(self, event: Event) -> None:
        for subscriber in list(self.subscribers):
            subscriber(event)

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
