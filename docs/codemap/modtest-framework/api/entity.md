# `Entity_*`

`fakes/entity.py`. Types are in [readme.md](readme.md#argument-types); the `Entity` fields read are in [world.md](../world.md#entity).

| Function | Returns | Behavior |
|---|---|---|
| `Entity_FromID(id)` | entity | Raises `Entity_FromID: no entity with id <id>` for an ID that is destroyed or unknown |
| `Entity_IsValid(id)` | boolean | Whether a live entity has the ID, spawned or not. Takes the number, so a handle raises |
| `Entity_GetID(entity)` | integer | `Entity.id` |
| `Entity_IsAlive(entity)` | boolean | `Entity.health` > 0 |
| `Entity_IsSpawned(entity)` | boolean | `Entity.spawned` |
| `Entity_GetBlueprint(entity)` | blueprint | The entity blueprint named by `Entity.bp`; a name the catalogue lacks gets a synthetic blueprint |
| `Entity_GetHealth(entity)` | number | `Entity.health` |
| `Entity_GetHealthMax(entity)` | number | `Entity.max_health` |
| `Entity_SetHealth(entity, fraction: number)` | nil | Sets health to `fraction` of max health through `ops.set_health` |
| `Entity_GetPosition(entity)` | pos | `Entity.pos` |
| `Entity_SetPosition(entity, pos)` | nil | Moves the entity through `ops.set_pos` |
| `Entity_GetRallyPointPositions(entity)` | table or nil | `{position1 = pos}` from `Entity.rally`; nil when it has none |
| `Entity_GetResource(entity, RT)` | number | What the entity holds of that resource; 0 when unset |
| `Entity_GetRemainingResourceDepositAmount(entity)` | number | The sum of everything in `Entity.resources`; 0 for an entity holding nothing |
| `Entity_GetStateTreeTargeting_EntityTarget(entity, targetType: any, key: any)` | entity or nil | For the deposit slots, the strings `("statetree_commited_target_type", "COMMITTED_RESOURCE_DEPOSIT")`, `("statetree_entity_target_type", "RESOURCE_DEPOSIT")` and `("statetree_physical_target_type", "PHYSICAL_RESOURCE_DEPOSIT")`: the node the entity's squad gathers from (`Squad.gathering`). Nil for any other pair, for an entity in no squad and for a squad gathering nothing |
| `Entity_GetPlayerOwner(entity)` | player | Raises `Entity_GetPlayerOwner: the object is owned by the world, not a player` for a world-owned entity |
| `Entity_GetSquad(entity)` | squad or nil | The squad it is a member of; nil for buildings and world objects |
| `Entity_GetStateModelFloat(entity, key: string)` | number | `Entity.state_model[key]`, 0 when unset |
| `Entity_GetStateModelInt(entity, key: string)` | integer | As `Float`, truncated |
| `Entity_GetStateModelBool(entity, key: string)` | boolean | As `Float`; true for any non-zero value |
| `Entity_Create(blueprint, player, pos, snap?: any)` | entity | Adds an unspawned entity owned by `player` through `ops.create_entity`; `snap` is ignored |
| `Entity_Spawn(entity)`, `Entity_DeSpawn(entity)` | nil | Set `Entity.spawned` through `ops.set_spawned`; the entity stays valid either way |
| `Entity_Destroy(entity)` | nil | Removes the entity at once through `ops.destroy_entity`, out of its squad and every egroup. No event fires |
| `Entity_IsBuilding(entity)` | boolean | True for a player-owned entity that is not a squad member |
| `Entity_HasProductionQueue(entity)` | boolean | The same answer as `Entity_IsBuilding` |
| `Entity_GetProductionQueueSize(entity)` | integer | The number of items in `Entity.queue`, the one in production included |
| `Entity_GetProductionQueueItem(entity, index: integer)` | blueprint | The squad or upgrade blueprint of the item at `index`, 0 being the one in production. Out of range raises `<fn>: entity <id> has no queue item <index>` |
| `Entity_GetProductionQueueItemType(entity, index: integer)` | enum | `PITEM_Spawn` for a squad, `PITEM_Upgrade` for an upgrade; indexes and errors as `Entity_GetProductionQueueItem` |
| `Entity_CancelProductionQueueItem(entity, index: integer)` | nil | Records the command `Entity_CancelProductionQueueItem` with `(('entity', id), index)` through `Capture.record` and changes nothing itself. With `research` on, the Simulator applies it as a `cancel` by the entity's owner on the next tick, which refunds the item and refuses an index out of range ([sim.md](../sim.md#research)) |
