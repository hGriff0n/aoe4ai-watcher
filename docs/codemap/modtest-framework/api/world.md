# `World_*` and `Game_GetLocalPlayer`

`fakes/world.py`. Types are in [readme.md](readme.md#argument-types); the World these read is in [world.md](../world.md).

| Function | Returns | Behavior |
|---|---|---|
| `World_GetGameTime()` | number | `world.game_time` in game seconds; 0 until the first tick, then 0.125 per tick |
| `World_GetPlayerCount()` | integer | Players in the World, alive or not |
| `World_GetPlayerAt(index: integer)` | player | The player at `index`, from 1 by ascending `Player.id`, not by lobby slot. Out of range raises `World_GetPlayerAt: index <i> out of range 1..<n>` |
| `World_GetWidth()`, `World_GetLength()` | number | `world.width`, `world.length` |
| `World_OwnsEntity(entity)`, `World_OwnsSquad(squad)` | boolean | Whether the record's owner is `None` |
| `World_GetAllEntities(egroup)` | nil | Replaces the group's members with every live entity, spawned or not, squad members included |
| `World_GetEntitiesNearPoint(player, egroup, pos, radius: number, ownerType: enum)` | nil | Replaces the group's members with the spawned entities within `radius` of `pos` on the ground (x and z; height is ignored) whose owner fits `ownerType` as `player` sees it: `OT_Player` its own, `OT_Ally` a teammate's, `OT_Enemy` another team's, `OT_Neutral` the world's. Any other `ownerType` matches nothing. Squad members are included |
| `World_Pos(x: number, y: number, z: number)` | pos | A position handle of the three values as floats |
| `World_GetTerrainCellType(x: any, z: any)` | integer | The type `world.terrain` gives there: 1 land, 2 water ([world.md](../world.md#terrain)) |
| `World_GetHeightAt(x: any, z: any)` | number | The height `world.terrain` gives there |
| `World_GetSpawnablePosition(pos, entity)` | pos | `pos` moved by 0.5 on x and z where `world.terrain` says a unit can stand, by 4 on each where it can't |
| `World_GetRand(min: integer, max: any)` | integer | `min`, always: tests stay deterministic |
| `Game_GetLocalPlayer()` | player | The first player added with `local=True`, else the first player added. Raises `Game_GetLocalPlayer: the World has no players` on an empty World |
