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

# Commands whose translation is confirmed: seen to do its job in a game, and not free where a player would pay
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
	local function upgrade(name) return blueprint("upgrade", BP_GetUpgradeBlueprint, nil, name) end
	-- A building's cost to P as {type, amount} pairs
	local function costs(bp)
		local c = Player_GetEntityBPCost(P, bp)
		return {{RT_Food, c.food}, {RT_Wood, c.wood}, {RT_Gold, c.gold}, {RT_Stone, c.stone}}
	end
	-- The construct call never charges, so the cost is taken here. It refuses nothing out loud either,
	-- so the resources and the site are checked first
	local function build(builders, bp, site, facing, queued)
		local cost = costs(bp)
		for _, c in ipairs(cost) do
			if Player_GetResource(P, c[1]) < c[2] then error("not enough resources", 0) end
		end
		if not Player_CanPlaceStructureOnPosition(P, builders, bp, site, facing) then error("the site is blocked", 0) end
		LocalCommand_PlayerSquadConstructBuilding(P, builders, bp, site, facing, queued)
		for _, c in ipairs(cost) do
			if c[2] > 0 then Player_GiftResource(P, c[1], -c[2]) end
		end
	end
"""


###
# Translation helpers
###

def translates(command: type, confirmed: bool) -> Callable:
    """Registers a function from a `command` to its `Lua` as that command's translation.
    `confirmed` is what `CONFIRMED` says."""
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


def upgrade(name: str) -> str:
    """An upgrade by blueprint name ("upgrade_unit_spearman_2")."""
    return f"upgrade({json.dumps(name)})"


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
class AttackGround(Aoe4Command):
    """The squads fire at the ground at the position."""
    squads: List[int]
    x: float
    z: float


@translates(AttackGround, confirmed=True)
def _attack_ground(c: AttackGround) -> Lua:
    # Players send SCMD_Attack (67) onto a point; SquadPositionAttack only walks there
    return Lua(f"LocalCommand_SquadPos(P, {group('squads', c.squads)}, SCMD_Attack, {position(c.x, c.z)}, false)",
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
class Stop(Aoe4Command):
    """The squads drop their orders and stand still."""
    squads: List[int]


@translates(Stop, confirmed=True)
def _stop(c: Stop) -> Lua:
    return Lua(f"LocalCommand_Squad(P, {group('squads', c.squads)}, SCMD_Stop, false)", squads=c.squads)


@dataclass
class HoldPosition(Aoe4Command):
    """The squads stay where they are and fight only what they can reach."""
    squads: List[int]


@translates(HoldPosition, confirmed=True)
def _hold_position(c: HoldPosition) -> Lua:
    # 1 turns hold on
    return Lua(f"LocalCommand_SquadExt(P, {group('squads', c.squads)}, SCMD_HoldPosition, 1, false)", squads=c.squads)


@dataclass
class AttackAnimal(Aoe4Command):
    """The squads attack a wild animal, such as a boar. The recording gives the animal's entity ID, and the
    order needs its squad."""
    squads: List[int]
    animal: int


@translates(AttackAnimal, confirmed=True)
def _attack_animal(c: AttackAnimal) -> Lua:
    return Lua(f"""local target = SGroup_CreateIfNotFound("aoe4ai_cmd_target")
	SGroup_Clear(target)
	SGroup_Add(target, Entity_GetSquad(entities[{int(c.animal)}]))
	LocalCommand_SquadSquad(P, {group('squads', c.squads)}, SCMD_Attack, target, false)""",
               squads=c.squads, entities=[c.animal])


@dataclass
class AttackSquad(Aoe4Command):
    """The squads attack an enemy squad. A wild animal has only an entity ID: use `AttackAnimal`."""
    squads: List[int]
    target: int


@translates(AttackSquad, confirmed=True)
def _attack_squad(c: AttackSquad) -> Lua:
    return Lua(f"LocalCommand_SquadSquad(P, {group('squads', c.squads)}, SCMD_Attack, "
               f"{group('target', [c.target])}, false)", squads=c.squads + [c.target])


@dataclass
class AttackBuilding(Aoe4Command):
    """The squads attack an enemy building."""
    squads: List[int]
    building: int


@translates(AttackBuilding, confirmed=True)
def _attack_building(c: AttackBuilding) -> Lua:
    return Lua(f"LocalCommand_SquadEntity(P, {group('squads', c.squads)}, SCMD_Attack, "
               f"{egroup('building', [c.building])}, false)", squads=c.squads, entities=[c.building])


@dataclass
class PickUpRelic(Aoe4Command):
    """The monk picks up the relic."""
    monk: int
    relic: int


@translates(PickUpRelic, confirmed=True)
def _pick_up_relic(c: PickUpRelic) -> Lua:
    return Lua(f"LocalCommand_SquadEntityAbility(P, {group('monk', [c.monk])}, {egroup('relic', [c.relic])}, "
               f"{ability('pickup_relic')}, false, false)", squads=[c.monk], entities=[c.relic])


@dataclass
class UseAbility(Aoe4Command):
    """The squads use an ability that takes no target. For a monk's conversion, `Convert`."""
    squads: List[int]
    ability: str


@translates(UseAbility, confirmed=True)
def _use_ability(c: UseAbility) -> Lua:
    return Lua(f"LocalCommand_SquadAbility(P, {group('squads', c.squads)}, {ability(c.ability)}, false, false)",
               squads=c.squads)


@dataclass
class Convert(Aoe4Command):
    """The monk, carrying a relic, converts the enemy units near it. It takes about 6 seconds."""
    monk: int


@translates(Convert, confirmed=True)
def _convert(c: Convert) -> Lua:
    # Needs a target, as ForceDropOff does
    return Lua(f"LocalCommand_SquadSquadAbility(P, {group('monk', [c.monk])}, {group('target', [c.monk])}, "
               f"{ability('monk_conversion')}, false, false)", squads=[c.monk])


@dataclass
class Garrison(Aoe4Command):
    """The squads go inside the building."""
    squads: List[int]
    building: int
    queued: bool = False


@translates(Garrison, confirmed=True)
def _garrison(c: Garrison) -> Lua:
    return Lua(f"LocalCommand_SquadEntity(P, {group('squads', c.squads)}, SCMD_Load, "
               f"{egroup('building', [c.building])}, {str(c.queued).lower()})", squads=c.squads, entities=[c.building])


@dataclass
class GarrisonSquad(Aoe4Command):
    """The squads get into another squad, such as a ram."""
    squads: List[int]
    carrier: int


@translates(GarrisonSquad, confirmed=True)
def _garrison_squad(c: GarrisonSquad) -> Lua:
    return Lua(f"LocalCommand_SquadSquad(P, {group('squads', c.squads)}, SCMD_Load, "
               f"{group('carrier', [c.carrier])}, false)", squads=c.squads + [c.carrier])


@dataclass
class UngarrisonSquad(Aoe4Command):
    """The squad, such as a ram, lets out everyone inside, toward the position."""
    carrier: int
    x: float
    z: float


@translates(UngarrisonSquad, confirmed=True)
def _ungarrison_squad(c: UngarrisonSquad) -> Lua:
    return Lua(f"LocalCommand_SquadPos(P, {group('carrier', [c.carrier])}, SCMD_UnloadSquads, "
               f"{position(c.x, c.z)}, false)", squads=[c.carrier])


@dataclass
class DepositRelic(Aoe4Command):
    """The monk puts the relic it carries in the building."""
    monk: int
    building: int
    queued: bool = False


@translates(DepositRelic, confirmed=True)
def _deposit_relic(c: DepositRelic) -> Lua:
    return Lua(f"LocalCommand_SquadEntityAbility(P, {group('monk', [c.monk])}, {egroup('building', [c.building])}, "
               f"{ability('monk_statetree_deposit_relic')}, false, {str(c.queued).lower()})",
               squads=[c.monk], entities=[c.building])


@dataclass
class DropRelic(Aoe4Command):
    """The monk puts the relic it carries on the ground at the position."""
    monk: int
    x: float
    z: float


@translates(DropRelic, confirmed=True)
def _drop_relic(c: DropRelic) -> Lua:
    return Lua(f"LocalCommand_SquadPosAbility(P, {group('monk', [c.monk])}, {position(c.x, c.z)}, "
               f"{ability('monk_statetree_drop_relic')}, false, false)", squads=[c.monk])


@dataclass
class DropOffHerd(Aoe4Command):
    """The scout leads the sheep following it to the building and leaves them there."""
    scout: int
    building: int


@translates(DropOffHerd, confirmed=True)
def _drop_off_herd(c: DropOffHerd) -> Lua:
    return Lua(f"LocalCommand_SquadEntityAbility(P, {group('scout', [c.scout])}, {egroup('building', [c.building])}, "
               f"{ability('scout_drop_off_herd_at_entity')}, false, false)", squads=[c.scout], entities=[c.building])


###
# Commands: villagers
###

@dataclass
class Gather(Aoe4Command):
    """The villagers gather a tree, mine or berry bush, idle or busy. A herded sheep or its carcass is a
    squad: use `GatherSquad`."""
    villagers: List[int]
    node: int
    queued: bool = False


@translates(Gather, confirmed=True)
def _gather(c: Gather) -> Lua:
    return Lua(f"LocalCommand_SquadEntity(P, {group('villagers', c.villagers)}, SCMD_Gather, "
               f"{egroup('node', [c.node])}, {str(c.queued).lower()})", squads=c.villagers, entities=[c.node])


@dataclass
class GatherSquad(Aoe4Command):
    """The villagers gather a squad: a herded sheep, a deer or a carcass."""
    villagers: List[int]
    target: int


@translates(GatherSquad, confirmed=True)
def _gather_squad(c: GatherSquad) -> Lua:
    return Lua(f"LocalCommand_SquadSquad(P, {group('villagers', c.villagers)}, SCMD_Gather, "
               f"{group('target', [c.target])}, false)", squads=c.villagers + [c.target])


@dataclass
class DropOff(Aoe4Command):
    """The villagers take what they carry to the drop-off building."""
    villagers: List[int]
    building: int


@translates(DropOff, confirmed=True)
def _drop_off(c: DropOff) -> Lua:
    return Lua(f"LocalCommand_SquadEntity(P, {group('villagers', c.villagers)}, SCMD_Gather, "
               f"{egroup('building', [c.building])}, false)", squads=c.villagers, entities=[c.building])


@dataclass
class ForceDropOff(Aoe4Command):
    """Gathering villagers take what they carry to the nearest drop-off, then go back to gathering."""
    villagers: List[int]


@translates(ForceDropOff, confirmed=True)
def _force_drop_off(c: ForceDropOff) -> Lua:
    # The villagers have to be named as the target too: SquadAbility fires the ability and does nothing
    return Lua(f"LocalCommand_SquadSquadAbility(P, {group('villagers', c.villagers)}, {group('target', c.villagers)}, "
               f"{ability('force_dropoff')}, false, false)", squads=c.villagers)


@dataclass
class SeekShelter(Aoe4Command):
    """The villagers go inside the nearest building that can hold them."""
    villagers: List[int]


@translates(SeekShelter, confirmed=True)
def _seek_shelter(c: SeekShelter) -> Lua:
    # Needs a target, as ForceDropOff does
    return Lua(f"LocalCommand_SquadSquadAbility(P, {group('villagers', c.villagers)}, {group('target', c.villagers)}, "
               f"{ability('villager_town_bell')}, false, false)", squads=c.villagers)


@dataclass
class ReturnToWork(Aoe4Command):
    """Villagers sent inside by `SeekShelter` come out and go back to what they were gathering."""
    villagers: List[int]


@translates(ReturnToWork, confirmed=True)
def _return_to_work(c: ReturnToWork) -> Lua:
    # Needs a target, as ForceDropOff does
    return Lua(f"LocalCommand_SquadSquadAbility(P, {group('villagers', c.villagers)}, {group('target', c.villagers)}, "
               f"{ability('villager_return_to_work')}, false, false)", squads=c.villagers)


@dataclass
class Build(Aoe4Command):
    """The villager places a building, paid for at once, and builds it. Use the exact blueprint name.
    A blocked site or too few resources is an error, and nothing is placed. Cancel it with
    `CancelFoundation(..., refund=True)`. For several builders, `BuildTogether`."""
    villager: int
    building: str
    x: float
    z: float
    queued: bool = False


@translates(Build, confirmed=True)
def _build(c: Build) -> Lua:
    x, z = _num(c.x), _num(c.z)
    # facing: as far past the site as the builder is before it, as the command probe sent
    return Lua(f"""local from = Squad_GetPosition(squads[{int(c.villager)}])
	local site = World_Pos({x}, from.y, {z})
	local facing = World_Pos(2 * {x} - from.x, from.y, 2 * {z} - from.z)
	build({group('builders', [c.villager])}, {building(c.building)}, site, facing, {str(c.queued).lower()})""",
               squads=[c.villager])


@dataclass
class BuildTogether(Aoe4Command):
    """As `Build`, with several villagers building the one building."""
    villagers: List[int]
    building: str
    x: float
    z: float


@translates(BuildTogether, confirmed=True)
def _build_together(c: BuildTogether) -> Lua:
    x, z = _num(c.x), _num(c.z)
    # facing: from the first villager, as in Build
    return Lua(f"""local from = Squad_GetPosition(squads[{int(c.villagers[0])}])
	local site = World_Pos({x}, from.y, {z})
	local facing = World_Pos(2 * {x} - from.x, from.y, 2 * {z} - from.z)
	build({group('builders', c.villagers)}, {building(c.building)}, site, facing, false)""",
               squads=c.villagers)


@dataclass
class JoinBuild(Aoe4Command):
    """The villagers help build a foundation that is already placed."""
    villagers: List[int]
    foundation: int


@translates(JoinBuild, confirmed=True)
def _join_build(c: JoinBuild) -> Lua:
    return Lua(f"LocalCommand_SquadEntity(P, {group('villagers', c.villagers)}, SCMD_BuildStructure, "
               f"{egroup('foundation', [c.foundation])}, false)", squads=c.villagers, entities=[c.foundation])


@dataclass
class RepairSquad(Aoe4Command):
    """The villagers repair a ram or other siege engine, which should stand still."""
    villagers: List[int]
    target: int


@translates(RepairSquad, confirmed=True)
def _repair_squad(c: RepairSquad) -> Lua:
    return Lua(f"LocalCommand_SquadSquadAbility(P, {group('villagers', c.villagers)}, {group('target', [c.target])}, "
               f"{ability('villager_repair')}, false, false)", squads=c.villagers + [c.target])


@dataclass
class RepairBuilding(Aoe4Command):
    """The villagers repair a damaged building."""
    villagers: List[int]
    building: int


@translates(RepairBuilding, confirmed=True)
def _repair_building(c: RepairBuilding) -> Lua:
    return Lua(f"LocalCommand_SquadEntityAbility(P, {group('villagers', c.villagers)}, "
               f"{egroup('building', [c.building])}, {ability('villager_repair')}, false, false)",
               squads=c.villagers, entities=[c.building])


@dataclass
class Wall(Aoe4Command):
    """The villagers build a wall ("building_defense_palisade") from one point to another."""
    villagers: List[int]
    wall: str
    x1: float
    z1: float
    x2: float
    z2: float


# Not usable in a real game: it places the wall without charging for it.
# TODO: walls and gates need the resource check, site check and charge that `build` in HELPERS does.
# The plan is to merge them into Build. A wall costs per segment, so its cost needs the segment count
@translates(Wall, confirmed=False)
def _wall(c: Wall) -> Lua:
    return Lua(f"LocalCommand_PlayerSquadConstructFence(P, {group('builders', c.villagers)}, {building(c.wall)}, "
               f"{position(c.x1, c.z1)}, {position(c.x2, c.z2)}, false)", squads=c.villagers)


@dataclass
class PlaceWall(Aoe4Command):
    """Places a wall's foundations from one point to another, with no builder: send villagers to them with
    `JoinBuild`. Use the exact blueprint name ("building_defense_palisade_ott")."""
    wall: str
    x1: float
    z1: float
    x2: float
    z2: float


@translates(PlaceWall, confirmed=True)
def _place_wall(c: PlaceWall) -> Lua:
    # The last argument is payOnApply. With true, a piece is charged as the first villager gets near, not on
    # placement as a player's is; with false, a building placed by the matching call was never charged
    return Lua(f"LocalCommand_PlayerPlaceAndConstructFencePlanned(P, {building(c.wall)}, "
               f"{position(c.x1, c.z1)}, {position(c.x2, c.z2)}, false, true)")


###
# Commands: player
###

@dataclass
class ChooseCivUpgrade(Aoe4Command):
    """The player uses a civ special that the game adds to the player UI, such as an Ottoman vizier point. For an
    upgrade a building offers, `Research`."""
    upgrade: str


@translates(ChooseCivUpgrade, confirmed=True)
def _choose_civ_upgrade(c: ChooseCivUpgrade) -> Lua:
    return Lua(f"LocalCommand_PlayerUpgrade(P, {upgrade(c.upgrade)}, false, false)")


@dataclass
class Surrender(Aoe4Command):
    """The player gives up the game."""


@translates(Surrender, confirmed=True)
def _surrender(c: Surrender) -> Lua:
    # The game's own function, not a player command. PCMD_Surrender only marks the player as surrendered
    return Lua("Surrender_OnSurrenderMatchRequested()")


###
# Commands: buildings
###

@dataclass
class Train(Aoe4Command):
    """The building queues one unit: villagers, military, siege, traders and prelates all seen."""
    building: int
    unit: str


@translates(Train, confirmed=True)
def _train(c: Train) -> Lua:
    return Lua(f"LocalCommand_EntityBuildSquad(P, {egroup('building', [c.building])}, {unit(c.unit)})",
               entities=[c.building])


@dataclass
class Research(Aoe4Command):
    """The building queues the upgrade."""
    building: int
    upgrade: str


@translates(Research, confirmed=True)
def _research(c: Research) -> Lua:
    return Lua(f"LocalCommand_EntityUpgrade(P, {egroup('building', [c.building])}, {upgrade(c.upgrade)}, false, false)",
               entities=[c.building])


@dataclass
class Ungarrison(Aoe4Command):
    """The building lets out every squad inside, toward the position."""
    building: int
    x: float
    z: float


@translates(Ungarrison, confirmed=True)
def _ungarrison(c: Ungarrison) -> Lua:
    return Lua(f"LocalCommand_EntityPos(P, {egroup('building', [c.building])}, CMD_UnloadSquads, {position(c.x, c.z)})",
               entities=[c.building])


@dataclass
class BuildingAbility(Aoe4Command):
    """The building uses an ability that takes no target, such as `core_market_buy_wood`."""
    building: int
    ability: str


@translates(BuildingAbility, confirmed=True)
def _building_ability(c: BuildingAbility) -> Lua:
    return Lua(f"LocalCommand_EntityAbility(P, {egroup('building', [c.building])}, {ability(c.ability)}, false, false)",
               entities=[c.building])


@dataclass
class TargetFire(Aoe4Command):
    """The building, such as an outpost, shoots at an enemy squad."""
    building: int
    target: int


@translates(TargetFire, confirmed=True)
def _target_fire(c: TargetFire) -> Lua:
    return Lua(f"LocalCommand_EntitySquad(P, {egroup('building', [c.building])}, CMD_AttackForced, "
               f"{group('target', [c.target])})", squads=[c.target], entities=[c.building])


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


@dataclass
class RallyToEntity(Aoe4Command):
    """The building's new units go to the entity: a resource, a relic or a building."""
    building: int
    target: int


@translates(RallyToEntity, confirmed=True)
def _rally_to_entity(c: RallyToEntity) -> Lua:
    return Lua(f"LocalCommand_EntityEntity(P, {egroup('building', [c.building])}, CMD_RallyPoint, "
               f"{egroup('target', [c.target])})", entities=[c.building, c.target])


@dataclass
class RallyToSquad(Aoe4Command):
    """The building's new units go to the squad, such as a herded sheep."""
    building: int
    target: int


@translates(RallyToSquad, confirmed=True)
def _rally_to_squad(c: RallyToSquad) -> Lua:
    return Lua(f"LocalCommand_EntitySquad(P, {egroup('building', [c.building])}, CMD_RallyPoint, "
               f"{group('target', [c.target])})", entities=[c.building], squads=[c.target])


@dataclass
class CancelProduction(Aoe4Command):
    """The building cancels one queued unit or upgrade, for a refund. `item` is its number in everything ever
    ordered at that building, from 1: not its place in the queue."""
    building: int
    item: int


@translates(CancelProduction, confirmed=True)
def _cancel_production(c: CancelProduction) -> Lua:
    return Lua(f"LocalCommand_EntityExt(P, {egroup('building', [c.building])}, CMD_CancelProduction, "
               f"{int(c.item)}, false)", entities=[c.building])


@dataclass
class CancelFoundation(Aoe4Command):
    """Removes a building that isn't finished. The game refunds only what it charged itself, so set
    `refund` for one placed by `Build` or `BuildTogether`."""
    foundation: int
    refund: bool = False


@translates(CancelFoundation, confirmed=True)
def _cancel_foundation(c: CancelFoundation) -> Lua:
    refund = f"""
	for _, c in ipairs(costs(Entity_GetBlueprint(entities[{int(c.foundation)}]))) do
		if c[2] > 0 then Player_GiftResource(P, c[1], c[2]) end
	end""" if c.refund else ""
    return Lua(f"LocalCommand_Entity(P, {egroup('foundation', [c.foundation])}, CMD_CancelConstruction){refund}",
               entities=[c.foundation])


@dataclass
class DeleteBuilding(Aoe4Command):
    """Destroys the player's own building."""
    building: int


@translates(DeleteBuilding, confirmed=True)
def _delete_building(c: DeleteBuilding) -> Lua:
    return Lua(f"LocalCommand_Entity(P, {egroup('building', [c.building])}, CMD_Destroy)", entities=[c.building])
