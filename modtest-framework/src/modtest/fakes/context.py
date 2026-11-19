"""What every fake family gets: the Env, the World, the Capture, and converters from Lua
arguments to World records that raise a Lua-visible error naming the function and argument."""

from __future__ import annotations

import random
from typing import Any, Dict, List, Optional, Tuple

from modtest.capture import Capture
from modtest.env import Env
from modtest.handles import describe
from modtest.sim import Simulator
from modtest.world import Blueprint, Entity, Group, Player, Squad, Vec3, World, resource_names


class ScarError(Exception):
    """A fake got an argument no source allows, or hit a state the game would fail on."""


class Context:
    def __init__(self, env: Env, world: World, capture: Capture, sim: Optional[Simulator] = None) -> None:
        self.env = env
        self.world = world
        self.capture = capture
        # the engine under the fakes: state changes a mechanic also makes go through it
        self.sim = sim if sim is not None else Simulator(world)
        self.h = env.handles
        self.modules: List[str] = []  # Core_RegisterModule names, in order
        # The game gives no guarantee about the order modules get a hook, so every delegate
        # call shuffles them and no test can come to depend on an order. The seed makes a
        # failing run reproducible; the Runner prints it.
        self.seed: int = random.randrange(2**32)
        self._module_rng = random.Random(self.seed)
        self.installed: set = set()  # names install_all has given a fake
        self.driver: Any = None  # set by the Driver, for Rule_* and the lifecycle
        self.resource_names: Dict[int, str] = resource_names(env.data['constants'])

    def reseed(self, seed: int) -> None:
        """Restarts the module shuffle from `seed` (to replay a failing run)."""
        self.seed = seed
        self._module_rng = random.Random(seed)

    def ordered_modules(self) -> List[str]:
        """Registered modules in a fresh random order for one delegate call."""
        modules = list(self.modules)
        self._module_rng.shuffle(modules)
        return modules

    ###
    # Lua argument -> World record
    ###

    def player(self, fn: str, value: Any, arg: int = 1) -> Player:
        pid = self._id(fn, value, arg, 'player')
        player = self.world.players.get(pid)
        if player is None:
            raise ScarError(f"{fn}: argument {arg} is player {pid}, which is not in the World")
        return player

    def squad(self, fn: str, value: Any, arg: int = 1) -> Squad:
        sid = self._id(fn, value, arg, 'squad')
        squad = self.world.squads.get(sid)
        if squad is None:
            raise ScarError(f"{fn}: argument {arg} is squad {sid}, which is destroyed or unknown")
        return squad

    def entity(self, fn: str, value: Any, arg: int = 1) -> Entity:
        eid = self._id(fn, value, arg, 'entity')
        entity = self.world.entities.get(eid)
        if entity is None:
            raise ScarError(f"{fn}: argument {arg} is entity {eid}, which is destroyed or unknown")
        return entity

    def group(self, fn: str, value: Any, kind: str, arg: int = 1) -> Group:
        gid = self._id(fn, value, arg, kind)
        group = self.world.groups.get(gid)
        if group is None or group.kind != kind:
            raise ScarError(f"{fn}: argument {arg} is {kind} {gid}, which is destroyed or unknown")
        return group

    def blueprint(self, fn: str, value: Any, arg: int = 1) -> Blueprint:
        pbgid = self._id(fn, value, arg, 'blueprint')
        bp = self.world.blueprints.from_id(pbgid)
        if bp is None:
            raise ScarError(f"{fn}: argument {arg} is blueprint {pbgid}, which the catalogue doesn't know")
        return bp

    def position(self, fn: str, value: Any, arg: int = 1) -> Vec3:
        if self.h.kind(value) != 'position':
            raise ScarError(f"{fn}: argument {arg} expected a position, got {describe(value)}")
        return (float(value.x), float(value.y), float(value.z))

    def number(self, fn: str, value: Any, arg: int = 1) -> float:
        if isinstance(value, bool) or not isinstance(value, (int, float)):
            raise ScarError(f"{fn}: argument {arg} expected a number, got {describe(value)}")
        return float(value)

    def integer(self, fn: str, value: Any, arg: int = 1) -> int:
        if isinstance(value, bool) or not isinstance(value, (int, float)):
            raise ScarError(f"{fn}: argument {arg} expected a number, got {describe(value)}")
        return int(value)

    def string(self, fn: str, value: Any, arg: int = 1) -> str:
        if not isinstance(value, str):
            raise ScarError(f"{fn}: argument {arg} expected a string, got {describe(value)}")
        return value

    def resource(self, fn: str, value: Any, arg: int = 2) -> str:
        """An RT_* constant value -> World resource key."""
        name = self.resource_names.get(self.integer(fn, value, arg))
        if name is None:
            raise ScarError(f"{fn}: argument {arg} is not an RT_* resource type: {describe(value)}")
        return name

    def _id(self, fn: str, value: Any, arg: int, kind: str) -> int:
        if self.h.kind(value) != kind:
            raise ScarError(f"{fn}: argument {arg} expected a {kind}, got {describe(value)}")
        return self.h.id_of(value, kind)

    ###
    # World record -> Lua handle
    ###

    def player_handle(self, player: Player) -> Any:
        return self.h.player(player.id)

    def squad_handle(self, squad: Squad) -> Any:
        return self.h.squad(squad.id)

    def entity_handle(self, entity: Entity) -> Any:
        return self.h.entity(entity.id)

    def group_handle(self, group: Group) -> Any:
        return self.h.sgroup(group.id) if group.kind == 'sgroup' else self.h.egroup(group.id)

    def blueprint_handle(self, bp: Blueprint) -> Any:
        return self.h.blueprint(bp.pbgid, bp.pbg_type)

    def position_handle(self, pos: Vec3) -> Any:
        return self.h.position(*pos)

    def owner_handle(self, fn: str, owner: Optional[int]) -> Any:
        if owner is None or owner not in self.world.players:
            raise ScarError(f"{fn}: the object is owned by the world, not a player")
        return self.h.player(owner)

    def enum(self, name: str) -> Any:
        return self.env.enums[name]

    def scartype_name(self, value: Any) -> str:
        """The scartype_tostring of any Lua value."""
        kind = self.h.kind(value)
        if kind is not None:
            return _SCARTYPE_BY_KIND[kind]
        return _scartype_of_plain(value, self.env)


_SCARTYPE_BY_KIND = {
    'player': "PLAYER",
    'squad': "SQUAD",
    'entity': "ENTITY",
    'sgroup': "SGROUP",
    'egroup': "EGROUP",
    'position': "SCARPOS",
    'locstring': "LOCSTRING",
    'blueprint': "PBG",
}


def _scartype_of_plain(value: Any, env: Env) -> str:
    from modtest.env import Enum  # local: avoids a cycle through fakes at import time

    if value is None:
        return "NIL"
    if isinstance(value, bool):
        return "BOOLEAN"
    if isinstance(value, (int, float)):
        return "NUMBER"
    if isinstance(value, str):
        return "STRING"
    if isinstance(value, Enum):
        return "ENUM"
    lua_type = env.globals.type(value)
    if lua_type == "table":
        return "TABLE"
    if lua_type == "function":
        return "FUNCTION"
    return "UNKNOWN"
