# aoe4ai-watcher

## Introduction

This project provides full-game state exporting that can be used for developing AI agents for playing Age of Empires IV. The repo provides a general purpose "agent launcher" script along with a library for writing the agent scripts the launcher can run. We additionally provide a gamemod that sets up a communication bridge for exporting game state and running actions that agents can use to interact with the game (in the absence of better alternatives).

This project was originally developed for the https://github.com/hGriff0n/aoe4-ai agent harness but was split out to a separate repo to allow for community development of alternative harnesses.

See [docs/readme.md](./docs/readme.md) for more project documentation, including project architecture, setup, and testing.

## Contributing

- ALWAYS indicate AI usage in any context, including the model that was used
    - AI-written commits MUST set `Co-Authored-By` to indicate the model.
    - Do NOT include long AI snippets inline when writing comments
        - Either crop the snippet to the relevant bits or attach the full snippet as a file
        - Do NOT ask your local AI to summarize it or perform the crops for you
- Do NOT use LLMs to open new issues or make/respond to comments
    - Every issue is reviewed manually and I cannot keep up with automated reports
        - Especially since it makes it trivial to create low-effort issues
    - We expect you to be able to describe the problem in your own words
- ALWAYS use local skills and agents to write docs or pr/commit messages
    - This is to ensure project documentation maintains a consistent standard based on the actual code
    - Improvements are acceptable, but must be provided to the local documentation skills via PR
        - PR should also update the existing docs to showcase what the improvement is
- Changes to `main` are only allowed through merge prs from a separate branch
    - PRs must be approved by at least one other human collaborator

### Issues

The supported set of issue templates in this repository. We prefer that all issues be created using one of these templates (and the linked form).

- Feature
- Research: A special template for research explorations
    - Any work and conclusions should be kept in a separate folder in `docs/research/`
    - Should generally be linked to a separate feature issue, intended to collect more information
        - Please investigate existing docs and prior research to see if the question has already been asked and answered
    - Should always produce a research PR, describing the evidence and the decision
- Bugfix

#### Tags

Some non-standard tags that we use for defining special "subtypes" of issues (parent indicated within `()`)

- Idea (Feature)
    - We use this tag to indicate that the feature is not planned for development but is potentially worthwhile
    - The issue is primarily a discussion board for designing the spec and debating if the feature is worthwhile
- Optimization (Bugfix)
    - A proposal/plan for improving the performance/etc of a small section of code
    - Larger rewrites are better categorized as a Feature, especially if they require architectural changes

## Organization

The repo consists of 3 main components - aoe4ai2 mod, aoe4ai library, and the watcher script - and a couple ancillary components (`modtest-framework`, aoe4-dump mod) that will likely be moved to separate repos in the future.

### Watcher launch script

A general-purpose "agent launcher" script that tails the game's log files to detect new game lobbies and launch isolated ai agent scripts for playing the game. The watcher currently relies on the `aoe4ai2` mod to determine which agents to launch, although we do plan to reduce this dependency to allow for alternative agent<->game communication channels. The watcher launch script is deliberately agent agnostic (the agent is passed in via config/cli arg), to allow for development of various agent harnesses. See [docs/interface.md](docs/interface.md) for more information on the public contract for an agent script to be launched from the watcher.

See [docs/codemap/aoe4ai/watcher.md](docs/codemap/aoe4ai/watcher.md) for documentation on the watcher

### `aoe4ai2` Mod

An AoE4 game mod that operates a dual-path communication channel that agents can connect to for interacting with a running AoE4 game. The mod exports a full game-state snapshot every tick, reporting the delta of what changed since the previous tick. The mod keeps track of visibility information for all active players for efficiency, relying on the agent library to filter the data before agent's can make decisions. The mod also provides a way for agents to send commands to the game via "scar command scripts", very small scar files written to the game's scratch directory.

Although I cannot guarantee performance and accuracy, the mod does seem to perform well enough in 1v1 games, even during late game periods.

See [docs/codemap/gamemod/aoe4ai2/](docs/codemap/gamemod/aoe4ai2/readme.md) for more documentation.

### `aoe4ai` Library

A helper library to simplify the communication between client agents and the watcher script. The library provides cli/config handling functions and an `IpcClient` for watcher<->agent communication, but the primary heft of the library is in the `GameShim` interfaces.

The `GameShim` (and related) interfaces provide a generic basis for writing agent harness agnostic of the communication channel, with the eye of enabling easy transitioning to more efficient approaches (compared to the [mod](#aoe4ai2-mod)). An initial implementation for the mod channel semantics is provided as a starting point. Logging of received tick snapshots and sent commands is automatically appended to agent-specific `.jsonl` files.

See [docs/codemap/aoe4ai/](docs/codemap/aoe4ai/readme.md) for documentation

### `modtest-framework`

This component attempts to provide an environment for running unit-/integration- tests of AoE4 game mods. For the most part, this framework just sets up enough fakes to mimic the scar environment that mod scripts run in. However, we do not currently guarantee correctness of simulation/etc. We plan to eventually move this to a separate repo once we can provide better guarantees.

See [docs/codemap/modtest-framework/](docs/codemap/modtest-framework/readme.md) for documentation
