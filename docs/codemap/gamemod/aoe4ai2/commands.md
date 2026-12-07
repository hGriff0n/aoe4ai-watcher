# Command executor

`gamemod/aoe4ai2/assets/scar/commands.scar` runs the command scripts an Agent's `CommandScriptWriter` writes into the game folder, the mod side of the `CommandSender`. The Python side, which writes them, is in [gameshim.md](../../aoe4ai/gameshim.md#commandsender). `recorder.scar` imports it and calls `AoE4AICommands_RunNext` at the start of each tick.

## Scripts

A command script is `<game dir>/cmd_<seq>_<seat>.scar`, the game folder being the recorder's ([recorder.md](recorder.md#output-location)). The seat is the player's number in `World_GetPlayerAt` order, from 1: the agent seat that also names the Agent's ready file ([agent_wait.md](agent_wait.md)). `seq` counts from 0 per seat.

Each tick, before the poll, the executor looks for each player's next script, in `World_GetPlayerAt` order. It looks only for the next `seq`, so a script whose `seq` skips one is never run. A missing file reads as `""`, so an empty script is never run either. A found script is:

1. **Run** as a Lua chunk named after the file, `cmd_<seq>_<seat>`, with an environment of its own: `P` is the seat's player, other globals read through to `_G`, and the globals it sets stay in that environment, so a script can't leave state behind for the next.
2. **Deleted** with `Misc_RemoveFile`.
3. **Reported** in the tick's [`executed_script`](recorder.md#tick_nnnjson) by name, and the player's `seq` goes up by one.

So each player runs at most one script per tick, and a run script counts as executed even when it failed. `seq` lives in Lua state only and starts at 0 in every game.

## Errors

A script returns a list of strings, the commands that failed or were skipped. Each goes to the tick's [errors file](recorder.md#errors) as `cmd_<seq>_<seat>: <message>`. A script that fails to load or raises gives one such line for the whole script. An error in the executor itself goes to the same file without a prefix, and that tick runs no further scripts.
