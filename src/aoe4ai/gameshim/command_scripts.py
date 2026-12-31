"""`CommandScriptWriter`: the `CommandSender` over the mod's command scripts.

Each batch becomes one SCAR script, `cmd_<seq>_<seat>.scar` in the game folder, which the mod
(`gamemod/aoe4ai2/assets/scar/commands.scar`) runs on its next tick with `P` set to the seat's player.
Each command translates to fixed SCAR through `_TRANSLATORS`, the same calls a mod would hardcode.
"""
from __future__ import annotations

import json
import os
import re
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Callable, Dict, List, Optional

from aoe4ai.gameshim.commands import (
    ABILITY_TARGETS, AgeUp, Aoe4Command, Attack, AttackMove, Build, Cancel, CommandSender, Delete, DropOff,
    Garrison, Gather, HoldPosition, Move, Patrol, PlayerAbility, Rally, Repair, Research, ReturnToWork, SetUnitOrders,
    Stop, Surrender, Target, Train, Ungarrison, UseAbility,
)
from aoe4ai.observability.writers.trace import TraceWriter

_EXECUTED = re.compile(r"cmd_(\d+)_(\d+)")

# The script's start, after `squads` and `entities`, the live handle of each id it uses. An error raised
# with level 0 carries no line number.
_PRELUDE = """
-- The squad an id stands for: orders take a unit or animal by its squad, and the ticks give a wild
-- animal by its entity
local function squad_of(id) return squads[id] or Entity_GetSquad(entities[id]) end

-- Whether the player owns it. What nobody owns, such as a wild animal, has no owner to ask for
local function is_own(id)
	local s, e = squads[id], entities[id]
	if s then return not World_OwnsSquad(s) and Player_GetID(Squad_GetPlayerOwner(s)) == Player_GetID(P) end
	return not World_OwnsEntity(e) and Player_GetID(Entity_GetPlayerOwner(e)) == Player_GetID(P)
end

-- Why unit id isn't sent an order now, or nil. The game drops one queued for a unit that is inside, or
-- behind its going in (game_0095); whether an unqueued one brings it out has yet to be seen in a game.
-- The only place that refuses a unit for being inside
local function unreachable(id, queued)
	local s = squads[id]
	if not s then return end
	local inside = Squad_IsInHoldEntity(s) and Entity_GetID(Squad_GetHoldEntity(s))
		or Squad_IsInHoldSquad(s) and Squad_GetID(Squad_GetHoldSquad(s))
	if inside then return id .. " is inside " .. inside .. ": use Ungarrison or ReturnToWork on that" end
	if queued and entering[id] then return id .. " is going inside, and drops what is queued behind that" end
end

-- Runs a command as f(ids), with those of its actors that are still there, the player's and not inside
-- something. It reports the others, and skips the command when it has actors but none is left, or when a
-- target is gone. queued is nil for what is no order to units
local function run(desc, actors, targets, queued, f)
	for _, id in ipairs(targets) do
		if not squads[id] and not entities[id] then
			errors[#errors + 1] = "skipped " .. desc .. ": no squad or entity " .. id
			return
		end
	end
	local ids, gone, foreign, out_of_reach = {}, {}, {}, {}
	for _, id in ipairs(actors) do
		local list = not squads[id] and not entities[id] and gone or not is_own(id) and foreign or ids
		local why = list == ids and unreachable(id, queued)
		if why then
			out_of_reach[#out_of_reach + 1] = why
		else
			list[#list + 1] = id
		end
	end
	local skipped = #actors > 0 and #ids == 0
	local start = (skipped and "skipped " or "") .. desc
	if #gone > 0 then errors[#errors + 1] = start .. ": no squad or entity " .. table.concat(gone, ", ") end
	if #foreign > 0 then errors[#errors + 1] = start .. ": not the player's: " .. table.concat(foreign, ", ") end
	for _, why in ipairs(out_of_reach) do errors[#errors + 1] = start .. ": " .. why end
	if skipped then return end
	if queued == false then
		for _, id in ipairs(ids) do entering[id] = nil end
	end
	local ok, err = pcall(f, ids)
	if not ok then errors[#errors + 1] = desc .. ": " .. tostring(err) end
end

local function squad_name(id) return BP_GetName(Squad_GetBlueprint(squad_of(id))) end

-- The ids as a group of squads and one of entities, each nil when it would be empty. Every argument of
-- one call needs its own name, or the second fill replaces the first.
local function split(name, ids)
	if #ids == 0 then error("no ids given", 0) end
	local sg = SGroup_CreateIfNotFound("aoe4ai_" .. name .. "_squads")
	local eg = EGroup_CreateIfNotFound("aoe4ai_" .. name .. "_entities")
	SGroup_Clear(sg)
	EGroup_Clear(eg)
	local has_squad, has_entity
	for _, id in ipairs(ids) do
		local s = squad_of(id)
		if s then
			SGroup_Add(sg, s)
			has_squad = true
		else
			EGroup_Add(eg, entities[id])
			has_entity = true
		end
	end
	return has_squad and sg or nil, has_entity and eg or nil
end

-- By its name too, so that a wall's piece counts, finished or not
local function is_building(e)
	return Entity_IsBuilding(e) or BP_GetName(Entity_GetBlueprint(e)):find("^building_") ~= nil
end

-- Those an order is given to, as a group of units and one of buildings
local function actors(ids, queued)
	for _, id in ipairs(ids) do
		if not squad_of(id) then
			if not is_building(entities[id]) then error(id .. " is not a unit or building", 0) end
			if queued then error("building " .. id .. " can't take this order queued", 0) end
		end
	end
	return split("actors", ids)
end

local function units(ids)
	for _, id in ipairs(ids) do
		if not squad_of(id) then error(id .. " is not a unit", 0) end
	end
	return (split("actors", ids))
end

local function is_villager(id) return squad_of(id) and squad_name(id):find("villager", 1, true) end

local function villagers(ids)
	for _, id in ipairs(ids) do
		if not is_villager(id) then error(id .. " is not a villager", 0) end
	end
	return units(ids)
end

-- One of the player's own buildings, as a group
local function building(id)
	local e = entities[id]
	if not e or squad_of(id) or not is_building(e) then error(id .. " is not a building", 0) end
	if not is_own(id) then error("building " .. id .. " is not the player's", 0) end
	local _, eg = split("actors", {id})
	return eg
end

local function producer(id)
	local eg = building(id)
	-- One still being built says it has a queue, and ignores what is sent (game_0095). Not judged for the
	-- Mongols: the game's own scripts don't go by the progress of their movable buildings
	local e = entities[id]
	if Entity_GetBuildingProgress(e) < 1 and not BP_GetName(Entity_GetBlueprint(e)):find("_mon") then
		error("building " .. id .. " is not finished", 0)
	end
	if not Entity_HasProductionQueue(e) then error("building " .. id .. " makes nothing", 0) end
	return eg
end

-- The blueprint of that exact name, or nil: the game raises on an unknown one
local function find(get, name)
	local ok, bp = pcall(get, name)
	return ok and bp or nil
end

local RESOURCES = {{"food", RT_Food}, {"wood", RT_Wood}, {"gold", RT_Gold}, {"stone", RT_Stone}}

-- The resources P has less of than the cost, as text, or nil
local function shortage(cost)
	local lacking = {}
	for _, r in ipairs(RESOURCES) do
		if Player_GetResource(P, r[2]) < (cost[r[1]] or 0) then lacking[#lacking + 1] = r[1] end
	end
	return #lacking > 0 and table.concat(lacking, ", ") or nil
end

-- Gives P the cost, or with sign -1 takes it: the game charges nothing for what a script places, and so
-- refunds nothing either
local function pay(cost, sign)
	for _, r in ipairs(RESOURCES) do
		local amount = cost[r[1]] or 0
		if amount > 0 then Player_GiftResource(P, r[2], sign * amount) end
	end
end

local function blueprint(kind, get, name)
	return find(get, name) or error("no " .. kind .. " is named " .. name, 0)
end

local QUEUE_CAPACITY = 15  -- read in game_0095: the game ignores a 16th item

-- Sends an item of that name to building id's queue, unless it is full. A lack of resources is only
-- reported: some buildings make a unit for less than its cost here
local function produce(id, name, cost, send)
	local size = queue_sizes[id] or Entity_GetProductionQueueSize(entities[id])
	if size >= QUEUE_CAPACITY then
		error(name .. " not queued: building " .. id .. " already has " .. size .. " in its queue", 0)
	end
	local lacking = shortage(cost)
	send()
	queue_sizes[id] = size + 1
	if lacking then error("sent, but the game may ignore it: it costs more " .. lacking .. " than there is", 0) end
end

-- P's buildings by ID, with units also its units
local function owned(units)
	local all = {}
	local eg, sg = Player_GetEntities(P), Player_GetSquads(P)
	for i = 1, EGroup_Count(eg) do
		local e = EGroup_GetEntityAt(eg, i)
		if not Entity_GetSquad(e) then all[Entity_GetID(e)] = e end
	end
	for i = 1, units and SGroup_CountSpawned(sg) or 0 do
		local s = SGroup_GetSpawnedSquadAt(sg, i)
		all[Squad_GetID(s)] = s
	end
	return all
end

-- What P pays for a wall of n pieces of bp: those, and an end piece at each end, which the game's count
-- leaves out and which has a cost of its own (game_0095)
local function wall_cost(bp, n)
	local name = BP_GetName(bp)
	local end_name = name:find("wall_") and name:gsub("wall_", "wall_bastion_") or name:gsub("palisade_", "palisade_bastion_")
	local end_bp = find(BP_GetEntityBlueprint, end_name)
	local piece, ends, total = Player_GetEntityBPCost(P, bp), end_bp and Player_GetEntityBPCost(P, end_bp) or {}, {}
	for _, r in ipairs(RESOURCES) do total[r[1]] = (piece[r[1]] or 0) * n + (ends[r[1]] or 0) * 2 end
	return total
end

-- Places the blueprint with send(), for total or else the cost of one, and takes the cost of those that appear. The game
-- carries a script's order out at once, so they are there when send() returns
local function place(bp, total, send)
	local cost = Player_GetEntityBPCost(P, bp)
	local siege = not BP_GetName(bp):find("^building_")
	-- none found isn't taken for free
	if siege and (cost.food or 0) + (cost.wood or 0) + (cost.gold or 0) + (cost.stone or 0) == 0 then
		error("the game gives no cost for it", 0)
	end
	local lacking = shortage(total or cost)
	if lacking then error("not enough " .. lacking, 0) end
	local before, placed = owned(siege), 0
	send()
	for id, h in pairs(owned(siege)) do
		if not before[id] then
			placed = placed + 1
			-- a wall's end pieces have a cost of their own
			if not siege then pay(Player_GetEntityBPCost(P, Entity_GetBlueprint(h)), -1) end
		end
	end
	-- field siege is a unit from the start, and one whatever it is made of
	if siege and placed > 0 then pay(cost, -1) end
	if placed == 0 then error("the game placed nothing: the site is blocked, or the player can't build it now", 0) end
end

-- A cancelled building has no health left on the tick it is cancelled, and is gone on the next
local function is_unfinished(e) return Entity_GetBuildingProgress(e) < 1 and Entity_GetHealth(e) > 0 end

-- A piece of a palisade or stone wall, its gates and end pieces included
local function is_wall(e)
	local name = BP_GetName(Entity_GetBlueprint(e))
	return name:find("^building_defense_palisade") or name:find("^building_defense_.*wall")
end

local function is_gate(e) return is_wall(e) and BP_GetName(Entity_GetBlueprint(e)):find("_gate") ~= nil end

-- P's piece of a wall nearest to position pos, from least to most away, for which fits(e) holds, or nil
local function near_piece(pos, least, most, fits)
	local best, best_d
	for _, e in pairs(owned(false)) do
		local p = Entity_GetPosition(e)
		local d = (p.x - pos.x) ^ 2 + (p.z - pos.z) ^ 2
		if d >= least ^ 2 and d <= most ^ 2 and (not best or d < best_d) and is_wall(e) and fits(e) then
			best, best_d = e, d
		end
	end
	return best
end

-- Whether gate e is being built over a finished piece, which stands until it is done. Its whole cost is then
-- the gate's; one made by the ability cost what the piece had not
local function is_over_wall(e)
	return near_piece(Entity_GetPosition(e), 0, 1, function(piece)
		return not is_gate(piece) and Entity_GetBuildingProgress(piece) >= 1
	end) ~= nil
end

-- The finished piece id of a wall that a gate can go over: its position, and the one the gate faces,
-- straight across the wall. The wall runs toward the next piece, at most 6 m away in game_0095
local function gate_site(id)
	building(id)
	local e = entities[id]
	if not is_wall(e) or is_gate(e) or BP_GetName(Entity_GetBlueprint(e)):find("_bastion") then
		error(id .. " is not a piece of a wall that a gate can go over", 0)
	end
	if Entity_GetBuildingProgress(e) < 1 then
		error("piece " .. id .. " is not finished: use the ability core_convert_to_palisade_gate or core_convert_to_gate", 0)
	end
	local p = Entity_GetPosition(e)
	local beside = near_piece(p, 1, 12, function() return true end)
	if not beside then error("piece " .. id .. " stands alone, so which way its gate faces isn't known", 0) end
	local q = Entity_GetPosition(beside)
	return p, World_Pos(p.x - (q.z - p.z), p.y, p.z + (q.x - p.x))
end

local function check_cancel(id)
	local eg, e = building(id), entities[id]
	if not is_unfinished(e) then error("building " .. id .. " is finished, cancelled or destroyed", 0) end
	if cancelled[id] then error("building " .. id .. " is already cancelled", 0) end
	if is_gate(e) and not is_over_wall(e) then
		error("what gate " .. id .. " cost isn't known, so it can't be refunded", 0)
	end
	return eg
end

-- Gives up the player's building id, still being built, and returns its cost
local function cancel_building(id)
	local eg, cost = check_cancel(id), Player_GetEntityBPCost(P, Entity_GetBlueprint(entities[id]))
	cancelled[id] = true
	LocalCommand_Entity(P, eg, CMD_CancelConstruction)
	pay(cost, 1)
end

-- What an order is aimed at, an id or a position: one of squads, entities and pos is set
local function target(t)
	if type(t) ~= "number" then return {pos = t} end
	local sg, eg = split("target", {t})
	return {id = t, squads = sg, entities = eg, name = eg and BP_GetName(Entity_GetBlueprint(entities[t]))}
end

-- The units as their own target, which some abilities need: without one they fire and do nothing
local function themselves(ids) return {squads = (split("target", ids))} end

-- A farm or another building that villagers gather from
local function is_field(t) return t.name:find("^building_resource_") or t.name:find("farm", 1, true) end

-- t, checked not to be a building without anything to gather: the gather order onto one is a drop-off
local function gatherable(t)
	if t.entities and t.name:find("^building_") and not is_field(t) then
		error(t.id .. " is a building with nothing to gather", 0)
	end
	return t
end

-- t, checked to be a building or a unit
local function holder(t)
	if t.entities and not t.name:find("^building_") then error(t.id .. " is not a building or unit", 0) end
	return t
end

-- The ids of P's units inside building or unit id, with villagers_only just those
local function inside(id, villagers_only)
	local ids, sg = {}, Player_GetSquads(P)
	if not squad_of(id) then building(id) end
	for i = 1, SGroup_CountSpawned(sg) do
		local s = SGroup_GetSpawnedSquadAt(sg, i)
		local unit = Squad_GetID(s)
		local holder = Squad_IsInHoldEntity(s) and Entity_GetID(Squad_GetHoldEntity(s))
			or Squad_IsInHoldSquad(s) and Squad_GetID(Squad_GetHoldSquad(s))
		if holder == id then
			squads[unit] = s
			if not villagers_only or is_villager(unit) then ids[#ids + 1] = unit end
		end
	end
	return ids
end

-- Calls f(id, held) for each building or unit id with the ids inside it, and reports those with none
local function for_each_holder(ids, villagers_only, f)
	local empty = {}
	for _, id in ipairs(ids) do
		local held = inside(id, villagers_only)
		if #held > 0 then f(id, held) else empty[#empty + 1] = id end
	end
	if #empty > 0 then
		error("no " .. (villagers_only and "villager" or "unit") .. " inside " .. table.concat(empty, ", "), 0)
	end
end

-- Tells the recorder of an order just sent, which it can't read when a script gives it
local function note(us, kind, t, queued) AoE4AI_NoteOrder(us, kind, t.squads or t.entities or t.pos, queued) end

local function order(us, command, kind, t, queued)
	if t.squads then
		LocalCommand_SquadSquad(P, us, command, t.squads, queued)
	elseif t.entities then
		LocalCommand_SquadEntity(P, us, command, t.entities, queued)
	else
		LocalCommand_SquadPos(P, us, command, t.pos, queued)
	end
	note(us, kind, t, queued)
end

local function use(us, ability, t, queued)
	local bp = blueprint("ability", BP_GetAbilityBlueprint, ability)
	if t.squads then
		LocalCommand_SquadSquadAbility(P, us, t.squads, bp, false, queued)
	elseif t.entities then
		LocalCommand_SquadEntityAbility(P, us, t.entities, bp, false, queued)
	else
		LocalCommand_SquadPosAbility(P, us, t.pos, bp, false, queued)
	end
end
"""


###
# Translation helpers
###

@dataclass
class _Lua:
    """One command as SCAR. The call has `ids`, the actors that can take the order: neither gone nor
    another player's. A target, which can be anyone's, skips the command when it is gone."""
    call: str
    actors: List[int] = field(default_factory=list)
    targets: List[int] = field(default_factory=list)


def _ids(ids: List[int]) -> str:
    return "{" + ", ".join(str(int(i)) for i in ids) + "}"


def _num(v: float) -> str:
    return repr(float(v))


def _bool(v: bool) -> str:
    return str(bool(v)).lower()


def _pos(x: float, z: float, y: float = 0.0) -> str:
    return f"World_Pos({_num(x)}, {_num(y)}, {_num(z)})"


def _str(name: str) -> str:
    return json.dumps(name, ensure_ascii=False)


def _aim(target: Target) -> str:
    return _pos(*target) if isinstance(target, (tuple, list)) else str(int(target))


def _target_ids(target: Optional[Target]) -> List[int]:
    return [] if target is None or isinstance(target, (tuple, list)) else [target]


###
# Translation
###

def _move(cmd: Move) -> _Lua:
    queued = _bool(cmd.queued)
    aim = _pos(cmd.x, cmd.z, cmd.y) if cmd.target is None else _aim(cmd.target)
    # An entity stays where it is, so walking to it is walking to its position, the call known to work.
    # queued, then reverseMove, split, acceptableProximity: the command probe's values
    return _Lua(f"""local us, t = units(ids), target({aim})
	if t.squads then
		order(us, SCMD_Move, "move", t, {queued})
		return
	end
	local pos = t.pos or Entity_GetPosition(entities[t.id])
	LocalCommand_SquadMovePos(P, us, pos, {queued}, false, false, 0)
	note(us, "move", {{pos = pos}}, {queued})""", cmd.squads, _target_ids(cmd.target))


def _attack(cmd: Attack) -> _Lua:
    queued = _bool(cmd.queued)
    return _Lua(f"""local us, buildings = actors(ids, {queued})
	local t = target({_aim(cmd.target)})
	if buildings and t.pos then error("a building can't attack the ground", 0) end
	if us then order(us, SCMD_Attack, "attack", t, {queued}) end
	if buildings and t.squads then LocalCommand_EntitySquad(P, buildings, CMD_AttackForced, t.squads) end
	if buildings and t.entities then LocalCommand_EntityEntity(P, buildings, CMD_AttackForced, t.entities) end""",
                cmd.attackers, _target_ids(cmd.target))


def _attack_move(cmd: AttackMove) -> _Lua:
    return _Lua(f'order(units(ids), SCMD_AttackMove, "attack_move", '
                f'target({_pos(cmd.x, cmd.z)}), {_bool(cmd.queued)})', cmd.units)


def _patrol(cmd: Patrol) -> _Lua:
    # Reported as a move: the recorder has no order type for a patrol
    return _Lua(f'order(units(ids), SCMD_AddPatrolPoint, "move", '
                f'target({_pos(cmd.x, cmd.z)}), {_bool(cmd.queued)})', cmd.units)


def _stop(cmd: Stop) -> _Lua:
    return _Lua(f"LocalCommand_Squad(P, units(ids), SCMD_Stop, {_bool(cmd.queued)})", cmd.units)


def _hold_position(cmd: HoldPosition) -> _Lua:
    # 1 turns hold on
    return _Lua(f"LocalCommand_SquadExt(P, units(ids), SCMD_HoldPosition, 1, {_bool(cmd.queued)})",
                cmd.units)


def _gather(cmd: Gather) -> _Lua:
    queued = _bool(cmd.queued)
    return _Lua(f"""local us, t = units(ids), target({_aim(cmd.target)})
	if t.entities and t.name:find("^relic") then
		use(us, "pickup_relic", t, {queued})
		note(us, "ability", t, {queued})
		return
	end
	order(us, SCMD_Gather, "gather", gatherable(t), {queued})""", cmd.units, _target_ids(cmd.target))


def _drop_off(cmd: DropOff) -> _Lua:
    queued = _bool(cmd.queued)
    if cmd.target is None:
        return _Lua(f'use(villagers(ids), "force_dropoff", themselves(ids), '
                    f'{queued})', cmd.units)
    return _Lua(f"""local t = target({_aim(cmd.target)})
	if t.squads or t.entities and (not t.name:find("^building_") or is_field(t)) then
		error(t.id .. " is not a building to drop off at", 0)
	end
	units(ids)
	local relics, herders, loaded = {{}}, {{}}, {{}}
	for _, id in ipairs(ids) do
		local list
		if squad_name(id):find("^unit_scout_") then
			list = herders
		elseif is_villager(id) then
			list = loaded
		elseif Entity_GetStateModelBool(Squad_GetFirstEntity(squad_of(id)), "is_carrying_entity") then
			list = relics
		else
			error(id .. " has nothing to drop off", 0)
		end
		if t.pos and list ~= relics then error(id .. " carries no relic to put on the ground", 0) end
		list[#list + 1] = id
	end
	if #relics > 0 then
		local us = units(relics)
		use(us, t.pos and "monk_statetree_drop_relic" or "monk_statetree_deposit_relic", t, {queued})
		note(us, "ability", t, {queued})
	end
	if #herders > 0 then
		local us = units(herders)
		use(us, "scout_drop_off_herd_at_entity", t, {queued})
		note(us, "ability", t, {queued})
	end
	if #loaded > 0 then order(units(loaded), SCMD_Gather, "drop_off", t, {queued}) end""",
                cmd.units, _target_ids(cmd.target))


def _repair(cmd: Repair) -> _Lua:
    queued = _bool(cmd.queued)
    return _Lua(f"""local us, t = villagers(ids), holder(target({_aim(cmd.target)}))
	use(us, "villager_repair", t, {queued})
	note(us, "ability", t, {queued})""", cmd.villagers, _target_ids(cmd.target))


def _garrison(cmd: Garrison) -> _Lua:
    queued = _bool(cmd.queued)
    if cmd.target is None:
        send = f'use(villagers(ids), "villager_town_bell", themselves(ids), {queued})'
    else:
        send = f'order(units(ids), SCMD_Load, "garrison", holder(target({_aim(cmd.target)})), {queued})'
    return _Lua(f"""{send}
	for _, id in ipairs(ids) do entering[id] = true end""", cmd.units, _target_ids(cmd.target))


def _ungarrison(cmd: Ungarrison) -> _Lua:
    # A unit that holds others has no rally: it goes to the position itself and unloads there
    pos = "nil" if cmd.x is None else _pos(cmd.x, cmd.z)
    return _Lua(f"""local pos = {pos}
	for _, id in ipairs(ids) do
		if pos and not squad_of(id) then error("building " .. id .. " takes no position: use Rally", 0) end
	end
	for_each_holder(ids, false, function(id, held)
		local us = split("held", held)
		if squad_of(id) then
			AoE4AI_NoteUngarrison(us)
			local carrier = units({{id}})
			if pos then
				LocalCommand_SquadMovePos(P, carrier, pos, false, false, false, 0)
				note(carrier, "move", {{pos = pos}}, false)
			end
			LocalCommand_SquadPos(P, carrier, SCMD_UnloadSquads, pos or Squad_GetPosition(squad_of(id)), pos ~= nil)
		else
			local toward = AoE4AI_NoteUngarrison(us, entities[id])
			LocalCommand_EntityPos(P, building(id), CMD_UnloadSquads, toward)
		end
	end)""", cmd.holders)


def _return_to_work(cmd: ReturnToWork) -> _Lua:
    return _Lua("""for_each_holder(ids, true, function(_, held)
		local us = split("held", held)
		AoE4AI_NoteUngarrison(us)
		use(us, "villager_return_to_work", themselves(held), false)
	end)""", cmd.holders)


def _delete(cmd: Delete) -> _Lua:
    queued = _bool(cmd.queued)
    # The game refunds a player's own delete of an unfinished building, but not one a script placed
    return _Lua(f"""local rest, unfinished = {{}}, {{}}
	actors(ids, {queued})
	for _, id in ipairs(ids) do
		local e = not squad_of(id) and entities[id]
		local list = e and is_unfinished(e) and unfinished or rest
		if list == unfinished then check_cancel(id) end
		list[#list + 1] = id
	end
	if #rest > 0 then
		local us, buildings = actors(rest, {queued})
		if us then LocalCommand_Squad(P, us, SCMD_Destroy, {queued}) end
		if buildings then LocalCommand_Entity(P, buildings, CMD_Destroy) end
	end
	for _, id in ipairs(unfinished) do cancel_building(id) end""", cmd.targets)


def _build(cmd: Build) -> _Lua:
    queued = _bool(cmd.queued)
    if cmd.building is not None and cmd.target is not None:
        return _Lua(f"""local us, bp = units(ids), blueprint("building", BP_GetEntityBlueprint, {_str(cmd.building)})
	local site, facing = gate_site({int(cmd.target)})
	place(bp, nil, function()
		LocalCommand_PlayerSquadConstructSlottedSplineReplacer(P, us, bp, site, facing, {queued})
	end)
	note(us, "build", {{pos = site}}, {queued})""", cmd.builders, _target_ids(cmd.target))
    if cmd.target is not None:
        # Siege put up in the field is a unit from the start, and only its health tells that it isn't done
        return _Lua(f"""local id = {int(cmd.target)}
	local s = squad_of(id)
	if s then
		if not squads[id] or not is_own(id) then error(id .. " is not the player's", 0) end
		local e = Squad_GetFirstEntity(s)
		if Entity_GetHealth(e) >= Entity_GetHealthMax(e) then error(id .. " is finished", 0) end
	else
		building(id)
		if not is_unfinished(entities[id]) then error("building " .. id .. " is finished, cancelled or destroyed", 0) end
	end
	order(units(ids), SCMD_BuildStructure, "build", target(id), {queued})""", cmd.builders, _target_ids(cmd.target))
    head = f"""local us = {"units(ids)" if cmd.builders else "nil"}
	local bp = blueprint("building", BP_GetEntityBlueprint, {_str(cmd.building)})
	"""
    # payOnApply, the last argument of the calls that need no builders: with true the game charges later on its own
    if cmd.to is not None:
        send = (f"LocalCommand_PlayerSquadConstructFence(P, us, bp, from, to, {queued})" if cmd.builders
                else "LocalCommand_PlayerPlaceAndConstructFencePlanned(P, bp, from, to, false, false)")
        return _Lua(head + f"""local from, to = {_pos(cmd.x, cmd.z)}, {_pos(*cmd.to)}
	place(bp, wall_cost(bp, Entity_GetFenceEntityCount(bp, from, to)), function() {send} end)
	if us then note(us, "build", {{pos = from}}, {queued}) end""", cmd.builders)
    x, z = _num(cmd.x), _num(cmd.z)
    if not cmd.builders:
        # Nobody to check the site for; one the game refuses is reported by place
        return _Lua(head + f"""local site, facing = World_Pos({x}, 0.0, {z}), World_Pos({x}, 0.0, {z} + 1)
	place(bp, nil, function() LocalCommand_PlayerPlaceAndConstructEntitiesPlanned(P, bp, site, facing, false, false) end)""")
    # facing: as far past the site as the first builder is before it, the command probe's choice
    return _Lua(head + f"""local from = Squad_GetPosition(squad_of(ids[1]))
	local site, facing = World_Pos({x}, from.y, {z}), World_Pos(2 * {x} - from.x, from.y, 2 * {z} - from.z)
	if from.x == {x} and from.z == {z} then facing = World_Pos({x}, from.y, {z} + 1) end
	place(bp, nil, function()
		if not Player_CanPlaceStructureOnPosition(P, us, bp, site, facing) then error("the site is blocked", 0) end
		LocalCommand_PlayerSquadConstructBuilding(P, us, bp, site, facing, {queued})
	end)
	note(us, "build", {{pos = site}}, {queued})""", cmd.builders)


def _age_up(cmd: AgeUp) -> _Lua:
    command = cmd.forwarded()
    return _research(command) if isinstance(command, Research) else _build(command)


def _train(cmd: Train) -> _Lua:
    id, unit = int(cmd.building), _str(cmd.unit)
    return _Lua(f"""local b, bp = producer({id}), blueprint("unit", BP_GetSquadBlueprint, {unit})
	produce({id}, {unit}, Player_GetSquadBPCost(P, bp), function() LocalCommand_EntityBuildSquad(P, b, bp) end)""",
                [cmd.building])


def _research(cmd: Research) -> _Lua:
    # instant, then queued
    id, upgrade = int(cmd.building), _str(cmd.upgrade)
    return _Lua(f"""local b, bp = producer({id}), blueprint("upgrade", BP_GetUpgradeBlueprint, {upgrade})
	produce({id}, {upgrade}, Player_GetUpgradeBPCost(P, bp), function()
		LocalCommand_EntityUpgrade(P, b, bp, false, false)
	end)""",
                [cmd.building])


def _rally(cmd: Rally) -> _Lua:
    return _Lua(f"""local b, t = building({int(cmd.building)}), target({_aim(cmd.target)})
	if t.squads then
		LocalCommand_EntitySquad(P, b, CMD_RallyPoint, t.squads)
	elseif t.entities then
		LocalCommand_EntityEntity(P, b, CMD_RallyPoint, t.entities)
	else
		LocalCommand_EntityPos(P, b, CMD_RallyPoint, t.pos)
	end
	note(b, "rally", t, false)""", [cmd.building], _target_ids(cmd.target))


def _set_unit_orders(cmd: SetUnitOrders) -> _Lua:
    orders, targets = [], []
    for order in cmd.orders:
        if isinstance(order, Move):
            pos = _pos(order.x, order.z, order.y) if order.target is None else _aim(order.target)
            orders.append(f'{{"move", {pos}}}')
        else:
            kind, check = ("gather", "gatherable") if isinstance(order, Gather) else ("garrison", "holder")
            orders.append(f'{{"{kind}", made_for({check}, {int(order.target)})}}')
            targets.append(order.target)
    # The mod keeps each target, so it gets the handle: the target group is filled again for the next
    return _Lua(f"""local function made_for(check, id)
		if check(target(id)).squads then error("a new unit can't be sent onto unit or animal " .. id, 0) end
		if check == gatherable and BP_GetName(Entity_GetBlueprint(entities[id])):find("^relic") then
			error("a new unit can't be sent to pick up relic " .. id, 0)
		end
		return entities[id]
	end
	AoE4AI_SetUnitOrders(building({int(cmd.building)}), {{{", ".join(orders)}}})""", [cmd.building], targets)


def _cancel(cmd: Cancel) -> _Lua:
    if cmd.index is None:
        return _Lua(f"cancel_building({int(cmd.building)})", [cmd.building])
    # Not a player's order but a direct change of the game's state, so it would probably desync a multiplayer game
    return _Lua(f"""local id, index = {int(cmd.building)}, {int(cmd.index)}
	producer(id)
	local size = Entity_GetProductionQueueSize(entities[id])
	if index >= size then error("building " .. id .. " has " .. size .. " in its queue, none at " .. index, 0) end
	Entity_CancelProductionQueueItem(entities[id], index)
	if queue_sizes[id] then queue_sizes[id] = queue_sizes[id] - 1 end""", [cmd.building])


def _use_ability(cmd: UseAbility) -> _Lua:
    queued, name = _bool(cmd.queued), _str(cmd.ability)
    kinds = ABILITY_TARGETS.get(cmd.ability)
    if kinds == ():
        return _Lua(f"use(units(ids), {name}, themselves(ids), {queued})", cmd.actors)
    if cmd.target is None:
        check = "" if not cmd.ability.startswith("core_convert_to_") else """
	for _, id in ipairs(ids) do
		if entities[id] and is_wall(entities[id]) and Entity_GetBuildingProgress(entities[id]) >= 1 then
			error("piece " .. id .. " is finished: use Build with the gate and target=" .. id, 0)
		end
	end"""
        # Buildings have no order queue, and ignore an ability sent queued
        return _Lua(f"""local us, buildings = actors(ids){check}
	local bp = blueprint("ability", BP_GetAbilityBlueprint, {name})
	if us then LocalCommand_SquadAbility(P, us, bp, false, {queued}) end
	if buildings then LocalCommand_EntityAbility(P, buildings, bp, false, false) end""", cmd.actors)
    fits = " or ".join(f"t.{kind}" for kind in kinds or ("squads", "entities", "pos"))
    # From a building, an ability takes the target itself, not a group
    return _Lua(f"""local us, buildings = actors(ids)
	local t = target({_aim(cmd.target)})
	if not ({fits}) then error({name} .. " can't be used on this kind of target", 0) end
	local bp = blueprint("ability", BP_GetAbilityBlueprint, {name})
	if us then
		use(us, {name}, t, {queued})
		note(us, "ability", t, {queued})
	end
	if buildings and t.squads then
		LocalCommand_EntityTargetSquadAbility(P, buildings, squad_of(t.id), bp, false, false)
	elseif buildings and t.entities then
		LocalCommand_EntityTargetEntityAbility(P, buildings, entities[t.id], bp, false, false)
	elseif buildings then
		LocalCommand_EntityPosAbility(P, buildings, t.pos, bp, false, false)
	end""", cmd.actors, _target_ids(cmd.target))


def _player_ability(cmd: PlayerAbility) -> _Lua:
    # No name is both an upgrade's and an ability's
    return _Lua(f"""local upgrade = find(BP_GetUpgradeBlueprint, {_str(cmd.name)})
	if upgrade then
		LocalCommand_PlayerUpgrade(P, upgrade, false, false)
	else
		LocalCommand_PlayerAbility(P, P, blueprint("upgrade or ability", BP_GetAbilityBlueprint, {_str(cmd.name)}), false)
	end""")


def _surrender(cmd: Surrender) -> _Lua:
    # What the game's surrender button makes every machine run, and it takes any player.
    # PCMD_Surrender only marks the player as surrendered
    return _Lua("Surrender_Notify(P)")


_TRANSLATORS: Dict[type, Callable[[Any], _Lua]] = {
    Move: _move,
    Attack: _attack,
    AttackMove: _attack_move,
    Patrol: _patrol,
    Stop: _stop,
    HoldPosition: _hold_position,
    Gather: _gather,
    DropOff: _drop_off,
    Repair: _repair,
    Garrison: _garrison,
    Ungarrison: _ungarrison,
    ReturnToWork: _return_to_work,
    Delete: _delete,
    Build: _build,
    AgeUp: _age_up,
    Train: _train,
    Research: _research,
    Rally: _rally,
    SetUnitOrders: _set_unit_orders,
    Cancel: _cancel,
    UseAbility: _use_ability,
    PlayerAbility: _player_ability,
    Surrender: _surrender,
}


def _script(name: str, commands: List[Aoe4Command]) -> Optional[str]:
    """The batch's script, or None when no command in it translates. A command with no translator
    is logged and left out."""
    parts = []
    for i, cmd in enumerate(commands, 1):
        translate = _TRANSLATORS.get(type(cmd))
        if translate is None:
            print(f"[CommandScriptWriter] Skipped command without a translator file={name} type={type(cmd).__name__}")
            continue
        queued = getattr(cmd, 'queued', None)
        parts.append((f"#{i} {type(cmd).__name__}", "nil" if queued is None else _bool(queued), translate(cmd)))
    if not parts:
        return None
    ids = sorted({int(i) for _, _, lua in parts for i in [*lua.actors, *lua.targets]})
    lines = [
        f"-- {name}, written by the harness's CommandScriptWriter",
        "local errors = {}",
        "local squads, entities = {}, {}",
        "local cancelled = {}  -- the buildings this script has cancelled, by ID",
        "local queue_sizes = {}  -- building ID -> items in its queue, for those this script has added to",
        "local entering = {}  -- the units whose last order in this script but for queued ones is to go inside, by ID",
        # An id is never both: the game counts squads from 50000 and entities from 1000005000
        f"for _, id in ipairs({_ids(ids)}) do",
        "\tif Squad_IsValid(id) then",
        "\t\tsquads[id] = Squad_FromID(id)",
        "\telseif Entity_IsValid(id) then",
        "\t\tentities[id] = Entity_FromID(id)",
        "\tend",
        "end",
        _PRELUDE,
    ]
    for desc, queued, lua in parts:
        lines.append(f'run("{desc}", {_ids(lua.actors)}, {_ids(lua.targets)}, {queued}, function(ids)')
        lines.append(f"\t{lua.call}")
        lines.append("end)")
    lines.append("return errors")
    return "\n".join(lines) + "\n"


###
# Writer
###

class CommandScriptWriter(CommandSender):
    """Writes each batch as the seat's next script. `seq` counts from 0 and goes up only after a
    script is written, so the mod, which looks only for the next seq, never waits on a gap."""

    def __init__(self, game_dir: Path, seat: str, trace: Optional[TraceWriter] = None,
                 tick: Callable[[], Optional[int]] = lambda: None, disable_command_send: bool = False):
        super().__init__(trace, tick, disable_command_send)
        self._game_dir = game_dir
        self._seat = seat
        self._seq = 0
        self._confirmed = 0  # seqs below this have run

    def _name(self, seq: int) -> str:
        return f"cmd_{seq}_{self._seat}"

    def _send(self, commands: List[Aoe4Command]) -> Optional[str]:
        name = self._name(self._seq)
        script = _script(name, commands)
        if script is None:
            return None
        path = self._game_dir / f"{name}.scar"
        tmp = path.with_suffix(".tmp")
        try:
            tmp.write_text(script, encoding="utf-8")
            # The mod reads the next script every tick; a rename lands it whole
            os.replace(tmp, path)
        except OSError as exc:
            print(f"[CommandScriptWriter] Write failed file={name} error={exc}")
            return None
        self._seq += 1
        return name

    def confirm(self, executed: List[str]) -> None:
        """Takes a tick's `executed_script` and deletes this seat's scripts up to the highest
        seq in it. The mod runs scripts in seq order, so every lower one has run too. The mod
        deletes each script it runs; this catches one it left behind."""
        seqs = [int(m[1]) for m in map(_EXECUTED.fullmatch, executed) if m and m[2] == self._seat]
        if not seqs:
            return
        for seq in range(self._confirmed, max(seqs) + 1):
            try:
                (self._game_dir / f"{self._name(seq)}.scar").unlink(missing_ok=True)
            except OSError as exc:
                print(f"[CommandScriptWriter] Delete failed file={self._name(seq)} error={exc}")
        self._confirmed = max(self._confirmed, max(seqs) + 1)
