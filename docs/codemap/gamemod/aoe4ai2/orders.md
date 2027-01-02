# Orders

`gamemod/aoe4ai2/assets/scar/orders.scar` tells what units do now (`order`), what they did before they went inside something (`before_garrison`) and where a building's units go (`rally`), as the ticks' [entity fields](recorder.md#entity-fields). It also knows who has just come out of something, and gives [units let out](#units-let-out) what their building's rally stands for. What a unit carries stays with the recorder ([Orders and loads](recorder.md#orders-and-loads)).

`recorder.scar` imports it and calls its `AoE4AIOrders_*` functions:

- **`AoE4AIOrders_Init(state, helpers)`** comes before any other. `state` is the recorder's own `_M`, not a copy: `orders.scar` reads its `tick`, `ticks_on`, `sent`, `units` and `trees`, and writes `due`, `before` and `going_in` in a unit's entry. Renaming one of these in `recorder.scar` breaks it here.
- **`_ReadUnit`, `_BeforeGarrison` and `_ReadBuilding`** fill the fields while the recorder reads its items. `_BeforeGarrison` runs every tick and `_ReadUnit` only when the unit is due.
- **`_Look`** and **`_GiveRally`** run on every step, before and after the command scripts: see [Units let out](#units-let-out). `AoE4AI_Step` calls them only while `process_command_scripts` is on, and they work with the tick export off.
- **`_Forget`** drops the rallies of items gone from the game, after each poll.
- **`_RallyIssued` and `_SquadOrdered`** listen to `GE_EntityCommandIssued` and `GE_SquadCommandIssued`, before the spam rules. These events must stay in the recorder's `_EVENTS`.

The [script helpers](script_helpers.md) share its judgement of units and targets, so a command and a rally treat a target alike. They call `_Ordered` after every order that replaces a unit's own, and `_Before` ahead of one that sends it inside something. Command scripts call the global `AoE4AI_NoteRally` and `AoE4AI_NoteUngarrison` ([commands.md](commands.md#reporting-orders)).

## Current order

The first filled state-tree slot in `_ORDERS` gives the type and target. The list's order matters: a builder fills the ability slot too, and a unit on its way fills the move slot, which is read last. `CACHED_ATTACK_TARGET` isn't used, because it outlives the attack.

A garrison order fills no slot of its own: the unit shows a move to the building's exact middle, where a click can't send it. So a move to a position in `_M.centres` is written as `garrison` with the building as `target`. `_CanHold` leaves out a building that can't hold the unit, such as a house: that stays a `move`. A script's own `LocalCommand_SquadMovePos` to the exact middle of one that can reads as a `garrison`, though the game doesn't take the unit in. `Move` [sends none there](#orders-onto-a-building).

## Before a garrison

`before_garrison` is what the unit's `order` and `position` were before the order to go inside something. It is sent while the unit is inside, for the agent: the mod doesn't act on it. No recorded game has [checked it](../../../research/unknown_gameplay.md#uses-of-the-librarys-commands-not-tried-in-a-game).

- **A script's order:** `_Before` reads both right before it is sent, and `going_in` keeps that until the unit is inside, or reads `idle`, which is taken to mean it was turned away.
- **A player's or an AI's:** the last order read that isn't a `garrison`, up to 8 ticks old. A way in that never reads as `garrison`, such as into a ram or by the town bell, is taken for what the unit did before.

## Units let out

The game sends units let out of a building to where its rally was placed, and no further. So `_GiveRally` gives each unit of an `Ungarrison` one order, for the rally's target, as a unit made there goes to it by itself (`_AtRally`):

| Rally's target | Order |
|---|---|
| Resource, field or animal, for a villager | `SCMD_Gather` |
| Wild animal, for another unit | `SCMD_Attack` |
| Herdable, own or allied unit | `SCMD_Move`, which follows it |
| Carcass, for a scout | `pickup_carcass`, which needs Professional Scouts |
| Relic, for a monk | `pickup_relic` |
| Building | [What a `Move` onto it does](#orders-onto-a-building) |
| Anything else, such as an enemy unit, or a target inside something | None: the game's own walk |

- **When.** On the second step outside. On the first the game's own walk out replaces any order, so the script helpers refuse one then (`AoE4AIOrders_JustOut`). No event tells of a unit that came out, so `_Look` compares who is inside with the step before, whatever let them out.
- **A script's order** by then takes the unit out of `_M.let_out`, so it gets that and not the rally's.
- **Which rally.** The last one ordered counts (`_LastRally`), though the building's own point has yet to confirm it, so one sent earlier in the same script does.

## Orders onto a building

`_AtBuilding` says what a unit does when it is sent onto a building, for a `Move` (`AoE4AIOrders_Onto`) and for a rally of units let out, as a player's click has it do:

| Building | Order |
|---|---|
| Enemy's | `attack`, unless `Squad_CanTargetEntity` says no |
| Own, unfinished | `build` for a villager |
| Own, finished, with room for the unit (`Entity_CanLoadSquad`, not as if empty) | `garrison` |
| Any other, such as a full one, a farm, an ally's or a neutral trade post | None: it walks there |

Room is asked for one unit at a time, not for all that are sent, and a failed read of it means the walk. What both getters answer is [unchecked in a game](../../../research/unknown_gameplay.md#uses-of-the-librarys-commands-not-tried-in-a-game), and so is a `Move` that goes by them. `AoE4AIOrders_BuildingAt(pos)` finds the building whose exact middle a position is, from the recorder's reads, so only with the tick export on.

## Rally points

No getter returns a rally target's ID, so `rally` comes from the orders, and the building's own first rally point (`Entity_GetRallyPointPositions(e).position1`) says which of them holds (`_SettleRally`). The orders are:

- **A player's:** a `GE_EntityCommandIssued` with `command` `CMD_RallyPoint` (`EntityCommandType(12)`), the building as `entity`, and a `target` that is a position `{x, y, z}`, a resource node `{entity, bp}` or a squad such as a sheep `{squad, bp}`. A group order gives one event per building.
- **A script's:** it fires no event, so the script reports it with `AoE4AI_NoteRally` ([commands.md](commands.md#reporting-orders)).

An order waits until the building's own point confirms it, by being within reach of where the order put the rally or of where its target is now. Reach is `_RALLY_SNAP` (0.75 units), as the game moves a click to the middle of a 1 m cell, or `_RALLY_SLACK` (5) for a rally with a target, whose point may be at a building's edge. The newest confirmed order wins. One not confirmed within `_RALLY_SETTLE` (8 ticks) is dropped: the getter gives only the first point, so a shifted click never shows. A rally onto the building itself clears it (`null`).

A point that no order explains is an AI player's rally or a script's unreported one, and is sent as a `position` with no `target`. One within 5 units of an earlier order's target keeps that target, and a shifted click on a target within 5 units of the first point replaces it. That 5 units covers every target is [unchecked in a game](../../../research/unknown_gameplay.md).

When the getter gives no point, the last order that waited out `_RALLY_SETTLE` is taken. It gives none in two cases:

- **The rally's target is gone** (game_0038), where the rally must stay.
- **The building is a town center,** always, though its rally works. So the last order wins there after about a second, a shifted click can't be told from a new rally, and a script's rally that isn't reported is missed.

`position` is always set: where the order put the rally, which stays there when the target moves, as the units' walk does. The target's own position is followed only to confirm the order. `target` is the ID the state reports it by (a deer's squad becomes its entity). It is removed once the target is gone, from the state (a felled tree, a used-up node) or from the game (`Entity_IsValid` and `Squad_IsValid` both false), and `position` stays. Villagers produced after that walk to the spot and gather from a node of the same resource nearby, or idle if there is none.

A script sets a rally with `LocalCommand_EntityPos(player, egroup, CMD_RallyPoint, pos)`, `LocalCommand_EntityEntity(player, egroup, CMD_RallyPoint, target_egroup)` or `EGroup_SetRallyPoint(egroup, pos)`, a wrapper that takes a position only.
