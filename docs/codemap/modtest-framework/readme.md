# Mod test runner

`modtest-framework/` is the Mod test runner: a uv project whose package `modtest` (under `src/modtest/`) runs a mod's SCAR in a Lua 5.3 host (lupa's `lua53`) against fake SCAR API functions over a test-authored World, without the game. Its own tests are in `modtest-framework/tests/`; `tests/test_example_mod.py` runs `gamemod/aoe4ai2` end to end and is the model for mod tests. How to write and run a mod test is in [testing.md](../../testing.md#writing-mod-tests).

Run everything with `cd modtest-framework && uv run pytest`.

| Module | Doc | Responsibility |
|---|---|---|
| `env.py`, `handles.py`, `dump.py`, `data/` | [env.md](env.md) | The Lua runtime: stdlib trimmed to the game's, every global the game's environment dump lists, `import`, `loadfile`, the committed data file and how to regenerate it |
| `world.py` | [world.md](world.md) | The World: dataclasses for players, squads, entities, groups and blueprints that tests build and change |
| `fakes/` | [fakes.md](fakes.md) | SCAR API fakes over the World, one module per family, and how to add one |
| `driver.py`, `capture.py`, `runner.py` | [driver.md](driver.md) | The Lua host: startup hooks, `Rule_*` scheduling, event delivery into Lua, capture of scratch files, prints and commands, and the `Runner`, which builds all of it on a Simulator |
| `sim/` | [sim.md](sim.md) | The Simulator, the engine every run is built on: game time and the tick loop, mechanics (accounting, movement, construction, gathering, production, research, age-up) that advance the World from Input stream entries, the `GE_*` events they emit, and the state primitives (`ops.py`) that mechanics, fakes and tests change a running game through |
| | [assumed-behaviors.md](assumed-behaviors.md) | Every faked behavior that was inferred rather than seen in the game, with what to probe in-game |

## What the modules share

- **Three layers.** The Simulator (mechanics and the state primitives in `sim/ops.py`) is the engine; the Lua host, and later the Arena, are its clients; a test is the fixture layer on top, written as Arrange, Act, Assert ([sim.md](sim.md), [testing.md](../../testing.md#writing-mod-tests)).
- **No simulation in the fakes.** A fake does what the call itself does, at once, and the World keeps the result (`Squad_CreateAndSpawnToward` adds a squad; `Entity_Destroy` removes one). A command that starts a process (move, attack, build, train) is captured and, by itself, changes nothing. What happens between ticks is the Simulator's ([sim.md](sim.md)): every `Runner` is built on one, which simulates what its enabled mechanics cover (straight-line movement, placing and building up buildings, gathering to drop-offs, training with rally points, research, the age a landmark grants, and the resources and population these move) and nothing else: no combat, vision or pathfinding. With none enabled it only advances time. A fake's change that a mechanic or a test also makes goes through the same primitive in `sim/ops.py` ([fakes.md](fakes.md#adding-a-fake)). Engine behavior still needs in-game verification.
- **Handles.** Mods see World records through handles: Lua tables carrying the record's ID with the game's metatable (see [env.md](env.md#handles)). A handle stays usable as a value after its record is destroyed, and any fake given it then raises.
- **Three exceptions reach a test** (all exported from `modtest`): `NotFaked` when the mod calls a dumped function nobody has faked yet (the message names it; add a fake, see [fakes.md](fakes.md#adding-a-fake)); `ScarError` when a fake gets an argument no source allows or a state the game would fail on; `ImportNotFound` when `import` names neither a mod file nor a game script. Inside Lua they are ordinary errors, so a mod's `pcall` catches them.
- **Provenance.** Each faked behavior is observed (seen in the game, source named next to it in the module docs) or assumed (listed in [assumed-behaviors.md](assumed-behaviors.md), the work list for an in-game probe spike). A new fake adds a row there unless its behavior was observed.
