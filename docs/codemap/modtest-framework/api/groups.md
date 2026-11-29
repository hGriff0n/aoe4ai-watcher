# `SGroup_*` and `EGroup_*`

`fakes/groups.py`. One implementation serves both prefixes: an `SGroup` holds squads and an `EGroup` entities ([world.md](../world.md#group)). Below, `group` is an `sgroup` for `SGroup_*` and an `egroup` for `EGroup_*`, and `member` a `squad` or an `entity`; the other types are in [readme.md](readme.md#argument-types). Errors name the full global (`SGroup_Add`).

A destroy removes the squad or entity from every group ([world.md](../world.md#destroying)), so members are always live records.

| Function | Returns | Behavior |
|---|---|---|
| `*_Create(name: string)` | group | A new empty group, or the existing group of that kind and name, unchanged |
| `*_CreateIfNotFound(name: string)` | group | The same as `*_Create` |
| `*_FromName(name: string)` | group | Raises `<fn>: no <kind> named '<name>'` when none exists |
| `*_Exists(name: string)` | boolean | Whether a group of that kind and name exists |
| `*_Destroy(group)` | nil | Removes the group; its members are untouched, and the handle raises afterwards |
| `*_GetName(group)` | string | The group's name |
| `*_Count(group)` | integer | Members, spawned or not |
| `*_CountSpawned(group)`, `*_CountDeSpawned(group)` | integer | Members whose `spawned` is true, and the rest |
| `*_Add(group, member)` | nil | Appends the member; one already in the group is not added twice |
| `*_Remove(group, member)` | nil | Removes the member; a non-member is a no-op |
| `*_Clear(group)` | nil | Removes every member |
| `SGroup_ContainsSquad(group, member)`, `EGroup_ContainsEntity(group, member)` | boolean | Whether the member is in the group |
| `*_ForEach(group, f: any)` | boolean | Calls `f(group, index, member)` with handles, `index` from 1, in insertion order over the members as they were when called, and stops at the first call returning a truthy value. Returns whether it stopped |
| `SGroup_GetSquadAt(group, index: integer)`, `EGroup_GetEntityAt(group, index: integer)` | member | The member at `index`, from 1 in insertion order. Out of range raises `<fn>: index <i> out of range 1..<n>` |
| `SGroup_GetSpawnedSquadAt(group, index: integer)`, `EGroup_GetSpawnedEntityAt(group, index: integer)` | member | As `*At`, counting spawned members only |
| `EGroup_Filter(egroup, filter: any, filterType: enum, split?: egroup)` | nil | `filter` is a blueprint, a type string or a Lua table of either (nested tables flatten); a blueprint matches by name, a string matches the name itself or a run of whole `_`-separated words in it (`town_center` matches `building_town_center_eng`). `FILTER_KEEP` keeps the matching members, `FILTER_REMOVE` drops them; any other `filterType` raises `<fn>: argument 3 expected FILTER_KEEP or FILTER_REMOVE`. Removed members are appended to `split` (argument 4) when given, skipping ones it holds. A `filter` that is neither a blueprint, a string nor a table raises as a `blueprint` argument |
| `EGroup_FilterUnderConstruction(egroup, filterType: enum)` | nil | `FILTER_REMOVE` drops members whose `complete` is false; `FILTER_KEEP` keeps only those. Any other `filterType` raises `EGroup_FilterUnderConstruction: argument 2 expected FILTER_KEEP or FILTER_REMOVE` |
