# Orders

`gamemod/aoe4ai2/assets/scar/orders.scar` tells what units were told to do (`order`), what they do now (`activity`), what they were told before they went inside something (`before_garrison`) and where a building's units go (`rally`), as the ticks' [entity fields](recorder.md#entity-fields). It also knows who has just come out of something, and gives [units let out](#units-let-out) what their building's rally stands for. What a unit carries stays with the recorder ([Orders and loads](recorder.md#orders-and-loads)).

`recorder.scar` imports it and calls its `AoE4AIOrders_*` functions:

- **`AoE4AIOrders_Init(state, helpers)`** comes before any other. `state` is the recorder's own `_M`, not a copy: `orders.scar` reads its `tick`, `ticks_on`, `sent`, `units`, `selected` and `trees`, and keeps its own state of each unit in the unit's entry in `units`, explained there. Renaming one of these in `recorder.scar` breaks it here.
- **`_ReadGiven`, `_ReadUnit` and `_ReadBuilding`** fill the fields while the recorder reads its items. `_ReadGiven` runs every tick, and `_ReadUnit` after it, only when the unit is due.
- **`_Look`** and **`_GiveRally`** run on every step, before and after the command scripts: see [Units let out](#units-let-out). `AoE4AI_Step` calls them only while `process_command_scripts` is on, and they work with the tick export off.
- **`_Forget`** drops the rallies of items gone from the game, after each poll.
- **`_RallyIssued`, `_SquadOrdered`, `_BellRung` and `_UnitBuilt`** listen to `GE_EntityCommandIssued`, `GE_SquadCommandIssued`, `GE_AbilityExecuted` and `GE_BuildItemComplete`, before the spam rules. These events must stay in the recorder's `_EVENTS`.

The [script helpers](script_helpers.md) share its judgement of units and targets, so a command and a rally treat a target alike. They call `_Ordered` after every order that replaces a unit's own, and `_Before` ahead of one that sends it inside something. Command scripts call the global `AoE4AI_NoteRally` and `AoE4AI_NoteUngarrison` ([commands.md](commands.md#reporting-orders)).

## Given order

`order` is the order the unit was given, kept as `given` in its entry from the tick it is sent. It comes from:

- **A script's command:** `_Ordered`, with the type from [the command's `spec`](script_helpers.md#checks-and-errors). A `Build`'s target is the building it placed.
- **A player's order:** `GE_SquadCommandIssued`. A group's event names one unit, so it goes to all that are selected with that one. That is the selection on this machine, so for a player on another only the named unit gets it. An ability on the unit itself, such as a formation, leaves the order as it is. A shifted click isn't told from a plain one, so it shows from the click on.
- **The town bell:** `GE_AbilityExecuted` with `villager_town_bell`.
- **The rally:** a new unit, and one let out to a rally target, takes the first thing it does as its order (`follows`).
- **A script's return to work:** the order from [before it went in](#before-a-garrison), unless that was `idle`.

Without any of these, as for an AI player's units, whose orders fire no event, `order` is the unit's [activity](#activity). So it is for an ability without a target from `UseAbility`, whose `spec` has no type.

`_EndOver` ends an order by the activity, each time that is read, `_SETTLE` (4) ticks after it was sent at the earliest, since it takes [a tick or two to show](../../../research/command-probe/data/run_report.md#orders-in-the-recordings-of-2026-12-30-to-2027-01-02), or `_BACK_SETTLE` (16) for a return to work. It is over when the unit:

- is idle. Its order is then `idle`.
- goes on by itself (`_IsOver`): its target is gone, what it builds or repairs is done, or it gathers after a `drop_off`.
- builds or goes inside without having been told, which means an order that nothing reported, such as a player's placing of a building.

In the last two its order is then its activity. An idle unit that attacks stays `idle`, since units fight back by themselves. An AI player's attack order to an idle unit looks the same.

## Activity

`activity` is what the game's own state says the unit does now, read [when the unit is due](recorder.md#orders-and-loads). The first filled state-tree slot in `_ACTIVITIES` gives the type and target. The list's order matters: a builder fills the ability slot too, and a unit on its way fills the move slot, which is read last. `CACHED_ATTACK_TARGET` isn't used, because it outlives the attack.

Going inside fills no slot of its own: the unit shows a move to the building's exact middle, where a click can't send it. So a move to a position in `_M.centres` is written as `garrison` with the building as `target`. `_CanHold` leaves out a building that can't hold the unit, such as a house: that stays a `move`. A script's own `LocalCommand_SquadMovePos` to the exact middle of one that can reads as a `garrison`, though the game doesn't take the unit in. `Move` [sends none there](#orders-onto-a-building).

## Before a garrison

`before_garrison` is the unit's `order` and `position` at the moment it is sent inside something, by a command, a player's order or the town bell (`_Before`). It is in the ticks while the unit is inside, for the agent. Nothing read later changes it: the next order to go inside replaces it, except one given on the way in. A script's `ReturnToWork` makes its order the unit's again. No recorded game has [checked it](../../../research/unknown_gameplay.md#uses-of-the-librarys-commands-not-tried-in-a-game).

Nothing tells of an AI player's order, so there it is what the unit had at the last read before its activity was `garrison`. Going into a ram or by the town bell never reads so. The field is then absent, or still that of an earlier garrison order that didn't get the unit inside.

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
