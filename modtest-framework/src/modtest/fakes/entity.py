"""Entity_* fakes."""

from __future__ import annotations

from typing import Any, Callable, Dict, Optional

from modtest.fakes.context import Context, ScarError
from modtest.fakes.squad import state_tree_targets
from modtest.sim import Ref, ops
from modtest.world import Squad


def _slot(squad: Squad, target_type: str, name: str) -> Optional[int]:
    """The entity in a slot, which only answers under the enum its name belongs to."""
    kind = {'COMMITTED': "statetree_commited_target_type", 'PHYSICAL': "statetree_physical_target_type"}
    if target_type != kind.get(name.split("_")[0], "statetree_entity_target_type"):
        return None
    return state_tree_targets(squad).get(name)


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

    def Entity_GetBuildingProgress(e: Any) -> float:
        """0 to 1; 0 for what is no building."""
        entity = ctx.entity("Entity_GetBuildingProgress", e)
        return (1 if entity.complete else entity.progress) if Entity_IsBuilding(e) else 0

    def Entity_GetHealthMax(e: Any) -> float:
        return ctx.entity("Entity_GetHealthMax", e).max_health

    def Entity_SetHealth(e: Any, percent: Any) -> None:
        ops.set_health(ctx.sim, Ref('entity', ctx.entity("Entity_SetHealth", e).id),
                       ctx.number("Entity_SetHealth", percent, 2))

    def Entity_GetPosition(e: Any) -> Any:
        return ctx.position_handle(ctx.entity("Entity_GetPosition", e).pos)

    def Entity_GetRallyPointPositions(e: Any) -> Any:
        """An empty table with no rally, and always for a town center, whose rally works all the same
        (game_0091)."""
        entity = ctx.entity("Entity_GetRallyPointPositions", e)
        shown = entity.rally and "town_center" not in entity.bp
        return ctx.env.lua.table_from({'position1': ctx.position_handle(entity.rally)} if shown else {})

    def Entity_SetPosition(e: Any, pos: Any) -> None:
        entity = ctx.entity("Entity_SetPosition", e)
        ops.set_pos(ctx.sim, Ref('entity', entity.id), ctx.position("Entity_SetPosition", pos, 2))

    def Entity_GetResource(e: Any, rt: Any) -> float:
        """What a node holds, or what a squad's member carries (game_0091)."""
        entity = ctx.entity("Entity_GetResource", e)
        squad = world.squads.get(entity.squad)
        if squad and squad.carried:
            return squad.carried.get(ctx.resource("Entity_GetResource", rt), 0)
        return entity.resources.get(ctx.resource("Entity_GetResource", rt), 0)

    def Entity_GetRemainingResourceDepositAmount(e: Any) -> float:
        return sum(ctx.entity("Entity_GetRemainingResourceDepositAmount", e).resources.values())

    def Entity_GetStateTreeTargeting_EntityTarget(e: Any, target_type: Any, target_enum: Any) -> Any:
        """A squad's slots (`state_tree_targets`), read on a member; every other slot is empty."""
        entity = ctx.entity("Entity_GetStateTreeTargeting_EntityTarget", e)
        squad = world.squads.get(entity.squad)
        target = _slot(squad, target_type, target_enum) if squad else None
        return ctx.h.entity(target) if target in world.entities else None

    def Entity_GetStateTreeTargeting_Vector3f(e: Any, target_type: Any, target_enum: Any) -> Any:
        """Where a slot's entity is, or the squad's destination in the move slots; the origin when empty."""
        entity = ctx.entity("Entity_GetStateTreeTargeting_Vector3f", e)
        squad = world.squads.get(entity.squad)
        target = _slot(squad, target_type, target_enum) if squad else None
        if target in world.entities:
            return ctx.position_handle(world.entities[target].pos)
        moves = target_enum in ("COMMITTED_ENTITY_MOVE_TARGET", "ENTITY_MOVE_TARGET")
        return ctx.position_handle(squad.destination if squad and moves and squad.destination else (0.0, 0.0, 0.0))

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
        # a neutral trade post is one too (game_0096)
        return entity.squad is None and (entity.owner is not None or entity.bp.startswith("building_"))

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

    def Entity_GetStateModelEntityTarget(e: Any, key: Any) -> Any:
        """The entity whose ID the key holds; nil when unset or gone."""
        entity = ctx.entity("Entity_GetStateModelEntityTarget", e)
        target = entity.state_model.get(ctx.string("Entity_GetStateModelEntityTarget", key, 2))
        return ctx.h.entity(target) if target in world.entities else None

    return {k: v for k, v in locals().items() if k.startswith("Entity_")}
