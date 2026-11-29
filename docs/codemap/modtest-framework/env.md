# Env

`modtest/env.py` builds the Lua 5.3 runtime a mod runs in; `modtest/handles.py` builds the SCAR object handles; `modtest/dump.py` turns the game's environment dump into the data file `Env` reads. `Runner` constructs the `Env` for you; construct one directly only to test the environment itself.

```python
env = Env(mod_root, prefixes={"C:/Users/.../assets/scar/": mod_root})
env.run_file(path, chunk_name)     # chunk names make Lua errors read "<file>:<line>: ..."
env.run_string(code, chunk_name)
env.install(name, python_callable) # sets a global
env.globals                        # lupa's _G proxy: env.globals.SBP, env.globals.type(v)
env.imported, env.game_imports     # what `import` ran, and which game scripts it was asked for
```

`Env(data=...)` takes an environment dict of the data-file shape for tests that want other globals. `dump.load_environment_data()` is cached and shared by every `Env`, so don't mutate the dict it returns; copy it.

## Stdlib

Present: `string`, `table`, `math`, `coroutine`, `utf8`, `load`, `loadfile` and the base functions (`pairs`, `setmetatable`, `print`, ...), all lupa's own. Nil: `io`, `os`, `debug`, `package`, `require`, `dofile`, `bit32`, `loadstring`, `setfenv`, `getfenv`, and lupa's `python` (set to nil; `register_eval`/`register_builtins` are off). Observed set: [mod_comms.md](../../research/replay-files/mod_comms.md). The dump lists some base functions too; where it does, lupa's definition stays.

## Globals from the dump

Every global the game's wincondition environment had is installed from `src/modtest/data/environment.json.gz`, per its kind. A name not in the data file is nil, as in the game (`getmapname`, `Sim_*`).

| Kind | Installed as |
|---|---|
| Function | A stub that raises `NotFaked("<name>")`, until a fake replaces it (fakes and command recorders are installed over these by `Runner`) |
| Enum userdata (`ST_ENTITY`, `CMD_Move`, `ABORTED`) | An `env.Enum` Python object. Lua sees userdata equal only to itself; `tostring` gives the dumped text (`ScarType(11)`). `env.enums[name]` holds them |
| Constant (`AGE_FEUDAL`, `RT_Food`, `GE_*`, `PBG_*`) | The dumped number, string or boolean. Dumped nils (`TIMER_PAUSED`) are left nil |
| Table (`SBP`, `EBP`, `UPG`, `t_registeredScriptModules`, `_vision`, ...) | A Lua table with the dumped keys. Integer-looking keys become Lua integers. Function values are stubs named `TABLE.key`; userdata values are `Enum`s; blueprint values are blueprint handles; loc strings are loc-string handles; a cycle the dump could not expand is an empty table |

The dump was taken inside the `aoe4dump` mod, so its own names are left out: exactly `_mod`, `DynImport`, `Import_UseAbsoluteDir`, and every name starting `Mod_` or `AoE4Dump_` (`dump.is_mod_own`). A mod under test defines these itself. The stdlib tables (`string`, `table`, `math`, `coroutine`, `utf8`) are not taken from the dump either.

## `import`

`import(path)` normalizes the path (backslashes to `/`, lower case) and then:

1. Looks for it under `mod_root`, walking each path segment case-insensitively as Windows would. Found: runs it once per normalized path (a second `import` of `Utils\COUNTER.scar` after `utils/counter.scar` does nothing) with a chunk name relative to the mod root, and appends the path to `env.imported`.
2. Otherwise, if the path is in `src/modtest/data/game_scripts.txt`, appends it to `env.game_imports` and runs nothing: the dump already holds everything the game's own scripts define. A mod file with the same name as a game script wins.
3. Otherwise raises `ImportNotFound` naming the path.

Paths are taken as relative to the mod root, never to the importing file (official scripts use root-relative paths throughout; listed in [assumed-behaviors.md](assumed-behaviors.md)).

`game_scripts.txt` is one path per line, `#` for comments, taken from the aoe4 MCP's `official_scar` module paths (`find_module`). When a mod imports a game script the list lacks, add the path there.

## `loadfile`

`loadfile(path)` maps `path` through `prefixes`: the first configured prefix the normalized path starts with is replaced by its directory, and the rest is walked case-insensitively like `import`. With no matching prefix the host path is tried as given. A missing file returns `nil, "cannot open <path>"` and a compile error returns `nil, <message>`, as stock Lua does, so a mod's `assert(loadfile(p))()` fails with the usual message. The chunk name is relative to the mod root when the file is under it.

This is what makes a mod's dev-time `DynImport` wrapper ([scar.md](../../styleguide/scar.md)) run in the cloud: its hard-coded `C:/Users/.../assets/scar/` prefix is mapped to the checkout's mod root by the test, e.g. `Runner(..., prefixes={absolute_dir: MOD_ROOT})`. `aoe4ai2` `import`s its scripts instead, so its tests pass no `prefixes`.

## Handles

`handles.py` builds the Lua tables mods see as SCAR objects. Each is a table carrying its ID field with a per-kind metatable (names and fields observed in the dump's `metatables.json`):

| Kind | `__name` | `scartype_tostring` | Fields |
|---|---|---|---|
| `player` | `plyr_mt` | `PLAYER` | `PlayerID` |
| `squad` | `sqd _mt` | `SQUAD` | `SquadID` |
| `entity` | `ent _mt` | `ENTITY` | `EntityID` |
| `sgroup` | `sg  _mt` | `SGROUP` | `SGroupID` |
| `egroup` | `eg  _mt` | `EGROUP` | `EGroupID` |
| `position` | `spos_mt` | `SCARPOS` | `x`, `y`, `z` |
| `locstring` | `utf8_mt` | `LOCSTRING` | `LocString` (the text; `tostring` gives `utf8_mt: <address>`, not the text) |
| `blueprint` | `pbg _mt` | `PBG` | `PropertyBagGroupID`, `PropertyBagGroupModPackID` (always 0), `PropertyBagGroupType` (the `PBG_*` constant's value) |

`__eq` compares the fields listed (so two handles to the same record are `==`, and `tostring` gives `<__name>: <address>`). The metatable's `_scr` names the kind: in the game it is an opaque userdata, here `Handles.kind(v)` reads it so `scartype` and the argument converters can tell handles apart. A handle is only a reference: `Handles.id_of(v, kind)` gives the ID, and the World says whether the record still exists. `Handles.global_name(fn)` finds the global a Lua function is bound to by scanning `_G`; the driver uses it to enforce named rule callbacks.

## The data file

`src/modtest/data/environment.json.gz` is committed so tests pass on a fresh clone without the 11 MB dump. Its shape (gzip JSON):

| Key | Contents |
|---|---|
| `functions` | Every dumped function name (engine and library alike) |
| `enums` | `name → tostring` of every userdata global |
| `constants` | `name → value` of every number, string and boolean global; dumped nils are dropped |
| `tables` | `name → shape`, where a shape is `key → shape` and a leaf is a real value or a tag: `{"$fn": 1}` function, `{"$ud": tostring}` userdata, `{"$pbg": [pbgid, pbg_type]}` blueprint, `{"$loc": text}` loc string, `{}` an unexpanded cycle |
| `blueprints` | `[pbg_type name, name, pbgid, path]` per blueprint, from the dump's `blueprints/` files; records without a `pbgid` are dropped. Feeds the World's blueprint catalogue |
| `attributes` | `{kind: {name: record}}`: the base data the Simulator's mechanics read, per blueprint that has a record, from the aoe4 MCP's index DB (`base_data_entries`). Feeds `Blueprint.attributes` ([world.md](world.md#blueprint-catalogue)) |

An attributes record keeps the fields in `dump.ATTRIBUTE_FIELDS`, renamed to snake_case; values keep aoe4world's ids (`produced_by: ["town-center"]`, `select: {id: ["villager"]}`), which is why `base_id` is stored. `dump.ATTRIBUTE_CATEGORIES` says which DB category joins which blueprint kind, on the blueprint name: `units` to `squad`, `buildings` to `entity`, `technologies` and `upgrades` to `upgrade`; a name with no blueprint in the dump is dropped.

| Field | Meaning |
|---|---|
| `base_id` | aoe4world's id of the blueprint; what `produced_by` lists and what effect selectors name |
| `age` | The age the item needs |
| `civs` | aoe4world civ codes across every civ variant; these don't match `Player.race`, so the mechanics don't check them |
| `classes` | aoe4world classes (`["worker"]`, `["light", "melee", "infantry"]`); what an effect's `select.class` matches |
| `produced_by` | `base_id`s of the buildings that produce it, across every civ variant |
| `costs` | Resource keys, `popcap` and `time` (game seconds). `total` is dropped |
| `hitpoints` | Health of one member or of the building |
| `effects` | Upgrades only: `{property, select, effect, value}` records, cut to the properties in `dump.EFFECT_PROPERTIES`, so an upgrade with only other effects has an empty list |
| `movement` | Squads only: `{speed}`, World units per game second, read by the `movement` mechanic. Kept as a dict so the path mirrors aoe4world's `movement.speed`, as `costs.time` does |

The DB has no gather rates, carry limits, node amounts, building footprints or drop-off lists; the mechanics that need them default or take a test override ([sim.md](sim.md#mechanics)).

The DB holds one row per civ variant of a blueprint. They are merged: `civs` and `produced_by` are the union, every other field is the lowest-age row's.

Regenerate it after a new dump (a game patch, or a dump taken differently) or after adding a field to `ATTRIBUTE_FIELDS`:

1. Extract `docs/research/globals.zip` into `data/globals/` (gitignored) with the entries' absolute prefix `C://Users/ghoop/Desktop/modwork/aoe4-ai/data/globals/` stripped, so `functions.json`, `tables/` and `blueprints/` sit directly in it. The dump's file formats are in the [aoe4dump codemap](../gamemod/aoe4dump/dump.md).
2. Have the aoe4 MCP's index DB at `~/.aoe4-mcp/index.sanitized.sqlite3`: `scripts/fetch-aoe4-db.sh` downloads it there (a session-start hook in the cloud; it prints why when it can't).
3. `cd modtest-framework && uv run python -m modtest.dump [dump] [--db path]` (the arguments name another dump directory or DB) and commit the new data file.

`dump.build_environment_data(dump_dir, db_path=None)` is the function behind step 3, for pointing an `Env(data=...)` at a dump without writing the file; without `db_path` the `attributes` key is empty. Tests read only the committed file, so neither the dump nor the DB is needed to run them.
