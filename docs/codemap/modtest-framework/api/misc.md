# `Misc_*`, the text datastore, `scartype` and `fatal`

`fakes/misc.py`. Types are in [readme.md](readme.md#argument-types); `Capture.scratch`, `Capture.datastores` and `Capture.sim_rate` are in [driver.md](../driver.md#capture).

| Function | Returns | Behavior |
|---|---|---|
| `Misc_WriteFile(path: string, text: string)` | integer | For a path starting `scratch:` (any case), stores `text` as `Capture.scratch[rest of the path]`, replacing what was there, and returns its UTF-8 byte count. Any other path returns 0, stores nothing and raises nothing, with `text` unchecked |
| `Misc_ReadFile(path: string)` | string | The text last written to that `scratch:` path; `""` for a path never written or not under `scratch:` |
| `Misc_RemoveFile(path: string)` | boolean | Deletes that `scratch:` path from `Capture.scratch` and returns true, also when nothing was there; false for a path not under `scratch:` |
| `Misc_GetSimRate()` | number | `Capture.sim_rate` |
| `Misc_SetSimRate(rate: number)` | nil | Sets `Capture.sim_rate`. Nothing else changes: the Runner keeps stepping and firing rules at rate 0, where the game would run none, so a test steps past a pause only as far as it means to |
| `Game_LoadTextDataStore(id: string, path: any)` | nil | Does nothing |
| `Game_RetrieveTableData(id: string, ...)` | table or nil | A new Lua table of `Capture.datastores[id]` on every call; nil when the test set none. Only a flat dict converts |
| `scartype(value: any)` | enum | The `ST_*` enum for `scartype_tostring(value)` |
| `scartype_tostring(value: any)` | string | By handle kind: `PLAYER`, `SQUAD`, `ENTITY`, `SGROUP`, `EGROUP`, `SCARPOS`, `LOCSTRING`, `PBG`; otherwise by value: `NIL`, `BOOLEAN`, `NUMBER`, `STRING`, `ENUM` (any dumped userdata global), `TABLE`, `FUNCTION`, else `UNKNOWN`. Never an `ST_CONST*` name |
| `fatal(message?: any)` | never | Raises `ScarError` `fatal: <message>`, which `pcall` catches |
