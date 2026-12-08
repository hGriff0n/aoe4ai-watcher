# aoe4ai-watcher

## Introduction

This project provides full-game state exporting that can be used for developing AI agents for playing Age of Empires IV. The repo provides a general purpose "agent launcher" script along with a library for writing the agent scripts the launcher can run. We additionally provide a gamemod that sets up a communication bridge for exporting game state and running actions that agents can use to interact with the game (in the absence of better alternatives).

This project was originally developed for the https://github.com/hGriff0n/aoe4-ai agent harness but was split out to a separate repo to allow for community development of alternative harnesses.

See [docs/readme.md](./docs/readme.md) for more project documentation, including instructions on how to setup the project. See [docs/interface.md](docs/interface.md) for more information on the public contract for an agent script to be launched from the watcher.

## Development

All code changes must be done through a pr in a separate branch.

## Organization

The repo consists of 3 main components - aoe4ai2 mod, aoe4ai library, and the watcher script - and a couple ancillary components (`modtest-framework`, aoe4-dump mod) that will likely be moved to separate repos in the future.

### Watcher launch script

A general-purpose "agent launcher" script that tails the game's log files to detect new game lobbies and launch isolated ai agent scripts for playing the game. The watcher currently relies on the `aoe4ai2` mod to determine which agents to launch, although we do plan to reduce this dependency to allow for alternative agent<->game communication channels. The watcher launch script is deliberately agent agnostic (the agent is passed in via config/cli arg), to allow for development of various agent harnesses.

See [docs/codemap/gamemod/](docs/codemap/gamemod/readme.md) for documentation

### `aoe4ai2` Mod

An AoE4 game mod that operates a dual-path communication channel that agents can connect to for interacting with a running AoE4 game. The mod exports a full game-state snapshot every tick, reporting the delta of what changed since the previous tick. The mod keeps track of visibility information for all active players for efficiency, relying on the agent library to filter the data before agent's can make decisions. The mod also provides a way for agents to send commands to the game via "scar command scripts", very small scar files written to the game's scratch directory.

Although I cannot guarantee performance and accuracy, the mod does seem to perform well enough in 1v1 games, even during late game periods.

See [docs/codemap/gamemod/](docs/codemap/gamemod/aoe4ai2/) for more documentation.

### `aoe4ai` Library

A helper library to simplify the communication between client agents and the watcher script. The library provides cli/config handling functions and an `IpcClient` for watcher<->agent communication, but the primary heft of the library is in the `GameShim` interfaces.

The `GameShim` (and related) interfaces provide a generic basis for writing agent harness agnostic of the communication channel, with the eye of enabling easy transitioning to more efficient approaches (compared to the [mod](#aoe4ai2-mod)). An initial implementation for the mod channel semantics is provided as a starting point. Logging of received tick snapshots and sent commands is automatically appended to agent-specific `.jsonl` files.

See [docs/codemap/gamemod/](docs/codemap/gamemod/readme.md) for documentation

### `modtest-framework`

This component attempts to provide an environment for running unit-/integration- tests of AoE4 game mods. For the most part, this framework just sets up enough fakes to mimic the scar environment that mod scripts run in. However, we do not currently guarantee correctness of simulation/etc. We plan to eventually move this to a separate repo once we can provide better guarantees.

See [docs/codemap/modtest-framework/](docs/codemap/modtest-framework/readme.md) for documentation
