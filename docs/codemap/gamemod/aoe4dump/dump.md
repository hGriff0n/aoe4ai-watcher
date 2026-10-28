# Dump

`gamemod/aoe4dump/assets/scar/dump.scar` exports what the engine exposes about game data to JSON, so it can be diffed against `base_data_entries` after each patch. Building and reloading are in [building.md](../../../building.md#mod).

Start any skirmish with the `AoE4 Data Dump` game mode. At game start (`AoE4Dump_Start`) the script queues one job per export and runs one job every 0.125 s of game time. The scarlog shows `[AOE4DUMP] dumping to scratch:aoe4dump/, <n> jobs`, one line per blueprint type with its count, then `[AOE4DUMP] done, <n> errors`. It then waits until 60 s of game time (`SAMPLE_UNTIL`) to finish sampling `globals.json`, so leave the game running until `done.json` appears. Each run overwrites the previous dump; no counter or per-run folder is kept.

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
| `done.json` | Written last. `files` maps each file name to the bytes `Misc_WriteFile` reported (0 means it failed), `errors` lists failed jobs and writes, `gt` is the game time at the end |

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

Samples: player 1 (`player`, `race_blueprint`, `loc_string` from its display name, `position` from its start), its first squad and entity and their blueprints, its squad and entity groups, and the first weapon blueprint. A sample that can't be read is missing.

Each sample is walked recursively: table entries, probed fields, the metatable (and its own metatable, and so on, including userdata such as `_scr`), and getter results are each walked the same way. A table or userdata already visited in the same sample is written as `{ref}` instead, `_G` is always written as a `{ref}`, and anything deeper than `MAX_DEPTH` (16) as `{truncated}`. Functions and threads are their `tostring`. Each walked table or userdata has:

| Field | Meaning |
|---|---|
| `type`, `scartype`, `str` | Lua type, `scartype_tostring`, `tostring` |
| `entries` | Tables only: every key → walked value |
| `fields` | Values of `PROBE_FIELDS` (`PropertyBagGroupID`, `LocString`, `x`, …) read by indexing; only fields that are non-nil |
| `metatable` | Walked `getmetatable` result, when not nil |
| `getters` | When `__index` is a table: result of calling each function in it whose name starts with the word `Get`/`Is`/`Has`/`Can` (either case, followed by an uppercase letter, `_` or nothing, so `Cancel` and `Issue` don't match) with the object as the only argument, or `{error}`. The prefix rule keeps it from calling anything that changes state. When `__index` is a function its keys can't be listed and `fields` is all there is |
