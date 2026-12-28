# `Squad_*`

`fakes/squad.py`. Types are in [readme.md](readme.md#argument-types); the `Squad` fields read are in [world.md](../world.md#squad).

| Function | Returns | Behavior |
|---|---|---|
| `Squad_FromID(id)` | squad | Raises `Squad_FromID: no squad with id <id>` for an ID that is destroyed or unknown |
| `Squad_IsValid(id)` | boolean | Whether a live squad has the ID. Takes the number, so a handle raises |
| `Squad_GetID(squad)` | integer | `Squad.id` |
| `Squad_IsAlive(squad)` | boolean | Whether the members' health sums to more than 0 |
| `Squad_GetBlueprint(squad)` | blueprint | The squad blueprint named by `Squad.bp`; a name the catalogue lacks gets a synthetic blueprint ([world.md](../world.md#blueprint-catalogue)) |
| `Squad_GetHealth(squad)` | number | The sum of the members' health |
| `Squad_SetHealth(squad, fraction: number)` | nil | Sets each member's health to `fraction` of its own max health through `ops.set_health` |
| `Squad_GetPosition(squad)` | pos | `Squad.pos`, not a member average |
| `Squad_SetPosition(squad, pos, toward?: any)` | nil | Moves the squad and its members to `pos` through `ops.set_pos`. A walking squad keeps its destination and order; `toward` is ignored |
| `Squad_GetPlayerOwner(squad)` | player | Raises `Squad_GetPlayerOwner: the object is owned by the world, not a player` for a world-owned squad |
| `Squad_Count(squad)` | integer | The number of members |
| `Squad_GetFirstEntity(squad)` | entity | The first member in creation order. Raises `Squad_GetFirstEntity: squad <id> has no entities` for an empty squad |
| `Squad_IsInHoldEntity(squad)` | boolean | Whether `Squad.hold_entity` is set |
| `Squad_GetHoldEntity(squad)` | entity or nil | The building in `Squad.hold_entity`; nil when not held |
| `Squad_IsInHoldSquad(squad)` | boolean | Whether `Squad.hold_squad` is set |
| `Squad_GetHoldSquad(squad)` | squad or nil | The squad in `Squad.hold_squad`; nil when not held |
| `Squad_IsIdle(squad)` | boolean | Whether the squad has no `destination`, isn't attack-moving and fills no [state-tree slot](entity.md#state-tree-slots) |
| `Squad_IsAttackMoving(squad)` | boolean | `Squad.attack_moving` |
| `Squad_CreateAndSpawnToward(blueprint, player, loadout: integer, pos, toward?: any)` | squad | Adds a spawned squad of `loadout` members (at least 1) at `pos` through `ops.spawn_squad`, as production spawns. Members get the blueprint's `hitpoints` after the player's upgrades, else 100. With `accounting` on, the squad takes its `costs.popcap` (0 without a record) from the player's population, past the cap if need be. No event fires and no command is recorded; `toward` is ignored |
| `Squad_Destroy(squad)` | nil | Removes the squad and its members at once through `ops.destroy_squad`, and from every group ([world.md](../world.md#destroying)). No event fires; with `accounting` on, its population is freed on the next tick |
