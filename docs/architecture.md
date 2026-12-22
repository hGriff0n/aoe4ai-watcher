This repo owns everything between a running AoE4 game and an agent script: the `aoe4ai2` mod that exports the game and runs commands, the Watcher, the gameshim library with `FileBasedGameShim` (its implementation over the mod's files), and the agent script contract ([interface.md](interface.md)). The agent script and what it makes of the game live in another repo. The `aoe4dump` mod and the Mod test runner are extras for building and testing the mods.

### AoE4 Mods

Code for the AoE4 mods is under `gamemod/`, one folder per mod: `aoe4ai2` records each game's lobby and ticks, runs the agents' command scripts and holds the game until every agent is ready; `aoe4dump` exports the engine's global environment for the Mod test runner's data file. See [codemap/gamemod/readme.md](codemap/gamemod/readme.md).

### `aoe4ai` package

The Python package under `src/aoe4ai/`, a uv project at the repo root with tests in `tests/`:

- `watcher/` and `__main__.py`: the Watcher (`python -m aoe4ai`), which follows AoE4's logs and launches an agent script per Agent seat of each recorder game, plus a null agent that logs the whole game.
- `gameshim/` and `client.py`: the library an agent script in another repo uses to read the game, send it commands and talk to the Watcher.
- `observability/`: trace writers and component versions, used by `gameshim/` and by agent scripts.

The contract between the two sides is [interface.md](interface.md); internals are in [codemap/aoe4ai/readme.md](codemap/aoe4ai/readme.md).

### Mod test runner

The mods' tests run without the game through the Mod test runner under `modtest-framework/`: a uv project, package `modtest` under `modtest-framework/src/`, its own tests under `modtest-framework/tests/`. It runs mod SCAR in a Lua 5.3 host against fake SCAR API functions over a test-authored World. Where each kind of test lives and how to run it is in [testing.md](testing.md). See [codemap/modtest-framework/readme.md](codemap/modtest-framework/readme.md) and [writing_tests.md](codemap/modtest-framework/writing_tests.md).
