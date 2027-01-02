# Command executor

`gamemod/aoe4ai2/assets/scar/commands.scar` runs the command scripts an Agent's `CommandScriptWriter` writes into the game folder, the mod side of the `CommandSender`. The Python side, which writes them, is in [gameshim.md](../../aoe4ai/gameshim.md#commandsender). `recorder.scar` imports it and calls `AoE4AICommands_RunNext` every 0.125 s from its `AoE4AI_Step` rule, unless the `process_command_scripts` [setting](recorder.md#settings) is `false`; `AoE4AI_OnGameOver` runs one last step and removes the rule. The step runs the scripts, then writes the tick (when `enable_tick_export` is on), so a tick reports the scripts run in that same 0.125 s, with their errors. Keep the two in one rule: as separate rules on the same interval, their order would be the engine's, and a script could be reported a tick late.

## Scripts

A command script is `<game dir>/cmd_<seq>_<seat>.scar`, the game folder being the recorder's ([recorder.md](recorder.md#output-location)). The [seat](#seats) also names the Agent's ready file ([agent_wait.md](agent_wait.md)). `seq` counts from 0 per seat.

Each run, the executor looks for each player's next script, in seat order. It looks only for the next `seq`, so a script whose `seq` skips one is never run. A missing file reads as `""`, so an empty script is never run either. A found script is:

1. **Run** after `AoE4AIScript_Start` has given the [script helpers](script_helpers.md) a new state, as a Lua chunk named after the file, `cmd_<seq>_<seat>`, with an environment of its own: `P` is the seat's player, other globals read through to `_G`, and the globals it sets stay in that environment, so a script can't leave state behind for the next. `AoE4AIScript_Finish` then destroys the script's groups, also when it broke off. What must outlive a script goes through a global function, as in [Reporting orders](#reporting-orders).
2. **Deleted** with `Misc_RemoveFile`.
3. **Reported** in the tick's [`executed_script`](recorder.md#tick_nnnjson) by name, and the player's `seq` goes up by one. With `enable_tick_export` off nothing is reported, so the `CommandScriptWriter` never learns which scripts ran.

So each player runs at most one script per tick, and a run script counts as executed even when it failed. `seq` lives in Lua state only and starts at 0 in every game.

## Seats

`AoE4AI_Seats()` gives every player with its seat, as a list of `{seat, player}` in seat order. A seat is the player's lobby slot, from 1 at the top (`Player_GetSlotIndex`); an empty slot has no entry. `World_GetPlayerAt`'s order is no substitute: it goes by the player IDs, which are random each match. The command scripts, the [agent wait](agent_wait.md#agent-seats) and [`lobby.json`](recorder.md#lobbyjson) all use this one lookup, or an Agent would see one player's view and command another.

## Reporting orders

The recorder can't read a rally's target, and no event tells of a script's order, so a script reports these through global functions of `orders.scar`:

| Function | Meaning |
|---|---|
| `AoE4AI_NoteRally(buildings, target)` | Call it right after sending the egroup's buildings a rally. `target` is a position, a squad, an entity, or a group, which stands for its first member. Without it the building's [`rally`](orders.md#rally-points) misses the target |
| `AoE4AI_NoteUngarrison(units, from)` | Call it before letting the sgroup's units out of building `from`: they then [follow its rally](orders.md#units-let-out). Returns the position to let them out toward: the rally, or the building without one. Without `from` they follow no rally: call it so before sending them back to work, which makes their order from [before they went in](orders.md#before-a-garrison) theirs again |

## Errors

A script's errors are, in this order, those the [script helpers](script_helpers.md#checks-and-errors) noted, then the strings of the list it returns, if any, or the error that ended it. Each goes to the tick's [errors file](recorder.md#errors) as `cmd_<seq>_<seat>: <message>`. The [visibility filter](../../../interface.md#visibility-filter) goes by that start, so change both together. A script that fails to load gives one such line. An error in the executor itself goes to the same file without a prefix, and that run starts no further scripts. The lines wait for the next tick, so they go to the errors file of the tick that reports the script. With `enable_tick_export` off there is no errors file: each line goes to the scarlog as `[AOE4AI] command error <line>`.
