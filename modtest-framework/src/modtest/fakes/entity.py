"""Entity_* fakes."""

from __future__ import annotations

from typing import Any, Callable, Dict

from modtest.fakes.context import Context, ScarError
from modtest.sim import Ref, ops


# (target type, key) of the statetree_*_target_type slots that can hold a gatherer's deposit
_DEPOSIT_SLOTS = {
    ("statetree_commited_target_type", "COMMITTED_RESOURCE_DEPOSIT"),
    ("statetree_entity_target_type", "RESOURCE_DEPOSIT"),
    ("statetree_physical_target_type", "PHYSICAL_RESOURCE_DEPOSIT"),
}


def fakes(ctx: Context) -> Dict[str, Callable]:
    world = ctx.world

    def Entity_GetID(e: Any) -> int:
        return ctx.entity("Entity_GetID", e).id

    def Entity_FromID(eid: Any) -> Any:
        eid = ctx.integer("Entity_FromID", eid)
        if eid not in world.entities:
            raise ScarError(f"Entity_FromID: no entity with id {eid}")
        return ctx.h.entity(eid)

    def Entity_IsValid(eid: Any) -> bool:
        return ctx.integer("Entity_IsValid", eid) in world.entities

    def Entity_IsAlive(e: Any) -> bool:
        return ctx.entity("Entity_IsAlive", e).health > 0

    def Entity_IsSpawned(e: Any) -> bool:
        return ctx.entity("Entity_IsSpawned", e).spawned

    def Entity_GetBlueprint(e: Any) -> Any:
        entity = ctx.entity("Entity_GetBlueprint", e)
        return ctx.blueprint_handle(world.blueprints.get('entity', entity.bp))

    def Entity_GetHealth(e: Any) -> float:
        return ctx.entity("Entity_GetHealth", e).health

    def Entity_GetHealthMax(e: Any) -> float:
        return ctx.entity("Entity_GetHealthMax", e).max_health

    def Entity_SetHealth(e: Any, percent: Any) -> None:
        ops.set_health(ctx.sim, Ref('entity', ctx.entity("Entity_SetHealth", e).id),
                       ctx.number("Entity_SetHealth", percent, 2))

    def Entity_GetPosition(e: Any) -> Any:
        return ctx.position_handle(ctx.entity("Entity_GetPosition", e).pos)

    def Entity_GetRallyPointPositions(e: Any) -> Any:
        rally = ctx.entity("Entity_GetRallyPointPositions", e).rally
        return ctx.env.lua.table_from({'position1': ctx.position_handle(rally)}) if rally else None

    def Entity_SetPosition(e: Any, pos: Any) -> None:
        entity = ctx.entity("Entity_SetPosition", e)
        ops.set_pos(ctx.sim, Ref('entity', entity.id), ctx.position("Entity_SetPosition", pos, 2))

    def Entity_GetResource(e: Any, rt: Any) -> float:
        entity = ctx.entity("Entity_GetResource", e)
        return entity.resources.get(ctx.resource("Entity_GetResource", rt), 0)

    def Entity_GetRemainingResourceDepositAmount(e: Any) -> float:
        return sum(ctx.entity("Entity_GetRemainingResourceDepositAmount", e).resources.values())

    def Entity_GetStateTreeTargeting_EntityTarget(e: Any, target_type: Any, target_enum: Any) -> Any:
        """Only the resource-deposit slots are modelled, each as the node the entity's squad
        gathers from; every other slot is empty."""
        entity = ctx.entity("Entity_GetStateTreeTargeting_EntityTarget", e)
        if (target_type, target_enum) not in _DEPOSIT_SLOTS:
            return None
        squad = world.squads.get(entity.squad) if entity.squad is not None else None
        return ctx.h.entity(squad.gathering) if squad and squad.gathering is not None else None

    def Entity_GetPlayerOwner(e: Any) -> Any:
        return ctx.owner_handle("Entity_GetPlayerOwner", ctx.entity("Entity_GetPlayerOwner", e).owner)

    def Entity_GetSquad(e: Any) -> Any:
        entity = ctx.entity("Entity_GetSquad", e)
        return ctx.h.squad(entity.squad) if entity.squad is not None else None

    def Entity_Create(ebp: Any, p: Any, pos: Any, snap: Any = None) -> Any:
        bp = ctx.blueprint("Entity_Create", ebp)
        player = ctx.player("Entity_Create", p, 2)
        entity = ops.create_entity(ctx.sim, player.id, bp.name, ctx.position("Entity_Create", pos, 3), spawned=False)
        return ctx.h.entity(entity.id)

    def Entity_Spawn(e: Any) -> None:
        ops.set_spawned(ctx.sim, ctx.entity("Entity_Spawn", e).id, True)

    def Entity_DeSpawn(e: Any) -> None:
        ops.set_spawned(ctx.sim, ctx.entity("Entity_DeSpawn", e).id, False)

    def Entity_Destroy(e: Any) -> None:
        ops.destroy_entity(ctx.sim, ctx.entity("Entity_Destroy", e).id)

    ###
    # Buildings and their production queue (filled by the Simulator's mechanics)
    ###

    def Entity_IsBuilding(e: Any) -> bool:
        entity = ctx.entity("Entity_IsBuilding", e)
        return entity.squad is None and entity.owner is not None

    def Entity_HasProductionQueue(e: Any) -> bool:
        return Entity_IsBuilding(e)

    def Entity_GetProductionQueueSize(e: Any) -> int:
        return len(ctx.entity("Entity_GetProductionQueueSize", e).queue)

    def _queue_item(fn: str, e: Any, index: Any) -> Any:
        entity = ctx.entity(fn, e)
        index = ctx.integer(fn, index, 2)
        if not 0 <= index < len(entity.queue):
            raise ScarError(f"{fn}: entity {entity.id} has no queue item {index}")
        return entity.queue[index]

    def Entity_GetProductionQueueItem(e: Any, index: Any) -> Any:
        item = _queue_item("Entity_GetProductionQueueItem", e, index)
        return ctx.blueprint_handle(world.blueprints.get(item.kind, item.bp))

    def Entity_GetProductionQueueItemType(e: Any, index: Any) -> Any:
        item = _queue_item("Entity_GetProductionQueueItemType", e, index)
        return ctx.enum("PITEM_Spawn" if item.kind == 'squad' else "PITEM_Upgrade")

    def Entity_CancelProductionQueueItem(e: Any, index: Any) -> None:
        # recorded like a command: the Runner's Simulator turns it into a cancel entry
        entity = ctx.entity("Entity_CancelProductionQueueItem", e)
        ctx.capture.record("Entity_CancelProductionQueueItem",
                           (('entity', entity.id), ctx.integer("Entity_CancelProductionQueueItem", index, 2)),
                           world.game_time)

    def Entity_GetStateModelFloat(e: Any, key: Any) -> float:
        """A key never set reads 0."""
        return ctx.entity("Entity_GetStateModelFloat", e).state_model.get(ctx.string("Entity_GetStateModelFloat", key, 2), 0)

    def Entity_GetStateModelInt(e: Any, key: Any) -> int:
        return int(ctx.entity("Entity_GetStateModelInt", e).state_model.get(ctx.string("Entity_GetStateModelInt", key, 2), 0))

    def Entity_GetStateModelBool(e: Any, key: Any) -> bool:
        return bool(ctx.entity("Entity_GetStateModelBool", e).state_model.get(ctx.string("Entity_GetStateModelBool", key, 2), 0))

    return {k: v for k, v in locals().items() if k.startswith("Entity_")}
