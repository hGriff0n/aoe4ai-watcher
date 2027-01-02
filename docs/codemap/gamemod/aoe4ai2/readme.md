# `aoe4ai2`

The Game Mode mod that records Traces. Its project file and lobby options are in [../readme.md](../readme.md). Paths below are under `gamemod/aoe4ai2/assets/`.

| File | Role |
|---|---|
| `scar/winconditions/aoe4ai2.scar` | The wincondition the Content Editor builds. A stub: it imports `gamemodes/standard_mode.scar` so the mode plays as Standard, then `import`s `recorder.scar` and `agent_wait.scar` |
| `scar/winconditions/aoe4ai2.rdo` | Wincondition data, including the lobby options. The options copy Standard's keys, which `standard_mode.scar` reads without nil checks, plus the Agent Seats section; see [Lobby options](../readme.md#lobby-options) |
| `locdb/aoe4ai2_en.csv` | English strings referenced by `m_locStringKey` in the `.rdo` files (mod name, option names) |
| `scar/recorder.scar` | Writes the per-game state and event files. See [recorder.md](recorder.md) |
| `scar/civs/` | One civ plugin per race, plus `common.scar` for every race: what the recorder does for each civ; imported by `recorder.scar`. See [civ_plugins.md](civ_plugins.md) |
| `scar/commands.scar` | Runs the Agents' command scripts each tick; imported by `recorder.scar`. See [commands.md](commands.md) |
| `scar/script_helpers.scar` | What the command scripts share: checks, targets, costs and errors, and the version a script checks; imported by `commands.scar` and `recorder.scar`. See [script_helpers.md](script_helpers.md) |
| `scar/orders.scar` | Tells what units were told to do, what they do, what they were told before they went inside something, and a building's rally, and sends units let out to it; imported by `recorder.scar` and `script_helpers.scar`. See [orders.md](orders.md) |
| `scar/terrain.scar` | Writes the map's terrain to `terrain.json` once and keeps the ground each team has explored; imported by `recorder.scar`. See [terrain.md](terrain.md) |
| `scar/agent_wait.scar` | Pauses the game at its start until the Watcher has an Agent running for every agent seat, behind a message with a Continue button, and switches off the built-in AI on those seats. See [agent_wait.md](agent_wait.md) |

New scripts go next to `recorder.scar` and are `import`ed from the stub or from `recorder.scar`, so they are packaged like it is.

The per-race pages under [civs/](civs/readme.md) are written by the civ audit.
