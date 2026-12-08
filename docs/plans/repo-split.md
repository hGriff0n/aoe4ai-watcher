# Repo split: game interface repo

> **Status: implemented through Phase 3; superseded as a spec.** [interface.md](../interface.md) is the contract as built. Since this plan was written, Facts were renamed SessionState (`facts` message → `session_state`, `add_fact_arguments` → `add_session_state_args`, `on_facts` → `on_session_state`), `--runs-dir` became `--data-dir`, and `--agent-python` gave way to `uv run`. Phases 4–5 are tracked in [repo-split-execution.md](repo-split-execution.md).

Split the in-game mod and the Watcher out of `aoe4-ai` into a new repo (working name `aoe4ai-watcher`). The new repo is how a program sees and drives a running AoE4 game: the recorder mod, a library for agent scripts to read the files it writes and send it commands, and the Watcher that follows the game's logs and manages launching agent processes per game. This repo keeps the agent script and pulls the new repo in as a git submodule under `submodules/aoe4ai-watcher/`, which `harness/` depends on.

Motivation: the interface is useful to any AoE4 agent, not just this one (see the headless game API thread linked from aoe4-ai's `docs/plans/PLAN.md`).

## Boundary

The new repo performs the following primary purposes:

1. Provide a session-aware watcher script to launch game agents based on observed AoE4 logs.
2. Provide a generic "gameshim" library that an AI agent script uses to receive game state updates and send commands to the running game.
3. Define the interface for AI agent scripts so that they can be launched and managed by the watcher.
4. Provide an aoe4 gamemod capable of exporting per-tick snapshots, running commands from external files, and holding the game until every agent is ready.
5. Provide a file-based gameshim implementation to interact with the aoe4 gamemod.

The new repo also carries over some support work that is not strictly necessary for the primary purpose, notably the `aoe4dump` gamemod and the `modtest-framework`. The latter is planned to be split out into a separate repo in the future as it aims to be a general-purpose unit-/integration-testing framework for aoe4 mod development.

The existing repo will be rewritten to lose the moved items, focusing on the development of the agent script that the watcher runs. The existing repo will keep a local watcher "shim" (launcher) to provide configuration data defaults for the watcher and agent script. The agent script will largely use the new repo's "gameshim" library to provide the raw data which it translates into its internal game state model (Snapshot, game state, commands). The use of the library means that it would become largely trivial to swap out the file-based read/write behavior in the future if better implementations are found.

## What moves

Everything the moved code needs moves with it. Anything this repo also uses is copied instead of moved, except the Python package, which this repo references as a dependency through the submodule. The moved gameshim code may be rewritten to fit the intended library/api interfaces described below (see [library](#aoe4ai-library) and [script](#watcher-launch-script)).

| Moves to the new repo | From |
|---|---|
| Recorder mod | `gamemod/aoe4ai2/` (recorder, `commands.scar`, `agent_wait.scar`, Agent Seats lobby options) |
| Tick schema | `docs/schemas/tick.schema.json` |
| State channel | `harness/harness/gameshim/channel.py`, `file_channel.py` |
| Command channel | `harness/harness/gameshim/commands.py`, `command_scripts.py`, the `Aoe4Command` types |
| Traces | `harness/harness/gameshim/trace.py` (`TraceWriter`) |
| Watcher | `harness/harness/gameshim/watcher.py`, `session.py`, `facts.py`, `datastore.py`, `harness/harness.py`, `config.DOCUMENTS_ROOT`, `config.RING_SIZE` |
| IPC, both sides | `harness/harness/gameshim/ipc.py`, `ipc_server.py`, `ipc_client.py` |
| Agent lifecycle | The ready file, fast-forward and silence handling now in `harness/harness/agent.py` (`Silence`, `_write_ready`, `_on_caught_up`, the IPC handlers), rewritten as library code |
| Mod test runner | `modtest-framework/`, until it gets its own repo |
| Tests | `harness/tests/gameshim/` except `test_snapshot.py` (incl. `fixtures/cmd_0_1.scar`, shared with `modtest-framework/tests/test_command_scripts.py`); `modtest-framework/tests/` |
| Docs | `docs/codemap/gamemod/aoe4ai2/` (`recorder.md`, `commands.md`, `agent_wait.md`), the Watcher, IPC, State channel, Command channel and Traces sections of `docs/codemap/harness/gameshim.md`, `docs/codemap/modtest-framework/` |
| Mod build tooling | `.agents/skills/aoe4mod-build/` |
| Engine data dump mod | `gamemod/aoe4dump/`, `docs/codemap/gamemod/aoe4dump/`: it writes the data behind `modtest/data/environment.json.gz`, which `modtest/dump.py` reads |
| Dump output | `docs/research/globals`, `dump.py`'s default input |
| aoe4-mcp index | `scripts/fetch-aoe4-db.sh`, `scripts/fetchaoedb.ps1` (copied), and the `aoe4-db` release asset, re-uploaded as a release of the new repo |

| Stays | |
|---|---|
| Agent | `harness/aoe4_agent.py`, `harness/harness/agent.py` (minus the lifecycle above) and the rest of the harness |
| Snapshot fold | `harness/harness/gameshim/snapshot.py`, `harness/tests/gameshim/test_snapshot.py` |
| Aoe4 tooling | `aoe4-mcp.toml`, `.mcp.json` entries the mod work uses (copied) |
| aoe4-mcp index | `scripts/fetch-aoe4-db.sh`, `scripts/fetchaoedb.ps1`. Uses the `aoe4-db` release asset from the new repo |
| Trace tooling | `civ_audit.py` and other readers of `<runs dir>/<date>/<time>/agent_<seat>/` |

History carries over with `git filter-repo`, keeping the paths above in a fresh clone.

## New repo layout

One uv project, one package (working name `aoe4ai`), with the Mod test runner as a second uv project beside it as it is today:

```
gamemod/aoe4ai2/           recorder mod
gamemod/aoe4dump/          engine data dump mod
schemas/tick.schema.json
scripts/                   aoe4-mcp index fetch
src/aoe4ai/gameshim/       TickProvider, CommandSender, Gameshim and their implementations
src/aoe4ai/watcher/        Watcher, Session, Facts, IPC server, GameBackend
src/aoe4ai/client.py       WatcherIpcClient
src/aoe4ai/__main__.py     the Watcher entry point (today's harness.py)
docs/interface.md          the public interface: library API, agent script contract, IPC messages
docs/                      internals: codemap for the mod, watcher and library
tests/
modtest-framework/         modtest package for gamemod tests
```

`docs/interface.md` is the one file the agent repo's sessions read. Everything else under `docs/` is for work on the new repo itself.

### AoE4Ai Library

Terms: a **seat** is the player an agent plays, by the log's `Player N` number (the mod's `World_GetPlayerAt` order). An agent's id is `agent_<seat>`.

- `TickProvider` interface which defines an event source for client users to register handlers for
    - Defines a `TickSnapshot` dataclass which mirrors the `tick` and `lobby` schemas exported by the gamemod
        - However, a `TickSnapshot` is always filtered to what the agent's seat knows (while the schema is for full game state exporting for multiple players)
        - Which is to say, the schema may be simplified a bit to remove stuff like per-player visibility/currency tracking, etc.
            - Although the schema does need to provide some per-player information since it also has to cover the `lobby` schema
        - Carries `late` (a higher tick number was already delivered) and `fast_forwarding` (see below), as today's `Record` does
        - Ticks are identified by their `tick` field, never the file name
    - Provides a single `on_new_tick` method which registers a callback taking a single `TickSnapshot` as argument
        - The callback is called for the `lobby.json` file and for every subsequent tick file, each tick once
    - Provides an `on_caught_up` method which registers a callback called once, after every snapshot already written when the provider started is delivered
        - Those snapshots carry `fast_forwarding=True`: history from a game that ran before its agent was up (harness started late, agent slow to start). The agent folds them but doesn't decide on them, and they don't start its silence timer
    - Appends each lobby and tick to the agent's `gamestate.jsonl` trace file independently of any registered callbacks
        - MUST not write to the same trace file as the `CommandSender` to avoid race conditions
        - Currently done pre-visibility filtering as we are only running one agent games currently
- `TickFileReader` implementation of `TickProvider` that provides new tick snapshots by watching the game's scratch directory (today's `FileStateChannel`)
    - Constructor takes in the game's scratch directory as an argument
    - Waits out the mod's `{}` placeholder `lobby.json`; an `errors_lobby.json` replaces the lobby
    - A partly written file is read again on its next event
    - Also has a `fast_forwarding` property, true until the files present at its first poll are delivered
- `CommandSender` interface which defines an API for sending commands to the game
    - Relies on a `Aoe4Command` python dataclass to constrain allowable commands
        - Clients construct a child type of `Aoe4Command` based on their intended action and the implementation is responsible for deterministically sending it to the game
        - Convertible to dict (`to_dict`: class name as `type`, then its fields) so that commands can be easily written to json traces
        - `Move` is the only command until the command probe (#23) lands
    - Integrates with python's `with` keyword to provide scoped sending like below. A block that is empty or raises sends nothing.
        ```
        with sender.new_batch() as cmds:
            cmds.add(f1)
            cmds.add(f2)
        ```
    - Appends each closed batch to the agent's `commands.jsonl` trace file independently of executing the batch
        - Each line is a json dict with `{"tick": <tick>, "file": <name sent under, or null>, "send_disabled": <bool>, "commands": [...]}`
        - MUST not write to the same trace file as the `TickProvider` to avoid race conditions
    - `disable_command_send` property (constructor argument, settable at any time): while true, a closed batch is traced with `"send_disabled": true` and `"file": null` and never reaches the game
        - For games where a human plays the seat and the agent only writes down what it would do in the same situation: it runs its full loop, and its traces (harness-internal reasoning and the commands it would have sent) can be packaged for eval without it touching the game
        - Lives on the base class, so every implementation gets it; `_send` is never called while it is set
- `CommandScriptWriter` implementation of `CommandSender` that writes sequential agent command scripts to the game's scratch directory
    - Constructor takes in the game's scratch directory and the agent's seat as arguments
    - Deterministic translation of `Aoe4Command` child types into a hardcoded scar script that the mod will directly execute
        - The script looks up a handle for every squad/entity id it uses first; a command whose id is gone is skipped and reported as `skipped #<i> <Type>: no squad <id>`
        - Each command runs in its own `pcall`; errors land in the tick's `errors_NNNNNN.json`
    - Always writes files as `cmd_<seq>_<seat>.scar` to the game's scratch dir, through a `.tmp` file and a rename, updating the `seq` only after a successful write
    - The mod runs at most one script per seat per tick, with `P` set to the seat's player, deletes it, and lists it in the tick's `executed_script` array
    - `confirm(executed_script)` deletes this seat's scripts up to the highest seq reported, as a fallback to the mod's own delete
- `Gameshim` interface type that is a combination of `TickProvider` and `CommandSender` interfaces (ie. can be used in any location a function expects a `TickProvider` or a `CommandSender`)
    - Writes every trace file to the agent's own trace folder, `--trace-dir`, which the watcher creates per agent (`<runs-dir>/<date>/<time>/agent_<seat>/`)
    - `ready()`: tells the game this agent is ready to decide from the next tick. The game holds until every agent seat is ready
        - The agent calls it, normally from its `on_caught_up` callback; an agent that needs more setup calls it later
        - Calling it again is a no-op
- `CombinationGameShim` implementation of `Gameshim`
    - Constructor takes a single `TickProvider` instance and a single `CommandSender` instance
        - `TickProvider` methods forward to the `TickProvider` instance, vice versa for `CommandSender`
        - `ready()` is a no-op unless a ready callable is given
    - Basically exists to allow for a `TickFileReader` to be used in conjunction with a (hypothetical) `ComputerUserCommandSender`
- `FileBasedGameShim` implementation of `Gameshim` based around interacting with the current AoE4Ai2 gamemod
    - Basically a wrapper of `CombinationGameShim(TickFileReader, CommandScriptWriter)` with some common setup
        - Constructed for a specific game dir (`--game-dir`, which the watcher creates before launch) and seat
        - Passes each tick's `executed_script` to `CommandScriptWriter.confirm` before the tick reaches the agent's callbacks
        - `ready()` writes `agent_<seat>.json` (`{"agent": <agent_id>}`) to the game dir, which `agent_wait.scar` waits for
    - Uses `<game dir>/agent_<seat>/` as the trace folder if `--trace-dir` is not provided
- `WatcherIpcClient` class responsible for communicating with the launching watcher script via IPC channel (today's `AgentClient`)
    - Connects to `--ipc` and sends `hello` on every connect; reconnects when the connection drops
    - Watcher may provide additional arguments post-agent launch so the class should be able to update facts
        - Owns the "facts" handling: `add_fact_arguments(parser)` for the agent's CLI, `facts` merged from the CLI and every later `facts` message, and `on_facts` for changes
    - Provides `on_<event>` registration functions for other modules to register callbacks for specific watcher communications (`on_paused`, `on_resumed`, `on_player_killed`, `on_game_over`)
    - Provides `send_game_over(reason)`, which waits out a reconnect before giving up
    - Owns the silence timeout: unpaused wall-clock time since the last live tick; on expiry it sends `game_over` `silence` and fires `on_game_over`

### Watcher Launch Script

```
python -m aoe4ai --agent-script <path> [--agent-python <path>] [--post-game-script <path>] [--documents-root ...] [--runs-dir ...] [--ring-size N]
```

- Every option can also come from a config file (`--config <path>`); flags win over the file

#### Game backend

The watcher itself does as little as possible that requires the gamemod and file-based communication, so it can be swapped out for other approaches in the future (hence the library interfaces). What the watcher does need from the gamemod sits behind one `GameBackend` interface, with `RecorderModBackend` its only implementation:

| `GameBackend` | `RecorderModBackend` today |
|---|---|
| `setup()`, once at watcher start | Writes `--ring-size` to the recorder's datastore in each profile |
| `seats(game)`: the seats that get an agent | The lobby's Agent Seats options (`option_agent_seat_N`) from the session's `DataCRC*.txt`, up to the game's player count |
| `agent_args(game)`: extra arguments for each agent of the game | Claims the game folder (`last_game.txt`) and passes `--game-dir` |

Everything else, the log tailing, `Session`, Facts, IPC and the agent processes, works from AoE4's own logs and doesn't change with the backend. `--trace-dir` defaulting into the game dir and `--game-dir` itself only exist for `RecorderModBackend` agents.

#### Agent script contract

- Requires clients to specify an `agent_script` python script through either command line arg or via config file
    - The watcher runs it with `--agent-python` (default: the watcher's own Python, `sys.executable`) and `-u`, hidden (`CREATE_NO_WINDOW`), stdout/stderr to `<trace-dir>/agent.log`, whenever it needs to spawn a new agent for a game
        - `--agent-python` lets the watcher run an agent script from another uv project, with that project's venv
    - It launches one agent per seat on `GAME -- Starting mission`. The seats aren't known before then, so agents can't launch at the `MapGen` block
        - Started mid-game, the watcher replays the running session's log and launches the last game's agents if that game has started and hasn't ended
    - Agent script must accept the following command line interface
        - `--ipc` the `host:port` that the watcher created the ipc channel on
            - This is primarily a communication channel for agent management, game signals, etc.
            - Also used as a channel for providing arguments post-agent launch (see "facts")
        - `--started-at` the ISO timestamp of the game's first `MapGen` line (aka when the game started); also the game's id in IPC
        - `--agent-id` the agent's id (`agent_<seat>`)
        - `--seat` the player number the agent plays
        - `--trace-dir` the agent's own trace folder, `<runs-dir>/<date>/<time>/agent_<seat>/` (optional if using the `FileBasedGameShim`)
        - backend arguments (`RecorderModBackend`: `--game-dir`, the game's folder under the recorder's `Scratch/aoe4ai/`, created before launch)
        - "facts" group (all flags here can also be provided through the ipc channel, keyed by dest name, parsed by the same argparse types)
            - `--player` (repeated, JSON `{"id", "name", "civ", "team"}`)
            - `--local-player` the `--player` id of the human at this machine, when the log names them
            - `--map-layout`, `--map-biome`, `--map-size`
            - `--game-speed`, `--win-conditions`, `--fog-of-war`
        - These are today's `aoe4_agent.py` arguments, unchanged, so the new watcher launches today's agent as is
        - Unknown arguments are an error, so an agent script built against an older contract fails loudly
    - The watcher relies on the agent script to gracefully shut down when it gets `game_over`
        - Also expects agents to proactively inform it when they exit, in case that is before the game finishes; an agent that exits without saying so is logged as `agent_exit`
- The watcher may support a `post_game_script` python script that it runs after all agents of a game exit
    - The watcher provides the game's scratch directory and the game's trace folder, and the script can be used for post-game cleanup/etc
    - Generally will be used for packaging agent traces in preparation of eval
- The watcher manages a collection of game sessions
    - Each session consists of 1 or more ai agents and ends when all agents have exited
    - Only one game runs at a time; a new game sends `game_over` `superseded` to every agent still playing
    - The watcher sets up one IPC listener for every agent
        - Each agent has its own connection and queue; messages for a disconnected agent are queued and sent after its next `hello`
        - A game-level message goes to every agent of the game; a message for one agent goes only on that agent's connection, so no message carries an `agent_id`
        - Messages are JSON objects `{"type": ..., ...}`; an unknown type is logged and ignored
    - Watcher->Agent communication list
        - `facts` `{<fact dest name>: value, ...}`: Facts learned after launch. Nothing sends it today (every Fact is known by `Starting mission`), but agents accept it
        - `paused` / `resumed` `{at}`: `SimulationController::Pause 1/0`. The mod's own wait (`Misc_SetSimRate(0)`) logs no pause, so it sends neither
        - `player_killed` `{at, player, game_tick, reason}`
        - `game_over` `{at, reason}`: `match_end` (with `winners`, `losers`), `shutdown` (game closed or a new client session), `superseded` (a newer game started)
    - Agent->Watcher communication list
        - `hello` `{game, agent}` on every connect: `game` is `--started-at`, `agent` is `--agent-id`. A hello for an unknown agent is refused
        - `game_over` `{at, reason}` when the agent stops on its own (`silence`, or any reason the agent script picks)

## This repo after the split

- The new repo is a git submodule at `submodules/aoe4ai-watcher/`, pinned to a commit. `harness/pyproject.toml` depends on it through `[tool.uv.sources] aoe4ai = { path = "../submodules/aoe4ai-watcher", editable = true }`.
    - Clones need `git submodule update --init`; `docs/setup.md` and the SessionStart hook say so
    - Changing both repos at once: commit in the submodule, push it, then commit the new pointer here
- `harness/harness.py` becomes a small launcher that runs the watcher script with this repo's `aoe4_agent.py` as its `agent_script`
    - Probably worth creating a `harness/config.yaml` file (and a secrets setup so I don't accidentally commit api keys)
- `agent.py` is rewritten to use the new `FileBasedGameShim` and `WatcherIpcClient` to feed each snapshot to `Snapshot.fold` which is the proto-layer to merge the new tick information with the agent's local state model. It calls `ready()` on caught-up and decides only on snapshots that aren't fast-forwarding
- Documentation updated to reference the new package as a dependency
    - Old docs for the implementation of the new package are dropped
    - `AGENTS.md` and `docs/readme.md` route questions about the game, the watcher, the gameshim library and the agent script contract to `submodules/aoe4ai-watcher/docs/interface.md`. That file is the only one in the submodule an agent here reads by default
    - Updates to debugging documentation to help with root-sourcing bugs/errors as potentially from the watcher, library, and gamemod
        - The gamemod in particular is a likely source for missing/delayed/incorrect information, especially if it is present in the `gamestate.jsonl`
        - When evidence points into the submodule (its traces disagree with the game, a library call breaks its documented interface, the mod's `errors_*.json`), the session doesn't read or fix the submodule's code. It writes down the evidence and asks for a separate investigation session in the `aoe4ai-watcher` repo, then carries on with a workaround or stops
    - Text for `AGENTS.md`:
        > `submodules/aoe4ai-watcher/` is the game interface: the recorder mod, the watcher that launches the agent, and the gameshim library the agent uses. Read its `docs/interface.md` for how any of them behave. Don't read or change anything else in the submodule. If a bug looks like it comes from there, stop and report the evidence so an investigation session can be opened in that repo.

## Order

[repo-split-execution.md](repo-split-execution.md) has the steps. The new repo is built and verified first, against this repo's agent as it is today; this repo changes only after that.

## Open questions

- **Names.** Repo and package names above are placeholders.
- **Mod install path.** The mod's in-game import path follows the checkout. With the mod inside a submodule, which checkout does the Content Editor build from: the submodule here, or a separate clone of the new repo?
