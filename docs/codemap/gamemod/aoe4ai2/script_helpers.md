# Script helpers

`gamemod/aoe4ai2/assets/scar/script_helpers.scar` holds the Lua that command scripts share, as the global functions `AoE4AIScript_*`: who gets an order, what it is aimed at, what it costs, and the errors. The scripts themselves are written by the library's [`CommandScriptWriter`](../../aoe4ai/gameshim.md#commandscriptwriter) and run by [commands.md](commands.md#scripts). Each function's comment says what it takes and gives.

`commands.scar` and `recorder.scar` import it. `AoE4AI_Start` hands it the recorder's ID lookups (`_HANDLES`) and `_GarrisonedIn` through `AoE4AIScript_Init`, with the tick export off too. `AoE4AIOrders_SquadOf`, `AoE4AIOrders_IsVillager` and `AoE4AIOrders_IsField` come from `orders.scar`. Changing one of these changes what the scripts do.

## Version

The library and the mod are installed apart, so a script first compares `AOE4AI_SCRIPT_HELPERS`, the mod's number, with the `_HELPERS_VERSION` in `command_scripts.py` that wrote it. On a mod with a lower number, or none, the script runs no command and returns [the error](../../../interface.md#commandsender-aoe4aigameshimcommands) that says to update the mod.

Raise both numbers together when a helper is added or its use changes. What a helper took and gave before has to keep working, since a library older than the mod still calls it that way.

## A script's state

`AoE4AIScript_Start(player)` replaces `_M.run` before each script, so nothing passes to the next script, seat or tick. It holds the player, the errors, and what one command of the batch has to know of the earlier ones:

- `cancelled` keeps a second `Cancel` or `Delete` of a building from paying again.
- `queue_sizes` counts what the script has queued in a building, since the game drops an item for a full queue without an error.
- `entering` holds the units on their way in. A command that sends units inside calls `AoE4AIScript_NoteEntering`, as `Garrison` does.

## Running a command

`AoE4AIScript_Run(desc, actors, targets, queued, f)` leaves out the actors that are gone, not the player's or inside something, and reports them. A gone target skips the command. It calls `f` with the actors left, in a `pcall`.

- **Units inside.** `_Unreachable` is the only place that refuses a unit for being inside something, or for a queued order behind its going in. The game drops orders queued for both.
- **Errors.** Raise one meant for the agent with level 0. `AoE4AIScript_Report` adds one while the command goes on, each text once per command.

## Sending an order

- **Groups are reused.** `AoE4AIScript_Actors`, `_Units`, `_Villagers`, `_Building`, `_Producer` and the holder in `AoE4AIScript_ForEachHolder` fill the same groups, and so do `AoE4AIScript_Target`, `_Themselves` and `_NewUnitTarget`. Send one group's order before making the next.
- **Reported orders.** `AoE4AIScript_Order` also reports the order to the recorder. After `AoE4AIScript_Use` or a direct `LocalCommand_*`, call `AoE4AIScript_Note`, or `pending_orders` misses the order ([commands.md](commands.md#reporting-orders)). Its type has to be one of `$defs/pendingOrder` in `schemas/tick.schema.json`, which has none for a patrol, so `Patrol` reports a `move`.
- **Holders.** `AoE4AIScript_ForEachHolder` calls its function for each holder with someone inside, then reports the empty ones. A check that must refuse the whole command comes before it, as `AoE4AIScript_CheckCarriers` does.

## What an ID names

A helper looks an ID up each time it needs it, and a script keeps no handles. Don't look it up in the library's tick state: that is at least a tick old and narrowed to the seat's view, so a unit that died or an animal that became a carcass would be sent the wrong call. A wild animal's ID in the ticks is its entity's, and `AoE4AIOrders_SquadOf` gives its squad. No ID is both a squad's and an entity's: the game counts squads from 50000 and entities from 1000005000.

Kinds are told by blueprint name: a villager by `villager`, a scout by `^unit_scout_`, a relic by `^relic`, a building by `^building_`, and one that villagers gather from by `^building_resource_` or `farm`. These patterns are a [guess](../../../research/scratch.md) that every civ's names fit: a unit or building they miss is refused or sent the wrong call. A monk carrying a relic is told by its state key `is_carrying_entity` instead. A building's name counts so that a wall's piece does too, finished or not.

## Production

- `AoE4AIScript_Producer` refuses an unfinished building, which the game says has a queue too. Mongol buildings, `_mon` in the name, aren't judged unfinished: the game's own scripts don't go by their progress.
- `AoE4AIScript_Produce` sends the item and then reports a lack of resources. Don't refuse for that: the cost getters give the usual cost, and some buildings may charge less.
- `AoE4AIScript_CancelItem` uses `Entity_CancelProductionQueueItem`, which changes the game's state directly instead of giving a player's order.

## Building

The game charges nothing for what a script places, so `AoE4AIScript_Place` takes the cost and `AoE4AIScript_CancelBuilding` gives it back ([ADR 0002](../../../adr/0002-charge-building-cost.md)).

- **Charging.** `AoE4AIScript_Place` compares the player's buildings, and for siege also its units, before and after the call, and charges each piece that appeared by its own blueprint. This relies on the game carrying out a script's order before the call returns. It checks the player has the cost first.
- **Walls.** `Entity_GetFenceEntityCount` counts the segments only, so `AoE4AIScript_WallCost`, used for that check, adds an end piece at each end, whose cost it reads from its own blueprint, `..._wall_bastion_...` or `..._palisade_bastion_...`.
- **Gates.** `AoE4AIScript_GateSite` takes the wall's direction from the nearest other piece and faces the gate straight across it. `_IsOverWall` tells a gate placed over a finished piece, which stands until the gate is done, from one made by the ability. Only the first is refunded: the game itself charged part of the other.
- **Siege in the field** has no building progress, so `AoE4AIScript_CheckUnfinished` takes health below full as unfinished.
- **Cancelling.** `_CheckCancel` refuses what can't be refunded. `_IsUnfinished` needs health above 0 too: a cancelled building stays until the next tick, with none left. `AoE4AIScript_SplitUnfinished` checks every building, so that `Delete` sends nothing when one is refused.
