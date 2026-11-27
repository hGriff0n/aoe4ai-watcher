# Driver, capture and Runner

`modtest/driver.py` is the mod's side of a run: startup hooks, `Rule_*` scheduling and event delivery into Lua. `modtest/capture.py` records what the mod emitted, and `modtest/runner.py` builds the `Runner` a test uses: a client of a Simulator ([sim.md](sim.md)) that wires `Env`, World, fakes, `Driver` and `Capture` onto it. The Driver has no clock; game time and the tick loop are the Simulator's.

## Runner

```python
runner = Runner(mod_root, "winconditions/aoe4ai2.scar", world)
runner.start()
runner.step(8)
runner.fire_event("GE_PlayerKilled", {'victim': 2})
```

| Member | Meaning |
|---|---|
| `Runner(mod_root, entry, world=None, prefixes=None, seed=None, simulator=None)` | `mod_root` is the mod's `assets/scar/` directory, `entry` the wincondition file relative to it, `world` a World (a fresh empty one when omitted), `prefixes` the `loadfile` prefix map ([env.md](env.md#loadfile)), `seed` the module-order seed (below), `simulator` a `Simulator` over the same `world` ([sim.md](sim.md); another World raises `ValueError`), else one with no mechanics, which only advances time. Construction installs every fake, the `Rule_*` fakes and the capture, subscribes the mod's listeners to the Simulator, appends `driver.run_rules` to its `after_tick`, sets `Capture.on_command` to its `mod_command`, prints `[modtest] module order seed=<n>`, and runs no mod code |
| `load()` | Runs the entry file, as the game does when it loads the wincondition. `start()` calls it, so the World can still be edited after construction |
| `start(until=None)` | `load()`, then the startup hooks below, stopping after `until` when given (`start(until="OnInit")`). A later `start()` continues from the next hook; no hook runs twice. Game time is still 0 and no rule has fired |
| `step(ticks=1)` | `simulator.step(ticks)`: on each tick the mod gets that tick's events, then its due rules fire (see Ticks and rules). Stepping the Simulator directly is the same clock |
| `fire_event(event, payload=None)` | Injects one `GE_*` event through `Simulator.fire`, see Events |
| `events` | `simulator.events`: every `Event` the Simulator emitted or the test fired so far ([sim.md](sim.md#events)) |
| `sim` | The Simulator, always set: the one given as `simulator=`, or the no-mechanics one. Issue test commands and call state primitives through it (`runner.sim.command(...)`, `runner.sim.set_pos(7, pos)`) |
| `game_time` | `world.game_time`, the value `World_GetGameTime` returns |
| `scratch` | `{path after "scratch:": last text written}` through `Misc_WriteFile` |
| `datastores` | `Capture.datastores`; set an entry before `start()` to give the mod a text datastore (`runner.datastores["aoe4ai_recorder"] = {"ring": 4}`) |
| `prints` | Each `print` call as one tab-joined line |
| `commands` | `CommandCall` records, see Capture |
| `modules` | `Core_RegisterModule` names in registration order |
| `seed` | The module-order seed of this run. Pass it back as `seed=` ONLY while debugging a failure, to replay the same order. A test MUST NEVER be committed with `seed=` set: tests must not rely on a specific module order |
| `env`, `world`, `driver`, `ctx`, `capture` | The parts, for tests that reach past the façade (`runner.env.imported`, `runner.env.run_string(...)`) |

## Startup hooks

`start()` calls, for each hook in this order, `<module>_<hook>()` on every module registered through `Core_RegisterModule`, skipping modules that don't define it: `OnGameSetup`, `PreInit`, `OnInit`, `PostInit`, `SetupVariables`, `SetDifficulty`, `SetRestrictions`, `Preset`, `InitComplete`, `PreStart`, `Start`. The order is the sequence official `core.scar` calls through `Core_CallDelegateFunctions` from game setup to start (`START_HOOKS`). Only the mod's own modules get called: the official modules in the dumped `t_registeredScriptModules` (`StandardMode`, `ReplayStatViewer`, ...) have no code in the runner, so nothing `standard_mode.scar` would do at startup happens here.

`start(until=hook)` stops after that hook, so a test can assert on the World and the capture after `OnInit` before `Start` registers the mod's rules; `driver.hooks_run` lists what has run and `driver.started` says whether all of it has. Within one hook, modules are called in a random order, reshuffled on every delegate call (`OnPlayerDefeated` and `OnGameOver` included) from the Runner's `seed`: the game gives no guarantee about the order of a mod's modules relative to their peers, and a fixed order here would let tests come to depend on one. A test that must survive any order registers a stand-in module next to the mod's. A failure that depends on the draw is replayed locally with the printed seed: `seed=` is a debugging aid only and is never committed in a test (the runner's own `test_seed_replays_the_same_module_order` is the one exception, since it tests the replay itself).

Later hooks the fakes call: `Core_SetPlayerDefeated` calls `OnPlayerDefeated(player, reason)` and `Core_OnGameOver` calls `OnGameOver()`, both on every registered module.

## Ticks and rules

A tick is 0.125 s of game time (`world.TICK`), 8 per game second ([mod_comms.md](../../research/replay-files/mod_comms.md)); `World_GetGameTime` starts at 0 and only `Simulator.step` advances it. Each tick is a Simulator tick ([sim.md](sim.md#a-tick)); the mod's part of it comes after the mechanics:

1. Game time advances, the tick's commands apply and the enabled mechanics run.
2. Each event the mechanics emitted reaches the mod's listeners through the Runner's subscriber, its tagged-tuple payload values turned into handles (`Runner._lua_payload`).
3. `Driver.run_rules` (an `after_tick` hook) fires every rule whose due time has arrived, in registration order; a rule never fires on the tick it was registered in, and a callback added by another callback waits for the next tick.

A command call the mod makes in step 3 reaches the Simulator at once through `Capture.on_command` and is applied on the next tick. Rule callbacks must be named global functions (the game rejects closures, [scar.md](../../styleguide/scar.md)); the driver finds the name by scanning `_G` and raises `ScarError` otherwise. Callbacks are called as `f(context, data)` with an empty table as `context`.

| Fake | Scheduling |
|---|---|
| `Rule_Add(f, data)` | Every tick |
| `Rule_AddInterval(f, n, data)` | First `n` seconds after registration, then every `n` |
| `Rule_AddInterval(f, {delay, interval, count}, data)` | The table form of official `rulesystem.scar`: `interval` defaults to 1, `delay` to `interval`, `count` to unlimited |
| `Rule_AddOneShot(f, delay, data)` | Once, `delay` seconds after registration; `0` or nil is the next tick |
| `Rule_Remove(f)` | Removes every rule of `f`; unknown `f` is a no-op |
| `Rule_RemoveMe()` | Removes the rule whose callback is running; raises outside one |
| `Rule_ChangeInterval(f, n)` | Sets the interval and the next firing to now + `n` |
| `Rule_Exists(f)` | True for a tick rule or an event rule of `f` |

Lua functions are compared with Lua's `rawequal`: lupa wraps a Lua function in a new proxy on every crossing, so Python equality would never match. Keep that in mind in any new fake that stores callbacks.

## Events

`GE_*` event types are integer constants in the dump, not userdata. `Rule_AddGlobalEvent(f, GE_x, data)` and the scoped `Rule_AddPlayerEvent`/`Rule_AddSquadEvent`/`Rule_AddEntityEvent(f, target, GE_x, data)` all accept any `GE_*` value and record a listener; a value that isn't a `GE_*` constant raises. `Rule_RemoveGlobalEvent(f)` removes every event listener of `f`.

`runner.fire_event(event, payload)` takes the event by name (`"GE_PlayerKilled"`) or value, records it in `runner.events` through `Simulator.fire` and calls every listener of it as `f(payload, data)` at once, regardless of scope or target, without advancing time. A dict payload becomes a Lua table (nested dicts and lists too); a tagged tuple (`('squad', 7)`, `('entity', id)`, `('player', id)`, `('blueprint', kind, name)`) becomes that handle, as for the Simulator's own events; any other value, a handle included, is passed through. Payload fields are whatever the test passes: the game's payload fields are mostly unknown ([mod_comms.md](../../research/replay-files/mod_comms.md) shows them as userdata), so a test chooses the fields the mod reads. The Simulator's events arrive the same way, with the fields listed per mechanic in [sim.md](sim.md#mechanics). Since handles are Lua tables, not the game's userdata, a mod that walks a payload by Lua type (the recorder's `copy()`) sees the handle's ID fields (`{EntityID = 100}`) where the game would give it opaque userdata.

## Capture

`install_capture(ctx)` runs after the fakes and replaces `print` and every dumped `LocalCommand_*`/`Command_*` function that has no fake:

| Record | Contents |
|---|---|
| `Capture.scratch` | Path after `scratch:` → the last text written. A mod that writes a file per tick leaves one key per tick |
| `Capture.datastores` | Text datastore id → the table `Game_RetrieveTableData` returns, as stored in the file. Set by the test; nothing the mod does changes it |
| `Capture.prints` | One string per `print` call, arguments `tostring`ed and tab-joined; also echoed to stdout so pytest shows them with a failing test |
| `Capture.commands` | `CommandCall(name, args, game_time)` per command call, which returns nil and changes nothing by itself. `args` are plain values: a handle becomes `(kind, id)`, a blueprint `('blueprint', name)`, a position `(x, y, z)`, a loc string its text, an enum its name. `Core_SetPlayerDefeated` records `(player_id, reason)`, `Core_OnGameOver` `()` and `Entity_CancelProductionQueueItem` `(('entity', id), index)` the same way. `commands_named(name)` filters |
| `Capture.record(name, args, game_time)` | Appends a `CommandCall` and passes it to `Capture.on_command`, when set. A fake that should be seen as a command (by tests, and by the Simulator) records through this, never by appending to `commands` |
| `Capture.on_command` | A callback the Runner sets to `simulator.mod_command`, so a call that an enabled mechanic translates becomes an Input stream entry as it is recorded ([sim.md](sim.md#input-stream-entries)) |
