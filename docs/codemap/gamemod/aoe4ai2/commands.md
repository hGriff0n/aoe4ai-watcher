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

The recorder can't read a script's queued orders or its rallies' targets, and no event tells of any script order, so a script reports them through these global functions of `orders.scar`. Without a report the unit's `pending_orders` and the rally's `target` miss the order. What becomes of one is in [orders.md](orders.md#pending-orders).

| Function | Meaning |
|---|---|
| `AoE4AI_NoteOrder(holders, type, target, queued, may_drop)` | Call it right after sending an order. `holders` is the sgroup that got it, or the egroup of buildings for a `"rally"`, which is never queued. `type` is `"rally"` or one of `$defs/pendingOrder` in `schemas/tick.schema.json`. `queued` is what the order was sent with. `may_drop` is set for an order that isn't sent but [held](orders.md#orders-behind-a-garrison), and left out otherwise. A target that is gone reports nothing |
| `AoE4AI_SetUnitOrders(buildings, orders)` | Call it once: from then on the mod gives these orders, each `{type, target}`, in turn, to every unit the egroup's buildings produce or let out ([Unit orders](orders.md#unit-orders)). It replaces the list set before; `{}` clears it, and so does a new rally, so send and report the rally first. `type` is `move` to a position, or `gather`, `attack` or `garrison` at a unit, animal or entity. A `gather` at a relic picks it up. Any other type or target, or one that is gone, raises, and nothing changes. So does any call with `enable_tick_export` off |
| `AoE4AI_NoteUngarrison(units, from, pos)` | Call it before letting the sgroup's units out. `from` is the building or carrier that holds them: once out they do what [a unit made there does](orders.md#units-let-out). `pos` instead is the spot a carrier is sent to: they go there. [Orders kept for them](orders.md#orders-for-units-inside) come behind that, or in place of it. With neither, they are being sent back to work: what was kept is dropped, and only later orders follow that or replace it. Returns the position to let them out toward: the rally, or `from` itself without one; nil without `from` |

A `target` is a position, a squad, an entity, or a group, which stands for its first member.

```lua
LocalCommand_SquadMovePos(P, walkers, pos, true, false, false, 0)
AoE4AI_NoteOrder(walkers, "move", pos, true)
```

## Errors

A script's errors are, in this order, those the [script helpers](script_helpers.md#checks-and-errors) noted, then the strings of the list it returns, if any, or the error that ended it. Each goes to the tick's [errors file](recorder.md#errors) as `cmd_<seq>_<seat>: <message>`. The [visibility filter](../../../interface.md#visibility-filter) goes by that start, so change both together. A script that fails to load gives one such line. An error in the executor itself goes to the same file without a prefix, and that run starts no further scripts. The lines wait for the next tick, so they go to the errors file of the tick that reports the script. With `enable_tick_export` off there is no errors file: each line goes to the scarlog as `[AOE4AI] command error <line>`.
