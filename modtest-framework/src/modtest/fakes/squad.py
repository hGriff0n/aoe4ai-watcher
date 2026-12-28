"""Squad_* fakes."""

from __future__ import annotations

from typing import Any, Callable, Dict

from modtest.fakes.context import Context, ScarError
from modtest.sim import Ref, ops
from modtest.world import Squad


def state_tree_targets(squad: Squad) -> Dict[str, int]:
    """The entity in each filled slot of the statetree_*_target_type enums, by slot name (seen in
    game_0091): what the squad's order works on, plus what a test put in `Squad.targets`."""
    slots = dict(squad.targets)
    if squad.building is not None:
        slots |= dict.fromkeys(("COMMITTED_CONSTRUCT", "COMMITTED_ABILITY", "ENTITY_CONSTRUCT_TARGET"), squad.building)
    if squad.gathering is not None:
        slots['RESOURCE_DEPOSIT'] = squad.gathering
        if squad.dropoff is None:
            slots |= dict.fromkeys(("COMMITTED_RESOURCE_DEPOSIT", "PHYSICAL_RESOURCE_DEPOSIT"), squad.gathering)
    if squad.dropoff is not None:
        slots |= dict.fromkeys(("COMMITTED_RESOURCE_DROPOFF", "COMMITTED_ENTITY_MOVE_TARGET"), squad.dropoff)
    return slots


def fakes(ctx: Context) -> Dict[str, Callable]:
    world = ctx.world

    def Squad_GetID(s: Any) -> int:
        return ctx.squad("Squad_GetID", s).id

    def Squad_FromID(sid: Any) -> Any:
        sid = ctx.integer("Squad_FromID", sid)
        if sid not in world.squads:
            raise ScarError(f"Squad_FromID: no squad with id {sid}")
        return ctx.h.squad(sid)

    def Squad_IsValid(sid: Any) -> bool:
        return ctx.integer("Squad_IsValid", sid) in world.squads

    def Squad_IsAlive(s: Any) -> bool:
        return world.squad_health(ctx.squad("Squad_IsAlive", s)) > 0

    def Squad_GetBlueprint(s: Any) -> Any:
        squad = ctx.squad("Squad_GetBlueprint", s)
        return ctx.blueprint_handle(world.blueprints.get('squad', squad.bp))

    def Squad_GetHealth(s: Any) -> float:
        return world.squad_health(ctx.squad("Squad_GetHealth", s))

    def Squad_GetPosition(s: Any) -> Any:
        return ctx.position_handle(ctx.squad("Squad_GetPosition", s).pos)

    def Squad_SetPosition(s: Any, pos: Any, toward: Any = None) -> None:
        squad = ctx.squad("Squad_SetPosition", s)
        ops.set_pos(ctx.sim, Ref('squad', squad.id), ctx.position("Squad_SetPosition", pos, 2))

    def Squad_GetPlayerOwner(s: Any) -> Any:
        return ctx.owner_handle("Squad_GetPlayerOwner", ctx.squad("Squad_GetPlayerOwner", s).owner)

    def Squad_Count(s: Any) -> int:
        return len(ctx.squad("Squad_Count", s).entities)

    def Squad_GetFirstEntity(s: Any) -> Any:
        squad = ctx.squad("Squad_GetFirstEntity", s)
        if not squad.entities:
            raise ScarError(f"Squad_GetFirstEntity: squad {squad.id} has no entities")
        return ctx.h.entity(squad.entities[0])

    def Squad_IsInHoldEntity(s: Any) -> bool:
        return ctx.squad("Squad_IsInHoldEntity", s).hold_entity is not None

    def Squad_GetHoldEntity(s: Any) -> Any:
        hold = ctx.squad("Squad_GetHoldEntity", s).hold_entity
        return ctx.h.entity(hold) if hold is not None else None

    def Squad_IsInHoldSquad(s: Any) -> bool:
        return ctx.squad("Squad_IsInHoldSquad", s).hold_squad is not None

    def Squad_GetHoldSquad(s: Any) -> Any:
        hold = ctx.squad("Squad_GetHoldSquad", s).hold_squad
        return ctx.h.squad(hold) if hold is not None else None

    def Squad_IsIdle(s: Any) -> bool:
        squad = ctx.squad("Squad_IsIdle", s)
        return squad.destination is None and not squad.attack_moving and not state_tree_targets(squad)

    def Squad_IsAttackMoving(s: Any) -> bool:
        return ctx.squad("Squad_IsAttackMoving", s).attack_moving

    def Squad_CreateAndSpawnToward(sbp: Any, p: Any, loadout: Any, pos: Any, toward: Any = None) -> Any:
        bp = ctx.blueprint("Squad_CreateAndSpawnToward", sbp)
        player = ctx.player("Squad_CreateAndSpawnToward", p, 2)
        count = max(1, ctx.integer("Squad_CreateAndSpawnToward", loadout, 3))
        position = ctx.position("Squad_CreateAndSpawnToward", pos, 4)
        # members get the blueprint's data hitpoints, or 100 when it has no record (sim.ops)
        squad = ops.spawn_squad(ctx.sim, player.id, bp.name, position, count=count)
        return ctx.h.squad(squad.id)

    def Squad_Destroy(s: Any) -> None:
        ops.destroy_squad(ctx.sim, ctx.squad("Squad_Destroy", s).id)

    def Squad_SetHealth(s: Any, percent: Any) -> None:
        ops.set_health(ctx.sim, Ref('squad', ctx.squad("Squad_SetHealth", s).id),
                       ctx.number("Squad_SetHealth", percent, 2))

    return {k: v for k, v in locals().items() if k.startswith("Squad_")}
