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
| `Entity_GetBuildingProgress(entity)` | number | `Entity.progress`, 0 to 1; 1 when `Entity.complete`, 0 when `Entity_IsBuilding` is false |
| `Entity_SetHealth(entity, fraction: number)` | nil | Sets health to `fraction` of max health through `ops.set_health` |
| `Entity_GetPosition(entity)` | pos | `Entity.pos` |
| `Entity_SetPosition(entity, pos)` | nil | Moves the entity through `ops.set_pos` |
| `Entity_GetRallyPointPositions(entity)` | table | `{position1 = pos}` from `Entity.rally`; empty when it has none, and always for a blueprint with `town_center` in its name |
| `Entity_GetResource(entity, RT)` | number | What the entity holds of that resource; for a member of a squad that carries a load, what the squad carries of it (`Squad.carried`). 0 when unset |
| `Entity_GetRemainingResourceDepositAmount(entity)` | number | The sum of everything in `Entity.resources`; 0 for an entity holding nothing |
| `Entity_GetStateTreeTargeting_EntityTarget(entity, targetType: any, key: any)` | entity or nil | The entity in slot `key` of the entity's squad ([State-tree slots](#state-tree-slots)). Nil for an empty slot, a target that is gone, an entity in no squad, or a `targetType` that isn't the slot's enum |
| `Entity_GetStateTreeTargeting_Vector3f(entity, targetType: any, key: any)` | pos | Where the slot's entity is; for `COMMITTED_ENTITY_MOVE_TARGET` and `ENTITY_MOVE_TARGET` without one, `Squad.destination`; else the origin |
| `Entity_GetPlayerOwner(entity)` | player | Raises `Entity_GetPlayerOwner: the object is owned by the world, not a player` for a world-owned entity |
| `Entity_GetSquad(entity)` | squad or nil | The squad it is a member of; nil for buildings and world objects |
| `Entity_GetStateModelFloat(entity, key: string)` | number | `Entity.state_model[key]`, 0 when unset |
| `Entity_GetStateModelInt(entity, key: string)` | integer | As `Float`, truncated |
| `Entity_GetStateModelBool(entity, key: string)` | boolean | As `Float`; true for any non-zero value |
| `Entity_GetStateModelEntityTarget(entity, key: string)` | entity or nil | The entity whose ID `Entity.state_model[key]` holds; nil when the key is unset or the ID names no live entity |
| `Entity_Create(blueprint, player, pos, snap?: any)` | entity | Adds an unspawned entity owned by `player` through `ops.create_entity`; `snap` is ignored |
| `Entity_Spawn(entity)`, `Entity_DeSpawn(entity)` | nil | Set `Entity.spawned` through `ops.set_spawned`; the entity stays valid either way |
| `Entity_Destroy(entity)` | nil | Removes the entity at once through `ops.destroy_entity`, out of its squad and every egroup. No event fires |
| `Entity_IsBuilding(entity)` | boolean | True for an entity that is not a squad member and is player-owned or named `building_*`, such as a neutral trade post |
| `Entity_HasProductionQueue(entity)` | boolean | The same answer as `Entity_IsBuilding` |
| `Entity_GetProductionQueueSize(entity)` | integer | The number of items in `Entity.queue`, the one in production included |
| `Entity_GetProductionQueueItem(entity, index: integer)` | blueprint | The squad or upgrade blueprint of the item at `index`, 0 being the one in production. Out of range raises `<fn>: entity <id> has no queue item <index>` |
| `Entity_GetProductionQueueItemType(entity, index: integer)` | enum | `PITEM_Spawn` for a squad, `PITEM_Upgrade` for an upgrade; indexes and errors as `Entity_GetProductionQueueItem` |
| `Entity_CancelProductionQueueItem(entity, index: integer)` | nil | Records the command `Entity_CancelProductionQueueItem` with `(('entity', id), index)` through `Capture.record` and changes nothing itself. The Simulator turns it into a `cancel` ([sim.md](../sim.md#production)) |

## State-tree slots

`state_tree_targets(squad)` in `fakes/squad.py` fills a squad's slots from its task, on top of what a test put in `Squad.targets`:

| Task | Slots |
|---|---|
| Building (`Squad.building`) | `COMMITTED_CONSTRUCT`, `COMMITTED_ABILITY`, `ENTITY_CONSTRUCT_TARGET`: the site |
| Gathering (`Squad.gathering`) | `RESOURCE_DEPOSIT`: the node. Also `COMMITTED_RESOURCE_DEPOSIT` and `PHYSICAL_RESOURCE_DEPOSIT`, except on the way to a drop-off |
| Dropping off (`Squad.dropoff`) | `COMMITTED_RESOURCE_DROPOFF`, `COMMITTED_ENTITY_MOVE_TARGET`: the building |

A slot answers only under the enum its name belongs to: `"statetree_commited_target_type"` (the game's spelling) for `COMMITTED_*`, `"statetree_physical_target_type"` for `PHYSICAL_*`, else `"statetree_entity_target_type"`.
