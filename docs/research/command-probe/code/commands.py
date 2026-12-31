"""What a live session can send besides the library's commands (`aoe4ai.gameshim.commands`): reads,
listeners, and the few orders the library doesn't cover, each with why it is here.

An order that proves itself moves to the library. One needs its dataclass and its `@translates` function
here. In a translation, `P` is the seat's player.
"""
from __future__ import annotations

import json
from dataclasses import dataclass
from typing import Any, Callable, Dict, Iterable, List

from aoe4ai.gameshim.command_scripts import _TRANSLATORS, _bool, _ids, _Lua, _num, _pos
from aoe4ai.gameshim.commands import Aoe4Command


class Lua(_Lua):
    """The library's `_Lua` for ids of anyone's: the whole command is skipped when one is gone."""

    def __init__(self, call: str, ids: Iterable[int] = ()):
        super().__init__(call, f"others = {_ids([*ids])}")


# Lua put before each translation's call, for reading and showing values. What sends an order uses the mod's helpers
# (`AoE4AIScript_*`), as the library's translations do.
HELPERS = """\
	-- v[k], or nil when v has no such field or can't have one
	local function field(v, k)
		local ok, x = pcall(function() return v[k] end)
		return ok and x or nil
	end
	-- What a read reports for a value: a handle as its kind, ID and blueprint, a position as (x, y, z)
	local function show(v, depth)
		depth = depth or 0
		if type(v) == "number" then return string.format("%.10g", v) end
		if type(v) ~= "table" and type(v) ~= "userdata" then return tostring(v) end
		local function get(k) return field(v, k) end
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
	-- Keeps the last 30 lines of a kind for Watched, each with the game time and the tick that will record it
	local function note(kind, text)
		local all = _G.aoe4ai_probe_events
		local last = _G.aoe4ai_probe_tick
		all[kind] = all[kind] or {}
		table.insert(all[kind], string.format("%.3f s tick %s ", World_GetGameTime(), last and show(last + 1) or "?") .. text)
		if #all[kind] > 30 then table.remove(all[kind], 1) end
	end
	-- The squads an event's payload names, each by a handle or a table with its ID, its own or a member's
	local function squads_in(ctx)
		local out = {}
		for _, v in pairs(ctx) do
			local id = field(v, "SquadID") or field(v, "EntityID")
			out[#out + 1] = id and AoE4AIOrders_SquadOf(id)
		end
		return out
	end
	-- Sends squad s, also one that is inside, an order past the library's checks. A position is moved to; an ID is what cmd, SCMD_Attack or SCMD_Gather, is aimed at
	local function order(s, cmd, target, queued)
		local g = SGroup_CreateIfNotFound("aoe4ai_cmd_order")
		SGroup_Clear(g)
		SGroup_Add(g, s)
		if type(target) ~= "number" then
			LocalCommand_SquadMovePos(P, g, target, queued or false, false, false, 0)
			return
		end
		local squad = AoE4AIOrders_SquadOf(target)
		if squad then
			local at = SGroup_CreateIfNotFound("aoe4ai_cmd_order_squad")
			SGroup_Clear(at)
			SGroup_Add(at, squad)
			LocalCommand_SquadSquad(P, g, cmd, at, queued or false)
		else
			local at = EGroup_CreateIfNotFound("aoe4ai_cmd_order_entity")
			EGroup_Clear(at)
			EGroup_Add(at, Entity_FromID(target))
			LocalCommand_SquadEntity(P, g, cmd, at, queued or false)
		end
	end
	-- Lets out those inside h, a building or a squad, toward pos, without the mod giving them anything as after Ungarrison
	local function unload(h, pos)
		if field(h, "SquadID") then
			local g = SGroup_CreateIfNotFound("aoe4ai_cmd_order")
			SGroup_Clear(g)
			SGroup_Add(g, h)
			LocalCommand_SquadPos(P, g, SCMD_UnloadSquads, pos, false)
		else
			local g = EGroup_CreateIfNotFound("aoe4ai_cmd_order_entity")
			EGroup_Clear(g)
			EGroup_Add(g, h)
			LocalCommand_EntityPos(P, g, CMD_UnloadSquads, pos)
		end
	end
"""


###
# Translation helpers
###

def translates(command: type) -> Callable:
    """Registers a function from a `command` to its `Lua` as that command's translation."""
    def register(translate: Callable[[Any], Lua]) -> Callable[[Any], Lua]:
        def with_helpers(cmd: Any) -> _Lua:
            lua = translate(cmd)
            return _Lua(HELPERS + "\t" + lua.call, lua.spec)

        _TRANSLATORS[command] = with_helpers
        return translate
    return register


def scar_call(cmd: Aoe4Command) -> str:
    """A command's SCAR without the helpers, for showing."""
    return _TRANSLATORS[type(cmd)](cmd).call.removeprefix(HELPERS).strip()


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


# Sets up what the helper `note` needs. The recorder's tick is private to it, but each tick it passes it to
# this global function, so a wrapper can keep it.
KEEP_EVENTS = """_G.aoe4ai_probe_events = _G.aoe4ai_probe_events or {}
	if not _G.aoe4ai_probe_resend then
		_G.aoe4ai_probe_resend = AoE4AITerrain_Resend
		_G.AoE4AITerrain_Resend = function(held, tick, ring)
			_G.aoe4ai_probe_tick = tick
			return _G.aoe4ai_probe_resend(held, tick, ring)
		end
	end"""


def report(lines: str) -> str:
    """Lua that reports the table `out` filled by `lines`. The error is the only way back to the sender, so a read
    that worked shows as an ERROR line."""
    return f'local out = {{}}\n\t{lines}\n\terror(table.concat(out, "; "), 0)'


def _read(what: str) -> str:
    return "\n\t".join(f"out[#out + 1] = {json.dumps(x[:60])} .. \" = \" .. try(function() return {x} end)"
                       for x in READS.get(what, [what]))


@dataclass
class ReadSquad(Aoe4Command):
    """Reports a squad: a name in `READS`, or any Lua expression of `s`, `e` and `P`. The expression can also give an
    order the library refuses, such as a direct one to a unit inside: `order(s, SCMD_Move, World_Pos(x, 0, z))`,
    `order(s, SCMD_Gather, id)` or `order(s, SCMD_Attack, id)`, or let out those inside without orders from the mod:
    `unload(s, World_Pos(x, 0, z))`. It then reports `nil`, or `failed:` when the call raised."""
    squad: int
    what: str


@translates(ReadSquad)
def _read_squad(c: ReadSquad) -> Lua:
    return Lua(f"local s = Squad_FromID({int(c.squad)})\n\tlocal e = Squad_GetFirstEntity(s)\n\t{report(_read(c.what))}",
               [c.squad])


@dataclass
class ReadEntity(Aoe4Command):
    """As `ReadSquad`, for an entity: a building, a holy site, a relic. A building lets out with `unload(e, ...)`."""
    entity: int
    what: str


@translates(ReadEntity)
def _read_entity(c: ReadEntity) -> Lua:
    return Lua(f"local e = Entity_FromID({int(c.entity)})\n\tlocal _, s = pcall(Entity_GetSquad, e)\n\t{report(_read(c.what))}",
               [c.entity])


@dataclass
class Watch(Aoe4Command):
    """Starts keeping the last 30 of each event in `WATCHED`, for `Watched`. Once per game. Each `GE_SquadUnloaded` also
    says, as read in the handler, whether each squad it names is still inside, where it is and whether it is idle."""


@translates(Watch)
def _watch(c: Watch) -> Lua:
    # _G outlives the script, and a listener has to be a named global
    return Lua(f"""{KEEP_EVENTS}
	local function on_unloaded(ctx, text)
		local ok, squads = pcall(squads_in, ctx)
		squads = ok and squads or {{}}
		for _, s in ipairs(squads) do
			text = text .. "; " .. show(s) .. " in entity " .. try(Squad_IsInHoldEntity, s) .. ", in squad "
				.. try(Squad_IsInHoldSquad, s) .. ", at " .. try(Squad_GetPosition, s) .. ", idle " .. try(Squad_IsIdle, s)
		end
		note("GE_SquadUnloaded", text .. (#squads == 0 and "; no squad found" or ""))
		local armed = _G.aoe4ai_probe_armed
		for _, s in ipairs(squads) do
			if armed and Squad_GetID(s) == armed.id then
				_G.aoe4ai_probe_armed = nil
				note("MoveOnUnload", show(s) .. (armed.queued and " queued" or " unqueued") .. " move: " .. try(function()
					order(s, SCMD_Move, armed.pos, armed.queued)
					return "sent"
				end))
				return
			end
		end
	end
	for _, kind in ipairs({{{', '.join(map(json.dumps, WATCHED))}}}) do
		local name = "AoE4AIProbe_On" .. kind
		if not _G[name] then
			_G[name] = function(ctx)
				pcall(kind == "GE_SquadUnloaded" and on_unloaded or function(_, text) note(kind, text) end, ctx, show(ctx))
			end
			pcall(Rule_AddGlobalEvent, _G[name], _G[kind])
		end
	end""")


@dataclass
class Watched(Aoe4Command):
    """Reports the events kept since `Watch` or the last `Watched`, and forgets them."""


@translates(Watched)
def _watched(c: Watched) -> Lua:
    return Lua(report("""for kind, list in pairs(_G.aoe4ai_probe_events or {not_started = {}}) do
		out[#out + 1] = kind .. ": " .. table.concat(list, " | ")
	end
	if _G.aoe4ai_probe_armed then out[#out + 1] = "MoveOnUnload still waits for squad " .. show(_G.aoe4ai_probe_armed.id) end
	_G.aoe4ai_probe_events = {}"""))


@dataclass
class MoveOnUnload(Aoe4Command):
    """The next `GE_SquadUnloaded` that names the squad sends it this move, once, from the event's own handler. `Watched`
    shows whether it did. Needs `Watch` first; sent again, it replaces the squad that waits."""
    squad: int
    x: float
    z: float
    queued: bool = False


@translates(MoveOnUnload)
def _move_on_unload(c: MoveOnUnload) -> Lua:
    return Lua(f"""if not _G.AoE4AIProbe_OnGE_SquadUnloaded then
		error("send Watch first", 0)
	end
	_G.aoe4ai_probe_armed = {{id = {int(c.squad)}, pos = {_pos(c.x, c.z)}, queued = {_bool(c.queued)}}}""", [c.squad])


@dataclass
class WatchBuilds(Aoe4Command):
    """From now on each unit made adds a `built` line for `Watched`: where the unit stands and, for each of these
    buildings, how far away it is, its queue and its entry in the recorder's `AOE4AI_ORDERS`, all read as
    `GE_BuildItemComplete` arrives. Sent again, it reads the new buildings instead."""
    buildings: List[int]


@translates(WatchBuilds)
def _watch_builds(c: WatchBuilds) -> Lua:
    return Lua(f"""{KEEP_EVENTS}
	_G.aoe4ai_probe_builders = {{{', '.join(f'Entity_FromID({int(b)})' for b in c.buildings)}}}
	if not _G.AoE4AIProbe_OnBuilt then
		_G.AoE4AIProbe_OnBuilt = function(ctx)
			local line = {{show(ctx) .. " at " .. try(Squad_GetPosition, ctx.spawnedSquad)}}
			for _, b in ipairs(_G.aoe4ai_probe_builders) do
				line[#line + 1] = show(b) .. " away " .. try(function()
					local at, from = Squad_GetPosition(ctx.spawnedSquad), Entity_GetPosition(b)
					return math.sqrt((at.x - from.x) ^ 2 + (at.z - from.z) ^ 2)
				end) .. " queue " .. try(queue, b) .. " orders " .. try(function()
					return AOE4AI_ORDERS[tostring(Entity_GetID(b))]
				end)
			end
			note("built", table.concat(line, ", "))
		end
		Rule_AddGlobalEvent(_G.AoE4AIProbe_OnBuilt, GE_BuildItemComplete)
	end""", c.buildings)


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


@translates(ReadLine)
def _read_line(c: ReadLine) -> Lua:
    return Lua(f"""local e = Squad_GetFirstEntity(Squad_FromID({int(c.walker)}))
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
	end"""), [c.walker])


@dataclass
class ReadMap(Aoe4Command):
    """Reports `rows` rows of the map from `row`, 0 at the lowest z, one character every `step` metres: ` ` sky,
    `.` land, `~` water, `?` a failed read, `#` land that rises or falls `rise` metres or more from the sample to its left."""
    row: int
    rows: int
    step: float = 4.0
    rise: float = 2.0


@translates(ReadMap)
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
# Orders the library doesn't cover
###

@dataclass
class CancelProduction(Aoe4Command):
    """The building cancels one queued unit or upgrade, for a refund. `item` is its number among the orders the
    building has accepted, from 1, finished and cancelled ones included: not its place in the queue.

    Here because it is the player's own order. The library's `Cancel` changes the game's state directly, which
    would probably desync a multiplayer game, so this may have to replace it there."""
    building: int
    item: int


@translates(CancelProduction)
def _cancel_production(c: CancelProduction) -> Lua:
    return _Lua(f"LocalCommand_EntityExt(P, c.building.entities, CMD_CancelProduction, {int(c.item)}, false)",
                f"building = {_ids([c.building])}")


# Other ways to end the game of any player than the library's `Surrender`. Why: ../drafts/journeys.md#surrender
SURRENDERS: Dict[str, str] = {
    'defeated': "Core_SetPlayerDefeated(P, Surrender_LoserPresentation, WR_SURRENDER)",
    'broadcast': 'if not _surrender.network_registered then\n\t\tSurrender_Start()\n\tend\n\t'
                 'Command_PlayerBroadcastMessage(P, P, network_events["Surrender_Notify"], "")',
    'lose': "World_SetPlayerLose(P)",
    'kill': "World_KillPlayer(P, KPR_Lost)",
}


@dataclass
class SurrenderBy(Aoe4Command):
    """Ends the seat's game in one of the `SURRENDERS` ways. Can't be undone."""
    way: str


@translates(SurrenderBy)
def _surrender_by(c: SurrenderBy) -> Lua:
    return Lua(SURRENDERS[c.way])
