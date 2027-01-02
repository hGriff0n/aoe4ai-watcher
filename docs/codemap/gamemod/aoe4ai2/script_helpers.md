# Script helpers

`gamemod/aoe4ai2/assets/scar/script_helpers.scar` holds the Lua that command scripts share, as the global functions `AoE4AIScript_*`: who gets an order, what it is aimed at, what it costs, and the errors. The scripts themselves are written by the library's [`CommandScriptWriter`](../../aoe4ai/gameshim.md#commandscriptwriter) and run by [commands.md](commands.md#scripts). Each function's comment says what it takes and gives.

`commands.scar` and `recorder.scar` import it. `AoE4AI_Start` hands it the recorder's ID lookups (`_HANDLES`) and `_GarrisonedIn` through `AoE4AIScript_Init`, with the tick export off too. `AoE4AIOrders_SquadOf`, `AoE4AIOrders_IsVillager` and `AoE4AIOrders_IsField` come from `orders.scar`. Changing one of these changes what the scripts do.

## Version

The library and the mod are installed apart, so a script first compares `AOE4AI_SCRIPT_HELPERS`, the mod's number, with the `_HELPERS_VERSION` in `command_scripts.py` that wrote it. On a mod with a lower number, or none, the script runs no command and returns [the error](../../../interface.md#commandsender-aoe4aigameshimcommands) that says to update the mod.

Raise both numbers together when a helper is added or its use changes. What a helper took and gave before has to keep working, since a library older than the mod still calls it that way.

## Phases

A script goes through three phases, so that every group is made once, stays as it is while orders use it, and is gone afterwards:

1. **Setup.** `AoE4AIScript_Prepare` for each command, in batch order. It looks up the IDs, checks that they exist, are the player's, can take an order now, and are of the right kind, and fills new groups for each command and argument. A failed check skips only that command.
2. **Commands.** `AoE4AIScript_Run(c, f)` for each prepared command `c`. It sends the orders. This phase only reads groups, so a new helper that needs one makes it in setup.
3. **Teardown.** `AoE4AIScript_Finish` destroys the groups. `commands.scar` calls it after every script, also one that broke off.

A check that depends on what earlier commands of the script did belongs in the commands phase: whether the player can pay, whether the queue has room, whether the site is free, whether the building is already cancelled. `AoE4AIScript_Run` also looks again whether the target and the units are still there.

`AoE4AIScript_Start(player)` replaces the state `_M.run` before each script, so nothing passes to the next script, seat or tick. Its entries are explained at `_M`.

`_FITS` (what a target has to be) and `_WHO` (who a command is for) are declared empty in the Data section and filled in the Private Implementation. To support another `fits` or another kind of actors in a `spec`, add an entry there.

## Checks and errors

- **Units that can't take an order.** `AoE4AIScript_Prepare` leaves out, with an error, units inside something, where the game drops an order, and those on [their first step outside](orders.md#units-let-out). Neither refusal has been [tried in a game](../../../research/unknown_gameplay.md#uses-of-the-librarys-commands-not-tried-in-a-game). With `order = "garrison"` in the `spec`, units already inside its target, or without a target inside anything, are left out without an error.
- **Moves onto a building.** With `onto` in the `spec`, `_PrepareOnto` splits the command by [what each unit does there](orders.md#orders-onto-a-building) into a command of its own for each order in `_ONTO`, and one for the walk. Where a unit that the building could hold only walks, it is sent 0.5 m beside the exact middle, since a move to the middle is recorded as a `garrison`.
- **Targets inside.** A `target` that is inside something refuses the command.
- **Errors.** Raise one meant for the agent with level 0. `AoE4AIScript_Report` adds one while the command goes on, each text once per command. `AoE4AIScript_Warn` adds a `warning: `, for an order sent otherwise than it was asked for. All errors of the setup come before those of the commands.
- **Given orders.** `order` in the `spec` is the type the units' [`order`](orders.md#given-order) gets in the ticks, one of those in `schemas/tick.schema.json`. `AoE4AIScript_Run` passes it on with the command's target, or what the command placed. Without it the units have no known order, and `order` shows what they do. Either way [units let out](orders.md#units-let-out) then don't follow the rally. `keeps` marks a command that leaves the units' order in place.

## What an ID names

The script looks an ID up when it runs. Don't look it up in the library's tick state: that is at least a tick old and narrowed to the seat's view, so a unit that died or an animal that became a carcass would be sent the wrong call. A wild animal's ID in the ticks is its entity's, and `AoE4AIOrders_SquadOf` gives its squad. No ID is both a squad's and an entity's: the game counts squads from 50000 and entities from 1000005000.

Kinds are told by blueprint name: a villager by `villager`, a scout by `^unit_scout_`, a relic by `^relic`, a building by `^building_`, and one that villagers gather from by `^building_resource_` or `farm`. These patterns are a [guess](../../../research/scratch.md) that every civ's names fit: a unit or building they miss is refused or sent the wrong call. A monk carrying a relic is told by its state key `is_carrying_entity` instead. A building's name counts so that a wall's piece does too, finished or not.

## Production

- A command for a `producer` is refused for an unfinished building, which the game says has a queue too. Mongol buildings, `_mon` in the name, aren't judged unfinished: the game's own scripts don't go by their progress.
- `AoE4AIScript_Produce` sends the item and then reports a lack of resources. Don't refuse for that: the cost getters give the usual cost, and some buildings may charge less.
- `AoE4AIScript_CancelItem` uses `Entity_CancelProductionQueueItem`, which changes the game's state directly instead of giving a player's order.

## Building

The game charges nothing for what a script places, so `AoE4AIScript_Place` takes the cost and `AoE4AIScript_CancelBuilding` gives it back ([ADR 0002](../../../adr/0002-charge-building-cost.md)).

- **Charging.** `AoE4AIScript_Place` compares the player's buildings, and for siege also its units, before and after the call, and charges each piece that appeared by its own blueprint. This relies on the game carrying out a script's order before the call returns. It checks the player has the cost first.
- **Walls.** `Entity_GetFenceEntityCount` counts the segments only, so `AoE4AIScript_WallCost`, used for that check, adds an end piece at each end, whose cost it reads from its own blueprint, `..._wall_bastion_...` or `..._palisade_bastion_...`.
- **Gates.** `AoE4AIScript_GateSite` takes the wall's direction from the nearest other piece and faces the gate straight across it. `_IsOverWall` tells a gate placed over a finished piece, which stands until the gate is done, from one made by the ability. Only the first is refunded: the game itself charged part of the other.
- **Siege in the field** has no building progress, so `AoE4AIScript_CheckUnfinished` takes health below full as unfinished.
- **Cancelling.** `_CheckCancel` refuses what can't be refunded. `_IsUnfinished` needs health above 0 too: a cancelled building stays until the next tick, with none left. `Delete` calls `AoE4AIScript_CheckCancel` on every unfinished building first, so that it sends nothing when one is refused.
