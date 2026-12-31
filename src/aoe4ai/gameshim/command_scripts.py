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

# The helpers the scripts call are the mod's (`gamemod/aoe4ai2/assets/scar/script_helpers.scar`), in every
# build whose AOE4AI_SCRIPT_HELPERS is at least this. Raise both when a helper is added or its use changes
_HELPERS_VERSION = 1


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
    return _Lua(f"""local us, t = AoE4AIScript_Units(ids), AoE4AIScript_Target({aim})
	if t.squads then
		AoE4AIScript_Order(us, SCMD_Move, "move", t, {queued})
		return
	end
	local pos = t.pos or Entity_GetPosition(t.handle)
	LocalCommand_SquadMovePos(P, us, pos, {queued}, false, false, 0)
	AoE4AIScript_Note(us, "move", {{pos = pos}}, {queued})""", cmd.squads, _target_ids(cmd.target))


def _attack(cmd: Attack) -> _Lua:
    queued = _bool(cmd.queued)
    return _Lua(f"""local us, buildings = AoE4AIScript_Actors(ids, {queued})
	local t = AoE4AIScript_Target({_aim(cmd.target)})
	if buildings and t.pos then
		error("a building can't attack the ground", 0)
	end
	if us then
		AoE4AIScript_Order(us, SCMD_Attack, "attack", t, {queued})
	end
	if buildings and t.squads then
		LocalCommand_EntitySquad(P, buildings, CMD_AttackForced, t.squads)
	elseif buildings then
		LocalCommand_EntityEntity(P, buildings, CMD_AttackForced, t.entities)
	end""", cmd.attackers, _target_ids(cmd.target))


def _attack_move(cmd: AttackMove) -> _Lua:
    return _Lua(f'AoE4AIScript_Order(AoE4AIScript_Units(ids), SCMD_AttackMove, "attack_move", '
                f'{{pos = {_pos(cmd.x, cmd.z)}}}, {_bool(cmd.queued)})', cmd.units)


def _patrol(cmd: Patrol) -> _Lua:
    # Reported as a move: the recorder has no order type for a patrol
    return _Lua(f'AoE4AIScript_Order(AoE4AIScript_Units(ids), SCMD_AddPatrolPoint, "move", '
                f'{{pos = {_pos(cmd.x, cmd.z)}}}, {_bool(cmd.queued)})', cmd.units)


def _stop(cmd: Stop) -> _Lua:
    return _Lua(f"LocalCommand_Squad(P, AoE4AIScript_Units(ids), SCMD_Stop, {_bool(cmd.queued)})", cmd.units)


def _hold_position(cmd: HoldPosition) -> _Lua:
    # 1 turns hold on
    return _Lua(f"LocalCommand_SquadExt(P, AoE4AIScript_Units(ids), SCMD_HoldPosition, 1, {_bool(cmd.queued)})",
                cmd.units)


def _gather(cmd: Gather) -> _Lua:
    queued = _bool(cmd.queued)
    return _Lua(f"""local us, t = AoE4AIScript_Units(ids), AoE4AIScript_Target({_aim(cmd.target)})
	if t.entities and t.name:find("^relic") then
		AoE4AIScript_Use(us, "pickup_relic", t, {queued})
		AoE4AIScript_Note(us, "ability", t, {queued})
	else
		AoE4AIScript_Order(us, SCMD_Gather, "gather", AoE4AIScript_Gatherable(t), {queued})
	end""", cmd.units, _target_ids(cmd.target))


def _drop_off(cmd: DropOff) -> _Lua:
    queued = _bool(cmd.queued)
    if cmd.target is None:
        return _Lua(f'AoE4AIScript_Use(AoE4AIScript_Villagers(ids), "force_dropoff", AoE4AIScript_Themselves(ids), '
                    f'{queued})', cmd.units)
    return _Lua(f"""local t = AoE4AIScript_Target({_aim(cmd.target)})
	local relics, herders, loaded = AoE4AIScript_SortLoads(ids, t)
	if #relics > 0 then
		local us = AoE4AIScript_Units(relics)
		AoE4AIScript_Use(us, t.pos and "monk_statetree_drop_relic" or "monk_statetree_deposit_relic", t, {queued})
		AoE4AIScript_Note(us, "ability", t, {queued})
	end
	if #herders > 0 then
		local us = AoE4AIScript_Units(herders)
		AoE4AIScript_Use(us, "scout_drop_off_herd_at_entity", t, {queued})
		AoE4AIScript_Note(us, "ability", t, {queued})
	end
	if #loaded > 0 then
		AoE4AIScript_Order(AoE4AIScript_Units(loaded), SCMD_Gather, "drop_off", t, {queued})
	end""", cmd.units, _target_ids(cmd.target))


def _repair(cmd: Repair) -> _Lua:
    queued = _bool(cmd.queued)
    return _Lua(f"""local us = AoE4AIScript_Villagers(ids)
	local t = AoE4AIScript_Holder(AoE4AIScript_Target({_aim(cmd.target)}))
	AoE4AIScript_Use(us, "villager_repair", t, {queued})
	AoE4AIScript_Note(us, "ability", t, {queued})""", cmd.villagers, _target_ids(cmd.target))


def _garrison(cmd: Garrison) -> _Lua:
    queued = _bool(cmd.queued)
    if cmd.target is None:
        send = ('AoE4AIScript_Use(AoE4AIScript_Villagers(ids), "villager_town_bell", AoE4AIScript_Themselves(ids), '
                f'{queued})')
    else:
        send = f"""local t = AoE4AIScript_Holder(AoE4AIScript_Target({_aim(cmd.target)}))
	AoE4AIScript_Order(AoE4AIScript_Units(ids), SCMD_Load, "garrison", t, {queued})"""
    return _Lua(f"""{send}
	AoE4AIScript_NoteEntering(ids)""", cmd.units, _target_ids(cmd.target))


def _ungarrison(cmd: Ungarrison) -> _Lua:
    if cmd.x is not None:
        # A unit that holds others has no rally: it goes to the position itself and unloads there
        return _Lua(f"""local pos = {_pos(cmd.x, cmd.z)}
	AoE4AIScript_CheckCarriers(ids)
	AoE4AIScript_ForEachHolder(ids, false, function(holder, us)
		AoE4AI_NoteUngarrison(us)
		LocalCommand_SquadMovePos(P, holder.squads, pos, false, false, false, 0)
		AoE4AIScript_Note(holder.squads, "move", {{pos = pos}}, false)
		LocalCommand_SquadPos(P, holder.squads, SCMD_UnloadSquads, pos, true)
	end)""", cmd.holders)
    return _Lua("""AoE4AIScript_ForEachHolder(ids, false, function(holder, us)
		if holder.squads then
			AoE4AI_NoteUngarrison(us)
			LocalCommand_SquadPos(P, holder.squads, SCMD_UnloadSquads, Squad_GetPosition(holder.handle), false)
		else
			local toward, why = AoE4AI_NoteUngarrison(us, holder.handle)
			LocalCommand_EntityPos(P, holder.entities, CMD_UnloadSquads, toward)
			AoE4AIScript_Report(why)
		end
	end)""", cmd.holders)


def _return_to_work(cmd: ReturnToWork) -> _Lua:
    return _Lua("""AoE4AIScript_ForEachHolder(ids, true, function(_, us, held)
		AoE4AI_NoteUngarrison(us)
		AoE4AIScript_Use(us, "villager_return_to_work", AoE4AIScript_Themselves(held), false)
	end)""", cmd.holders)


def _delete(cmd: Delete) -> _Lua:
    queued = _bool(cmd.queued)
    # The game refunds a player's own delete of an unfinished building, but not one a script placed
    return _Lua(f"""AoE4AIScript_Actors(ids, {queued})
	local unfinished, rest = AoE4AIScript_SplitUnfinished(ids)
	if #rest > 0 then
		local us, buildings = AoE4AIScript_Actors(rest, {queued})
		if us then
			LocalCommand_Squad(P, us, SCMD_Destroy, {queued})
		end
		if buildings then
			LocalCommand_Entity(P, buildings, CMD_Destroy)
		end
	end
	for _, id in ipairs(unfinished) do
		AoE4AIScript_CancelBuilding(id)
	end""", cmd.targets)


def _build(cmd: Build) -> _Lua:
    queued = _bool(cmd.queued)
    if cmd.building is None:
        id = int(cmd.target)
        return _Lua(f"""AoE4AIScript_CheckUnfinished({id})
	AoE4AIScript_Order(AoE4AIScript_Units(ids), SCMD_BuildStructure, "build", AoE4AIScript_Target({id}), {queued})""",
                    cmd.builders, _target_ids(cmd.target))
    head = f"""local us = {"AoE4AIScript_Units(ids)" if cmd.builders else "nil"}
	local bp = AoE4AIScript_Blueprint("building", BP_GetEntityBlueprint, {_str(cmd.building)})
	"""
    if cmd.target is not None:
        return _Lua(head + f"""local site, facing = AoE4AIScript_GateSite({int(cmd.target)})
	AoE4AIScript_Place(bp, nil, function()
		LocalCommand_PlayerSquadConstructSlottedSplineReplacer(P, us, bp, site, facing, {queued})
	end)
	AoE4AIScript_Note(us, "build", {{pos = site}}, {queued})""", cmd.builders, _target_ids(cmd.target))
    # payOnApply, the last argument of the calls that need no builders: with true the game charges later on its own
    if cmd.to is not None:
        send = (f"LocalCommand_PlayerSquadConstructFence(P, us, bp, from, to, {queued})" if cmd.builders
                else "LocalCommand_PlayerPlaceAndConstructFencePlanned(P, bp, from, to, false, false)")
        note = f'\n\tAoE4AIScript_Note(us, "build", {{pos = from}}, {queued})' if cmd.builders else ""
        return _Lua(head + f"""local from, to = {_pos(cmd.x, cmd.z)}, {_pos(*cmd.to)}
	AoE4AIScript_Place(bp, AoE4AIScript_WallCost(bp, from, to), function()
		{send}
	end){note}""", cmd.builders)
    x, z = _num(cmd.x), _num(cmd.z)
    if not cmd.builders:
        # Nobody to check the site for; one the game refuses is reported by AoE4AIScript_Place
        return _Lua(head + f"""local site, facing = World_Pos({x}, 0.0, {z}), World_Pos({x}, 0.0, {z} + 1)
	AoE4AIScript_Place(bp, nil, function()
		LocalCommand_PlayerPlaceAndConstructEntitiesPlanned(P, bp, site, facing, false, false)
	end)""")
    # facing: as far past the site as the first builder is before it, the command probe's choice
    return _Lua(head + f"""local from = Squad_GetPosition(SGroup_GetSpawnedSquadAt(us, 1))
	local site, facing = World_Pos({x}, from.y, {z}), World_Pos(2 * {x} - from.x, from.y, 2 * {z} - from.z)
	if from.x == {x} and from.z == {z} then
		facing = World_Pos({x}, from.y, {z} + 1)
	end
	AoE4AIScript_Place(bp, nil, function()
		if not Player_CanPlaceStructureOnPosition(P, us, bp, site, facing) then
			error("the site is blocked", 0)
		end
		LocalCommand_PlayerSquadConstructBuilding(P, us, bp, site, facing, {queued})
	end)
	AoE4AIScript_Note(us, "build", {{pos = site}}, {queued})""", cmd.builders)


def _age_up(cmd: AgeUp) -> _Lua:
    command = cmd.forwarded()
    return _research(command) if isinstance(command, Research) else _build(command)


def _train(cmd: Train) -> _Lua:
    id, unit = int(cmd.building), _str(cmd.unit)
    return _Lua(f"""local b = AoE4AIScript_Producer({id})
	local bp = AoE4AIScript_Blueprint("unit", BP_GetSquadBlueprint, {unit})
	AoE4AIScript_Produce({id}, {unit}, Player_GetSquadBPCost(P, bp), function()
		LocalCommand_EntityBuildSquad(P, b, bp)
	end)""", [cmd.building])


def _research(cmd: Research) -> _Lua:
    # instant, then queued
    id, upgrade = int(cmd.building), _str(cmd.upgrade)
    return _Lua(f"""local b = AoE4AIScript_Producer({id})
	local bp = AoE4AIScript_Blueprint("upgrade", BP_GetUpgradeBlueprint, {upgrade})
	AoE4AIScript_Produce({id}, {upgrade}, Player_GetUpgradeBPCost(P, bp), function()
		LocalCommand_EntityUpgrade(P, b, bp, false, false)
	end)""", [cmd.building])


def _rally(cmd: Rally) -> _Lua:
    return _Lua(f"""local b, t = AoE4AIScript_Building({int(cmd.building)}), AoE4AIScript_Target({_aim(cmd.target)})
	if t.squads then
		LocalCommand_EntitySquad(P, b, CMD_RallyPoint, t.squads)
	elseif t.entities then
		LocalCommand_EntityEntity(P, b, CMD_RallyPoint, t.entities)
	else
		LocalCommand_EntityPos(P, b, CMD_RallyPoint, t.pos)
	end
	AoE4AIScript_Note(b, "rally", t, false)""", [cmd.building], _target_ids(cmd.target))


def _set_unit_orders(cmd: SetUnitOrders) -> _Lua:
    orders, targets = [], []
    for order in cmd.orders:
        if isinstance(order, Move):
            pos = _pos(order.x, order.z, order.y) if order.target is None else _aim(order.target)
            orders.append(f'{{"move", {pos}}}')
        else:
            kind = "gather" if isinstance(order, Gather) else "garrison"
            orders.append(f'{{"{kind}", AoE4AIScript_NewUnitTarget("{kind}", {int(order.target)})}}')
            targets.append(order.target)
    return _Lua(f"local orders = {{{', '.join(orders)}}}\n"
                f"\tAoE4AI_SetUnitOrders(AoE4AIScript_Building({int(cmd.building)}), orders)", [cmd.building], targets)


def _cancel(cmd: Cancel) -> _Lua:
    call = (f"AoE4AIScript_CancelBuilding({int(cmd.building)})" if cmd.index is None
            else f"AoE4AIScript_CancelItem({int(cmd.building)}, {int(cmd.index)})")
    return _Lua(call, [cmd.building])


def _use_ability(cmd: UseAbility) -> _Lua:
    queued, name = _bool(cmd.queued), _str(cmd.ability)
    kinds = ABILITY_TARGETS.get(cmd.ability)
    if kinds == ():
        return _Lua(f"AoE4AIScript_Use(AoE4AIScript_Units(ids), {name}, AoE4AIScript_Themselves(ids), {queued})",
                    cmd.actors)
    head = f"""local us, buildings = AoE4AIScript_Actors(ids)
	local bp = AoE4AIScript_Blueprint("ability", BP_GetAbilityBlueprint, {name})
	"""
    if cmd.target is None:
        check = "AoE4AIScript_CheckConvertible(ids)\n\t" if cmd.ability.startswith("core_convert_to_") else ""
        # Buildings have no order queue, and ignore an ability sent queued
        return _Lua(head + check + f"""if us then
		LocalCommand_SquadAbility(P, us, bp, false, {queued})
	end
	if buildings then
		LocalCommand_EntityAbility(P, buildings, bp, false, false)
	end""", cmd.actors)
    fits = " or ".join(f"t.{kind}" for kind in kinds or ("squads", "entities", "pos"))
    # From a building, an ability takes the target itself, not a group
    return _Lua(head + f"""local t = AoE4AIScript_Target({_aim(cmd.target)})
	if not ({fits}) then
		error({name} .. " can't be used on this kind of target", 0)
	end
	if us then
		AoE4AIScript_Use(us, {name}, t, {queued})
		AoE4AIScript_Note(us, "ability", t, {queued})
	end
	if buildings and t.squads then
		LocalCommand_EntityTargetSquadAbility(P, buildings, t.handle, bp, false, false)
	elseif buildings and t.entities then
		LocalCommand_EntityTargetEntityAbility(P, buildings, t.handle, bp, false, false)
	elseif buildings then
		LocalCommand_EntityPosAbility(P, buildings, t.pos, bp, false, false)
	end""", cmd.actors, _target_ids(cmd.target))


def _player_ability(cmd: PlayerAbility) -> _Lua:
    # No name is both an upgrade's and an ability's
    name = _str(cmd.name)
    return _Lua(f"""local upgrade = AoE4AIScript_FindUpgrade({name})
	if upgrade then
		LocalCommand_PlayerUpgrade(P, upgrade, false, false)
	else
		local bp = AoE4AIScript_Blueprint("upgrade or ability", BP_GetAbilityBlueprint, {name})
		LocalCommand_PlayerAbility(P, P, bp, false)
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
    lines = [
        f"-- {name}, written by the harness's CommandScriptWriter",
        f"if (AOE4AI_SCRIPT_HELPERS or 0) < {_HELPERS_VERSION} then",
        '\treturn {"nothing was sent: the installed aoe4ai2 mod is older than the aoe4ai library, so update the mod"}',
        "end",
    ]
    for desc, queued, lua in parts:
        lines.append(f'AoE4AIScript_Run("{desc}", {_ids(lua.actors)}, {_ids(lua.targets)}, {queued}, function(ids)')
        lines.append(f"\t{lua.call}")
        lines.append("end)")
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
