# Agent wait

`gamemod/aoe4ai2/assets/scar/agent_wait.scar`, module `AoE4AIWait`, holds a game at its start until the harness's Agent for the local player is running, so no ticks pass undecided. It needs the [recorder](recorder.md)'s game folder (`AoE4AI_GetGameDir()`); with the recorder disabled there is no folder and no wait.

## Ready file

The Agent writes `agent_<n>.json` into its game folder once it knows its local player ([harness readme](../../harness/readme.md#agent)). `n` is the local player's position in `World_GetPlayerAt` order from 1, the same number as the log's `Player N` and the harness's `--local-player`. The mod counts the file as there when `Misc_ReadFile` returns a non-empty string; it never reads the contents.

## Sequence

1. **First tick after `Start`** (`AoE4AIWait_Check`). With the ready file there, the game runs on. Without it, a XAML message "Waiting for the agent" with a Continue button is added under the name `AoE4AIAgentWait`.
2. **Next tick** (`AoE4AIWait_Pause`). If the ready file appeared meanwhile, the message goes and the game runs on. Otherwise the current sim rate is saved (`Misc_GetSimRate`) and the game paused with `Misc_SetSimRate(0)`. The pause comes a tick after the message because a message added on the tick the game pauses doesn't load.
3. **Continue** (`AoE4AIWait_Continue`, the button's command). Removes the message and restores the saved rate. Pressed before step 2, it cancels the pause.

A paused game runs no rules, so the mod never notices the ready file once paused: only Continue ends the pause, whether or not an Agent has started.

## Open questions

- **Untested in game:** `Misc_ReadFile` on a missing file (the call is `pcall`ed and anything but a non-empty string counts as missing); `Misc_SetSimRate(0)` as a pause, and whether the log shows `SimulationController::Pause` for it, which would send the Agent `paused`; that the button's command fires at sim rate 0; that the mod's player number matches the log's `Player N`.
- **Reused folder.** After `last_game.txt` is deleted, a game folder can still hold an earlier game's `agent_<n>.json`, and the game then runs without waiting.
