# Agent wait

`gamemod/aoe4ai2/assets/scar/agent_wait.scar`, module `AoE4AIWait`, holds a game at its start until the Watcher has an Agent running for every agent seat, so no ticks pass undecided, and switches off the game's built-in AI on those seats. The wait needs the [recorder](recorder.md)'s game folder (`AoE4AI_GetGameDir()`); with the recorder disabled there is no folder and no wait, but the AI is still switched off.

## Agent seats

At `Start` the mod reads the lobby's Agent Seats section (`section_agent_seats`, [lobby options](../readme.md#lobby-options)) through `Setup_GetWinConditionOptions`. Seat `n` is player `n` in `World_GetPlayerAt` order from 1, the same number as the log's `Player N` and the Agent's `--seat`, and is an agent seat when `option_agent_seat_<n>` is on. Options past `World_GetPlayerCount()` are ignored, as the Watcher ignores them. With no agent seat the game runs without waiting (`[AOE4AI] no agent seats`).

## Built-in AI

At `Start`, before the game-folder check, each agent seat whose player `AI_IsAIPlayer` reports as an AI gets `AI_Enable(player, false)` (`[AOE4AI] AI disabled for player=<n>`), so that only the Agent gives orders there. In [live session 4](../../../research/command-probe/data/run_report.md#live-session-4-2026-12-25-ottoman-age-i-to-ii-against-an-easy-ai) the AI then gave no orders for the rest of the game, except that its scout walked on until tick 31, probably on an order from before `Start`. Commands sent as that player still worked. AI players on other seats and all humans are left alone.

This has to stay in `Start`, the last startup hook official `core.scar` calls. A cutscene (`nis.scar`) disables the AI players that are enabled and enables just those again when it ends, which would undo a switch-off made while it plays. An opening cutscene ends before `Start`, and a later one leaves an AI that is already off alone. `Start` comes about a second after `PreStart`, so the AI may give a few orders first.

## Ready files

Each Agent writes `agent_<seat>.json` into the game folder once it has caught up on the files already written, so the game runs on only from a tick the Agent decides ([interface.md](../../../interface.md#gameshim-aoe4aigameshimshim)). An Agent that is slow to start, or launched into a running game, therefore usually finds the game paused behind the message. The mod counts a file as there when `Misc_ReadFile` returns a non-empty string; it never reads the contents.

## Sequence

1. **First tick after `Start`** (`AoE4AIWait_Check`). With every seat's ready file there, the game runs on. Otherwise a XAML message "Waiting for the agent" with a Continue button is added under the name `AoE4AIAgentWait`; its text names the missing seats (`{missing}` in `_XAML`, filled in when the message is added and not updated after).
2. **Next tick** (`AoE4AIWait_Pause`). If every file appeared meanwhile, the message goes and the game runs on. Otherwise the current sim rate is saved (`Misc_GetSimRate`) and the game paused with `Misc_SetSimRate(0)`. The game logs no `SimulationController::Pause` for this pause, so the Agents get no `paused` message. The pause comes a tick after the message because a message added on the tick the game pauses doesn't load.
3. **Continue** (`AoE4AIWait_Continue`, the button's command). Checks every seat's file. With one missing, nothing changes: the message stays and the game stays paused (`[AOE4AI] continue ignored; no agent for players=<seats>`). With all there, the message goes and the saved rate is restored; pressed before step 2, it cancels the pause.

A paused game runs no rules, so the files are checked only when Continue is pressed. A seat whose Agent never starts (no Watcher running, or the Watcher launched none for the game, [watcher.md](../../aoe4ai/watcher.md#game-start)) keeps the game paused until the human leaves it.

## Open questions

- **Reused folder.** After `last_game.txt` is deleted, a game folder can still hold an earlier game's `agent_<n>.json`, and the game then runs without waiting for that seat.
