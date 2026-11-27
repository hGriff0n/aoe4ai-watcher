# Fakes

`modtest/fakes/` holds the SCAR API functions the runner answers, one module per family. Each module exposes `fakes(ctx) -> {global name: callable}`; `fakes.install_all(ctx)` installs every family into the `Env` and refuses a name that is not in the dump's function list, since a fake for a function the game doesn't have would hide a mod bug. `Rule_*` fakes come from the driver instead ([driver.md](driver.md)).

| Module | Globals |
|---|---|
| `player.py` | `Player_*` (`Player_FromId` spelled as the game spells it); `Player_HasUpgrade` reads `Player.upgrades`; `Player_SetResource` sets the stockpile through `sim.ops.set_resource` |
| `squad.py` | `Squad_*`; `Squad_SetPosition`, `Squad_SetHealth` and `Squad_Destroy` go through `sim.ops.set_pos`/`set_health`/`destroy_squad`; `Squad_CreateAndSpawnToward` spawns through `sim.ops.spawn_squad`, as production does, so the squad gets the data's hit points and, with `accounting` on, its population ([sim.md](sim.md#state-primitives)) |
| `entity.py` | `Entity_*`; `Entity_SetPosition`, `Entity_SetHealth`, `Entity_Create`, `Entity_Spawn`/`DeSpawn` and `Entity_Destroy` go through `sim.ops` (`set_pos`, `set_health`, `create_entity`, `set_spawned`, `destroy_entity`); the building and queue reads over `Entity.queue` (`Entity_IsBuilding`, `Entity_HasProductionQueue`, `Entity_GetProductionQueueSize`, `Entity_GetProductionQueueItem`, `Entity_GetProductionQueueItemType`) and `Entity_CancelProductionQueueItem`, which only records a command: the `research` mechanic turns it into a cancel ([sim.md](sim.md#research)); with that mechanic off it changes nothing |
| `groups.py` | `SGroup_*` and `EGroup_*`: one implementation over `Group`, instantiated per prefix with its member kind; the member-specific names (`SGroup_GetSquadAt`, `EGroup_ContainsEntity`) are built from the member kind |
| `world.py` | `World_*`, `Game_GetLocalPlayer` |
| `misc.py` | `Misc_WriteFile`, `Misc_ReadFile`, the text datastore's `Game_LoadTextDataStore` and `Game_RetrieveTableData`, `scartype`, `scartype_tostring`, `fatal` |
| `blueprint.py` | `BP_GetName`, `BP_Get{Squad,Entity,Upgrade,Ability}Blueprint` |
| `core.py` | `Core_*`: module registration and delegate calls following official `core.scar`; `Core_SetPlayerDefeated` goes through `sim.ops.defeat_player`; `call_delegates(ctx, suffix, *args)` is what the driver's startup uses |

What each fake does with invalid IDs, empty groups, ignored arguments and so on is in [assumed-behaviors.md](assumed-behaviors.md), not repeated here.

## `Context`

`fakes/context.py` gives every family one `Context(env, world, capture, sim=None)`: `ctx.env`, `ctx.world`, `ctx.capture`, `ctx.sim` (the Simulator under the fakes: the Runner's, or a no-mechanics one over `world` when none is given), `ctx.h` (the `Handles`), `ctx.modules` (`Core_RegisterModule` names in order), `ctx.installed` (names given a fake, which the command capture skips) and `ctx.driver` (set when the `Driver` is built).

Its converters turn a Lua argument into a World record and raise `ScarError` naming the function and argument position when they can't: `ctx.player(fn, v, arg)`, `squad`, `entity`, `group(fn, v, kind, arg)`, `blueprint`, `position`, `integer`, `string`, `resource` (an `RT_*` value to a resource key). A handle of the wrong kind, a destroyed or unknown record and a non-number where a number is due all fail the same way. The reverse direction is `*_handle(record)`; `owner_handle(fn, owner)` raises for a world-owned object. `scartype_name(v)` is the one place a Lua value is classified: handle kinds by metatable, `Enum` objects as `ENUM`, plain values by Lua type, anything else `UNKNOWN`.

`ScarError` is an ordinary Lua error inside the mod (`pcall` catches it) and, uncaught, the `ScarError` a test sees.

## Observed behaviors

These fakes follow something seen in the game; the rest of the API is assumed.

| Function | Behavior | Source |
|---|---|---|
| `Misc_WriteFile(path, text)` | Only paths under `scratch:` (alias matched case-insensitively) are stored, under `Capture.scratch` keyed by the rest of the path; the byte count is returned. Any other path returns 0 and raises nothing, so a wrong path loses data silently | [mod_comms.md](../../research/replay-files/mod_comms.md) |
| `Misc_ReadFile(path)` | Reads only `scratch:` paths | [mod_comms.md](../../research/replay-files/mod_comms.md) |
| `Game_LoadTextDataStore(id, path)`, `Game_RetrieveTableData(id, ...)` | The game re-reads the file on every load, so `Load` does nothing and `Retrieve` returns `Capture.datastores[id]` as a new Lua table each call, or nil when the test set none. Only flat tables convert | [mod_comms.md](../../research/replay-files/mod_comms.md) |
| Object handles | Lua tables with the metatable names, ID fields and `__eq` in [env.md](env.md#handles); `tostring` of a loc string is not its text | `metatables.json` in the globals dump |
| Blueprint handles | Carry `PropertyBagGroupID`, `PropertyBagGroupModPackID` 0 and `PropertyBagGroupType` | the dump's `SBP`/`EBP` tables |
| `Core_RegisterModule(name)` | Appends `{name, is_enabled = true}` to `t_registeredScriptModules`, the registry the dump shows the official modules in | the dump; official `core.scar` |
| `scartype`, `scartype_tostring` | Return the `ST_*` enum and name per the handle table; `ST_PLAYER` exists although the `.api` file omits it | `enums.json` in the dump |

## Adding a fake

1. The mod raised `NotFaked: no fake for SCAR function <Name>`. Confirm the name is in the dump (`"<Name>" in dump.load_environment_data()['functions']`); a name that isn't is nil in the game too, and the mod is the bug.
2. Settle what it does from the best source available, in this order: something observed in the game ([mod_comms.md](../../research/replay-files/mod_comms.md), the dump, a recording), how official SCAR uses it (aoe4 MCP `inspect_symbol`, `find_usage`), then `Essence_ScarFunctions.api` from `globals.zip` (`find_api`). The `.api` file has no return types, writes handles as `EntityID`/`PlayerID` and numeric IDs as `Integer id`, and some of its descriptions are stale, so don't derive argument checks from it. A library function (not in the `.api` file) has Lua source in official SCAR; reduce it to engine calls the way that source does.
3. Add one function inside the family's `fakes(ctx)`. In `player`, `squad`, `entity`, `world` and `core` the dict is built from `locals()` by prefix, so the Python name is the global name; `groups`, `misc` and `blueprint` list their names explicitly. Convert arguments with the `Context` converters so bad input raises the standard message; read and write the World; return handles through `ctx.*_handle`. A change a mechanic or a test also makes (spawning, placing or destroying, setting resources or population) goes through `modtest.sim.ops` with `ctx.sim`, adding the function there if none fits, so they can't disagree on it. A returned table carries only fields some source shows.
4. A fake for a `LocalCommand_*`/`Command_*` name replaces the capture recorder for it, so record the call yourself through `ctx.capture.record(name, args, game_time)` if tests or the Simulator should still see it (`Core_SetPlayerDefeated` and `Entity_CancelProductionQueueItem` do this); `record` is what hands the call to the Simulator.
5. Test it in `tests/test_fakes_<family>.py` with the `ctx`/`lua` fixtures from `tests/conftest.py`, and add a row to [assumed-behaviors.md](assumed-behaviors.md) for every behavior you inferred, or to the observed table above with its source.

A new family is a module with `fakes(ctx)` added to `FAMILIES` in `fakes/__init__.py`.
