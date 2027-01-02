# Orders

`gamemod/aoe4ai2/assets/scar/orders.scar` tells what units do now (`order`), what they do next (`pending_orders`), where a building's units go (`rally`) and what they are to do after that (`unit_orders`), as the ticks' [entity fields](recorder.md#entity-fields). What a unit carries stays with the recorder ([Orders and loads](recorder.md#orders-and-loads)).

`recorder.scar` imports it and calls its `AoE4AIOrders_*` functions:

- **`AoE4AIOrders_Init(state, helpers)`** comes before any other. `state` is the recorder's own `_M`, not a copy: `orders.scar` reads its `tick`, `ticks_on`, `sent`, `units`, `queues` and `trees`, sets `due` in a unit's entry to have it read sooner, and adds to its `command_errors`. Renaming one of these in `recorder.scar` breaks it here.
- **`_ReadUnit`, `_Pending` and `_ReadBuilding`** fill the fields while the recorder reads its items. `_Pending` runs every tick and `_ReadUnit` only when the unit is due.
- **`_LetOut`** hands units that came out of something on the step before the [orders kept for them](#orders-for-units-inside). `AoE4AI_Step` calls it before the command scripts, so that an order a script queues on that step comes behind these.
- **`_Step`** gives new units their building's [unit orders](#unit-orders). `AoE4AI_Step` calls it on every step, after the command scripts, so that a script's changes count on the same step.
- **`_Forget`** drops the orders of items gone from the game, after each poll.
- **`_RallyIssued`, `_UnitBuilt`, `_SquadOrdered` and `_AbilityUsed`** listen to `GE_EntityCommandIssued`, `GE_BuildItemComplete`, `GE_SquadCommandIssued` and `GE_AbilityExecuted`, before the spam rules. These events must stay in the recorder's `_EVENTS`.

`AoE4AIOrders_SquadOf`, `AoE4AIOrders_IsVillager` and `AoE4AIOrders_IsField` are shared with the [script helpers](script_helpers.md), so a command and a rally judge a target alike.

What no getter gives is kept in `AOE4AI_ORDERS`, by the ID of the unit or building. It is global so that command scripts can use it: they write to it through `AoE4AI_NoteOrder`, `AoE4AI_NoteUngarrison` and `AoE4AI_SetUnitOrders` ([commands.md](commands.md#reporting-orders)), and may read it, as the research command `WatchBuilds` does.

## Current order

The first filled state-tree slot in `_ORDERS` gives the type and target. The list's order matters: a builder fills the ability slot too, and a unit on its way fills the move slot, which is read last. `CACHED_ATTACK_TARGET` isn't used, because it outlives the attack.

A garrison order fills no slot of its own: the unit shows a move to the building's exact middle, where a click can't send it. So a move to a position in `_M.centres` is written as `garrison` with the building as `target`. `_CanHold` leaves out a building that can't hold the unit, such as a house: that stays a `move`. A script's own `LocalCommand_SquadMovePos` to the exact middle of one that can reads as a `garrison`, though the game doesn't take the unit in. `Move` [sends none there](#orders-onto-a-building).

## Pending orders

No getter shows a shifted order and no event marks one. Don't work it out from whether the unit's current order changes after the event: that is a race, as the order can finish or lag between the event and the read. Instead, command scripts report the orders they give through `AoE4AI_NoteOrder` ([commands.md](commands.md#reporting-orders)), and `orders.scar` keeps them.

- **Joining.** An order that isn't queued replaces the unit's list, and stays in it until the unit gets to it. A queued one joins the list when it is known, and starts one when the unit is idle; otherwise the list stays unknown.
- **Leaving.** An entry goes, with those before it, when the unit's current `order` is that one or a later one: the same target, or the same type within `_SPREAD` (5 units) of the spot. A `garrison` goes once the unit is on its way in. Once it is inside the whole list goes, since the game does nothing that was queued behind going in. An `ability` aimed at a position goes when `GE_AbilityExecuted` fires within `_SPREAD` of the spot (`_AbilityUsed`), since the unit's ability slot names only a target that is a unit or an entity. The list empties when the unit is idle at two reads in a row; one isn't enough, since an order takes a moment to start. It goes with the unit.
- **A new unit.** Its list starts empty, so orders a script queues behind its walk to the rally point join it. After a rally by hand it stays unknown, since the player may have shifted points onto the rally that no getter gives; a rally no order explains counts as by hand. With no rally, a script's or a cleared one, it is known. `AoE4AIOrders_UnitBuilt` does this at `GE_BuildItemComplete`.
- **Its building.** The event doesn't name it, so `_Maker` takes the owner's building whose queue is shorter than at the last look, and the nearest one when there are several. A unit queued since that look hides the building, and the list stays unknown. While any building has `unit_orders`, `_Step` looks at every queue, so only a unit queued on the very step another finishes hides it. Otherwise the last look is the recorder's read, up to 1 s old.
- **Unknown again.** A player's order to the unit (`GE_SquadCommandIssued`) makes the list unknown, since the order may or may not have been shifted. The event of a group order names only one of its units. So the list also becomes unknown when the unit does something that is not in the list, not its last order and not what it goes on to by itself (`_Strange`, with `_OWN` listing the last, such as `drop_off` after `gather`). A unit that carries something after an `attack` isn't judged, since a scout delivers the deer it was sent to kill by itself. The first 8 ticks after an order (`_GRACE`) aren't judged.

The list can be wrong in these cases:

- An order the game refuses stays listed until the unit is idle or reaches a later one.
- A script's order that isn't reported is missing.
- Two spots within 5 units of each other count as one.
- A player's group order of the same type as the unit's current one, such as gathering another tree, isn't noticed on the units its event doesn't name.
- A player's building placement doesn't make the list unknown, because its event names no units.

## Unit orders

`unit_orders` holds the orders a command script set with `AoE4AI_SetUnitOrders` ([commands.md](commands.md#reporting-orders)) for every unit the building produces. The mod gives them to each one, all queued, so the unit first walks to the rally point; with no rally they just follow each other.

- **Which rallies clear them.** One a script reports, and any the player sets by hand. A player's shift-click clears them too, since no event tells it from a plain click. An AI player's rally or a script's unreported one doesn't.
- **Which types.** A `move` to a position, and those in `_SCMD` onto a unit, animal or entity. A `gather` at a relic is stored as an `ability`, `pickup_relic`. To allow another type, add its command to `_SCMD`; one with another kind of target also needs the target check in `AoE4AI_SetUnitOrders` and the call in `_Give` changed. Some of the queued calls are [untried](../../../research/unknown_gameplay.md#uses-of-the-librarys-commands-not-tried-in-a-game).
- **When.** `_WALK` (2 ticks) after the unit appears, because its walk to the rally point shows one tick after that, and orders queued before the walk [might be replaced by it](../../../research/unknown_gameplay.md). Until then a player's order to the unit, or a script's unqueued one, drops them.
- **In `pending_orders`.** The unit's list has them from its first tick. When that list is unknown, such as after a rally by hand, the unit still gets the orders but the list stays unknown.
- **A target that is gone** when a unit comes out is skipped, and the rest are sent. The errors say so once: `skipped <type>, its target <id> is gone`.
- **A building that can't be told** ([Its building](#pending-orders)): the unit gets none. When its owner has a building with `unit_orders`, the errors say `can't tell which building made <id>, so it gets none`.
- **Errors.** They go to the tick's errors file, each starting with `unit_orders of player <player id>: `. The [visibility filter](../../../interface.md#visibility-filter) goes by that start, so change both together. Besides the two above, `unit <id>: <Lua error>` means that sending raised, and so does `units <ids>: <Lua error>` for [units let out](#orders-for-units-inside).
- **Needs the tick export.** The building is found from the recorder's reads, so with `enable_tick_export` off ([Settings](recorder.md#settings)) no unit would get any. `AoE4AI_SetUnitOrders` then raises `no unit would get these orders: enable_tick_export is off`, also for `{}`.

## Units let out

A unit a script lets out does what one made in that building does. A produced unit goes to the rally's target by itself, so for one let out `_AtRally` picks the order that does the same:

| Rally's target | Order |
|---|---|
| Resource, field or animal, for a villager | `gather` |
| Wild animal, for another unit | `attack` |
| Herdable, for another unit | `move`, which follows it |
| Carcass, for a scout | `ability`, `pickup_carcass`, which needs Professional Scouts |
| Relic, for a monk | `ability`, `pickup_relic` |
| Building | [What a `Move` onto it does](#orders-onto-a-building); never into the one it came out of |
| Own or allied unit | `move`, which follows it |
| Anything else, such as an enemy unit, or a target inside something | None: it walks to where the rally was placed |

The building's `unit_orders` come after it. Behind a `garrison` they are [held](#orders-behind-a-garrison), with no warning. The last rally order counts (`_LastRally`), though the building's own point has yet to confirm it, so one sent earlier in the same script does. A carrier has no rally.

## Orders onto a building

`_AtBuilding` says what a unit does when it is sent onto a building, for a `Move` (`AoE4AIOrders_Onto`) and for a rally of units let out, as a player's click has it do:

| Building | Order |
|---|---|
| Enemy's | `attack`, unless `Squad_CanTargetEntity` says no |
| Own, unfinished | `build` for a villager |
| Own, finished, with room for the unit (`Entity_CanLoadSquad`, not as if empty) | `garrison` |
| Any other, such as a full one, a farm, an ally's or a neutral trade post | None: it walks there |

Room is asked for each unit alone, or for one of each blueprint at a rally, not for all that are sent. A failed read of it means the walk. `AoE4AIOrders_BuildingAt(pos)` finds the building whose exact middle a position is, from the recorder's reads, so only with the tick export on.

## Orders for units inside

`_M.holders` keeps, for each building or carrier with a player's units inside, one list of orders per unit blueprint. `_M.inside` keeps what each player's units were inside at the last step, with a list or without. The comment on `_M` gives the shapes. The game drops an order sent to a unit that is inside, so they wait there, with no time limit. This needs no recorder reads, so it works with the tick export off.

- **`AoE4AIOrders_Keep(ids, entry, replaces)`** adds a command's order to the lists of its units ([script helpers](script_helpers.md#orders-for-units-inside)), or makes it the only one. A new list starts with the rally. `ids` has to hold every unit of a blueprint in the holder, since the list can't tell them apart. Units in `_M.leaving` are the exception: those named get a copy of their group's list for themselves, and on an empty list the order is the only one, with no rally before it. So are units [on their way in](#orders-behind-a-garrison), each with a list of its own. It compares who is inside first, as `_LetOut` does (`_CameOut`), since a `Delete` earlier in the script empties its holder at once.
- **`AoE4AI_NoteUngarrison`** ([commands.md](commands.md#reporting-orders)) sets the list's first entry, its `start`: the rally, a position, or the return to work. A list whose rally was replaced has no `start` and stays as it is, except that a return to work replaces the whole list, whatever is in it. A later rally or position doesn't replace a return to work.
- **`AoE4AIOrders_LetOut()`** compares who is inside with the last step, so it doesn't matter what brought a unit out: a script, a player's click, or the destruction of the holder, which its units survive. It puts all that came out in `_M.leaving`, with their list or an empty one, and hands over on the next step. Don't hand over on the first step outside: the game's own walk out replaces any order given then, and one step later an order replaces the walk, queued or not. The rally and `unit_orders` are read on the first step, as a destroyed holder's are gone by the next. A list still empty by then sends nothing and leaves `pending_orders` alone, so the game's own walk goes on. A player's own order in between takes the unit out of `_M.leaving`.
- **Back to work.** The way back starts some ticks after the unit came out. Until then its order reads `ability`, and any order replaces it, queued or not. So a unit sent back to work stays in `_M.leaving` until `_StartsBack` says it is on its way, with no limit, as each further unit let out together starts later. `back` in its group tells that its first step outside is over. This reads the game, so it works with the tick export off.
- **`AoE4AIOrders_Leaving(id, queued)`** gives the holder that a unit has just come out of, whether or not anything was kept for it, so that the script helpers keep an order to it as for one inside. With `queued` it does so for a unit still waiting to go back to work too; an unqueued order to that goes out at once.
- **`AoE4AIOrders_GarrisonPlace(id)`** tells where a garrison is among the orders of a unit outside, by its `pending_orders` and its `order`, since the game takes one only as the first or the last: `first`, `last`, `none`, or `idle` for a unit with no orders, whose next one comes first even when queued. `first` also comes for a unit in `_M.entering`, with the ID of what it goes into. With the tick export off it knows only that `first`, `none` and `idle`. A garrison in what can't hold the unit doesn't count (`_CanHold`, for the script helpers `AoE4AIOrders_CanHold`): the game is asked with `Entity_CanLoadSquad` as if the building were empty, so this needs no list by civ or upgrade. A failed read, and a unit as the holder, count as able to.
- **`AoE4AIOrders_Drop(id, enters)`** is for an unqueued order that replaces the unit's own. It drops what a new unit was still to get from its building, and what one in `_M.leaving` or `_M.entering` was to do. It also ends the unit's way in, which empties `pending_orders`, unless the order sends it inside itself (`enters`). Without it `_GarrisonPlace` would still find the garrison after an order that isn't reported, such as a `Stop`.
- **`_HandOver`** sends the list, also to units turned away from a garrison. The first order isn't queued, so that it replaces the walk out, and the rest are. From there they are ordinary orders in `pending_orders`. Behind a return to work even the first is queued.
- **Whose list.** It goes once no unit of its blueprint is left inside, so a unit that enters before that gets it too. A unit whose blueprint changes inside takes its list along, unless its new blueprint has one.
- **`AoE4AIOrders_AddError(text)`** adds to the tick's errors, for a command whose script has ended.

## Orders behind a garrison

The game skips a garrison that comes first when the next order follows it too soon, and drops what is queued once the unit is in. So what is queued behind one is held in `_M.entering`, for each unit by itself, from the moment the garrison is sent (`AoE4AIOrders_Enter`, or `_Give` for the mod's own). The comment on `_M` gives the shape. `_SettleEntering`, which `_LetOut` calls before the command scripts, looks at each on every step. It reads the game, so this works with the tick export off.

- **In.** The unit is inside something, its target or not, or dead: the held orders are dropped.
- **Turned away.** It was seen on its way and isn't for two steps in a row: `_HandOver` sends what is held, the first order unqueued. `_IsGoingIn` tells it by the move slot, which holds the target's exact middle, or by the order's target. What a unit going into another unit reads as isn't known, so for that and for the town bell, which names no target, anything but idle counts.
- **Never on its way.** After `_GRACE` (8) steps it counts as turned away. This bounds how long the order may take to show, not the walk.
- **An order that can't be held,** a gate over a wall, is sent at once, and `AoE4AIOrders_Behind(id)` has what is held follow it on the next step.
- **In `pending_orders`** the held orders come last, with `may_drop`, which `AoE4AI_NoteOrder` sets. `_TakeUp` never takes the unit to be at one.

## Rally points

No getter returns a rally target's ID, so `rally` comes from the orders, and the building's own first rally point (`Entity_GetRallyPointPositions(e).position1`) says which of them holds (`_SettleRally`). The orders are:

- **A player's:** a `GE_EntityCommandIssued` with `command` `CMD_RallyPoint` (`EntityCommandType(12)`), the building as `entity`, and a `target` that is a position `{x, y, z}`, a resource node `{entity, bp}` or a squad such as a sheep `{squad, bp}`. A group order gives one event per building.
- **A script's:** it fires no event, so the script reports it with `AoE4AI_NoteOrder(..., "rally", ...)` ([commands.md](commands.md#reporting-orders)).

An order waits until the building's own point confirms it, by being within reach of where the order put the rally or of where its target is now. Reach is `_RALLY_SNAP` (0.75 units), as the game moves a click to the middle of a 1 m cell, or `_RALLY_SLACK` (5) for a rally with a target, whose point may be at a building's edge. The newest confirmed order wins. One not confirmed within `_RALLY_SETTLE` (8 ticks) is dropped: the getter gives only the first point, so a shifted click never shows. A rally onto the building itself clears it (`null`).

A point that no order explains is an AI player's rally or a script's unreported one, and is sent as a `position` with no `target`. One within 5 units of an earlier order's target keeps that target, and a shifted click on a target within 5 units of the first point replaces it. That 5 units covers every target is [unchecked in a game](../../../research/unknown_gameplay.md).

When the getter gives no point, the last order that waited out `_RALLY_SETTLE` is taken. It gives none in two cases:

- **The rally's target is gone** (game_0038), where the rally must stay.
- **The building is a town center,** always, though its rally works. So the last order wins there after about a second, a shifted click can't be told from a new rally, and a script's rally that isn't reported is missed.

`position` is always set: where the order put the rally, which stays there when the target moves, as the units' walk does. The target's own position is followed only to confirm the order. `target` is the ID the state reports it by (a deer's squad becomes its entity). It is removed once the target is gone, from the state (a felled tree, a used-up node) or from the game (`Entity_IsValid` and `Squad_IsValid` both false), and `position` stays. Villagers produced after that walk to the spot and gather from a node of the same resource nearby, or idle if there is none.

A script sets a rally with `LocalCommand_EntityPos(player, egroup, CMD_RallyPoint, pos)`, `LocalCommand_EntityEntity(player, egroup, CMD_RallyPoint, target_egroup)` or `EGroup_SetRallyPoint(egroup, pos)`, a wrapper that takes a position only.
