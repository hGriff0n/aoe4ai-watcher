Carried over from aoe4-ai's `docs/plans/harness/shim.md`, with the Multi-agent isolation section of its `docs/plans/harness.md`. The code it plans is in [codemap/aoe4ai/](../codemap/aoe4ai/readme.md).

The "game shim" is the harness's boundary with the running game. Everything the Agent knows about a game comes in through it, and every command the Agent issues goes out through it. Nothing above the shim knows whether the game state came from files, shared memory or an API, or whether the Backend is the real game or the Simulator. Keeping that boundary narrow means the rest of the harness can be built and tested against recorded games while the channels themselves are still changing.

The shim is also where the harness splits into two programs. A long-running Watcher follows the game itself through AoE4's own logs, and a per-game Agent plays one game. The Watcher sees the session from outside any single game (game starts, pauses, kills, game over); the Agent sees one game from the inside through the recorder mod. Both sides are documented in the [game shim codemap](../codemap/aoe4ai/readme.md).

### Design

- **Watcher**: One per machine. Tails `warnings.log` (plus `DataCRCNNN.txt`) to detect each new game and launches a detached Agent for it during loading, so the Agent is set up before the first tick
    - Relays game-level signals the recorder can't see or that are cheaper to read from the logs: lobby SessionState, pause and resume, player kills, game over
    - Owns the Agents' lifetimes: an Agent that exits mid-game is a player disconnecting
    - Long term this is the natural home for cross-game services, such as the meta-knowledge database, served to Agents over IPC or a local API
- **Agent**: One per game, isolated from other games. Starts from the launch SessionState and reads game state through a State channel
- **SessionState**: What the native logs say about a game that the Agent uses (players, map, game speed, win conditions). Each key is a named argument and can also arrive later over IPC, since some are only logged after the Agent has started
- **State channel**: An interface delivering the recorder's lobby, initial state and ticks in order. The first implementation watches the recorder's files; shared memory or an API can replace it without touching the driver
    - Ticks are identified by the number inside them, never by file name, so the recorder is free to reuse files (a ring) to save disk space
    - A tick that lands late is reconciled into the Snapshot instead of holding back newer ticks
- **Command channel**: How commands reach the game. The first implementation writes each batch of commands as a SCAR script that the mod runs on its next tick ([game shim codemap](../codemap/aoe4ai/gameshim.md#commandsender)); human-style input could sit behind the same interface (see the open questions in aoe4-ai's `docs/plans/PLAN.md`)

### Ideas

- **Visibility in the API**: The recorder currently filters what the local player can't see. If the mod instead exports the full state with a seen-by field per team, the State channel becomes the place that enforces each Agent's view. This is what Agent-vs-Agent games on one machine need (see [Multi-agent isolation](#multi-agent-isolation))
- **Game memory**: Reading game memory directly is the fallback if file export becomes the bottleneck. It would sit behind the same State channel interface
- **Replay files**: `.rec` files are a command stream. A shim that reads them could feed recorded games through the same Agent for reviews and evals
- **Simulator Backend**: The Simulator implements the same State and Command channels, so an Agent can play there unchanged and much faster than real time
- **Log signals**: `warnings.log` carries more than the shim uses today (age-up start and finish, AI types). Each is a candidate SessionState key or signal once an Agent has a use for it

### Multi-agent isolation

The current design is developed under the assumption that only one agent runs per game. This has enabled us to put all visibility filtering on the mod side, which provides an extremely strong guarantee that the agent is not using non-visible information. However, running the same mod and filtering for multiple agents is extremely non-performant as we end up duplicating a lot of work.

Probably the better solution in this situation is to just export everything (or read shared memory) and ensure that the individual agents only access game state through an API/pattern that applies similar visibility restrictions. This is a little more fragile so we have to make sure the agent does not try to crack the boundary (and that the implementation is accurate). This could be either an in-memory api server or utilizing the processor system to create split reports.

The filtered game log trial ([gameshim.md](../codemap/aoe4ai/gameshim.md#filtered-game-log)) shows the cost: to send an item whole at the seat's first sight, each Agent folds every item's full state from the same tick files. One shared reader per game (the `game.py` idea in [todo.md](todo.md)) would fold once and push each Agent its seat-filtered updates.
