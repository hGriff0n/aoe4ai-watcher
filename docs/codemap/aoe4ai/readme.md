# `aoe4ai` package

`src/aoe4ai/` is the `aoe4ai` package: the Watcher and the gameshim library an agent script uses. Its tests are in `tests/`. Setup is in [building.md](../../building.md#aoe4ai-package), running the tests in [testing.md](../../testing.md#package-tests). The contract an agent script relies on is [interface.md](../../interface.md); these docs cover internals.

| Module | Doc | Responsibility |
|---|---|---|
| `__main__.py` | This page | The Watcher's entry point, `python -m aoe4ai` |
| `config.py` | This page | Defaults the Watcher's options fall back to |
| `client.py` | [watcher.md](watcher.md#ipc) | `WatcherIpcClient`: the agent script's link to the Watcher, its arguments and the silence timeout |
| `watcher/` | [watcher.md](watcher.md) | The Watcher, the Game backend, `Session`, SessionState, the recorder's datastore and IPC |
| `gameshim/` | [gameshim.md](gameshim.md) | `TickProvider`, `CommandSender`, `Gameshim` and their recorder mod implementations |
| `observability/` | [observability.md](observability.md) | `ObservabilityManager`, `TraceWriter`, `Component` and its fingerprint, the version lock and its bump script |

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

The options and the config file are part of the contract, in [interface.md](../../interface.md#watcher-options). Their defaults are `config.py`'s: `DOCUMENTS_ROOT`, `DATA_DIR` (the main checkout's `data/`, found with `git rev-parse --git-common-dir`; this checkout's when git can't say) and `RING_SIZE`, which must match the recorder's `_RING_DEFAULT`. `__main__._load_config` turns the file into parser defaults, so flags win. A new path option takes `__main__._path` as its argparse `type`, which makes flags and file values resolve alike. The recorder settings are written by the Game backend ([watcher.md](watcher.md#recorder-settings)).
