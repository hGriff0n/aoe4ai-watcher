"""The commands a live session can send, each with the one SCAR translation we currently think works.

Same shape as the library (`aoe4ai.gameshim.commands`, `command_scripts`), so confirmed ones can move
there. A command that takes a new form of call needs its dataclass and its `@translates` function here.
In a translation, `P` is the seat's player.
"""
from __future__ import annotations

import json
from dataclasses import dataclass
from typing import Any, Callable, List, Set

from aoe4ai.gameshim.command_scripts import _TRANSLATORS, _ids, _Lua as Lua, _num
from aoe4ai.gameshim.commands import Aoe4Command, Move

# Commands whose translation was seen to work in a game
CONFIRMED: Set[type] = {Move}

# Lua put before each translation's call. `squads` and `entities` are the script's own tables.
HELPERS = """\
	local function sgroup(name, ids)
		local g = SGroup_CreateIfNotFound("aoe4ai_cmd_" .. name)
		SGroup_Clear(g)
		for _, id in ipairs(ids) do SGroup_Add(g, squads[id]) end
		return g
	end
	local function egroup(name, ids)
		local g = EGroup_CreateIfNotFound("aoe4ai_cmd_" .. name)
		EGroup_Clear(g)
		for _, id in ipairs(ids) do EGroup_Add(g, entities[id]) end
		return g
	end
	-- english -> eng, abbasid_ha_01 -> abb_ha_01
	local function civ()
		local race = Player_GetRaceName(P)
		local base, variant = race:match("^(.-)(_ha_.+)$")
		base = base or race
		return (base == "japanese" and "jpn" or base:sub(1, 3)) .. (variant or "")
	end
	-- The civ's own name goes before the exact one: a generic blueprint can exist and not be buildable
	local function blueprint(kind, get, convert, name)
		local ok, bp = pcall(function() return convert and convert(name, P) end)
		if ok and bp then return bp end
		for _, n in ipairs({name .. "_" .. civ(), name .. "_control_" .. civ(), name}) do
			ok, bp = pcall(get, n)
			if ok and bp then return bp end
		end
		error("no " .. kind .. " blueprint for " .. name, 0)
	end
	local function ability(name) return blueprint("ability", BP_GetAbilityBlueprint, nil, name) end
	local function unit(name)
		return blueprint("unit", BP_GetSquadBlueprint, Cardinal_ConvertTypeToSquadBlueprint, name)
	end
	local function building(name)
		return blueprint("building", BP_GetEntityBlueprint, Cardinal_ConvertTypeToEntityBlueprint, name)
	end
"""


###
# Translation helpers
###

def translates(command: type, confirmed: bool) -> Callable:
    """Registers a function from a `command` to its `Lua` as that command's translation."""
    def register(translate: Callable[[Any], Lua]) -> Callable[[Any], Lua]:
        def with_helpers(cmd: Any) -> Lua:
            lua = translate(cmd)
            return Lua(HELPERS + "\t" + lua.call, lua.squads, lua.entities)

        _TRANSLATORS[command] = with_helpers
        CONFIRMED.discard(command)
        if confirmed:
            CONFIRMED.add(command)
        return translate
    return register


def scar_call(cmd: Aoe4Command) -> str:
    """A command's SCAR without the helpers, for showing."""
    return _TRANSLATORS[type(cmd)](cmd).call.removeprefix(HELPERS).strip()


def group(name: str, squads: List[int]) -> str:
    """An SGroup of these squads. Each argument of one call needs its own name."""
    return f'sgroup("{name}", {_ids(squads)})'


def egroup(name: str, entities: List[int]) -> str:
    """As `group`, an EGroup of buildings, resource nodes or relics."""
    return f'egroup("{name}", {_ids(entities)})'


def ability(name: str) -> str:
    return f"ability({json.dumps(name)})"


def unit(name: str) -> str:
    """A unit by type ("villager", for the civ and age) or blueprint name."""
    return f"unit({json.dumps(name)})"


def building(name: str) -> str:
    """A building by type ("house", for the civ) or blueprint name."""
    return f"building({json.dumps(name)})"


def position(x: float, z: float) -> str:
    return f"World_Pos({_num(x)}, 0.0, {_num(z)})"


###
# Commands: units
###

@dataclass
class AttackMove(Aoe4Command):
    """The squads walk to the position, fighting what they meet."""
    squads: List[int]
    x: float
    z: float


@translates(AttackMove, confirmed=True)
def _attack_move(c: AttackMove) -> Lua:
    return Lua(f"LocalCommand_SquadPos(P, {group('squads', c.squads)}, SCMD_AttackMove, {position(c.x, c.z)}, false)",
               squads=c.squads)


@dataclass
class MoveToSquad(Aoe4Command):
    """The squads walk to another squad."""
    squads: List[int]
    target: int


@translates(MoveToSquad, confirmed=True)
def _move_to_squad(c: MoveToSquad) -> Lua:
    return Lua(f"LocalCommand_SquadSquad(P, {group('squads', c.squads)}, SCMD_Move, "
               f"{group('target', [c.target])}, false)", squads=c.squads + [c.target])


@dataclass
class Patrol(Aoe4Command):
    """The squads patrol between where they are and the position."""
    squads: List[int]
    x: float
    z: float


@translates(Patrol, confirmed=True)
def _patrol(c: Patrol) -> Lua:
    return Lua(f"LocalCommand_SquadPos(P, {group('squads', c.squads)}, SCMD_AddPatrolPoint, "
               f"{position(c.x, c.z)}, false)", squads=c.squads)


@dataclass
class DeleteSquads(Aoe4Command):
    """Kills the player's own squads."""
    squads: List[int]


@translates(DeleteSquads, confirmed=True)
def _delete_squads(c: DeleteSquads) -> Lua:
    return Lua(f"LocalCommand_Squad(P, {group('squads', c.squads)}, SCMD_Destroy, false)", squads=c.squads)


@dataclass
class PickUpRelic(Aoe4Command):
    """The monk picks up the relic."""
    monk: int
    relic: int


@translates(PickUpRelic, confirmed=True)
def _pick_up_relic(c: PickUpRelic) -> Lua:
    return Lua(f"LocalCommand_SquadEntityAbility(P, {group('monk', [c.monk])}, {egroup('relic', [c.relic])}, "
               f"{ability('pickup_relic')}, false, false)", squads=[c.monk], entities=[c.relic])


###
# Commands: villagers
###

@dataclass
class Gather(Aoe4Command):
    """The villagers gather a tree, mine or berry bush. Seen to work on idle villagers; with busy ones
    the check couldn't tell. A herded sheep or its carcass is a squad, which this call can't target."""
    villagers: List[int]
    node: int


@translates(Gather, confirmed=True)
def _gather(c: Gather) -> Lua:
    return Lua(f"LocalCommand_SquadEntity(P, {group('villagers', c.villagers)}, SCMD_Gather, "
               f"{egroup('node', [c.node])}, false)", squads=c.villagers, entities=[c.node])


@dataclass
class DropOff(Aoe4Command):
    """The villagers take what they carry to a drop-off building."""
    villagers: List[int]


@translates(DropOff, confirmed=False)
def _drop_off(c: DropOff) -> Lua:
    return Lua(f"LocalCommand_SquadAbility(P, {group('villagers', c.villagers)}, {ability('force_dropoff')}, "
               "false, false)", squads=c.villagers)


@dataclass
class Build(Aoe4Command):
    """The villager places a building ("house") and builds it. Only one builder has been tried."""
    villager: int
    building: str
    x: float
    z: float


@translates(Build, confirmed=True)
def _build(c: Build) -> Lua:
    x, z = _num(c.x), _num(c.z)
    # facing: as far past the site as the builder is before it, as the command probe sent
    return Lua(f"""local from = Squad_GetPosition(squads[{int(c.villager)}])
	local site = World_Pos({x}, from.y, {z})
	local facing = World_Pos(2 * {x} - from.x, from.y, 2 * {z} - from.z)
	LocalCommand_PlayerSquadConstructBuilding(P, {group('builders', [c.villager])}, {building(c.building)}, site, facing, false)""",
               squads=[c.villager])


###
# Commands: buildings
###

@dataclass
class Train(Aoe4Command):
    """The building queues one unit. Seen to work for a villager at a town center."""
    building: int
    unit: str


@translates(Train, confirmed=True)
def _train(c: Train) -> Lua:
    return Lua(f"LocalCommand_EntityBuildSquad(P, {egroup('building', [c.building])}, {unit(c.unit)})",
               entities=[c.building])


@dataclass
class Rally(Aoe4Command):
    """The building's new units go to the position."""
    building: int
    x: float
    z: float


@translates(Rally, confirmed=True)
def _rally(c: Rally) -> Lua:
    return Lua(f"LocalCommand_EntityPos(P, {egroup('building', [c.building])}, CMD_RallyPoint, {position(c.x, c.z)})",
               entities=[c.building])
