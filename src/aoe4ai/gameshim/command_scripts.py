"""`CommandScriptWriter`: the `CommandSender` over the mod's command scripts.

Each batch becomes one SCAR script, `cmd_<seq>_<seat>.scar` in the game folder, which the mod
(`gamemod/aoe4ai2/assets/scar/commands.scar`) runs on its next tick with `P` set to the seat's player.
Each command translates to fixed SCAR through `_TRANSLATORS`, the same calls a mod would hardcode.

The translation is deterministic: the same batch under the same name always gives the same script text. It reads only
the batch, never the game's state, and settles orders that would replace each other from the IDs and `queued`
flags alone (`_settle`).
"""
from __future__ import annotations

import dataclasses
import json
import os
import re
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Callable, Dict, List, Optional, Tuple

from aoe4ai.gameshim.commands import (
    ABILITY_TARGETS, AgeUp, Aoe4Command, Attack, AttackMove, Build, Cancel, CommandSender, Delete, DropOff,
    Garrison, Gather, HoldPosition, Move, Patrol, PlayerAbility, Rally, Repair, Research, ReturnToWork, SetUnitOrders,
    Stop, Surrender, Target, Train, Ungarrison, UseAbility,
)
from aoe4ai.observability.writers.trace import TraceWriter

_EXECUTED = re.compile(r"cmd_(\d+)_(\d+)")

# The helpers the scripts call are the mod's (`gamemod/aoe4ai2/assets/scar/script_helpers.scar`), in every
# build whose AOE4AI_SCRIPT_HELPERS is at least this. Raise both when a helper is added or its use changes
_HELPERS_VERSION = 5

# The abilities that leave a unit's order in place, the formations. Any other is taken to interrupt it until a game
# shows otherwise.
_KEEPS_ORDER = re.compile(r"^(core|naval)_formation_")


###
# Translation helpers
###

@dataclass
class _Lua:
    """One command as SCAR. `spec` is what its setup checks and makes groups of, the fields of the table
    AoE4AIScript_Prepare takes. `call` sends it, with the result as `c`; it makes no group. Whether the
    order is queued is `c.queued`, which for units inside something isn't known until they are out."""
    call: str
    spec: str = ""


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


###
# Translation
###

def _move(cmd: Move) -> _Lua:
    aim = _pos(cmd.x, cmd.z, cmd.y) if cmd.target is None else _aim(cmd.target)
    # Onto a building the mod sends what a click there does, and this only to the units it means nothing else for.
    # An entity stays where it is, so walking to it is walking to its position, the call known to work
    return _Lua(f"""if c.target.squads then
		AoE4AIScript_Order(c.units, SCMD_Move, "move", c.target, c.queued)
		return
	end
	AoE4AIScript_Walk(c.units, c.target.pos or Entity_GetPosition(c.target.handle), c.queued)""",
                f"units = {_ids(cmd.squads)}, target = {aim}, onto = true, noted = true")


def _attack(cmd: Attack) -> _Lua:
    return _Lua(f"""if c.buildings and c.target.pos then
		error("a building can't attack the ground", 0)
	end
	if c.units then
		AoE4AIScript_Order(c.units, SCMD_Attack, "attack", c.target, c.queued)
	end
	if c.buildings and c.target.squads then
		LocalCommand_EntitySquad(P, c.buildings, CMD_AttackForced, c.target.squads)
	elseif c.buildings then
		LocalCommand_EntityEntity(P, c.buildings, CMD_AttackForced, c.target.entities)
	end""", f"actors = {_ids(cmd.attackers)}, target = {_aim(cmd.target)}, noted = true")


def _attack_move(cmd: AttackMove) -> _Lua:
    return _Lua('AoE4AIScript_Order(c.units, SCMD_AttackMove, "attack_move", c.target, c.queued)',
                f"units = {_ids(cmd.units)}, target = {_pos(cmd.x, cmd.z)}, noted = true")


def _patrol(cmd: Patrol) -> _Lua:
    # Reported as a move: the recorder has no order type for a patrol
    return _Lua('AoE4AIScript_Order(c.units, SCMD_AddPatrolPoint, "move", c.target, c.queued)',
                f"units = {_ids(cmd.units)}, target = {_pos(cmd.x, cmd.z)}, noted = true")


def _stop(cmd: Stop) -> _Lua:
    return _Lua("LocalCommand_Squad(P, c.units, SCMD_Stop, c.queued)", f"units = {_ids(cmd.units)}")


def _hold_position(cmd: HoldPosition) -> _Lua:
    # 1 turns hold on
    return _Lua("LocalCommand_SquadExt(P, c.units, SCMD_HoldPosition, 1, c.queued)",
                f"units = {_ids(cmd.units)}")


def _gather(cmd: Gather) -> _Lua:
    return _Lua("""if c.target.name and c.target.name:find("^relic") then
		AoE4AIScript_Use(c.units, "pickup_relic", c.target, c.queued)
		AoE4AIScript_Note(c.units, "ability", c.target, c.queued)
	else
		AoE4AIScript_Order(c.units, SCMD_Gather, "gather", c.target, c.queued)
	end""", f'units = {_ids(cmd.units)}, target = {_aim(cmd.target)}, fits = "gather", noted = true')


def _drop_off(cmd: DropOff) -> _Lua:
    if cmd.target is None:
        return _Lua('AoE4AIScript_Use(c.units, "force_dropoff", c.target, c.queued)',
                    f"villagers = {_ids(cmd.units)}, themselves = true")
    return _Lua("""if c.relics then
		local ability = c.target.pos and "monk_statetree_drop_relic" or "monk_statetree_deposit_relic"
		AoE4AIScript_Use(c.relics, ability, c.target, c.queued)
		AoE4AIScript_Note(c.relics, "ability", c.target, c.queued)
	end
	if c.herders then
		AoE4AIScript_Use(c.herders, "scout_drop_off_herd_at_entity", c.target, c.queued)
		AoE4AIScript_Note(c.herders, "ability", c.target, c.queued)
	end
	if c.loaded then
		AoE4AIScript_Order(c.loaded, SCMD_Gather, "drop_off", c.target, c.queued)
	end""", f'loads = {_ids(cmd.units)}, target = {_aim(cmd.target)}, fits = "drop_off", noted = true')


def _repair(cmd: Repair) -> _Lua:
    return _Lua("""AoE4AIScript_Use(c.units, "villager_repair", c.target, c.queued)
	AoE4AIScript_Note(c.units, "ability", c.target, c.queued)""",
                f'villagers = {_ids(cmd.villagers)}, target = {_aim(cmd.target)}, fits = "hold", noted = true')


def _garrison(cmd: Garrison) -> _Lua:
    if cmd.target is None:
        return _Lua('AoE4AIScript_Use(c.units, "villager_town_bell", c.target, c.queued)',
                    f"villagers = {_ids(cmd.units)}, themselves = true, enters = true")
    return _Lua('AoE4AIScript_Order(c.units, SCMD_Load, "garrison", c.target, c.queued)',
                f'units = {_ids(cmd.units)}, target = {_aim(cmd.target)}, fits = "hold", enters = true, noted = true')


def _ungarrison(cmd: Ungarrison) -> _Lua:
    if cmd.x is not None:
        # A unit that holds others has no rally: it goes to the position itself and unloads there
        return _Lua(f"""local pos = {_pos(cmd.x, cmd.z)}
	for _, h in ipairs(c.holders) do
		AoE4AI_NoteUngarrison(h.held, nil, pos)
		LocalCommand_SquadMovePos(P, h.squads, pos, false, false, false, 0)
		AoE4AIScript_Note(h.squads, "move", {{pos = pos}}, false)
		LocalCommand_SquadPos(P, h.squads, SCMD_UnloadSquads, pos, true)
	end""", f"holders = {_ids(cmd.holders)}, carriers_only = true")
    return _Lua("""for _, h in ipairs(c.holders) do
		local toward = AoE4AI_NoteUngarrison(h.held, h.handle)
		if h.squads then
			LocalCommand_SquadPos(P, h.squads, SCMD_UnloadSquads, toward, false)
		else
			LocalCommand_EntityPos(P, h.entities, CMD_UnloadSquads, toward)
		end
	end""", f"holders = {_ids(cmd.holders)}")


def _return_to_work(cmd: ReturnToWork) -> _Lua:
    return _Lua("""for _, h in ipairs(c.holders) do
		AoE4AI_NoteUngarrison(h.held)
		AoE4AIScript_Use(h.held, "villager_return_to_work", {squads = h.held_too}, false)
	end""", f"holders = {_ids(cmd.holders)}, villagers_only = true")


def _delete(cmd: Delete) -> _Lua:
    # The game refunds a player's own delete of an unfinished building, but not one a script placed
    return _Lua("""AoE4AIScript_CheckCancel(c.unfinished)
	if c.units then
		LocalCommand_Squad(P, c.units, SCMD_Destroy, c.queued)
	end
	if c.buildings then
		LocalCommand_Entity(P, c.buildings, CMD_Destroy)
	end
	for _, b in ipairs(c.unfinished) do
		AoE4AIScript_CancelBuilding(b)
	end""", f"deletes = {_ids(cmd.targets)}")


def _build(cmd: Build) -> _Lua:
    # With no builders the command is for nobody. What places something can't wait for them: it is paid for at once
    builders = f"units = {_ids(cmd.builders)}" if cmd.builders else ""
    if cmd.building is not None and builders:
        # A gate over a wall can't be placed without them
        builders += ", at_once = true" + (", places = true" if cmd.target is None else "")
    if cmd.building is None:
        return _Lua("""AoE4AIScript_CheckUnfinished(c.target)
	AoE4AIScript_Order(c.units, SCMD_BuildStructure, "build", c.target, c.queued)""",
                    f'{builders}, target = {_aim(cmd.target)}, fits = "own", noted = true')
    head = f"""local bp = AoE4AIScript_Blueprint("building", BP_GetEntityBlueprint, {_str(cmd.building)})
	"""
    if cmd.target is not None:
        return _Lua(head + f"""local site, facing = AoE4AIScript_GateSite(c.target)
	AoE4AIScript_Place(bp, nil, function()
		LocalCommand_PlayerSquadConstructSlottedSplineReplacer(P, c.units, bp, site, facing, c.queued)
	end)
	AoE4AIScript_Note(c.units, "build", {{pos = site}}, c.queued)""",
                    f'{builders}, target = {_aim(cmd.target)}, fits = "own"')
    # payOnApply, the last argument of the calls that need no builders: with true the game charges later on its own
    if cmd.to is not None:
        return _Lua(head + f"""local from, to = {_pos(cmd.x, cmd.z)}, {_pos(*cmd.to)}
	local placed = AoE4AIScript_Place(bp, AoE4AIScript_WallCost(bp, from, to), function()
		if c.units then
			LocalCommand_PlayerSquadConstructFence(P, c.units, bp, from, to, c.queued)
		else
			LocalCommand_PlayerPlaceAndConstructFencePlanned(P, bp, from, to, false, false)
		end
	end)
	if c.units then
		AoE4AIScript_Note(c.units, "build", {{pos = from}}, c.queued)
	end
	AoE4AIScript_HoldBuild(c, placed, from)""", builders)
    x, z = _num(cmd.x), _num(cmd.z)
    if not cmd.builders:
        # Nobody to check the site for; one the game refuses is reported by AoE4AIScript_Place
        return _Lua(head + f"""local site, facing = World_Pos({x}, 0.0, {z}), World_Pos({x}, 0.0, {z} + 1)
	AoE4AIScript_Place(bp, nil, function()
		LocalCommand_PlayerPlaceAndConstructEntitiesPlanned(P, bp, site, facing, false, false)
	end)""")
    # facing: as far past the site as the first builder is before it, the command probe's choice
    return _Lua(head + f"""local builders = c.units or c.hold.units
	local from = Squad_GetPosition(SGroup_GetSpawnedSquadAt(builders, 1))
	local site, facing = World_Pos({x}, from.y, {z}), World_Pos(2 * {x} - from.x, from.y, 2 * {z} - from.z)
	if from.x == {x} and from.z == {z} then
		facing = World_Pos({x}, from.y, {z} + 1)
	end
	local placed = AoE4AIScript_Place(bp, nil, function()
		if not Player_CanPlaceStructureOnPosition(P, builders, bp, site, facing) then
			error("the site is blocked", 0)
		end
		if c.units then
			LocalCommand_PlayerSquadConstructBuilding(P, c.units, bp, site, facing, c.queued)
		else
			LocalCommand_PlayerPlaceAndConstructEntitiesPlanned(P, bp, site, facing, false, false)
		end
	end)
	if c.units then
		AoE4AIScript_Note(c.units, "build", {{pos = site}}, c.queued)
	end
	AoE4AIScript_HoldBuild(c, placed, site)""", builders)


def _age_up(cmd: AgeUp) -> _Lua:
    command = cmd.forwarded()
    return _research(command) if isinstance(command, Research) else _build(command)


def _train(cmd: Train) -> _Lua:
    unit = _str(cmd.unit)
    return _Lua(f"""local bp = AoE4AIScript_Blueprint("unit", BP_GetSquadBlueprint, {unit})
	AoE4AIScript_Produce(c.building, {unit}, Player_GetSquadBPCost(P, bp), function()
		LocalCommand_EntityBuildSquad(P, c.building.entities, bp)
	end)""", f"producer = {_ids([cmd.building])}")


def _research(cmd: Research) -> _Lua:
    # instant, then queued
    upgrade = _str(cmd.upgrade)
    return _Lua(f"""local bp = AoE4AIScript_Blueprint("upgrade", BP_GetUpgradeBlueprint, {upgrade})
	AoE4AIScript_Produce(c.building, {upgrade}, Player_GetUpgradeBPCost(P, bp), function()
		LocalCommand_EntityUpgrade(P, c.building.entities, bp, false, false)
	end)""", f"producer = {_ids([cmd.building])}")


def _rally(cmd: Rally) -> _Lua:
    return _Lua("""local b, t = c.building.entities, c.target
	if t.squads then
		LocalCommand_EntitySquad(P, b, CMD_RallyPoint, t.squads)
	elseif t.entities then
		LocalCommand_EntityEntity(P, b, CMD_RallyPoint, t.entities)
	else
		LocalCommand_EntityPos(P, b, CMD_RallyPoint, t.pos)
	end
	AoE4AIScript_Note(b, "rally", t, false)""", f"building = {_ids([cmd.building])}, target = {_aim(cmd.target)}")


def _set_unit_orders(cmd: SetUnitOrders) -> _Lua:
    orders, targets = [], []
    for order in cmd.orders:
        if isinstance(order, Move):
            pos = _pos(order.x, order.z, order.y) if order.target is None else _aim(order.target)
            orders.append(f'{{"move", {pos}}}')
        else:
            kind = type(order).__name__.lower()
            orders.append(f'{{"{kind}", AoE4AIScript_NewUnitTarget("{kind}", {int(order.target)})}}')
            targets.append(order.target)
    return _Lua(f"local orders = {{{', '.join(orders)}}}\n"
                f"\tAoE4AI_SetUnitOrders(c.building.entities, orders)",
                f"building = {_ids([cmd.building])}, others = {_ids(targets)}")


def _cancel(cmd: Cancel) -> _Lua:
    if cmd.index is None:
        return _Lua("AoE4AIScript_CancelBuilding(c.building)", f"building = {_ids([cmd.building])}")
    return _Lua(f"AoE4AIScript_CancelItem(c.building, {int(cmd.index)})", f"producer = {_ids([cmd.building])}")


def _use_ability(cmd: UseAbility) -> _Lua:
    name = _str(cmd.ability)
    kinds = ABILITY_TARGETS.get(cmd.ability)
    if kinds == ():
        return _Lua(f"AoE4AIScript_Use(c.units, {name}, c.target, c.queued)",
                    f"units = {_ids(cmd.actors)}, themselves = true")
    # Buildings have no order queue, and ignore an ability sent queued
    who = f"actors = {_ids(cmd.actors)}, buildings_at_once = true"
    if _KEEPS_ORDER.search(cmd.ability):
        who += ", keeps = true"
    head = f"""local bp = AoE4AIScript_Blueprint("ability", BP_GetAbilityBlueprint, {name})
	"""
    if cmd.target is None:
        check = "AoE4AIScript_CheckConvertible(c)\n\t" if cmd.ability.startswith("core_convert_to_") else ""
        return _Lua(head + check + f"""if c.units then
		LocalCommand_SquadAbility(P, c.units, bp, false, c.queued)
	end
	if c.buildings then
		LocalCommand_EntityAbility(P, c.buildings, bp, false, false)
	end""", who)
    fits = " or ".join(f"t.{kind}" for kind in kinds or ("squads", "entities", "pos"))
    # From a building, an ability takes the target itself, not a group
    return _Lua(head + f"""local t = c.target
	if not ({fits}) then
		error({name} .. " can't be used on this kind of target", 0)
	end
	if c.units then
		AoE4AIScript_Use(c.units, {name}, t, c.queued)
		AoE4AIScript_Note(c.units, "ability", t, c.queued)
	end
	if c.buildings and t.squads then
		LocalCommand_EntityTargetSquadAbility(P, c.buildings, t.handle, bp, false, false)
	elseif c.buildings and t.entities then
		LocalCommand_EntityTargetEntityAbility(P, c.buildings, t.handle, bp, false, false)
	elseif c.buildings then
		LocalCommand_EntityPosAbility(P, c.buildings, t.pos, bp, false, false)
	end""", f"{who}, target = {_aim(cmd.target)}, noted = true")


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


###
# Overlapping orders
###

# The game counts squads from 50000 and entities, buildings among them, from this
_FIRST_ENTITY = 1_000_005_000

# The field with the units that each order replaces what they are doing. `Ungarrison` counts for the carrier it moves
# to a position, not for the units let out. `Delete` and `ReturnToWork` aren't listed, nor what buildings are told.
_ORDERED: Dict[type, str] = {
    Move: 'squads', Attack: 'attackers', AttackMove: 'units', Patrol: 'units', Stop: 'units', HoldPosition: 'units',
    Gather: 'units', DropOff: 'units', Repair: 'villagers', Garrison: 'units', Build: 'builders', AgeUp: 'builders',
    UseAbility: 'actors', Ungarrison: 'holders',
}


def _ordered(cmd: Aoe4Command) -> List[int]:
    """The units, each once, whose current order `cmd` replaces."""
    name = _ORDERED.get(type(cmd))
    if name is None or getattr(cmd, 'queued', False):
        return []
    if isinstance(cmd, UseAbility) and _KEEPS_ORDER.search(cmd.ability):
        return []
    if isinstance(cmd, Ungarrison) and cmd.x is None:
        return []
    return [id for id in dict.fromkeys(getattr(cmd, name)) if id < _FIRST_ENTITY]


def _settle(commands: List[Aoe4Command]) -> Tuple[List[Optional[Aoe4Command]], List[str]]:
    """The batch with each unit in only one of the orders that would replace each other, and a warning for each
    order that lost units. An order to a unit alone wins over a group's, whichever comes first; otherwise the later
    wins. An order left with nobody is None. Decided from the IDs and `queued` alone."""
    ordered = [_ordered(cmd) for cmd in commands]
    winner: Dict[int, int] = {}
    for alone in (False, True):  # those to a unit alone last, so that they win
        for i, cmd in enumerate(commands):
            if ordered[i] and (len(set(getattr(cmd, _ORDERED[type(cmd)]))) == 1) == alone:
                winner.update(dict.fromkeys(ordered[i], i))
    settled: List[Optional[Aoe4Command]] = []
    warnings = []
    for i, cmd in enumerate(commands):
        lost = [id for id in ordered[i] if winner[id] != i]
        if not lost:
            settled.append(cmd)
            continue
        name = _ORDERED[type(cmd)]
        left = [id for id in getattr(cmd, name) if id not in lost]
        settled.append(dataclasses.replace(cmd, **{name: left}) if left else None)
        for w in sorted({winner[id] for id in lost}):
            units = ", ".join(str(id) for id in lost if winner[id] == w)
            warnings.append(f"{'' if left else 'skipped '}#{i + 1} {type(cmd).__name__}: "
                            f"left out, for #{w + 1} {type(commands[w]).__name__}: {units}")
    return settled, warnings


###
# Script
###

def _script(name: str, commands: List[Aoe4Command]) -> Optional[str]:
    """The batch's script, or None when no command in it translates. A command with no translator
    is logged and left out."""
    settled, warnings = _settle(commands)
    setup, run = [f"AoE4AIScript_Warn({_str(warning)})" for warning in warnings], []
    for i, cmd in enumerate(settled, 1):
        if cmd is None:
            continue
        translate = _TRANSLATORS.get(type(cmd))
        if translate is None:
            print(f"[CommandScriptWriter] Skipped command without a translator file={name} type={type(cmd).__name__}")
            continue
        queued = getattr(cmd, 'queued', None)
        lua = translate(cmd)
        setup.append(f'c[{i}] = AoE4AIScript_Prepare("#{i} {type(cmd).__name__}", '
                     f'{"nil" if queued is None else _bool(queued)}, {{{lua.spec}}})')
        run += [f"AoE4AIScript_Run(c[{i}], function(c)", f"\t{lua.call}", "end)"]
    if not run:
        return None
    return "\n".join([
        f"-- {name}, written by the harness's CommandScriptWriter",
        f"if (AOE4AI_SCRIPT_HELPERS or 0) < {_HELPERS_VERSION} then",
        '\treturn {"nothing was sent: the installed aoe4ai2 mod is older than the aoe4ai library, so update the mod"}',
        "end",
        "",
        "-- Setup",
        "local c = {}",
        *setup,
        "",
        "-- Commands",
        *run,
    ]) + "\n"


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
