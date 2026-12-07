# Mod test runner spec (goal run)

You are building the first pass of the Mod test runner: a Python test framework that runs mod SCAR in a Lua 5.3 host against fake SCAR API functions, so mod code can be checked without launching the game. The aim is a runner that **a human can write a mod test with**, and that the project keeps improving afterwards. Don't build ahead of that.

Read first: [AGENTS.md](../../../AGENTS.md), [docs/readme.md](../../readme.md), [the glossary](../../glossary.md) (use its terms exactly), the [general](../../styleguide/general.md), [Python](../../styleguide/python.md) and [SCAR](../../styleguide/scar.md) style guides, [mod_comms.md](../../research/replay-files/mod_comms.md), then `docs/plans/handoff/` if it exists: a previous session stopped before Done and left it.

## Ground rules

- **Progress and decisions live in git, not in files.** Work in small tracer commits. Start the subject of the commit that finishes a milestone with `M<n> done:`. Every choice this spec didn't make (an API name, a dependency, an approximated behavior) goes in the body of the commit that makes it, with why and how to undo it; at Done, collect them into the PR description.
- **Handoff only when stopping early.** `docs/plans/handoff/` is not committed during normal work. Write it only when the session stops before Done: `progress.md` (milestone checkboxes, current task, an exact next step naming files and functions, failing or unwritten tests) and `decisions.md` (the decisions so far, gathered from commit bodies). A session that resumes from it keeps it current if it stops again, and deletes the directory in the commit that reaches Done.
- **No game.** The cloud environment has no AoE4. Nothing here may need the game to verify.
- **No simulation.** The runner doesn't model what the engine does *between* ticks: movement, combat, gathering, production queues, AI, fog updates. A fake does what the call itself does, at once, and the World keeps that state: `Squad_CreateAndSpawnToward` adds a squad with a fresh ID that `Squad_GetID`, `SGroup_*` and `Player_GetSquads` then see; `Entity_Destroy` removes the entity. A command that only starts a process (move, attack, build) is captured and changes nothing. If a fake seems to need game mechanics to answer, approximate the behavior as best you can and record the possible discrepancy as a decision.
- **Fidelity is not the goal of this run.** Get the API shape right; edge-case behavior is settled later by an in-game probe spike. Record what you assumed (see Provenance).
- **Handoff via an Opus subagent** if the session is about to end without having written the handoff (credits or context running out). Run:

```
Use the Agent tool (subagent_type: general-purpose, model: opus) with this prompt:
"Read docs/plans/specs/mod-test-runner.md (Ground rules), docs/plans/handoff/* if it exists, `git log origin/main..HEAD` with bodies, `git diff origin/main --stat`, and run `uv run pytest` from the runner's directory. Write docs/plans/handoff/progress.md and decisions.md as the Ground rules describe. Do not write code. Commit as 'WIP: handoff' and push."
```

## Stack

Python 3.12+, a uv project at `modtest-framework/`, documentation in `docs/...`. Runtime dependency: `lupa`, using its Lua 5.3 runtime (`lupa.lua53`), since the game runs Lua 5.3. Dev dependency: pytest. Add nothing else without recording why as a decision.

## The environment the mod runs in

What the spike ([mod_comms.md](../../research/replay-files/mod_comms.md)) and the dump ([globals.zip](../../research/globals.zip)) observed in the game's wincondition environment:

- Lua 5.3. `string`, `table`, `math`, `coroutine`, `utf8` exist. `io`, `os`, `debug`, `package`, `bit32`, `require`, `dofile`, `loadstring`, `setfenv`, `getfenv` are nil. `loadfile` and `load` exist.
- `docs/research/globals.zip` is a dump of the game's global environment, taken by the `aoe4dump` mod 60 s into a skirmish. Its entries are relative to the dump folder; unzip it into `data/globals/`. `data/globals/` is the gitignored extraction target. It holds 5457 top-level names across four files, each name in exactly one:

  | File | Contents |
  |---|---|
  | `functions.json` | List of 3817 function names. Engine and library functions are not told apart; `Essence_ScarFunctions.api` does that (below). |
  | `enums.json` | 626 userdata globals, `name → tostring`, e.g. `ABORTED → "PlayerState(1)"`, `ST_ENTITY → "ScarType(11)"`. The part before `(` is the enum family. |
  | `globals.json` | 854 number, string and boolean globals, `name → [value]` with the **real value** (`AGE_FEUDAL → [2]`, `AT_CIRCLE → ["icons/minimap/area_circle"]`). `TIMER_PAUSED → [null]` is present but nil. |
  | `tables/<NAME>.json` | 160 top-level tables, one file each. Every value is a record `{type, str, scartype, entries, fields, metatable}`, nested for table values. Blueprint values (in `EBP`, `SBP`, `UPG`, `ABILITY`, ...) are records with `scartype: "PBG"`, `str: "pbg _mt: ..."` and `PropertyBagGroupID`/`PropertyBagGroupModPackID`/`PropertyBagGroupType`. |

  Besides the globals, two files describe objects:

  | File | Contents |
  |---|---|
  | `metatables.json` | One sample each of `player`, `squad`, `entity`, `sgroup`, `egroup`, `position`, `loc_string` and four blueprint kinds, in the record format above: Lua type, `scartype`, `tostring`, own fields (`PlayerID`, `EntityID`, `x`/`y`/`z`, `LocString`, ...) and the metatable's `__name` and `__eq`. This is the observed source for [Object semantics](#object-semantics). |
  | `blueprints/<PBG type>_NN.json` | Every blueprint of each type: `pbg_type`, `path`, `pbgid`, `name`. Source for the World's blueprint catalogue. Format in the [dump codemap](../../codemap/gamemod/aoe4dump/dump.md). |

  `done.json` is the dump's own run record, not a global. Event types are partially documented in [mod_comms.md](../../research/replay-files/mod_comms.md).

  The zip also holds `Essence_ScarFunctions.api` at its root: the game's own SCAR API export, one line per engine function with its parameters and a description. It's a reference for writing fakes, and the runner doesn't load it. See [Signatures and types](#signatures-and-types) for how to read it.

  **The dump ran inside a mod, so it includes that mod's own names**: `_mod`, the `Mod_*` hooks, `AoE4Dump_*`, `DynImport` and `Import_UseAbsoluteDir`. A mod under test defines these itself, so the runner leaves them out. Every other name exists in the runner with its dumped type; names not in the dump are nil (e.g. `getmapname`, documented but absent). What stands behind each name depends on its kind:

  | Kind | Examples | In the runner |
  |---|---|---|
  | Engine functions (named in the `.api` file) | `Entity_GetID`, `SGroup_ForEach`, `Misc_WriteFile` | A fake over the World. With no fake yet: a stub that raises `NotFaked("<name>")`, so a test fails loudly and names the missing fake. |
  | Library functions (not in the `.api` file; defined in Lua in the MCP's `official_scar`, `inspect_symbol` reports `function_def`) | `Core_RegisterModule`, `Rule_AddInterval`, `Player_GetCurrentAge` | Same as engine functions. Fake them by following their official source, which usually reduces them to engine calls. |
  | Enum userdata (`enums.json`) | `CMD_Move`, `ST_ENTITY`, `ABORTED` | A distinct opaque userdata per name, equal only to itself, whose `tostring` is the dumped string. |
  | Constants (`globals.json`) | `AGE_FEUDAL`, `AT_CIRCLE` | The dumped value. |
  | Blueprint and data tables (`tables/`) | `EBP`, `SBP`, `UPG`, `ABILITY`, `RACE` | A table with the dumped keys. Blueprint values are blueprint objects the World knows, so `SBP.x` works with the blueprint fakes. |
  | Library and game-mode state (`tables/`) | `sg_allsquads`, `t_registeredScriptModules`, `_annihilation`, `region_dist_*` | A table with the dumped keys and placeholder values. Mods shouldn't read these; note any that a fake turns out to rely on. |
  | Stdlib (`tables/`) | `string`, `math`, `coroutine` | Lupa's own. |

  Install all of them in milestone 2, so a mod never hits a nil the game would have answered. Faking the functions behind them is incremental (see [API surface](#api-surface-for-this-run)).
- **`import` is where the runner is most likely to go wrong; give it its own tests.** In the game, `import(path)` runs a file once per path into the shared global environment, resolving it against the mod's `assets/scar/` first and then the game's own scripts. Mods import game library files that aren't in this repo (`aoe4ai2.scar` imports `cardinal.scar`, `ScarUtil.scar` and `gamemodes/standard_mode.scar`). The dump was taken after those imports ran, so everything they define is already installed from the dump. The runner's `import` therefore:
  - loads mod-local paths from the mod root, once per normalized path (case and `\` vs `/`), with chunk names that make a Lua error point at the right file and line;
  - treats a path that names a game script as already loaded, and records it. The runner can't call the MCP at test time, so commit the list of game script paths, taken from the aoe4 MCP's `official_scar` module paths (`find_module`). Official scripts import `Cardinal.scar` and the file is `cardinal.scar`, so matching ignores case;
  - raises on a path that is neither, naming the path.

  Check these rules against official SCAR (`find_usage` on `import`) and record what you assumed. `loadfile` reads the host filesystem. Mods' dev-time wrapper (`utils/dynimport.scar`, see the [SCAR style guide](../../styleguide/scar.md)) `loadfile`s from a hard-coded Windows directory (`C:/Users/ghoop/.../assets/scar/`), which doesn't exist in the cloud, so the runner takes a configurable map from absolute prefixes to the mod root.

## Architecture

| Module | Responsibility |
|---|---|
| `env` | Builds the Lua 5.3 runtime: trims the stdlib, installs globals per the lists above, provides `import`/`loadfile`, loads a mod's entry file. |
| `world` | The World: plain dataclasses (players, squads, entities, groups, resources, positions, health, blueprints, per-player visibility, game time). Tests build and change it, and fakes change it for the immediate effects of a call (create, destroy, add to a group, set health, ...). |
| `fakes` | SCAR API functions over the World, one module per family (`player`, `squad`, `entity`, `groups`, `world`, `misc`, `blueprint`, `core`, `rule`). |
| `driver` | Runs the lifecycle and ticks (below). |
| `capture` | What the mod emitted: files written through `Misc_WriteFile`, `print` lines, and every call to a command-like function (`LocalCommand_*`, `Command_*`, `Core_SetPlayerDefeated`, ...) with its arguments. |

### Lifecycle and ticks

- Mods register through `Core_RegisterModule(name)`. The game then calls the global functions named `<name>_<Hook>`, for hooks such as `PreInit`, `OnInit`, `OnGameSetup`, `Start`, `OnPlayerDefeated`, `OnGameOver`. Check the hook names and their order with the aoe4 MCP (`find_api`, `inspect_symbol`) and record what you find in the codemap doc.
- `driver.start()` runs the startup hooks in order. `driver.step(n=1)` advances game time by 0.125 s per tick (8 ticks per game-second) and fires the rules that are due.
- `Rule_AddInterval(fn, seconds)`, `Rule_AddOneShot`, `Rule_Add` (every tick), `Rule_Remove`, `Rule_RemoveMe` are scheduled by the driver. Callbacks are named global functions, as in the game ([SCAR style guide](../../styleguide/scar.md)). `Rule_AddGlobalEvent` is recorded; tests fire events by hand with `driver.fire_event(event, payload)`.
- `World_GetGameTime` returns the driver's game time. Only the driver advances it.

### Object semantics

Mods see SCAR objects (players, squads, entities, groups, blueprints, loc strings) as opaque values. The fakes keep what mods rely on:

- Each object is a handle onto a World record, so state round-trips: an entity spawned by the mod or the test has an ID, `Entity_FromID(Entity_GetID(e))` finds it again, a squad's entities are entities, and a group lists what was added to it until it is cleared or destroyed. Destroyed objects stay as handles, and `Entity_IsValid` and `Squad_IsValid`, which take the numeric ID, report false for them.
- Objects are Lua tables, not userdata (`metatables.json`). Each carries its ID field (`PlayerID`, `EntityID`, ...) and a per-type metatable with the game's `__name` (`plyr_mt`, `sqd _mt`, `ent _mt`, `sg  _mt`, `eg  _mt`, `spos_mt`, `utf8_mt`, `pbg _mt`) and an `__eq`, so `tostring` gives `plyr_mt: 0000013FE4CCEC30` and two handles to the same object compare equal. A position is `{x, y, z}` with `spos_mt`.
- `scartype(v)` returns the `ST_*` constant for the type, and `scartype_tostring(v)` its name (`"LOCSTRING"`, ...). Mods compare these with `==`.
- A loc string carries its text in `.LocString`. `tostring` returns the address-style string, not the text.
- Blueprints are compared structurally by mods, never with `==`. Two lookups of the same blueprint may return different values.
- `Misc_WriteFile(path, text)` stores the file and returns the byte count only for paths under `scratch:`. Any other path returns 0 and raises nothing, as the game does.

### API surface for this run

Fake these first (the functions the aoe4ai2 mod uses):

`BP_GetName`, `Core_OnGameOver`, `Core_RegisterModule`, `Core_SetPlayerDefeated`, `EGroup_Count`, `EGroup_Create`, `EGroup_Destroy`, `EGroup_GetEntityAt`, `EGroup_GetName`, `Entity_FromID`, `Entity_GetBlueprint`, `Entity_GetHealth`, `Entity_GetID`, `Entity_GetPosition`, `Entity_GetResource`, `Entity_IsSpawned`, `Entity_IsValid`, `Game_GetLocalPlayer`, `Misc_WriteFile`, `Misc_ReadFile`, `Player_CanSeeEntity`, `Player_CanSeeSquad`, `Player_GetDisplayName`, `Player_GetEntities`, `Player_GetID`, `Player_GetSquads`, `Player_GetCurrentAge`, `Player_GetCurrentPopulation`, `Player_GetMaxPopulationCap`, `Player_GetRaceName`, `Player_GetResource`, `Player_GetStartingPosition`, `Player_GetTeam`, `Player_IsAlive`, `Rule_AddInterval`, `SGroup_Count`, `SGroup_GetName`, `SGroup_GetSpawnedSquadAt`, `Squad_GetBlueprint`, `Squad_GetHealth`, `Squad_GetID`, `Squad_GetPosition`, `World_GetAllEntities`, `World_GetGameTime`, `World_GetPlayerAt`, `World_GetPlayerCount`, `World_OwnsEntity`, `World_GetLength`, `World_GetWidth`, `scartype`, `scartype_tostring`.

Then the rest of the lifecycle and `Rule_*` functions above, and the creation and destruction functions the example mod and tests need (`Squad_CreateAndSpawnToward`, `Entity_Create`, `Entity_Spawn`, `Squad_Destroy`, `Entity_Destroy`, `SGroup_Create`, `SGroup_Add`, ...). Add others only when a test needs them.

### Signatures and types

No single source gives full, correct signatures. Many functions take or return tables whose fields nobody documents, and event payloads are userdata whose fields are unknown. Settle each signature from these, best first:

1. **Observed** in the game: the [spike](../../research/replay-files/mod_comms.md), globals/ dump, and recorded games.
2. **Official SCAR usage**: how the game's own scripts call the function and use what it returns (aoe4 MCP `inspect_symbol`, `find_usage`). This is the best evidence for table fields and which argument types work.
3. **`Essence_ScarFunctions.api`**: the parameters and description of each engine function. This is the base reference for what a function does. `find_api` serves the same file.

If these don't answer a question, approximate and record the assumption rather than looking for other docs.

The `.api` file is a raw export with these known oddities:

- **No return types.** `RETURNS:` is empty on every line. A description may say what comes back (`Misc_WriteFile`: bytes written); otherwise use official SCAR.
- **Handle types look like IDs.** `EntityID`, `SquadID`, `PlayerID`, `SGroupID`, `EGroupID`, `Player&` and `Entity&` all mean the object handle, so `Entity_GetID( EntityID entity )` takes an entity. A numeric ID is written `Integer id` (`Entity_FromID`, `Entity_IsValid`).
- **Some parameters are prose, not types**: `Game_SetPlayerColour( target player, 1 based player colour index. )`, `EGroupID / SGroup group`. Don't generate argument checks from this file.
- **Some lines are mangled.** Seven `__declspec(` lines have lost their function name. Two `0( Void AIPlayer_...(` lines have the real name after the prefix, so searching for `^Name(` misses them. `fatal` appears twice.
- **Descriptions can be stale or copied.** `World_OwnsEntity` says "squad", and `scartype` lists `ST_TEAM`, which isn't in the dump, and omits `ST_PLAYER`.
- **The dump decides what exists.** 1711 of the file's names are in `functions.json`. About 300 aren't (`AIProductionScoring_*`, `Sim_*`, `Cursor_*`, ...), and those are nil in the runner.
- **Its `# ENUMS` section is empty.** Enums come from `enums.json`.

When sources disagree, follow the higher one, accept what the others allow too if it's cheap, and record the conflict in the assumed-behaviors table. A fake that gets an argument of a type no source allows raises a Lua error naming the function and argument, as the game would fail loudly. A returned table carries only the fields some source shows; add fields when a source turns up, not speculatively.

### Provenance

Every faked behavior is either:

- **observed**: seen in the game, with its source (the spike, a recorded game, or the in-game notes this spec quotes), or
- **assumed**: taken from API docs or inferred.

Keep a table of assumed behaviors (function, assumption, best source, what to probe in-game) in the codemap doc. Signature guesses, return-table fields and placeholder constant values belong in it too. This run is a first pass: the signatures it settles are expected to be wrong in places. The table is the work list for a follow-up in-game spike that produces accurate docs for the whole API, and the fakes are corrected from those. Invalid IDs, despawned objects, empty groups, `nil` arguments and out-of-range indices are the usual suspects; for each, record what the fake does now.

### Example mod and tests

Use `gamemod/aoe4ai2` as the validation mod. Tests use it to show the intended style:

```python
world.add_squad(id=7, owner=2, bp="unit_knight_2_eng", pos=(10, 0, 10))
runner.start()
world.set_visible(squad=7, player=1, visible=False)
runner.step()
assert "7" not in runner.scratch["modfilepath"]
```

The API in this snippet is illustrative; pick what reads best and record it as a decision.

## Milestones

Work in order. Mark each finished one with an `M<n> done:` commit.

1. **Skeleton:** uv project at `modtest-framework/`, `modtest` package, pytest running, a Lua 5.3 runtime that loads and runs a `.scar` file.
2. **Environment:** stdlib trimmed to the spike's findings, every global in the lists installed per its kind (`NotFaked` stubs, enum userdata, constants, tables with their listed keys; absent names nil), `import` and `loadfile` with the absolute-prefix map. Tests for each rule.
3. **World and fakes:** the World, object semantics (including objects the mod creates and destroys), the API surface above. Tests per fake family.
4. **Driver and capture:** lifecycle hooks, rule scheduling, `step`, game time, `fire_event`, capture of files, prints and command calls.
5. **Example mod:** end-to-end tests of `gamemod/aoe4ai2` over several ticks (start, change the World, step, assert on scratch).
6. **Docs:** a codemap doc for `modtest` (including the assumed-behaviors table) and a "Writing mod tests" section in [testing.md](../../testing.md) replacing "Tests cannot be written for `*.scar` files"; run the `doc-writer` agent as AGENTS.md says.

## Done

Every milestone has its `M<n> done:` commit, `uv run pytest` (from `modtest-framework/`) passes with its output shown in the transcript, the example mod's end-to-end tests are among them, `docs/plans/handoff/` is gone, and a PR is open with the decisions in its description.

## Out of scope

Full aoe4 Simulator/Arena, replay files, loading recorded tick state or full-state dumps as a World, effects that play out over ticks (a move command moving a squad, a build command producing a unit), and anything that needs the game to verify.

