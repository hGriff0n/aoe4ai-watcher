# `aoe4ai` package

`src/aoe4ai/` is the `aoe4ai` package: the Watcher and the gameshim library an agent script uses. Its tests are in `tests/`. Setup is in [building.md](../../building.md#aoe4ai-package), running the tests in [testing.md](../../testing.md#package-tests). The contract an agent script relies on is [interface.md](../../interface.md); these docs cover internals.

| Module | Doc | Responsibility |
|---|---|---|
| `__main__.py` | This page | The Watcher's entry point, `python -m aoe4ai` |
| `config.py` | This page | Defaults the Watcher's options fall back to |
| `client.py` | [watcher.md](watcher.md#ipc) | `WatcherIpcClient`: the agent script's link to the Watcher, its arguments and the silence timeout |
| `watcher/` | [watcher.md](watcher.md) | The Watcher, the Game backend, `Session`, SessionState, the recorder's datastore and IPC |
| `gameshim/` | [gameshim.md](gameshim.md) | `TickProvider`, `CommandSender`, `Gameshim` and their recorder mod implementations, and the trace writer |

## Two programs

| Program | Script | Lifetime | Job |
|---|---|---|---|
| Watcher | `python -m aoe4ai` | One per machine, long-running | Follows the game's log, launches an Agent for each Agent seat of each new game, plus a null agent that logs the whole game, and relays game-level signals (pause, player killed, game over) to them. See [watcher.md](watcher.md) |
| Agent | `--agent-script` | One per Agent seat of a game, plus the null agent | Another repo's script on this library: reads the game through a `TickProvider`, sends its seat's commands through a `CommandSender` and talks to the Watcher through `WatcherIpcClient`. Launched by the Watcher, never by hand; a game already running when the Watcher starts gets its Agents too |

```
AoE4 ──writes──▶ LogFiles/AoE4_<session>/warnings.*.txt, DataCRCNNN.txt   (native logs)
     ──writes──▶ Scratch/aoe4ai/game_NNNN/*.json          (recorder)

Watcher ◀── tails native logs
   │  launch (uv run <agent script>, one arg per SessionState key)
   ▼
Agent ◀──IPC──▶ Watcher        (session_state, paused/resumed, player_killed, game_over)
   │
   ├── TickFileReader watches the game folder ──▶ TickSnapshots ──▶ the agent's callbacks
   └── CommandScriptWriter writes cmd_<seq>_<seat>.scar ──▶ mod runs it next tick
```

## Watcher options

| Option | Default | Meaning |
|---|---|---|
| `--config` | None | A YAML file of option values keyed by option name (`agent_script` or `agent-script`), parsed with each option's own type. Flags win over it, its relative paths are from the file's folder, and an unknown key or bad value stops the Watcher with an error. Its `agent` mapping is the agent script's own section: the Watcher skips it and passes the file's absolute path to every agent as `--config-file`. The values the Watcher passes its agents are the ones it runs with, from a flag, the file or a default |
| `--agent-script` | Required, as a flag or in `--config` | The agent script launched per Agent seat, run with `uv run` in its own project ([interface.md](../../interface.md#agent-script-contract)) |
| `--documents-root` | `config.DOCUMENTS_ROOT`, `~/Documents/My Games/Age of Empires IV` | The game's Documents folder. Set it when Documents is redirected. `LogFiles/` and the recorder's `Scratch/aoe4ai/` are found under it |
| `--data-dir` | `config.DATA_DIR`, the main checkout's `data/` (gitignored), also from a git worktree (`git rev-parse --git-common-dir`; this checkout's when git can't say) | Where the Watcher writes its output. Each Agent's trace folder, `<game>/<agent id>/`, goes under its `runs/`, `<game>` being a `YYYY-MM-DD/HH-MM-SS` folder named after its start time ([watcher.md](watcher.md#agent-processes)) |
| `--observer-mode` | Off | Launches every seated agent with `--agent-mode send_disabled`, so it runs and traces the commands it would send without sending them: for games a human plays ([interface.md](../../interface.md#arguments)) |
| `--disable-command-send` | Off | Launches every agent with `disable_command_send` set in its SessionState, so it traces its batches instead of sending them; for when the mod won't run command scripts ([interface.md](../../interface.md#arguments)) |
| `--ring-size` | `config.RING_SIZE`, 256 | Tick files in the recorder's ring, written to its datastore on startup and so used from the next game ([watcher.md](watcher.md#recorder-settings)). 0 is no ring: every tick keeps its own file. Below 0 is refused |
| `--disable-tick-export` | Off | Writes `enable_tick_export = false` to the recorder's datastore on startup, so from the next game it writes no tick files ([recorder.md](../gamemod/aoe4ai2/recorder.md#settings)). Without it the Watcher writes `true` |
| `--disable-command-scripts` | Off | Writes `process_command_scripts = false` to the recorder's datastore on startup, so from the next game it runs no command scripts ([recorder.md](../gamemod/aoe4ai2/recorder.md#settings)). Without it the Watcher writes `true`. Implies `--disable-command-send`, so the agents trace their batches instead of writing scripts that won't run |
