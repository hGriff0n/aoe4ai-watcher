"""The commands a live session can send, each with the one SCAR translation we currently think works.

Same shape as the library (`aoe4ai.gameshim.commands`, `command_scripts`), so confirmed ones can move
there. A command that takes a new form of call needs its dataclass and its `@translates` function here.
In a translation, `P` is the seat's player.
"""
from __future__ import annotations

import json
from dataclasses import dataclass
from typing import Any, Callable, Dict, List, Set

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
	-- What a read reports for a value: a handle as its kind, ID and blueprint, a position as (x, y, z)
	local function show(v, depth)
		depth = depth or 0
		if type(v) == "number" then return string.format("%.10g", v) end
		if type(v) ~= "table" and type(v) ~= "userdata" then return tostring(v) end
		local function get(k)
			local ok, x = pcall(function() return v[k] end)
			return ok and x or nil
		end
		local function named(kind, id, bp)
			local ok, name = pcall(bp)
			return kind .. " " .. show(id) .. (ok and name and " " .. name or "")
		end
		if get("EntityID") then
			return named("entity", get("EntityID"), function()
				return BP_GetName(Entity_GetBlueprint(Entity_FromID(v.EntityID)))
			end)
		elseif get("SquadID") then
			return named("squad", get("SquadID"), function()
				return BP_GetName(Squad_GetBlueprint(Squad_FromID(v.SquadID)))
			end)
		elseif get("PlayerID") then
			return "player " .. show(get("PlayerID"))
		elseif get("PropertyBagGroupID") then
			return named("bp", get("PropertyBagGroupID"), function() return BP_GetName(v) end)
		elseif get("x") and get("z") then
			return string.format("(%.2f, %.2f, %.2f)", v.x, get("y") or 0, v.z)
		elseif type(v) == "userdata" or depth > 3 then
			return tostring(v)
		end
		local parts = {}
		for k, x in pairs(v) do parts[#parts + 1] = tostring(k) .. "=" .. show(x, depth + 1) end
		table.sort(parts)
		return "{" .. table.concat(parts, ", ") .. "}"
	end
	-- f's value, or why it has none: a missing function or a failed call must not lose the other reads
	local function try(f, ...)
		local ok, v = pcall(f, ...)
		return ok and show(v) or "failed: " .. tostring(v)
	end
	-- The members of the group that fill(group) fills
	local function squads_of(fill)
		local g = SGroup_CreateIfNotFound("aoe4ai_cmd_read")
		SGroup_Clear(g)
		fill(g)
		local out = {}
		for i = 1, SGroup_CountSpawned(g) do out[i] = SGroup_GetSpawnedSquadAt(g, i) end
		return out
	end
	local _SLOTS = "IDLE_AGGRO_COMBAT_TARGET CACHED_ATTACK_TARGET HERDER_TARGET CHARGE_BLOCK_TARGET COMBAT_TARGET "
		.. "COVER_TARGET FORMATION_SPOT RETALIATE_TARGET ATTACK_COMMAND_TARGET RESOURCE_DROPOFF "
		.. "COMMANDED_COMBAT_TARGET RESOURCE_DEPOSIT FLEE_FROM_TARGET LEASH_TARGET ENTITY_CONSTRUCT_TARGET "
		.. "CHARGE_TARGET VEHICLE_TARGET FORCED_ENGAGED_TARGET RESOURCE_DROPOFF_SEARCH_RESULT ENTITY_MOVE_TARGET "
		.. "COMBAT_CONSTRAINT_LOCATION ATTACK_MOVE_TARGET ENTITY_COMMAND_TARGET"
	local _COMMITTED = "COMMITTED_PICK_UP_TARGET COMMITTED_CHARGE_TARGET COMMITTED_ENTITY_COMBAT_TARGET "
		.. "COMMITTED_IDLE_AGGRO_TARGET COMMITTED_ABILITY COMMITTED_CREATOR COMMITTED_RETALIATE_TARGET "
		.. "COMMITTED_FORCED_ENGAGEMENT COMMITTED_RESOURCE_DEPOSIT COMMITTED_ENTITY_MOVE_TARGET "
		.. "COMMITTED_RESOURCE_DROPOFF COMMITTED_VEHICLE_TARGET COMMITTED_UNLOAD_DESTINATION COMMITTED_HOLD "
		.. "COMMITTED_UNLOAD_SQUAD COMMITTED_HERDER_TARGET COMMITTED_CONSTRUCT COMMITTED_ATTACK_MOVE_TARGET "
		.. "COMMITTED_COMMANDED_COMBAT_TARGET COMMITTED_ENTITY_FACE_TARGET"
	-- The state-tree slots of e that hold something. The names are the two enums in Attrib.sga
	local function slots(e)
		local out, failed = {}, 0
		for type_name, names in pairs({statetree_entity_target_type = _SLOTS,
			statetree_commited_target_type = _COMMITTED}) do
			for name in names:gmatch("%S+") do
				for _, kind in ipairs({"EntityTarget", "SquadTarget", "Vector3f"}) do
					local ok, v = pcall(function() return _G["Entity_GetStateTreeTargeting_" .. kind](e, type_name, name) end)
					if not ok then
						failed = failed + 1
						out.first_failure = out.first_failure or tostring(v)
					elseif v ~= nil and not (kind == "Vector3f" and v.x == 0 and v.z == 0) then
						out[name .. "/" .. kind] = v
					end
				end
			end
		end
		out.failed = failed
		return out
	end
	-- h's state-model keys that aren't 0, false or empty. scope is "Entity" or "Squad", keys is kind -> names
	local function model(scope, h, keys)
		local out, failed = {}, {}
		for kind, names in pairs(keys) do
			for name in names:gmatch("%S+") do
				local ok, v = pcall(function() return _G[scope .. "_GetStateModel" .. kind](h, name) end)
				if not ok then
					failed[#failed + 1] = name
				elseif v and v ~= 0 then
					out[name .. "/" .. kind] = v
				end
			end
		end
		out.failed = table.concat(failed, " ")
		return out
	end
	-- What lies within radius of e that could be carried, with the keys that may say it is
	local function near(e, radius)
		local g = EGroup_CreateIfNotFound("aoe4ai_cmd_read")
		EGroup_Clear(g)
		World_GetNeutralEntitiesNearPoint(g, Entity_GetPosition(e), radius)
		local out = {}
		for i = 1, EGroup_Count(g) do
			local x = EGroup_GetEntityAt(g, i)
			local bp = BP_GetName(Entity_GetBlueprint(x))
			if bp:match("relic") or bp:match("gaia") or bp:match("corpse") or bp:match("carcass") then
				out[#out + 1] = {what = x, at = Entity_GetPosition(x),
					model = model("Entity", x, {Bool = "is_carried is_being_carried"})}
			end
		end
		return out
	end
	local function by_resource(f, h)
		return {food = try(f, h, RT_Food), wood = try(f, h, RT_Wood), gold = try(f, h, RT_Gold), stone = try(f, h, RT_Stone)}
	end
	local function by_player(f)
		local out = {}
		for i = 1, World_GetPlayerCount() do
			local p = World_GetPlayerAt(i)
			out[show(p)] = try(f, p)
		end
		return out
	end
	local function queue(e)
		local out = {}
		for i = 0, Entity_GetProductionQueueSize(e) - 1 do
			out[i] = try(Entity_GetProductionQueueItem, e, i) .. " " .. try(Entity_GetProductionQueueItemType, e, i)
		end
		return out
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


def _note(holders: str, kind: str, target: str, queued: bool = False) -> str:
    """The line after an order's call that reports it to the recorder, which can't read a script's
    queued orders or rallies. Orders without it leave the recorder's list for the unit as it was."""
    return f'\n\tAoE4AI_NoteOrder({holders}, "{kind}", {target}, {str(queued).lower()})'


###
# Reads
###

# What ReadSquad and ReadEntity can report, each a list of Lua expressions. `s` is the squad, `e` the entity;
# a squad's `e` is its first member, and a building has no `s`. The names come from the API list and Attrib.sga, and
# most were read in game_0091: which ones answer, and what they give, is in data/run_report.md, live session 7. A name
# that report doesn't list is still unsettled. The recorder reads the useful ones itself.
READS: Dict[str, List[str]] = {
    'held': [
        'Entity_GetStateModelInt(e, "pickup_attachments_count")',
        'model("Entity", e, {Bool = "is_carrying_entity dropping_relic is_carried is_being_carried", '
        'Int = "pickup_attachments_max_count relic_count held_relic_last_issued_tick", '
        'Float = "carrying_relics Relic_Count", '
        'EntityTarget = "claimed_relic held_ability_target carcass_dropoff_target entity_target temp_target '
        'temp_target_two", SquadTarget = "held_ability_target temp_target temp_target_two"})',
        'model("Squad", s, {Bool = "is_carrying_entity", Int = "pickup_attachments_count", '
        'EntityTarget = "claimed_relic held_ability_target temp_target"})',
        'slots(e)',
        'Entity_GetNumInteractors(e, "pickup_item")',
        'Entity_GetNumInteractors(e, "food_generation")',
        'near(e, 6)',
    ],
    'carried': [
        'by_resource(Entity_GetResource, e)',
        'by_resource(Squad_GetResource, s)',
        'by_resource(Squad_IsGatheringResourceType, s)',
        'Entity_GetRemainingResourceDepositAmount(e)',
        'model("Entity", e, {Float = "additional_carry_food_amount additional_carry_wood_amount '
        'additional_carry_gold_amount additional_carry_stone_amount gathered_food gathered_wood '
        'total_resources_deposited", EntityTarget = "last_resource_dropoff_target"})',
        'slots(e)',
    ],
    'orders': [
        'Squad_IsIdle(s)', 'Squad_HasActiveCommand(s)', 'Squad_HasAcceptedCommands(s)', 'Squad_IsMoving(s)',
        'Squad_IsAttackMoving(s)', 'Squad_IsAttacking(s, 1)', 'Squad_IsConstructing(s)', 'Squad_IsHoldingPosition(s)',
        # GetDestination may only be called when HasDestination is true
        'Squad_HasDestination(s) and Squad_GetDestination(s)',
        'Entity_GetActiveCommand(e)', 'Entity_GetAttackTargetSquad(e)', 'Entity_GetAttackTargetEntity(e)',
        'squads_of(function(g) Squad_GetAttackTargets(s, g) end)',
        'model("Entity", e, {EntityTarget = "last_construction_target last_resource_dropoff_target '
        'held_ability_target", SquadTarget = "held_ability_target", Vector3f = "return_to_work_location"})',
        'slots(e)',
    ],
    # Of a building
    'queue': ['Entity_HasProductionQueue(e)', 'queue(e)', 'by_resource(Player_GetResource, P)'],
    'rally': ['Entity_GetRallyPointPositions(e)', 'Entity_GetActiveCommand(e)'],
    'aim': [
        'Entity_GetActiveCommand(e)', 'Entity_GetAttackTargetSquad(e)', 'Entity_GetAttackTargetEntity(e)',
        'Entity_IsAttacking(e, 1)', 'slots(e)',
    ],
    'site': [
        'World_OwnsEntity(e)', 'not World_OwnsEntity(e) and Entity_GetPlayerOwner(e)', 'Entity_IsStrategicPoint(e)',
        'by_player(function(p) return Entity_IsStrategicPointCapturedBy(e, p) end)',
        'by_player(function(p) return Player_GetStrategicPointCaptureProgress(p, e) end)',
        'Entity_GetStrategicPointSecureCount(e)', 'by_player(Player_GetNumStrategicPoints)',
    ],
    # Of a passenger, then of what holds it
    'inside': [
        'Squad_IsInHoldEntity(s)', 'Squad_IsInHoldEntity(s) and Squad_GetHoldEntity(s)',
        'Squad_IsInHoldSquad(s)', 'Squad_IsInHoldSquad(s) and Squad_GetHoldSquad(s)', 'Squad_GetPosition(s)',
    ],
    'holds': [
        's and Squad_IsHoldingAny(s)', 's and squads_of(function(g) Squad_GetSquadsHeld(s, g) end)',
        'Entity_IsHoldingAny(e)', 'squads_of(function(g) Entity_GetSquadsHeld(e, g) end)',
    ],
}

# Events the recorder doesn't record, that Watch listens to. In game_0091 GE_StrategicPointChanged came with changeType,
# strategicPointEntity, instigatorSquad and, once captured, strategicPointOwner, and GE_BuildItemStart and
# GE_BuildItemCancelled with only pbg and player. The other payloads aren't known
WATCHED = [
    "GE_StrategicPointChanged", "GE_EntityOwnerChange", "GE_SquadItemPickup", "GE_SquadItemDeposit",
    "GE_BuildItemStart", "GE_BuildItemCancelled", "GE_Garrison", "GE_GarrisonSquad", "GE_SquadUnloaded",
    "GE_CommandStatusUpdate", "GE_CommandReceiverStatusUpdate", "GE_ResourceGathererAtCapacity",
]


def report(lines: str) -> str:
    """Lua that reports the table `out` filled by `lines`. The error is the only way back to the sender, so a read
    that worked shows as an ERROR line."""
    return f'local out = {{}}\n\t{lines}\n\terror(table.concat(out, "; "), 0)'


def _read(what: str) -> str:
    return "\n\t".join(f"out[#out + 1] = {json.dumps(x[:60])} .. \" = \" .. try(function() return {x} end)"
                       for x in READS.get(what, [what]))


@dataclass
class ReadSquad(Aoe4Command):
    """Reports a squad: a name in `READS`, or any Lua expression of `s`, `e` and `P`."""
    squad: int
    what: str


@translates(ReadSquad, confirmed=False)
def _read_squad(c: ReadSquad) -> Lua:
    return Lua(f"local s = squads[{int(c.squad)}]\n\tlocal e = Squad_GetFirstEntity(s)\n\t{report(_read(c.what))}",
               squads=[c.squad])


@dataclass
class ReadEntity(Aoe4Command):
    """As `ReadSquad`, for an entity: a building, a holy site, a relic."""
    entity: int
    what: str


@translates(ReadEntity, confirmed=False)
def _read_entity(c: ReadEntity) -> Lua:
    return Lua(f"local e = entities[{int(c.entity)}]\n\tlocal _, s = pcall(Entity_GetSquad, e)\n\t{report(_read(c.what))}",
               entities=[c.entity])


@dataclass
class Watch(Aoe4Command):
    """Starts keeping the last 30 of each event in `WATCHED`, for `Watched`. Once per game."""


@translates(Watch, confirmed=False)
def _watch(c: Watch) -> Lua:
    # _G outlives the script, and a listener has to be a named global
    return Lua(f"""_G.aoe4ai_probe_events = _G.aoe4ai_probe_events or {{}}
	for _, kind in ipairs({{{', '.join(map(json.dumps, WATCHED))}}}) do
		local name = "AoE4AIProbe_On" .. kind
		if not _G[name] then
			_G[name] = function(ctx)
				pcall(function()
					local all = _G.aoe4ai_probe_events
					all[kind] = all[kind] or {{}}
					table.insert(all[kind], string.format("%.3f s ", World_GetGameTime()) .. show(ctx))
					if #all[kind] > 30 then table.remove(all[kind], 1) end
				end)
			end
			pcall(Rule_AddGlobalEvent, _G[name], _G[kind])
		end
	end""")


@dataclass
class Watched(Aoe4Command):
    """Reports the events kept since `Watch` or the last `Watched`, and forgets them."""


@translates(Watched, confirmed=False)
def _watched(c: Watched) -> Lua:
    return Lua(report("""for kind, list in pairs(_G.aoe4ai_probe_events or {not_started = {}}) do
		out[#out + 1] = kind .. ": " .. table.concat(list, " | ")
	end
	_G.aoe4ai_probe_events = {}"""))


@dataclass
class WatchBuilds(Aoe4Command):
    """From now on each unit made adds a `built` line for `Watched`: where the unit stands and, for each of these
    buildings, how far away it is, its queue and its entry in the recorder's `AOE4AI_ORDERS`, all read as
    `GE_BuildItemComplete` arrives. Sent again, it reads the new buildings instead."""
    buildings: List[int]


@translates(WatchBuilds, confirmed=False)
def _watch_builds(c: WatchBuilds) -> Lua:
    return Lua(f"""_G.aoe4ai_probe_events = _G.aoe4ai_probe_events or {{}}
	_G.aoe4ai_probe_builders = {{{', '.join(f'entities[{int(b)}]' for b in c.buildings)}}}
	if not _G.AoE4AIProbe_OnBuilt then
		_G.AoE4AIProbe_OnBuilt = function(ctx)
			local all = _G.aoe4ai_probe_events
			all.built = all.built or {{}}
			local line = {{string.format("%.3f s ", World_GetGameTime()) .. show(ctx) .. " at "
				.. try(Squad_GetPosition, ctx.spawnedSquad)}}
			for _, b in ipairs(_G.aoe4ai_probe_builders) do
				line[#line + 1] = show(b) .. " away " .. try(function()
					local at, from = Squad_GetPosition(ctx.spawnedSquad), Entity_GetPosition(b)
					return math.sqrt((at.x - from.x) ^ 2 + (at.z - from.z) ^ 2)
				end) .. " queue " .. try(queue, b) .. " orders " .. try(function()
					return AOE4AI_ORDERS[tostring(Entity_GetID(b))]
				end)
			end
			table.insert(all.built, table.concat(line, ", "))
			if #all.built > 30 then table.remove(all.built, 1) end
		end
		Rule_AddGlobalEvent(_G.AoE4AIProbe_OnBuilt, GE_BuildItemComplete)
	end""", entities=c.buildings)


@dataclass
class ReadLine(Aoe4Command):
    """Reports the ground every `step` metres from one point to another: its cell type (0 sky, 1 land, 2 water), its
    height, and how far the game moves `walker`'s spawn point to find room there. Up to 0.71 m is only the snap to the
    middle of a 1 m cell; more than 1 m is ground that can't be walked: a cliff, deep water, a tree, a building or the
    map's edge."""
    walker: int
    x1: float
    z1: float
    x2: float
    z2: float
    step: float = 1.0


@translates(ReadLine, confirmed=False)
def _read_line(c: ReadLine) -> Lua:
    return Lua(f"""local e = Squad_GetFirstEntity(squads[{int(c.walker)}])
	local x1, z1, dx, dz = {_num(c.x1)}, {_num(c.z1)}, {_num(c.x2 - c.x1)}, {_num(c.z2 - c.z1)}
	local n = math.max(1, math.ceil(math.sqrt(dx * dx + dz * dz) / {_num(c.step)}))
	""" + report("""for i = 0, n do
		local x, z = x1 + dx * i / n, z1 + dz * i / n
		local moved = try(function()
			local from = World_Pos(x, World_GetHeightAt(x, z), z)
			local to = World_GetSpawnablePosition(from, e)
			return math.sqrt((to.x - x) ^ 2 + (to.z - z) ^ 2)
		end)
		out[#out + 1] = string.format("(%.1f, %.1f) type ", x, z) .. try(World_GetTerrainCellType, x, z)
			.. " height " .. try(World_GetHeightAt, x, z) .. " moved " .. moved
	end"""), squads=[c.walker])


@dataclass
class ReadMap(Aoe4Command):
    """Reports `rows` rows of the map from `row`, 0 at the lowest z, one character every `step` metres: ` ` sky,
    `.` land, `~` water, `?` a failed read, `#` land that rises or falls `rise` metres or more from the sample to its left."""
    row: int
    rows: int
    step: float = 4.0
    rise: float = 2.0


@translates(ReadMap, confirmed=False)
def _read_map(c: ReadMap) -> Lua:
    # The origin is the middle of the map
    return Lua(f"""local step, first, rows, rise = {_num(c.step)}, {int(c.row)}, {int(c.rows)}, {_num(c.rise)}
	local width, length = World_GetWidth(), World_GetLength()
	local started = try(Game_CurrentSystemTimeSeconds)
	""" + report("""for row = first, math.min(first + rows, math.floor(length / step)) - 1 do
		local z, line, last = -length / 2 + (row + 0.5) * step, {}, nil
		for col = 0, math.floor(width / step) - 1 do
			local x = -width / 2 + (col + 0.5) * step
			local typed, kind = pcall(World_GetTerrainCellType, x, z)
			local measured, height = pcall(World_GetHeightAt, x, z)
			height = measured and height or nil
			local mark = not typed and "?" or kind == 2 and "~" or kind == 1 and "." or " "
			if mark == "." and last and height and math.abs(height - last) >= rise then mark = "#" end
			line[#line + 1], last = mark, height
		end
		out[#out + 1] = row .. ":" .. table.concat(line)
	end
	out[#out + 1] = "map " .. show(width) .. " x " .. show(length) .. ", clock " .. started .. " to "
		.. try(Game_CurrentSystemTimeSeconds)"""))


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
               f"{egroup('building', [c.building])}, {str(c.queued).lower()})" + _note(
                   group('squads', c.squads), "garrison", egroup('building', [c.building]), c.queued),
               squads=c.squads, entities=[c.building])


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
               f"{ability('monk_statetree_deposit_relic')}, false, {str(c.queued).lower()})" + _note(
                   group('monk', [c.monk]), "ability", egroup('building', [c.building]), c.queued),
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
               f"{egroup('node', [c.node])}, {str(c.queued).lower()})" + _note(
                   group('villagers', c.villagers), "gather", egroup('node', [c.node]), c.queued),
               squads=c.villagers, entities=[c.node])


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
	build({group('builders', [c.villager])}, {building(c.building)}, site, facing, {str(c.queued).lower()})"""
               + _note(group('builders', [c.villager]), "build", "site", c.queued),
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
    return Lua(f"LocalCommand_EntityPos(P, {egroup('building', [c.building])}, CMD_RallyPoint, {position(c.x, c.z)})"
               + _note(egroup('building', [c.building]), "rally", position(c.x, c.z)), entities=[c.building])


# These three always fail: the calls take exactly 4 arguments and raise with a fifth, "invalid number of arguments.
# expected: 4 received: 5" (game_0091). A player can shift-queue both orders, but no call found does it from a script.
# They are kept as a record of what was tried (data/failed_translations.md)

@dataclass
class QueueRally(Aoe4Command):
    """Always fails: `LocalCommand_EntityPos` has no place for `queued`. Meant to add a rally point after the
    building's present one."""
    building: int
    x: float
    z: float


@translates(QueueRally, confirmed=False)
def _queue_rally(c: QueueRally) -> Lua:
    return Lua(f"LocalCommand_EntityPos(P, {egroup('building', [c.building])}, CMD_RallyPoint, {position(c.x, c.z)}, "
               "true)", entities=[c.building])


@dataclass
class QueueRallyToEntity(Aoe4Command):
    """Always fails: `LocalCommand_EntityEntity` has no place for `queued`. Meant as `QueueRally`, onto an entity."""
    building: int
    target: int


@translates(QueueRallyToEntity, confirmed=False)
def _queue_rally_to_entity(c: QueueRallyToEntity) -> Lua:
    return Lua(f"LocalCommand_EntityEntity(P, {egroup('building', [c.building])}, CMD_RallyPoint, "
               f"{egroup('target', [c.target])}, true)", entities=[c.building, c.target])


@dataclass
class QueueTargetFire(Aoe4Command):
    """Always fails: `LocalCommand_EntitySquad` has no place for `queued`. Meant to have the building shoot at an enemy
    squad after its present target; send `TargetFire` once that one is dead instead (untested)."""
    building: int
    target: int


@translates(QueueTargetFire, confirmed=False)
def _queue_target_fire(c: QueueTargetFire) -> Lua:
    return Lua(f"LocalCommand_EntitySquad(P, {egroup('building', [c.building])}, CMD_AttackForced, "
               f"{group('target', [c.target])}, true)", squads=[c.target], entities=[c.building])


@dataclass
class RallyToEntity(Aoe4Command):
    """The building's new units go to the entity: a resource, a relic or a building."""
    building: int
    target: int


@translates(RallyToEntity, confirmed=True)
def _rally_to_entity(c: RallyToEntity) -> Lua:
    return Lua(f"LocalCommand_EntityEntity(P, {egroup('building', [c.building])}, CMD_RallyPoint, "
               f"{egroup('target', [c.target])})" + _note(
                   egroup('building', [c.building]), "rally", egroup('target', [c.target])),
               entities=[c.building, c.target])


@dataclass
class RallyToSquad(Aoe4Command):
    """The building's new units go to the squad, such as a herded sheep."""
    building: int
    target: int


@translates(RallyToSquad, confirmed=True)
def _rally_to_squad(c: RallyToSquad) -> Lua:
    return Lua(f"LocalCommand_EntitySquad(P, {egroup('building', [c.building])}, CMD_RallyPoint, "
               f"{group('target', [c.target])})" + _note(
                   egroup('building', [c.building]), "rally", group('target', [c.target])),
               entities=[c.building], squads=[c.target])


@dataclass
class CancelProduction(Aoe4Command):
    """The building cancels one queued unit or upgrade, for a refund. `item` is its number among the orders the
    building has accepted, from 1, finished and cancelled ones included: not its place in the queue. An order the game
    refused doesn't count. `CancelQueueItem` needs no count."""
    building: int
    item: int


@translates(CancelProduction, confirmed=True)
def _cancel_production(c: CancelProduction) -> Lua:
    return Lua(f"LocalCommand_EntityExt(P, {egroup('building', [c.building])}, CMD_CancelProduction, "
               f"{int(c.item)}, false)", entities=[c.building])


@dataclass
class CancelQueueItem(Aoe4Command):
    """As `CancelProduction`, by place in the queue: 0 is the item in production. The whole cost comes back at once.
    Seen with units; an upgrade is untested."""
    building: int
    index: int


@translates(CancelQueueItem, confirmed=True)
def _cancel_queue_item(c: CancelQueueItem) -> Lua:
    # A state function, not a player command, so in multiplayer it would probably desync the game
    return Lua(f"Entity_CancelProductionQueueItem(entities[{int(c.building)}], {int(c.index)})", entities=[c.building])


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
