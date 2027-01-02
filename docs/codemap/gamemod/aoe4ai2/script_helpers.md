# Script helpers

`gamemod/aoe4ai2/assets/scar/script_helpers.scar` holds the Lua that command scripts share, as the global functions `AoE4AIScript_*`: who gets an order, what it is aimed at, what it costs, and the errors. The scripts themselves are written by the library's [`CommandScriptWriter`](../../aoe4ai/gameshim.md#commandscriptwriter) and run by [commands.md](commands.md#scripts). Each function's comment says what it takes and gives.

`commands.scar` and `recorder.scar` import it. `AoE4AI_Start` hands it the recorder's ID lookups (`_HANDLES`) and `_GarrisonedIn` through `AoE4AIScript_Init`, with the tick export off too. `AoE4AIOrders_SquadOf`, `AoE4AIOrders_IsVillager` and `AoE4AIOrders_IsField` come from `orders.scar`. Changing one of these changes what the scripts do.

## Version

The library and the mod are installed apart, so a script first compares `AOE4AI_SCRIPT_HELPERS`, the mod's number, with the `_HELPERS_VERSION` in `command_scripts.py` that wrote it. On a mod with a lower number, or none, the script runs no command and returns [the error](../../../interface.md#commandsender-aoe4aigameshimcommands) that says to update the mod.

Raise both numbers together when a helper is added or its use changes. What a helper took and gave before has to keep working, since a library older than the mod still calls it that way.

## Phases

A script goes through three phases, so that every group is made once, stays as it is while orders use it, and is gone afterwards:

1. **Setup.** `AoE4AIScript_Prepare` for each command, in batch order. It looks up the IDs, checks that they exist, are the player's, can take the order now or [once they are out](#orders-for-units-inside), and are of the right kind, and fills new groups for each command and argument. A failed check skips only that command.
2. **Commands.** `AoE4AIScript_Run(c, f)` for each prepared command `c`. It sends the orders. This phase only reads groups, so a new helper that needs one makes it in setup.
3. **Teardown.** `AoE4AIScript_Finish` destroys the groups. `commands.scar` calls it after every script, also one that broke off.

A check that depends on what earlier commands of the script did belongs in the commands phase: whether the player can pay, whether the queue has room, whether the site is free, whether the building is already cancelled. `AoE4AIScript_Run` also looks again whether the target and the units are still there.

`AoE4AIScript_Start(player, name)` replaces the state `_M.run` before each script, so nothing passes to the next script, seat or tick. Its entries are explained at `_M`. `name` is the script's file name, which starts the errors of the orders it leaves for units inside.

`_FITS` (what a target has to be) and `_WHO` (who a command is for) are declared empty in the Data section and filled in the Private Implementation. To support another `fits` or another kind of actors in a `spec`, add an entry there.

## Checks and errors

- **Units inside.** `AoE4AIScript_Prepare` sorts out units that are inside something: [their order is kept](#orders-for-units-inside), and `_WholeKinds` refuses one that names only some of a blueprint in a holder. A command that sends units inside sets `enters` in its `spec`, as `Garrison` does. Units already inside its target, or without a target inside anything, are then left out without an error, before `_WholeKinds` looks.
- **A garrison in a queue.** What is queued behind a garrison that comes first is [held](#orders-for-units-inside), and the game [skips](../../../interface.md#commandsender-aoe4aigameshimcommands) one between other orders, which is sent all the same. Both come with a warning. `_Chain` follows each unit through the script's commands (`_M.run.chains`), and starts from `AoE4AIOrders_GarrisonPlace` for what earlier scripts sent, which for a garrison that comes last needs the tick export. A garrison in a building that can't hold the unit doesn't count. Units inside have no chain before an unqueued order of the script: what comes before is known only once they are out, when the command is set up anew. `warned` in the `spec` then holds the units already warned about.
- **Moves onto a building.** With `onto` in the `spec`, `_PrepareOnto` splits the command by [what each unit does there](orders.md#orders-onto-a-building) into a command of its own for each order in `_ONTO`, and one for the walk. Where a unit that the building could hold only walks, it is sent 0.5 m beside the exact middle, since a move to the middle is recorded as a `garrison`.
- **Targets inside.** A `target` that is inside something refuses the command. `AoE4AIScript_NewUnitTarget` does the same for the orders of new units.
- **Errors.** Raise one meant for the agent with level 0. `AoE4AIScript_Report` adds one while the command goes on, each text once per command. `AoE4AIScript_Warn` adds a `warning: `, for an order sent otherwise than it was asked for. All errors of the setup come before those of the commands.
- **Reported orders.** `AoE4AIScript_Order`, and `AoE4AIScript_Walk` for a move to a position, also report the order to the recorder. After `AoE4AIScript_Use` or a direct `LocalCommand_*`, call `AoE4AIScript_Note`, or `pending_orders` misses the order ([commands.md](commands.md#reporting-orders)). Its type has to be one of `$defs/pendingOrder` in `schemas/tick.schema.json`, which has none for a patrol, so `Patrol` reports a `move`.

## Orders for units inside

An order to units inside a building or carrier waits until they are out, whether or not a command lets them out. One to units seen outside for the first time on this step (`AoE4AIOrders_Leaving`) waits one step more, also when nothing was kept for them, and needn't name all of a blueprint. A queued one to villagers the library sent back to work waits [until they are on their way](orders.md#orders-for-units-inside), and one queued to units on their way in [until they are turned away](orders.md#orders-behind-a-garrison).

- **Setup** puts such units in the command's `later` instead of its `ids`, and checks them too, so that what is already wrong is refused at once. `at_once` in the `spec` refuses them instead: set it on a command that places and pays for something. Commands for `holders` count as `at_once`. Units on their way in aren't refused: an `at_once` command is sent to them, unless it has `places`.
- **Running.** `AoE4AIScript_Run` sends the order to the `ids` and passes one for the `later` units to [`AoE4AIOrders_Keep`](orders.md#orders-for-units-inside).
- **Once they are out,** `_Kept` prepares and runs the command anew, as a script of its own, for the units of a holder that are handed their orders on that step. So the `f` of `AoE4AIScript_Run` can run several times and long after its script: it uses only `c` and values, never a group or handle from the script around it. It sends with `c.queued`, never the command's own `queued`: which of the kept orders goes first, unqueued, is known only then. Its errors go to that tick, each text once per command.
- **`noted`** in the `spec` says that `f` sends only through `AoE4AIScript_Order`, `_Use` and `_Walk` and reports what it sends. For units on their way in, `AoE4AIScript_Run` then calls it once more with `_M.run.holding` set, so that it only reports the held order, with `may_drop`. Without `noted` the order is held too, but `pending_orders` misses it.
- **`places`** goes with `at_once` on a command that can place its building without its builders. Those on their way in are then in `c.hold`, and `c.units` has only the others, or is nil when there are none. `AoE4AIScript_HoldBuild` holds their `SCMD_BuildStructure` for each piece that `AoE4AIScript_Place` returned.
- **`keeps`** in the `spec` marks an order that leaves the unit's current one in place, so it joins the kept orders without replacing them. Any other unqueued order replaces them, and one sent at once ends the unit's way into something and drops what a unit was still to get, new or just let out ([`AoE4AIOrders_Drop`](orders.md#orders-for-units-inside)).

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
