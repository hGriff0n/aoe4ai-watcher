# Orders

`gamemod/aoe4ai2/assets/scar/orders.scar` tells what units do now (`order`), what they do next (`pending_orders`), where a building's units go (`rally`) and what they are to do after that (`unit_orders`), as the ticks' [entity fields](recorder.md#entity-fields). What a unit carries stays with the recorder ([Orders and loads](recorder.md#orders-and-loads)).

`recorder.scar` imports it and calls its `AoE4AIOrders_*` functions:

- **`AoE4AIOrders_Init(state, helpers)`** comes before any other. `state` is the recorder's own `_M`, not a copy: `orders.scar` reads its `tick`, `sent`, `units`, `queues` and `trees`, and sets `due` in a unit's entry to have it read sooner. Renaming one of these in `recorder.scar` breaks it here.
- **`_ReadUnit`, `_Pending` and `_ReadBuilding`** fill the fields while the recorder reads its items. `_Pending` runs every tick and `_ReadUnit` only when the unit is due.
- **`_Forget`** drops the orders of items gone from the game, after each poll.
- **`_RallyIssued`, `_UnitBuilt` and `_SquadOrdered`** listen to `GE_EntityCommandIssued`, `GE_BuildItemComplete` and `GE_SquadCommandIssued`, before the spam rules. These events must stay in the recorder's `_EVENTS`.

What no getter gives is kept in `AOE4AI_ORDERS`, by the ID of the unit or building. It is global so that command scripts can use it: they write to it through `AoE4AI_NoteOrder` and `AoE4AI_SetUnitOrders` ([commands.md](commands.md#reporting-orders)), and may read it, as the research command `WatchBuilds` does.

## Current order

The first filled state-tree slot in `_ORDERS` gives the type and target. The list's order matters: a builder fills the ability slot too, and a unit on its way fills the move slot, which is read last. `CACHED_ATTACK_TARGET` isn't used, because it outlives the attack.

A garrison order fills no slot of its own: the unit shows a move to the building's exact middle, where a click can't send it. So a move to a position in `_M.centres` is written as `garrison` with the building as `target`. A script's plain `Move` to a building's exact middle reads the same.

## Pending orders

No getter shows a shifted order and no event marks one. Don't work it out from whether the unit's current order changes after the event: that is a race, as the order can finish or lag between the event and the read. Instead, command scripts report the orders they give through `AoE4AI_NoteOrder` ([commands.md](commands.md#reporting-orders)), and `orders.scar` keeps them.

- **Joining.** An order that isn't queued replaces the unit's list, and stays in it until the unit gets to it. A queued one joins the list when it is known, and starts one when the unit is idle; otherwise the list stays unknown.
- **Leaving.** An entry goes, with those before it, when the unit's current `order` is that one or a later one: the same target, or the same type within `_SPREAD` (5 units) of the spot. A `garrison` goes once the unit is on its way in or inside. The list empties when the unit is idle at two reads in a row; one isn't enough, since an order takes a moment to start. It goes with the unit.
- **A new unit.** Its list starts empty, so orders a script queues behind its walk to the rally point join it. After a rally by hand it stays unknown, since the player may have shifted points onto the rally that no getter gives; a rally no order explains counts as by hand. With no rally, a script's or a cleared one, it is known. `AoE4AIOrders_UnitBuilt` does this at `GE_BuildItemComplete`.
- **Its building.** The event doesn't name it, so `_Maker` takes the owner's building whose queue is shorter than at its last read, and the nearest one when there are several. A unit queued since that read, up to 1 s, hides the building, and the list stays unknown.
- **Unknown again.** A player's order to the unit (`GE_SquadCommandIssued`) makes the list unknown, since the order may or may not have been shifted. The event of a group order names only one of its units. So the list also becomes unknown when the unit does something that is not in the list, not its last order and not what it goes on to by itself (`_Strange`, with `_OWN` listing the last, such as `drop_off` after `gather`). The first 8 ticks after an order (`_GRACE`) aren't judged.

The list can be wrong in these cases:

- An order the game refuses stays listed until the unit is idle or reaches a later one.
- A script's order that isn't reported is missing.
- Two spots within 5 units of each other count as one.
- A player's group order of the same type as the unit's current one, such as gathering another tree, isn't noticed on the units its event doesn't name.
- A player's building placement doesn't make the list unknown, because its event names no units.

## Unit orders

`unit_orders` holds the orders a command script set with `AoE4AI_SetUnitOrders` ([commands.md](commands.md#reporting-orders)) for every unit the building produces. They are apart from the building's `rally` and `queue`, and go with the building.

**They are only recorded: nothing sends them to a new unit.** Sending them belongs to the [core commands](../../../plans/specs/core-commands.md#queued-orders).

## Rally points

No getter returns a rally target's ID, so `rally` comes from the orders, and the building's own first rally point (`Entity_GetRallyPointPositions(e).position1`) says which of them holds (`_SettleRally`). The orders are:

- **A player's:** a `GE_EntityCommandIssued` with `command` `CMD_RallyPoint` (`EntityCommandType(12)`), the building as `entity`, and a `target` that is a position `{x, y, z}`, a resource node `{entity, bp}` or a squad such as a sheep `{squad, bp}`. A group order gives one event per building.
- **A script's:** it fires no event, so the script reports it with `AoE4AI_NoteOrder(..., "rally", ...)` ([commands.md](commands.md#reporting-orders)).

An order waits until the building's own point confirms it, by being within reach of where the order put the rally or of where its target is now. Reach is `_RALLY_SNAP` (0.75 units), as the game moves a click to the middle of a 1 m cell, or `_RALLY_SLACK` (5) for a rally with a target, whose point may be at a building's edge. The newest confirmed order wins. One not confirmed within `_RALLY_SETTLE` (8 ticks) is dropped: the getter gives only the first point, so a shifted click never shows. A rally onto the building itself clears it (`null`).

A point that no order explains is an AI player's rally or a script's unreported one, and is sent as a `position` with no `target`. One within 5 units of an earlier order's target keeps that target, and a shifted click on a target within 5 units of the first point replaces it. That 5 units covers every target is [unchecked in a game](../../../research/unknown_gameplay.md).

When the getter gives no point, the last order that waited out `_RALLY_SETTLE` is taken. It gives none in two cases:

- **The rally's target is gone** (game_0038), where the rally must stay.
- **The building is a town center,** always, though its rally works. So the last order wins there after about a second, a shifted click can't be told from a new rally, and a script's rally that isn't reported is missed.

`position` is always set: the order's position, or the target's, followed while the state holds the target. `target` is the ID the state reports it by (a deer's squad becomes its entity). It is removed once the target is gone, from the state (a felled tree, a used-up node) or from the game (`Entity_IsValid` and `Squad_IsValid` both false), and `position` stays where the target was last. Villagers produced after that walk to the spot and gather from a node of the same resource nearby, or idle if there is none.

A script sets a rally with `LocalCommand_EntityPos(player, egroup, CMD_RallyPoint, pos)`, `LocalCommand_EntityEntity(player, egroup, CMD_RallyPoint, target_egroup)` or `EGroup_SetRallyPoint(egroup, pos)`, a wrapper that takes a position only.
