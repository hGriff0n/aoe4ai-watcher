# Dump

`gamemod/aoe4dump/assets/scar/dump.scar` exports what the engine exposes about game data to JSON, so it can be diffed against `base_data_entries` after each patch. Building and reloading are in [building.md](../../../building.md#mod).

Start any skirmish with the `AoE4 Data Dump` game mode. At game start (`AoE4Dump_Start`) the script queues one job per export and runs one job every 0.125 s of game time, and starts [recording events](#events) for the rest of the game. The scarlog shows `[AOE4DUMP] dumping to scratch:aoe4dump/, <n> jobs`, one line per blueprint type with its count, then `[AOE4DUMP] done, <n> errors`. It then waits until 60 s of game time (`SAMPLE_UNTIL`) to finish sampling `globals.json`, so leave the game running until `done.json` appears. Each run overwrites the previous data dump; only event runs are numbered.

## Output

All under `Scratch/aoe4dump/` (`Documents/My Games/Age of Empires IV/Scratch/`). The committed copy is `docs/research/globals.zip`, a zip of that folder's contents. Unzip it into `docs/research/globals/`, which is git-ignored; to update it, re-zip a fresh dump over it.

| File | Contents |
|---|---|
| `metatables.json` | Export 1: one entry per sample object, see below |
| `enums.json` | Export 4: every userdata global, `NAME → tostring(value)` |
| `globals.json` | Export 5: every boolean, string and number global, `NAME → [values]`: each distinct value in the order first seen, sampled every `STEP` from game start to `SAMPLE_UNTIL`. NaN is skipped |
| `functions.json` | Export 6: sorted names of every function global. Lua can't reflect their arguments or return types |
| `tables/<NAME>.json` | Export 7: one file per table global except `_G`, walked the same way as the `metatables.json` samples (below), one job each |
| `blueprints/<PBG type>_NN.json` | Export 2: one array of records per file, at most 1000 records (`CHUNK`), numbered from `01` |
| `events/game_NNNN/tick_NNNNNN.json` | Every `GE_*` event of one game, see [Events](#events). The run number comes from the counter `events/last_game.txt` |
| `done.json` | Written last for the data exports. `files` maps each file name to the bytes `Misc_WriteFile` reported (0 means it failed), `errors` lists failed jobs and writes, `gt` is the game time at the end |

### Blueprint records

PBG types are every global named `PBG_*` with a number value, so new types are picked up without an edit. For each, `BP_GetPropertyBagGroupCount` and `BP_GetPropertyBagGroupPathName` (0-based) list every group.

| Field | Meaning |
|---|---|
| `pbg_type` | The `PBG_*` constant name |
| `path` | Path name from `BP_GetPropertyBagGroupPathName` |
| `pbgid` | `PropertyBagGroupID` of the blueprint; joins to `base_data_entries.pbgid` and to IDs in DataCRC and event payloads |
| `name` | `BP_GetName`, the short name; joins to `base_data_entries.attrib_name` |
| `source` | Always `static` for now |

`pbgid` and `name` need a getter that turns the path into a blueprint. The script has one for ability, entity, move type, pass type, race (`World_GetRaceBlueprint`), slot item, squad, upgrade and weapon (`GETTERS`); it tries the full path, then its last segment. Other types, and any path the getter rejects, have `path` only.

### `metatables.json`

Samples: player 1 (`player`, `race_blueprint`, `loc_string` from its display name, `position` from its start), its first squad and entity and their blueprints, its squad and entity groups, the first weapon blueprint, and `resource_node`, the first world entity whose blueprint starts with `resource_`. A sample that can't be read is missing. `resource_node` also has `remaining`, the amount left from `Entity_GetRemainingResourceDepositAmount`, since that isn't on the metatable.

Each sample is walked recursively: table entries, probed fields, the metatable (and its own metatable, and so on, including userdata such as `_scr`), and getter results are each walked the same way. A table or userdata already visited in the same sample is written as `{ref}` instead, `_G` is always written as a `{ref}`, and anything deeper than `MAX_DEPTH` (16) as `{truncated}`. Functions and threads are their `tostring`. Each walked table or userdata has:

| Field | Meaning |
|---|---|
| `type`, `scartype`, `str` | Lua type, `scartype_tostring`, `tostring` |
| `entries` | Tables only: every key → walked value |
| `fields` | Values of `PROBE_FIELDS` (`PropertyBagGroupID`, `LocString`, `x`, …) read by indexing; only fields that are non-nil |
| `metatable` | Walked `getmetatable` result, when not nil |
| `getters` | When `__index` is a table: result of calling each function in it whose name starts with the word `Get`/`Is`/`Has`/`Can` (either case, followed by an uppercase letter, `_` or nothing, so `Cancel` and `Issue` don't match) with the object as the only argument, or `{error}`. The prefix rule keeps it from calling anything that changes state. When `__index` is a function its keys can't be listed and `fields` is all there is |

## Events

`start_events` subscribes every `GE_*` global at all four registration scopes, so the dump shows which events fire, at which scope, and what their payloads hold. The [recorder](../aoe4ai2/recorder.md#events) subscribes only an allowlist of these. The scarlog shows `[AOE4DUMP] events to <dir>`.

A tick counter advances every 0.125 s of game time, and a file is written only on ticks that have events, so gaps in the numbering are normal. A failed write keeps the events, and the next file holds them. Each file is `{tick, gt, events}`: `gt` is the game time at the write, and `events` maps each `GE_*` name to its payloads. Each payload's `via` names the scope that delivered it. An event that reaches several listeners is recorded once for each:

| `via` | Registration | Registered on |
|---|---|---|
| `global` | `Rule_AddGlobalEvent` | The game, at start |
| `player` | `Rule_AddPlayerEvent` | Every player, at start |
| `squad` | `Rule_AddSquadEvent` | Every spawned squad, the first tick it is listed |
| `entity` | `Rule_AddEntityEvent` | Each squad's first member (`Squad_GetFirstEntity`), since ability events name a member, and every `Player_GetEntities` item, the first tick it is listed. Not world entities or other squad members |

New squads and entities are picked up every tick, through fog, and their listeners are never removed. `Rule_AddSGroupEvent` and `Rule_AddEGroupEvent` aren't used, since they only call the squad and entity versions for each group member. Each scope accepts only some events, and the rest raise when registered. The scarlog shows the result once per scope, for its first target: `[AOE4DUMP] listen via=squad ok=<n> of <total> accepted=<names> first_error=<message>`. A raise while picking up new items logs `[AOE4DUMP] listen FAIL <message>`.

A `squad` payload is the same event as the `global` one, naming the squad where `global` names the member entity.

Payload players, squads and entities, which are tables with a per-kind metatable (or userdata), are written as `{player}`, `{squad, bp}` and `{entity, bp, squad}`, with `bp` and `squad` whatever the visibility, unlike the recorder. `squad` on an entity is the ID of the squad it belongs to, which joins a member's events to its squad's; absent for buildings. Positions are `{x, y, z}` and blueprints `{bp}`. Loc strings are written as their text, other userdata as `{scartype, str}`, and functions as their `tostring`. A payload that can't be copied is `{error}`, and one that isn't a table is `{value}`.

`GE_AbilityExecuted` and `GE_AbilityComplete` identical to one received through the same `via` within 1.125 s (`ABILITY_REPEAT`) are dropped, since always-on abilities repeat every tick or every second.
