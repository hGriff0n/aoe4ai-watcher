# `Player_*`

`fakes/player.py`. Types are in [readme.md](readme.md#argument-types); the `Player` fields read are in [world.md](../world.md#player).

| Function | Returns | Behavior |
|---|---|---|
| `Player_FromId(id)` | player | Raises `Player_FromId: no player with id <id>` for an ID not in the World. Spelled `FromId`, as the game spells it |
| `Player_GetID(player)` | integer | `Player.id` |
| `Player_GetSlotIndex(player)` | integer | `Player.slot`, from 1 |
| `Player_GetDisplayName(player)` | loc string | A loc-string handle whose `LocString` is `Player.name` |
| `Player_GetRaceName(player)` | string | `Player.race` |
| `Player_GetTeam(player)` | integer | `Player.team`; equal values are allies |
| `Player_IsAlive(player)` | boolean | `Player.alive` |
| `Player_GetCurrentAge(player)` | integer | `Player.age` |
| `Player_GetStartingPosition(player)` | pos | `Player.start` |
| `Player_GetResource(player, RT)` | number | The stockpile of that resource; 0 when never set |
| `Player_GetResources(player)` | table | `{resource key: amount}` for every key in `Player.resources`, `popcap` and civ currencies included |
| `Player_SetResource(player, RT, amount: number)` | nil | Sets the stockpile to `amount` through `ops.set_resource` (an `accounting` change by the difference), with no clamping and no event |
| `Player_GetCurrentPopulation(player, capType?: any)` | number | `Player.population`; `capType` is ignored |
| `Player_GetCurrentPopulationCap(player, capType?: any)` | number | The `popcap` resource, 0 when unset; `capType` is ignored |
| `Player_GetMaxPopulationCap(player, capType?: any)` | number | `Player.max_population`; `capType` is ignored |
| `Player_GetSquadBPCost(player, blueprint)` | table | `{food, wood, gold, stone}` from the squad blueprint's `costs` after the player's owned upgrade effects, 0 for a resource it doesn't cost. A blueprint with no `costs` record raises `MissingAttribute` |
| `Player_GetUpgradeBPCost(player, blueprint)` | table | As `Player_GetSquadBPCost`, for an upgrade blueprint |
| `Player_GetEntityBPCost(player, blueprint)` | table | As `Player_GetSquadBPCost`, for an entity blueprint |
| `Player_GiftResource(player, RT, amount: number)` | nil | Adds `amount` to the stockpile, or takes it when negative, through `ops.set_resource`: no clamping and no event, and no other player gains or pays |
| `Player_CanPlaceStructureOnPosition(player, sgroup, blueprint, pos, facingPos)` | boolean | False when the footprint leaves the map or shares ground with a non-squad entity's, as a [`build`](../sim.md#construction) is refused. The group and facing are ignored, and so are the player's age and builders |
| `Player_HasUpgrade(player, blueprint)` | boolean | Whether the blueprint's name is in `Player.upgrades` |
| `Player_GetStateModelFloat(player, key: string)` | number | `Player.state_model[key]`, 0 when unset |
| `Player_GetStateModelInt(player, key: string)` | integer | As `Float`, truncated |
| `Player_GetStateModelBool(player, key: string)` | boolean | As `Float`; true for any non-zero value |
| `Player_GetStateModelEntityTarget(player, key: string)` | entity or nil | The entity whose ID `Player.state_model[key]` holds; nil when the key is unset or the ID names no live entity |
| `Player_GetStrategicPointCaptureProgress(player, entity)` | number | `Entity.capture` for the player, 0 to 1; 0 when unset |
| `Player_GetSquads(player)` | sgroup | The group `__Player_GetSquads_<id>`, created on first call. Each call replaces its members with every squad the player owns, spawned or not, so the same group comes back with fresh contents |
| `Player_GetEntities(player)` | egroup | The group `__Player_GetEntities_<id>`, refilled the same way with the player's entities that are not squad members |
| `Player_GetEntitiesEGroup(player, egroup)` | nil | Replaces the members of `egroup` (argument 2) with the player's entities that are not squad members |
| `Player_CanSeeSquad(player, squad, all?: any)` | boolean | True for the player's own squad; otherwise the World's visibility map, visible when unset. `all` is ignored |
| `Player_CanSeeEntity(player, entity)` | boolean | As `Player_CanSeeSquad`, for an entity |
| `Player_CanSeePosition(player, pos)` | boolean | `World.sees_ground` for the player and the position, true everywhere by default ([world.md](../world.md#visibility)) |
