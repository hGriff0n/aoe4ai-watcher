Each folder under `gamemod/` is one Content Editor mod project. All scripts are SCAR (Lua 5.3, no `io`/`os`/`require`). Building and reloading are in [building.md](../../building.md#mod).

## `aoe4ai2/`

The Game Mode mod that records Phase 1 Traces. The project file is `aoe4ai2/aoe4ai2.aoe4mod`; assets are under `aoe4ai2/assets/`:

| File | Role |
|---|---|
| `scar/winconditions/aoe4ai2.scar` | The wincondition the Content Editor builds. A stub: it imports `gamemodes/standard_mode.scar` so the mode plays as Standard, then `import`s `recorder.scar` and `agent_wait.scar` |
| `scar/winconditions/aoe4ai2.rdo` | Wincondition data, including the lobby options. The options copy Standard's keys, which `standard_mode.scar` reads without nil checks, plus the Agent Seats section; see below |
| `locdb/aoe4ai2_en.csv` | English strings referenced by `m_locStringKey` in the `.rdo` files (mod name, option names) |
| `scar/recorder.scar` | Writes the per-game state and event files. See [aoe4ai2/recorder.md](aoe4ai2/recorder.md) |
| `scar/civs/` | One civ plugin per race, plus `common.scar` for every race: what the recorder does for each civ; imported by `recorder.scar`. See [aoe4ai2/civ_plugins.md](aoe4ai2/civ_plugins.md) |
| `scar/commands.scar` | Runs the Agents' command scripts each tick; imported by `recorder.scar`. See [aoe4ai2/commands.md](aoe4ai2/commands.md) |
| `scar/agent_wait.scar` | Pauses the game at its start until the Watcher has an Agent running for every agent seat, behind a message with a Continue button. See [aoe4ai2/agent_wait.md](aoe4ai2/agent_wait.md) |

New scripts go next to `recorder.scar` and are `import`ed from the stub or from `recorder.scar`, so they are packaged like it is.

### Lobby options

`StandardMode_OnGameSetup` reads these through `Setup_GetWinConditionOptions`. Renaming or removing a key breaks Standard setup with a nil-index error; `section_debug_options` is the only section it checks for first, and it is left out here.

| Section | Option | Kind | Default |
|---|---|---|---|
| `section_starting_conditions` | `option_speed` | enum `option_speed_1x` / `_2x` / `_3x` | `option_speed_1x` |
| | `option_fow` | enum `option_fow_default` / `_explore` / `_reveal` | `option_fow_default` |
| | `option_score` | boolean | false |
| `section_inner_win_conditions` | `option_win_condition_conquest`, `_religious`, `_wonder` | boolean | true |
| | `option_win_condition_regicide` | boolean | false |
| `section_agent_seats` | `option_agent_seat_1` ... `_8` ("Agent plays Player N") | boolean | false |

`section_agent_seats` is the mod's own: it chooses which players get an Agent. [agent_wait.md](aoe4ai2/agent_wait.md) reads it through `Setup_GetWinConditionOptions`, and the Watcher reads the same keys from `DataCRCNNN.txt` ([gameshim.md](../aoe4ai/watcher.md#game-start)), so renaming a key needs both changed.

Only `option_speed_2x`/`_3x` and `option_fow_explore`/`_reveal` are read by name; the default items just need to be something else. A new option needs a loc string row in `aoe4ai2_en.csv` for its `m_locStringKey`, and object `Id`s that are unique in the file.

## `aoe4dump/`

A Game Mode mod that exports what the engine exposes about game data, for diffing against the DB after each patch, and records every `GE_*` event at every registration scope for the whole game. It is a copy of `aoe4ai2`'s project (same Standard lobby options and stub, its own mod GUID) whose stub loads `dump.scar` instead of `recorder.scar`. See [aoe4dump/dump.md](aoe4dump/dump.md).
