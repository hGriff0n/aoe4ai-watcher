"""Squad_* fakes."""

from __future__ import annotations

from typing import Any, Callable, Dict

from modtest.fakes.context import Context, ScarError
from modtest.sim import ops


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
        squad.pos = ctx.position("Squad_SetPosition", pos, 2)
        for member in squad.entities:
            world.entities[member].pos = squad.pos

    def Squad_GetPlayerOwner(s: Any) -> Any:
        return ctx.owner_handle("Squad_GetPlayerOwner", ctx.squad("Squad_GetPlayerOwner", s).owner)

    def Squad_Count(s: Any) -> int:
        return len(ctx.squad("Squad_Count", s).entities)

    def Squad_GetFirstEntity(s: Any) -> Any:
        squad = ctx.squad("Squad_GetFirstEntity", s)
        if not squad.entities:
            raise ScarError(f"Squad_GetFirstEntity: squad {squad.id} has no entities")
        return ctx.h.entity(squad.entities[0])

    def Squad_CreateAndSpawnToward(sbp: Any, p: Any, loadout: Any, pos: Any, toward: Any = None) -> Any:
        bp = ctx.blueprint("Squad_CreateAndSpawnToward", sbp)
        player = ctx.player("Squad_CreateAndSpawnToward", p, 2)
        count = max(1, ctx.integer("Squad_CreateAndSpawnToward", loadout, 3))
        position = ctx.position("Squad_CreateAndSpawnToward", pos, 4)
        # members get the blueprint's data hitpoints, or 100 when it has no record (sim.ops)
        squad = ops.spawn_squad(ctx.sim, player.id, bp.name, position, count=count)
        return ctx.h.squad(squad.id)

    def Squad_Destroy(s: Any) -> None:
        world.destroy_squad(ctx.squad("Squad_Destroy", s).id)

    def Squad_SetHealth(s: Any, percent: Any) -> None:
        squad = ctx.squad("Squad_SetHealth", s)
        for member in squad.entities:
            entity = world.entities[member]
            entity.health = entity.max_health * float(percent)

    return {k: v for k, v in locals().items() if k.startswith("Squad_")}
