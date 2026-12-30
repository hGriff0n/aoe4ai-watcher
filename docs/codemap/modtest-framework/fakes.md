# Fakes

`modtest/fakes/` holds the SCAR API functions the runner answers, one module per family. Each module exposes `fakes(ctx) -> {global name: callable}`; `fakes.install_all(ctx)` installs every family into the `Env` and refuses a name that is not in the dump's function list, since a fake for a function the game doesn't have would hide a mod bug. `Rule_*` fakes come from the driver instead ([driver.md](driver.md)).

| Module | Globals | Reference |
|---|---|---|
| `player.py` | `Player_*` | [api/player.md](api/player.md) |
| `squad.py` | `Squad_*` | [api/squad.md](api/squad.md) |
| `entity.py` | `Entity_*` | [api/entity.md](api/entity.md) |
| `groups.py` | `SGroup_*` and `EGroup_*`: one implementation over `Group`, instantiated per prefix with its member kind; the member-specific names (`SGroup_GetSquadAt`, `EGroup_ContainsEntity`) are built from the member kind | [api/groups.md](api/groups.md) |
| `world.py` | `World_*`, `Game_GetLocalPlayer` | [api/world.md](api/world.md) |
| `misc.py` | `Misc_WriteFile`, `Misc_ReadFile`, `Misc_GetSimRate`, `Misc_SetSimRate`, the text datastore's `Game_LoadTextDataStore` and `Game_RetrieveTableData`, `scartype`, `scartype_tostring`, `fatal` | [api/misc.md](api/misc.md) |
| `blueprint.py` | `BP_GetName`, `BP_Get{Squad,Entity,Upgrade,Ability}Blueprint`, `Cardinal_ConvertTypeToSquadBlueprint` | [api/blueprint.md](api/blueprint.md) |
| `core.py` | `Core_*`; `call_delegates(ctx, suffix, *args)` is what the driver's startup uses | [api/core.md](api/core.md) |
| `ui.py` | `UI_AddChild`, `UI_Remove`, `UI_CreateCommand`, `UI_CreateDataContext`: a XAML presenter | [api/ui.md](api/ui.md) |
| `setup.py` | `Setup_GetWinConditionOptions`: the lobby's options | [api/setup.md](api/setup.md) |
| `ai.py` | `AI_IsAIPlayer`, `AI_Enable`: the built-in AI players | [api/ai.md](api/ai.md) |

What each function takes, returns, raises and changes is in its reference; whether that behavior was seen in the game is in the observed table below or in [assumed-behaviors.md](assumed-behaviors.md).

## `Context`

`fakes/context.py` gives every family one `Context(env, world, capture, sim=None)`: `ctx.env`, `ctx.world`, `ctx.capture`, `ctx.sim` (the Simulator under the fakes: the Runner's, or a no-mechanics one over `world` when none is given), `ctx.h` (the `Handles`), `ctx.modules` (`Core_RegisterModule` names in order), `ctx.installed` (names given a fake, which the command capture skips) and `ctx.driver` (set when the `Driver` is built).

Its converters turn a Lua argument into a World record and raise `ScarError` naming the function and argument position when they can't: `ctx.player(fn, v, arg)`, `squad`, `entity`, `group(fn, v, kind, arg)`, `blueprint`, `position`, `integer`, `string`, `resource` (an `RT_*` value to a resource key). What each accepts, and the message it raises, is in [api/readme.md](api/readme.md#argument-types). The reverse direction is `*_handle(record)`; `owner_handle(fn, owner)` raises for a world-owned object. `scartype_name(v)` is the one place a Lua value is classified: handle kinds by metatable, `Enum` objects as `ENUM`, plain values by Lua type, anything else `UNKNOWN`.

`ScarError` is an ordinary Lua error inside the mod (`pcall` catches it) and, uncaught, the `ScarError` a test sees.

## Observed behaviors

These fakes follow something seen in the game; the rest of the API is assumed.

| Function | Behavior | Source |
|---|---|---|
| `Misc_WriteFile(path, text)` | Only paths under `scratch:` (alias matched case-insensitively) are stored, under `Capture.scratch` keyed by the rest of the path; the byte count is returned. Any other path returns 0 and raises nothing, so a wrong path loses data silently | [mod_comms.md](../../research/replay-files/mod_comms.md) |
| `Misc_ReadFile(path)` | Reads only `scratch:` paths | [mod_comms.md](../../research/replay-files/mod_comms.md) |
| `Misc_RemoveFile(path)` | Deletes a `scratch:` file | the command executor deleting each script it runs, in game ([commands.md](../gamemod/aoe4ai2/commands.md)) |
| `Game_LoadTextDataStore(id, path)`, `Game_RetrieveTableData(id, ...)` | The game re-reads the file on every load, so `Load` does nothing and `Retrieve` returns `Capture.datastores[id]` as a new Lua table each call, or nil when the test set none. Only flat tables convert | [mod_comms.md](../../research/replay-files/mod_comms.md) |
| Object handles | Lua tables with the metatable names, ID fields and `__eq` in [env.md](env.md#handles); `tostring` of a loc string is not its text | `metatables.json` in the globals dump |
| Blueprint handles | Carry `PropertyBagGroupID`, `PropertyBagGroupModPackID` 0 and `PropertyBagGroupType` | the dump's `SBP`/`EBP` tables |
| `Core_RegisterModule(name)` | Appends `{name, is_enabled = true}` to `t_registeredScriptModules`, the registry the dump shows the official modules in | the dump; official `core.scar` |
| `UI_CreateCommand(function_name)`, `UI_CreateDataContext(table)` | A button bound to the command through the data context's key (`{Binding [continue]}`) calls the named global when pressed, also while the sim rate is 0 | the agent wait's Continue button in game ([agent_wait.md](../gamemod/aoe4ai2/agent_wait.md)) |
| `Misc_GetSimRate()` | 8 at a game's start, the default rate; only a mod that sets the rate in its setup changes it | the developer's in-game experience |
| `Misc_SetSimRate(rate)` | 0 pauses the game: no tick is written and no rule runs until a UI command restores the rate. The game's log has no `SimulationController::Pause` line for it | the agent wait in game ([agent_wait.md](../gamemod/aoe4ai2/agent_wait.md)) |
| `Setup_GetWinConditionOptions(options)` | Fills `options` with a subtable per lobby section, keyed by section and option key; a boolean option is a Lua boolean | the agent wait's seats in game ([agent_wait.md](../gamemod/aoe4ai2/agent_wait.md)) |
| `AI_Enable(player, false)` | Called at `Start`, it switches the AI player's AI off for the rest of the game, and commands sent as that player still work | [live session 4](../../research/command-probe/data/run_report.md#live-session-4-2026-12-25-ottoman-age-i-to-ii-against-an-easy-ai) |
| `Entity_GetStateTreeTargeting_EntityTarget`, `_Vector3f` | A unit's order fills the slots in [State-tree slots](api/entity.md#state-tree-slots), an attack `ATTACK_COMMAND_TARGET` and a move the position of `COMMITTED_ENTITY_MOVE_TARGET`; an empty position slot reads as the origin | `game_0091` |
| `Squad_IsAttackMoving(squad)` | Tells an attack-move from a move, which fill the same slot | `game_0091` |
| `Entity_GetResource(entity, RT)` | On a gatherer's member entity, the load it carries | `game_0091` |
| `Entity_GetRallyPointPositions(entity)` | Only the first point of a rally, as `position1`; an empty table with no rally, and always for a town center, whose rally works all the same. The game also gives nothing once a rally's target is gone (`game_0038`), while the fake keeps returning `Entity.rally` until the test clears it | `game_0091` |
| `Player_GetSlotIndex(player)` | The lobby slot, from 1 at the top | [`game_0094`](../../research/command-probe/data/run_report.md#live-session-10-2026-12-30-english-against-an-idle-ai) |
| `World_GetPlayerAt(index)` | Goes by ascending player ID, whatever the lobby slots | the `Player N` lines of the game logs, beside `playermap` ([game-files.md](../../game-files.md#session-logs)) |
| `Entity_GetProductionQueueItem(entity, index)` | Index 0 is the item in production; an upgrade gives a named blueprint as a unit does | `game_0091` |
| `Entity_CancelProductionQueueItem(entity, index)` | Cancels the unit at `index`, waiting or in production, or a waiting upgrade, and refunds its whole cost, at the time [sim.md](sim.md#production) gives | `game_0091`; an upgrade, `game_0092` |
| `Player_GetStrategicPointCaptureProgress(player, entity)` | Rises from 0 to 1 during a capture and stays 1 for the owner | `game_0091` |
| `World_GetTerrainCellType(x, z)`, `World_GetSpawnablePosition(pos, entity)` | 1 is land and 2 water. A point where a unit can stand moves by at most 0.71, to the middle of its 1 m cell, and by more than 1 where it can't | `game_0091` |
| `scartype`, `scartype_tostring` | Return the `ST_*` enum and name per the handle table; `ST_PLAYER` exists although the `.api` file omits it | `enums.json` in the dump |

## Adding a fake

1. The mod raised `NotFaked: no fake for SCAR function <Name>`. Confirm the name is in the dump (`"<Name>" in dump.load_environment_data()['functions']`); a name that isn't is nil in the game too, and the mod is the bug.
2. Settle what it does from the best source available, in this order: something observed in the game ([mod_comms.md](../../research/replay-files/mod_comms.md), the dump, a recording), how official SCAR uses it (aoe4 MCP `inspect_symbol`, `find_usage`), then `Essence_ScarFunctions.api` from `globals.zip` (`find_api`). The `.api` file has no return types, writes handles as `EntityID`/`PlayerID` and numeric IDs as `Integer id`, and some of its descriptions are stale, so don't derive argument checks from it. A library function (not in the `.api` file) has Lua source in official SCAR; reduce it to engine calls the way that source does.
3. Add one function inside the family's `fakes(ctx)`. In `player`, `squad`, `entity`, `world`, `core` and `ai` the dict is built from `locals()` by prefix, so the Python name is the global name; `groups`, `misc`, `blueprint`, `ui` and `setup` list their names explicitly. Convert arguments with the `Context` converters so bad input raises the standard message; read and write the World; return handles through `ctx.*_handle`. A change a mechanic or a test also makes (spawning, placing or destroying, setting resources or population) goes through `modtest.sim.ops` with `ctx.sim`, adding the function there if none fits, so they can't disagree on it. A returned table carries only fields some source shows.
4. A fake for a `LocalCommand_*`/`Command_*` name replaces the capture recorder for it, so record the call yourself through `ctx.capture.record(name, args, game_time)` if tests or the Simulator should still see it (`Core_SetPlayerDefeated` and `Entity_CancelProductionQueueItem` do this); `record` is what hands the call to the Simulator.
5. Test it in `tests/test_fakes_<family>.py` with the `ctx`/`lua` fixtures from `tests/conftest.py`, add its row to the family's [api/](api/readme.md) reference, and add a row to [assumed-behaviors.md](assumed-behaviors.md) for every behavior you inferred, or to the observed table above with its source. Game data that later contradicts a fake is handled as Provenance in [readme.md](readme.md#what-the-modules-share) says.

A new family is a module with `fakes(ctx)` added to `FAMILIES` in `fakes/__init__.py`.
