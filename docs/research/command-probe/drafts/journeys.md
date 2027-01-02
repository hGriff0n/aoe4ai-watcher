# Player journeys

What a player wants to do, the steps it takes, and which commands we have for each step. Use the index to see what isn't covered yet.

This file decides what works: its labels are the verdict on a journey, a step, or a call used for that step. [localcommand.md](localcommand.md) holds the facts they rest on. Its own labels are about a function, command type or ability in general, so they can differ from the label for one use here. The channels nobody has tried are in [ai.md](ai.md) and [other-channels.md](other-channels.md).

Naval play isn't covered for now: ships, docks, fishing, transports and naval abilities have no entries. Neither are team games, so sending tribute has none.

A combination, such as "hide villagers during a raid, then resume work", is a sequence of these journeys and has no entry of its own.

## Status

| Status | Sent from script? | Meaning | Next |
|---|---|---|---|
| Works | yes | The effect was confirmed, by the probe's check or by the player watching | widen it: other targets, larger groups |
| Probably | yes | Something points to this order working, such as a unit that reacted, but it doesn't prove the effect | confirm the effect |
| Inconclusive | yes | Nothing points either way, because the test had a likely mistake or its check couldn't see the effect. The result says nothing about the call | fix the test and rerun it |
| Failed | yes | Nothing happened or it raised an error, and we know of no mistake in the test | a different call or different arguments |
| Player only | no | Only seen from the human player. Whether the Agent can do the same through commands hasn't been validated, and the player may not have ordered it directly | send it |
| Untested | no | Not seen from the human player either | send it |
| Partly | some steps | For a whole journey only: at least one step works and another isn't confirmed | the other steps |

A call that was sent takes a "yes" label even when players give the same order. When several calls were tried for one step, the step takes the best label among them, in the table's order, leaving out a call that can't do the step at all.

A journey marked "by the user's decision" is the exception: its steps worked, but the whole wasn't rerun after a change.

A journey's status is in the index only and covers the whole journey, so one with a working first step can still be "Partly".

## Index

**Economy**

| Journey | Status | What's missing |
|---|---|---|
| [Reassign villagers to a resource](#reassign-villagers-to-a-resource) | Works | Idle and busy villagers, farms included. Every node type takes the same order |
| [Force villagers to drop off](#force-villagers-to-drop-off) | Works | `force_dropoff`, on one miner, who then went back to work. Several at once weren't tried |
| [Hunt deer, or eat sheep and carcasses](#hunt-deer-or-eat-sheep-and-carcasses) | Works | Sheep, a sheep's carcass and a boar. No villager was sent to a deer. A scout hunts one and delivers the carcass |
| [Move or stop sheep by hand](#move-or-stop-sheep-by-hand) | Works | A sheep that is following a scout wasn't tried |
| [Drop off the scout's sheep at a town center](#drop-off-the-scouts-sheep-at-a-town-center) | Works | With 4 and 5 sheep. A mill or another scout as the target wasn't tried |
| [Buy or sell at the market](#buy-or-sell-at-the-market) | Works | A sale and a purchase in one script both went through. The `_bulk` abilities weren't tried |
| [Run a trade route](#run-a-trade-route) | Works | Through the market's rally onto a trade post. The direct trade order wasn't sent |

**Production**

| Journey | Status | What's missing |
|---|---|---|
| [Queue villagers and rally them to a resource](#queue-villagers-and-rally-them-to-a-resource) | Works | Onto gold, trees and a sheep's carcass |
| [Queue military units and rally them to a point](#queue-military-units-and-rally-them-to-a-point) | Works | Onto an enemy building they attack it, onto an enemy unit they only walk. A rally into the fog wasn't tried |
| [Change a rally, or rally onto a friendly unit](#change-a-rally-or-rally-onto-a-friendly-unit) | Works | A point, a unit, a resource, a holy site, a relic, an own building and a trade post. Back onto the building itself [may need a test](#main-gaps) |
| [Keep buildings producing without a break](#keep-buildings-producing-without-a-break) | Works | One town center without a gap. Several buildings at once weren't tried |
| [Cancel a queued unit or research](#cancel-a-queued-unit-or-research) | Works | Units by place in the queue or by order number, and an upgrade by order number |
| [Research a technology](#research-a-technology) | Works | At a barracks and a blacksmith |
| [Switch what a building produces](#switch-what-a-building-produces) | Works | The Guild Hall's resource. Other buildings are the same action with other toggle names (the user's statement) |

**Building**

| Journey | Status | What's missing |
|---|---|---|
| [Place a building](#place-a-building) | Works | `Build` takes the cost itself, except civ currencies |
| [Build a house, then a mining camp with one villager](#build-a-house-then-a-mining-camp-with-one-villager) | Works | By the user's decision: not rerun since `Build` charges. The queue was shown with a barracks, then a house |
| [Place several farms with many villagers](#place-several-farms-with-many-villagers) | Works | By the user's decision: not rerun since `Build` charges. 8 farms around a mill went up |
| [Add builders to a foundation](#add-builders-to-a-foundation) | Works | While it is being built, and near the end |
| [Cancel a foundation](#cancel-a-foundation) | Works | With the refund |
| [Build a wall with a gate](#build-a-wall-with-a-gate) | Works | Palisade and stone, charged by the piece, and a gate on a finished or an unfinished piece |
| [Repair a building](#repair-a-building) | Works | One villager on a house |
| [Repair a ram or siege with villagers](#repair-a-ram-or-siege-with-villagers) | Works | One villager on a ram that stood still. Other siege engines weren't tried |
| [Build a ram with military units](#build-a-ram-with-military-units) | Works | With the charge. It was finished and took a move, and more units helped |
| [Age up](#age-up) | Works | A landmark, charged and finished. A Templar tech age-up started and was charged, and nobody watched it finish |

**Movement**

| Journey | Status | What's missing |
|---|---|---|
| [Move a scout into fog of war](#move-a-scout-into-fog-of-war) | Works | Into ground out of sight. The recording doesn't mark fog |
| [Reposition or retreat units](#reposition-or-retreat-units) | Works | A plain move to a point or a friendly unit |
| [Patrol](#patrol) | Works | Between the unit and one point |
| [Hold or stop](#hold-or-stop) | Works | Hold on an idle unit, stop on a moving one. Turning hold off wasn't tried |
| [Change formation](#change-formation) | Works | Spread was confirmed by the user. For line and wedge the recording shows only that the units moved. Turning one off [may need a test](#main-gaps) |

**Combat**

| Journey | Status | What's missing |
|---|---|---|
| [Attack a chosen unit or building](#attack-a-chosen-unit-or-building) | Works | A scout onto a ram and onto a house, and an outpost onto a villager |
| [Attack-move](#attack-move) | Works | One unit, which fought an enemy on the way. A large group wasn't tried |
| [Attack the ground](#attack-the-ground) | Works | A mangonel. Damage to a target wasn't checked |
| [Garrison units inside a ram](#garrison-units-inside-a-ram) | Works | Spearmen in a French ram built in the field, and a man-at-arms in an English one |
| [Ungarrison units from a ram](#ungarrison-units-from-a-ram) | Works | Toward a point, also queued behind the ram's own move |

**Garrison and religion**

| Journey | Status | What's missing |
|---|---|---|
| [Garrison villagers in the nearest building](#garrison-villagers-in-the-nearest-building) | Works | One building, or Seek Shelter, which picks the buildings. A full building wasn't tried |
| [Ungarrison and return to previous work](#ungarrison-and-return-to-previous-work) | Works | Unloading and gathering again, or `villager_return_to_work`, which works for one villager of several too. No other [direct order](#direct-orders-to-a-unit-inside) brings a unit out |
| [Pick up and deposit a relic](#pick-up-and-deposit-a-relic) | Works | Dropping it on the ground too |
| [Capture a holy site, convert or heal](#capture-a-holy-site-convert-or-heal) | Works | A monk moved or rallied onto a holy site captured it, a monk carrying a relic converted an enemy villager, and a monk heals nearby units without an order |

**Abilities and other**

| Journey | Status | What's missing |
|---|---|---|
| [Use a unit or building ability](#use-a-unit-or-building-ability) | Works | With no target, from a unit or a building, and from a unit onto a point, unit, building or object. Those the player owns are [part of the per-civ checks](#main-gaps) |
| [Use civ-specific buttons and abilities](#use-civ-specific-buttons-and-abilities) | Partly | Two Guild Hall buttons and an Ottoman vizier point were sent. The rest wait on [per-civ checks](#main-gaps) |
| [Delete my own unit or building](#delete-my-own-unit-or-building) | Works | Both |
| [Surrender](#surrender) | Works | For the local player with no opponent, and [for another seat](#surrender-for-another-player) with others still playing |

### Main gaps

The user judges that enough is covered for general gameplay, and the next work is the overseer's design. One gap is left:

- **Civ-specific buttons and the abilities a player owns.** These are one topic, to be checked civ by civ, with an issue for each ([civ-specific](#use-civ-specific-buttons-and-abilities)). `PlayerAbility` was sent only with market abilities, which the market owns, and `PlayerPosAbility` never.

Two things that work may still need more testing:

- [rallying](#change-a-rally-or-rally-onto-a-friendly-unit) a monastery back onto itself, after a relic
- [turning a formation off](#change-formation)

Everything else listed as "Not tried" needs no test of its own, by the user's decision. The library should generalize what was confirmed instead of hardcoding the cases that were tested. For example, villagers can be sent to any resource node or farm, and only real differences, such as a squad or an entity as the target, need their own case.

An order that needs an enemy or damage can be tested against an AI opponent, by [commanding its units](../readme.md#setup).

## How to read an entry

Calls leave out the `LocalCommand_` prefix. `P` is the player, `sg` and `sg2` are SGroups, `eg` and `eg2` are EGroups, `pos` is a position and `bp` a blueprint. Booleans and other arguments are written as sent; [Arguments](localcommand.md#arguments) says what they mean. Each label links to the section of localcommand.md with the facts behind it. "Next" is what still needs a test or a change. "Not tried" lists variants that [don't need one](#main-gaps); none has been sent in a way that shows a result.

Runs are [run 1][r1], [run 2][r2] and [run 3][r3], and the live sessions [live 1][l1], [live 2][l2], [live 3][l3], [live 4][l4], [live 5][l5], [live 6][l6], [live 7][l7], [live 8][l8], [live 10][l10], [live 11][l11], [live 12][l12], [live 13][l13] and [live 14][l14]. Recorded games go by the names in [localcommand.md](localcommand.md#evidence).

## Shared steps

### Pick actors

Put squads in an SGroup and buildings in an EGroup; every function that takes actors wants a group. The probe picked them by control group, by selection and by type, nearest first, and all three worked. To take `X` villagers, prefer idle ones, then the nearest to the target.

Remember each villager's `gather_target` before moving it, if it has to go back to work later. No getter gives a unit's previous job.

### Find a target

- **Resources:** wood, food and gold nodes were found by type, nearest first. Trees, mines and berries are entities. Sheep, deer and their carcasses are squads, so they need the [`SquadSquad…` form](localcommand.md#command-types). The recording gives a wild animal's entity ID: get its squad with `Entity_GetSquad` ([live 2][l2]).
- **Neutral targets:** relics, trade posts and holy sites belong to no player.
- **Ground:** a position has to be on the map. For a building it also has to be free and visible. The game turns down a site that isn't without an error ([live 1][l1]), so [check it first](#place-a-building). Straggler trees don't block a site; forest trees and gold deposits do. The game moves the site onto its own grid, so a few metres decide whether it is free. A wall can't start right at the map edge: 1 m from it nothing was placed, 4 m from it worked ([live 2][l2]). Don't put the site exactly under the builder, which makes the facing degenerate.
- **Blueprints:** use the civ's own name, such as `building_econ_mining_camp_control_hre`. The generic name resolves but may not be buildable, and a short type name such as `mining_camp` can resolve to another building. A wrong blueprint, too, is turned down without an error.

`Misc_GetMouseOnTerrain` gives the map origin both from the dev console ([run 1][r1]) and from a command script ([live 1][l1]), so a target can't come from the mouse.

### Find a capable producer

Choose the building by what it can produce, and check it is finished: an unfinished one says it has a queue and ignores what it is sent. A queue holds 15 items, and the game ignores a 16th ([live 11][l11]). Don't use the selection, which [sent orders to the wrong building](localcommand.md#entity-functions) in run 3. To check a building took an item, compare `Entity_GetProductionQueueSize` before and after.

### Queued orders

A second order after the first, as with shift-click, needs `queued` set to `true`. The recordings don't mark shift-queued orders. In [live 1][l1], a garrison queued after a relic deposit worked. In [live 2][l2], a building and a gather queued after a building both worked, in [live 7][l7] so did two queued moves, and in [live 10][l10] a garrison queued after a move. In [live 11][l11] an attack, attack-move, patrol, hold, stop, repair, drop-off, garrison, relic pickup, relic drop at a point and formation each waited for a move before it. A deposit queued after a pickup, and a gather queued after `force_dropoff`, didn't visibly happen. Orders queued for a unit that is [inside](#direct-orders-to-a-unit-inside) are lost, and so is a building's queued ability. A garrison is taken only as the first or the last order of a chain. Behind a first one the rest is dropped once the unit is in, and sent within 3 ticks it can make the game skip the garrison: wait 4 ticks or more ([live 14][l14]). Units a full building turns away go on to the rest. One in the middle is skipped and the rest done, except that units ordered one at a time by script, or arriving apart, went in ([live 12][l12], [live 13][l13]). The other way is to wait for the first order to finish and then send the next.

A building's rally and its attacks can be queued by a player, not by a script. A player's shift-clicks queued three rally points at a town center, and an outpost's attacks on four deer ([live 7][l7]). The script calls take exactly 4 arguments, with none for `queued`, and [raise with a fifth](../data/failed_translations.md#queuerally). What the Agent does instead:

- **Rally:** queued orders for each unit the building makes, once it is made. They come after its walk to the rally point. Works when sent by hand: two new spearmen walked to the rally point, then followed two queued `Move`s ([live 8][l8]). The mod can send them by itself: the library's [`SetUnitOrders`](../../../interface.md#orders-for-new-units) sets a building's list once, [after its rally](../../../codemap/gamemod/aoe4ai2/orders.md#unit-orders), and `[]` clears it. Units of two barracks each followed their own building's list, with moves and a garrison ([live 10][l10]), and a villager with a gather ([live 11][l11]). Untested: clearing it.
- **Attack:** the next attack, sent once the target is dead. Untested.

### Confirm the result

| Signal | Shows |
|---|---|
| `gather_target` | what a villager is gathering |
| `position` | movement, and garrisoning: a garrisoned squad sits at the building's centre |
| `garrison` | which building or ram a squad is inside ([live 8][l8] and [live 7][l7]) |
| `order` | what a unit is doing, and its target. The type is `idle` for an idle unit, and `garrison` for one walking into a building |
| `pending_orders` | the queued orders a unit still has to get to, when the script that sent them reported them |
| `carried_resources` | what a villager carries |
| `rally` | a building's rally: its first point, and the target when the order named one |
| `unit_orders` | the orders the mod gives each new unit of a building |
| `queue` | what a building has in production and waiting, up to 1 s late |
| `contents` | what is inside a building or ram, and the relic a monk or the carcass a scout [carries](../../../codemap/gamemod/aoe4ai2/recorder.md#orders-and-loads). `held_item` stays 0 for both |
| `owner` and `capture` of a holy site | who holds it, and how far a capture is |
| `hp` | repair and damage |
| player resources | cost, refund, market |
| `GE_ConstructionStart`, `GE_ConstructionComplete`, `GE_ConstructionCancelled` | buildings. The last one fires for a foundation that is destroyed too, with `GE_EntityKilled`, so it must not trigger a refund ([live 6][l6]) |
| `GE_UpgradeStart`, `GE_UpgradeComplete` | research and age-ups. The first comes when the upgrade is queued, not when its research begins ([live 8][l8]). `GE_UpgradeCancelled` counts only without a `GE_UpgradeComplete` on the same tick |
| `GE_BuildItemComplete` | a unit came out, but [not who ordered it](../../replay-files/recorder-issues.md#misleading-events) |
| `GE_AbilityExecuted` | the ability fired, not that it had an effect. One sent without the target it needs fires too |
| `GE_*CommandIssued` | the player's own orders only: script orders fire none ([live 1][l1]). A group order's `GE_SquadCommandIssued` names one squad ([live 8][l8]) |
| `GE_TradeRouteCompleted` | a trader finished a trip |

Fields are described in [recorder.md](../../../codemap/gamemod/aoe4ai2/recorder.md#entity-fields). Nothing recorded shows a player's own shift-queued orders, a unit's formation or whether it holds position; from script, `Squad_IsHoldingPosition` gives the last. What a script can read about a unit's order, target and load, and which getters stay empty, is in [live 7][l7].

## Economy

### Reassign villagers to a resource

1. [Pick](#pick-actors) `X` villagers and [find](#find-a-target) the resource.
2. Send them to gather.

| Tried | Status |
|---|---|
| `SquadEntity(P, sg, SCMD_Gather, eg, false)`, idle villagers | [Works](localcommand.md#command-types) |
| same, villagers already busy | [Inconclusive](localcommand.md#command-types) |
| `SquadEntity(P, sg, SCMD_Gather, eg, false)`, one villager per farm | [Works](localcommand.md#command-types) (recording) |
| `SquadSquad(P, sg, SCMD_Gather, sg2, false)`, villagers busy on wood, onto a sheep | [Works](localcommand.md#command-types) |

A villager's current order doesn't block the new one. The order is the same for every resource node and farm; only a squad, such as a sheep, needs the other form.

Confirm: `gather_target` names a node of the new resource.

### Force villagers to drop off

1. [Pick](#pick-actors) villagers that carry something.
2. Fire the drop-off ability. Its description says they go to the nearest drop-off and then return to their current action.

| Tried | Status |
|---|---|
| `SquadSquadAbility(P, sg, sg, force_dropoff, false, false)`, the villager as its own target | [Works](localcommand.md#abilities), on one miner (recording): an early trip, then back to mining |
| `SquadEntity(P, sg, SCMD_Gather, eg, false)` onto the drop-off building | [Works](localcommand.md#command-types); the villagers then stand idle |
| `SquadAbility(P, sg, force_dropoff, false, false)` | [Failed](localcommand.md#abilities): it fires and does nothing |

Not tried: `force_dropoff` on several villagers in one call; a queued gather after the `SquadEntity` drop-off, to send them back to work.

Confirm: `carried_resources` goes away before it reached a full load, and the player's resources rise by that much.

### Hunt deer, or eat sheep and carcasses

1. [Pick](#pick-actors) villagers and find the animal.
2. Send them to gather it. For an animal that fights back, send them to attack it first.

| Target | Tried | Status |
|---|---|---|
| Own sheep (a squad) | `SquadSquad(P, sg, SCMD_Gather, sg2, false)` | [Works](localcommand.md#command-types) |
| Carcass of a sheep | same | [Works](localcommand.md#command-types) (recording) |
| Boar | `SquadSquad(P, sg, SCMD_Attack, sg2, false)`, onto its squad | [Works](localcommand.md#command-types): 5 villagers killed it and lost one. The user steered two of them during the fight. The rest then gathered the carcass, with no gather order noted from script |
| Deer, by villagers | not tried | [Player only](localcommand.md#command-types) |
| Deer, by a scout or soldier | `SquadSquad(P, sg, SCMD_Attack, sg2, false)`, onto its squad, or a rally onto it | Works: a scout and a spearman killed it ([live 12][l12]) |
| Carcass of a deer, by a scout | `SquadSquadAbility(P, sg, sg2, pickup_carcass, false, false)`, onto the carcass's squad | [Works](localcommand.md#abilities), once Professional Scouts is researched |

A scout that kills a deer picks up the carcass with no order for it, and takes it to a drop-off by itself. An order queued behind comes after that ([live 12][l12]). Only the drop command, a mill or the town center makes it let go, not a move (the user's statement).

Not tried: the gather call on a deer and on a wild animal's carcass; a scout's `drop_attached_entity` and `scout_set_dropoff_target` abilities.

Confirm: `gather_target` names the animal or its carcass.

### Move or stop sheep by hand

1. Put the sheep's squad in an SGroup.
2. Move it, or stop it.

| Tried | Status |
|---|---|
| `SquadMovePos(P, sg, pos, false, false, false, 0)` | [Works](localcommand.md#squad-functions) |
| `Squad(P, sg, SCMD_Stop, false)`, on a walking sheep | [Works](localcommand.md#command-types) |

Not tried: both on a sheep that is following a scout.

Confirm: the sheep's `position` reaches the point, or stays put while the scout moves on.

### Drop off the scout's sheep at a town center

1. Take the scout that has sheep following it, and the town center, mill or other scout to leave them at.
2. Fire the scout's herd ability on that building.

| Tried | Status |
|---|---|
| `SquadEntityAbility(P, sg, eg, scout_drop_off_herd_at_entity, false, false)`, onto a town center | [Works](localcommand.md#abilities) |

Wait for the scout to arrive before giving it another order: the ability fires near the building, not when it is ordered. With a single sheep it never fired in seven tries ([live 2][l2]); the plain alternative is to [move the sheep](#move-or-stop-sheep-by-hand).

Not tried: a mill, and another scout, which would need `SquadSquadAbility`. Mongol khans have `khan_drop_off_herd_at_entity`.

Confirm: `GE_AbilityExecuted`, and the sheep's `position` settles by the building.

### Buy or sell at the market

1. Find an own, finished market.
2. Fire the market's ability for the resource.

| Tried | Status |
|---|---|
| `EntityAbility(P, eg, bp, false, false)` with `core_market_buy_wood`, `core_market_buy_stone` and `core_market_sell_food` | [Works](localcommand.md#abilities) (recording) |
| same, `core_market_sell_wood` | [Failed](localcommand.md#abilities), on a single try |
| `PlayerAbility(P, P, core_market_buy_food, false)`, and `core_market_sell_wood` | [Inconclusive](localcommand.md#player-functions), and can't do this step: the market owns these abilities, not the player |

Two different trades in one script both go through. Three identical ones made only one trade, so repeat a trade in a new script.

Not tried: the `_bulk` abilities.

Confirm: one resource falls and another rises.

### Run a trade route

1. Get a trader from a market.
2. Send it to a neutral trade post or an ally's market. It then repeats the trip itself.
3. For French and Abbasid traders, choose the resource they bring back, with a `toggle_trade_resource_<res>` ability.

| Tried | Status |
|---|---|
| `EntityEntity(P, eg, CMD_RallyPoint, eg2)`, the market onto a trade post, before the trader came out | [Works](localcommand.md#command-types) |
| `SquadEntity(P, sg, SCMD_Trade, eg, false)`, the order players send | not tried: [Player only](localcommand.md#command-types) |

Not tried: `SCMD_Trade` on a trader already out.

Confirm: `GE_TradeRouteCompleted`, and the income.

## Production

### Queue villagers and rally them to a resource

1. [Find](#find-a-capable-producer) the town center.
2. Queue one villager per call, `X` times.
3. Rally the town center onto the resource, so new villagers start gathering. At a bare point they may stand idle.

| Step | Call | Status |
|---|---|---|
| 2 | `EntityBuildSquad(P, eg, bp)`, one villager | [Works](localcommand.md#entity-functions) |
| 3 | `EntityPos(P, eg, CMD_RallyPoint, pos)`, onto a point | [Works](localcommand.md#command-types) |
| 3 | `EntityEntity(P, eg, CMD_RallyPoint, eg2)`, onto a resource | [Works](localcommand.md#command-types), onto gold and trees |
| 3 | `EntitySquad(P, eg, CMD_RallyPoint, sg)`, onto a sheep or its carcass | [Works](localcommand.md#command-types) |

Confirm: the queue size grows by `X`, food falls, and the new villagers get a `gather_target`.

### Queue military units and rally them to a point

1. [Find](#find-a-capable-producer) a building that makes the unit.
2. Queue one unit per call, `X` times.
3. Rally the building to the point, such as the enemy town center.

| Step | Tried | Status |
|---|---|---|
| 2 | `EntityBuildSquad(P, eg, bp)`: a spearman at a barracks, a mangonel at a siege workshop | [Works](localcommand.md#entity-functions) |
| 3 | `EntityPos(P, eg, CMD_RallyPoint, pos)` | [Works](localcommand.md#command-types) |

New units attack an enemy building they are rallied onto. Onto an enemy unit, they walk to where it stood when the rally was set and stop there, also when a player sets the rally ([live 12][l12]).

Not tried: a rally to a point in the fog.

Confirm: queue size, resources, then the new units' `position`.

### Change a rally, or rally onto a friendly unit

1. Choose the building and the new target.
2. Send the rally again. The new one replaces the old.

| Target | Call | Status |
|---|---|---|
| Point | `EntityPos(P, eg, CMD_RallyPoint, pos)` | [Works](localcommand.md#command-types) |
| Own unit, sheep | `EntitySquad(P, eg, CMD_RallyPoint, sg)` | [Works](localcommand.md#command-types) |
| Resource, holy site, relic, own building, trade post | `EntityEntity(P, eg, CMD_RallyPoint, eg2)` | [Works](localcommand.md#command-types) |
| The building itself | same | [Player only](localcommand.md#command-types) |

New units rallied onto a ram walk to it but don't get in. Onto an own building that holds units they go inside, and a monk picks up a relic ([live 12][l12]). A trade post is for a market's traders only (the user's statement).

The rally point stays where it was placed when its target moves ([live 12][l12]).

Next: a monastery rallied back onto itself, with `EntityEntity(P, eg, CMD_RallyPoint, eg)`.

Not tried: `EntitySquad` onto a scout that then moves.

Confirm: `rally`, and where the next unit goes. Onto the building itself, which is how a player clears a rally, `rally` goes away. At a town center `rally` shows the last order after about a second, since the game [gives no point to check it by](../../../codemap/gamemod/aoe4ai2/orders.md#rally-points).

### Keep buildings producing without a break

The goal is constant production: no producing building stands idle while it could be making something.

1. List the finished buildings that should keep producing.
2. Queue the next unit you can afford at each.
3. Whenever a queue runs out, queue again.

Steps 1 and 2 are the two journeys above. Queueing at several buildings in one script [works](localcommand.md#entity-functions) ([live 1][l1]). Commit `4c9c647` in the aoe4-ai repo added a loop that queues villagers at every town center. Queueing villagers at one town center as food allowed kept it producing [without a gap](localcommand.md#entity-functions) ([live 2][l2]).

Step 3 needs to know when a queue runs out: the building's `queue` is gone, up to 1 s late, or read `Entity_GetProductionQueueSize` from script.

Not tried: step 3 at several buildings at once; several buildings in one EGroup, to see whether one call queues a unit in each or in only one; what happens at the population cap and with too few resources.

Confirm: a steady flow of `GE_BuildItemComplete` from each building, with no gap longer than one unit's production time.

### Cancel a queued unit or research

1. Find the building and the item's place in its `queue`.
2. Cancel it and get the refund.

| Tried | Status |
|---|---|
| `Entity_CancelProductionQueueItem(entity, index)`, with the place in the queue, 0 for the item in production | [Works](other-channels.md#direct-state-functions), for a waiting unit, the one in production, and a waiting upgrade ([live 8][l8]) |
| `EntityExt(P, eg, CMD_CancelProduction, n, false)`, with the item's number | [Works](localcommand.md#command-types), for units, and for an upgrade (recording) |
| same with `0`, and in [run 3][r3] with `0` and `1` | [Inconclusive](localcommand.md#command-types): probably the wrong number |
| `Entity(P, eg, CMD_CancelProduction)` | [Failed](localcommand.md#command-types) |
| `Player(P, P, PCMD_CancelProduction)`, `PlayerEntity(P, P, PCMD_CancelProduction, eg)` | [Failed](localcommand.md#command-types) |

The first call is the one to use, since it needs no count. It is a state function and not a player's order, so [its caveats](other-channels.md#direct-state-functions) apply.

`n` is the item's number among the orders the building has accepted, from 1. Finished and cancelled ones count, and a refused one doesn't ([live 7][l7]). It isn't the place in the queue. So the caller has to count every accepted order at each building, the player's own too. A number that is finished or not used yet does nothing, so without a count, sending 1 up to a high number cancels the whole queue.

Either way the whole cost comes back. When the item in production is cancelled the next one starts from nothing, and cancelling a waiting one leaves the item in production alone.

Confirm: the resources come back, and the item leaves `queue`. For research, a `GE_UpgradeCancelled` with no `GE_UpgradeComplete`.

### Research a technology

1. [Find](#find-a-capable-producer) the building that offers the technology.
2. Order the research.

| Tried | Status |
|---|---|
| `EntityUpgrade(P, eg, bp, false, false)`: `upgrade_unit_spearman_2` at a barracks, `upgrade_siege_engineers` at a blacksmith | [Works](localcommand.md#entity-functions) |
| `EntityUpgrade(P, eg, upgrade_econ_resource_food_harvest_rate_2, false, false)`, at a building that may not have been a mill | [Inconclusive](localcommand.md#entity-functions) |
| `PlayerUpgrade(P, upgrade_econ_resource_food_harvest_rate_2, false, false)` | [Inconclusive](localcommand.md#player-functions) |

This covers every upgrade a building offers, [age-ups](#age-up) included. `PlayerUpgrade` is for [civ specials in the player UI](#use-civ-specific-buttons-and-abilities), such as a vizier point.

Confirm: `GE_UpgradeStart`, then `GE_UpgradeComplete`.

### Switch what a building produces

1. Find the building with a production mode, such as the French Guild Hall or the Ottoman military school.
2. Fire the ability for the wanted unit or mode.

| Tried | Status |
|---|---|
| `EntityAbility(P, eg, toggle_guild_hall_resource_stone_fre, false, false)` | [Works](localcommand.md#abilities) (recording). It also pays out what the hall had banked |
| `military_school_<unit>_production_ott` | [Player only](localcommand.md#abilities) |

The user says other buildings are the same action with other toggle names, such as Zhu Xi's Prefecture (`toggle_jiangnan_*`) and Macedonian Varangian production. For an ordinary building, "switching" means [cancelling](#cancel-a-queued-unit-or-research) and queueing something else.

Confirm: `GE_AbilityExecuted`, then what comes out. The Guild Hall's mode is in its `state_model` (`guild_hall_resource_type_fre`); a military school's isn't recorded.

## Building

### Place a building

1. [Pick](#pick-actors) a builder and find free, visible ground.
2. Send the build order with the civ's blueprint.

| Tried | Status |
|---|---|
| `PlayerSquadConstructBuilding(P, sg, bp, pos, facingPos, false)`, with the cost taken in the same script | [Works](localcommand.md#player-functions), charged at once. This is `Build` |
| the same call alone, with one builder or several | [Works](localcommand.md#player-functions), but free, so not usable in a real game |
| `PlayerPlaceAndConstructEntitiesPlanned(P, bp, pos, facingPos, false, true)`, then [builders](#add-builders-to-a-foundation) | [Works](localcommand.md#player-functions), but charged late |
| same, `payOnApply` `false` | [Works](localcommand.md#player-functions) (recording), but free |
| `Cmd_Construct(sg, bp, pos, facingPos, false)`, the game's own wrapper | [Failed](other-channels.md#cmd_): it places the building, but free |
| `PCMD_PlaceAndConstructEntities`, the player's own command type, through every generic `Player*` call | [Failed](localcommand.md#command-types) |

A player's own placement is charged on the tick it is placed and sends the selected villagers ([live 4][l4]). No single call does both, so [our scripts charge the cost themselves](../../../adr/0002-charge-building-cost.md). In one script, `Build` ([live 5][l5]):

1. compares `Player_GetEntityBPCost(P, bp)`, which includes the player's discounts, with the player's resources. Too few is an error, and nothing is placed
2. checks the site with `Player_CanPlaceStructureOnPosition(P, sg, bp, pos, facingPos)`. A blocked one is an error, and nothing is placed
3. places the building
4. takes the food, wood, gold and stone with [`Player_GiftResource`](other-channels.md#direct-state-functions) and a negative amount. Civ currencies aren't charged

The game carries out a script's order before the call returns, so the same script can check what was placed (inferred). Each building placed by a script is in the entities of the tick that reports the script, in all four cases looked at: game_0091 ticks 6359 and 7371, game_0092 ticks 11765 and 12008.

The game adds no charge of its own when the builder arrives ([live 6][l6]). [Cancelling](#cancel-a-foundation) has to give the cost back.

The opponent can't see a foundation, and a unit ordered to attack it did no damage, until a builder gets near: about 8.6 m from the middle of a house, before its `hp` rises. From then on it can be attacked and destroyed ([live 6][l6]).

[`AI_FindConstructionLocation`](ai.md#helpers-that-dont-give-orders) may find a legal spot.

Not tried: a site in fog.

Confirm: `GE_ConstructionStart`, and the resources fall on the same tick.

### Build a house, then a mining camp with one villager

1. [Place](#place-a-building) the house.
2. Order the mining camp with the same villager, to start when the house is done.
3. Optionally, queue a gather order on the gold.

| Step | Tried | Status |
|---|---|---|
| 2 | `PlayerSquadConstructBuilding(P, sg, bp, pos, facingPos, true)`, a house after a barracks | [Works](localcommand.md#player-functions): both foundations appear at once. Sent before `Build` charged |
| 3 | `SquadEntity(P, sg, SCMD_Gather, eg, true)`, after a building | [Works](localcommand.md#command-types) |

Not tried: the journey with the charge, which takes the cost of both buildings when they are placed.

Confirm: two foundations, finished in order by one villager.

### Place several farms with many villagers

1. Place the mill, then the farms around it. Centres 8 m apart fit.
2. Send the group to the mill.
3. When it is done, the villagers spread over the farms by themselves, build them and start farming.

| Step | Tried | Status |
|---|---|---|
| 1 | `PlayerSquadConstructBuilding(P, sg, bp, pos, facingPos, true)`, one villager, once per farm | [Works](localcommand.md#player-functions). Sent before `Build` charged |
| 2 | `SquadEntity(P, sg, SCMD_BuildStructure, eg, false)`, the whole group onto the mill | [Works](localcommand.md#command-types) |

The user finds this better than leaving the farms queued.

Not tried: the farms with the charge; one villager per farm from the start, which the user expects to be better still; `PlayerSquadConstructField(P, sg, bp, posStart, posEnd, false)`, which may not apply to AoE4 farms.

Confirm: one foundation per farm, then each villager's `gather_target` names its own farm.

### Add builders to a foundation

1. [Pick](#pick-actors) villagers.
2. Send them to the existing foundation.

| Tried | Status |
|---|---|
| `SquadEntity(P, sg, SCMD_BuildStructure, eg, false)` | [Works](localcommand.md#command-types), also as the first builders. For a wall, one villager per piece |

A ram in the field takes [another form](#build-a-ram-with-military-units).

Confirm: the foundation's `hp` rises faster. The new builders' `position` is at the site.

### Cancel a foundation

1. Take the unfinished building.
2. Cancel it and get the refund.

| Tried | Status |
|---|---|
| `Entity(P, eg, CMD_CancelConstruction)`, with the foundation as `eg` | [Works](localcommand.md#command-types) |

The game refunds only what it charged itself: a player's own placement, or a `Planned` one after its late charge, comes back in full ([live 4][l4], [live 5][l5]). For a foundation `Build` placed, the library's [`Cancel`](../../../interface.md#building) gives the cost back. On one the game charged, that would pay it twice.

Confirm: `GE_ConstructionCancelled` and the refund.

### Build a wall with a gate

The goal is a wall from a forest edge to the map edge with a gate in it.

1. Find the two ends. The forest end comes from the tree positions, the map end from the map size.
2. Order the wall from one end to the other.
3. Turn one segment into a gate, or place a gate on it.
4. Check for gaps.

| Step | Tried | Status |
|---|---|---|
| 2 | `PlayerSquadConstructFence(P, sg, bp, posStart, posEnd, false)` with the civ's palisade, `building_defense_palisade_<civ>` (HRE, French) | [Works](localcommand.md#player-functions), but free, so the library charges it: segments and bastions, no gap. Stone too |
| 2 | `PlayerPlaceAndConstructFencePlanned(P, bp, posStart, posEnd, false, true)` with `building_defense_palisade_ott`, then [builders](#add-builders-to-a-foundation) | [Works](localcommand.md#player-functions), but [charged late](#place-a-building) |
| 2 | `PlayerSquadConstructSlottedSpline(P, sg, bp, posStart, posEnd, false)` with the generic `building_defense_palisade` | [Inconclusive](localcommand.md#player-functions) |
| 3 | `EntityAbility(P, eg, core_convert_to_palisade_gate, false, false)` on an unfinished segment | [Works](localcommand.md#abilities): the gate opens |
| 3 | the same on a finished segment | [Failed](localcommand.md#abilities): nothing happens |
| 3 | `PlayerSquadConstructSlottedSplineReplacer(P, sg, bp, segmentPos, facingPos, false)` with `building_defense_palisade_gate_<civ>` or `building_defense_wall_gate_<civ>`, on a finished segment | [Works](localcommand.md#player-functions), but free. The old segment stands until the gate is done |

Players have built walls with gates. In the solo games `game_0003` and `game_0005` they [converted a wall](../../replay-files/recorder-issues.md#blueprint-changes-in-place-are-not-recorded), which keeps the segment's ID and changes its blueprint, for example from `building_defense_palisade_abb` to `building_defense_palisade_gate_abb`. In `game_0006` a gate was placed directly. An AI built 43 segments and 6 gates in 12-12 Ottoman.

Its cost is per piece. Whether a bastion costs anything depends on the wall ([live 11][l11] for both):

- **Stone:** a bastion costs the same as a segment, 25 stone: 1 segment and 2 bastions took 75. In the game recorded as 2026-12-12 08-28-16, an AI playing Zhu Xi paid for each wall on the tick its pieces appeared: on 6418 stone went from 130 to -45 for 5 segments and 2 bastions, on 7538 from 135 to 10 for 3 and 2, and on 9106 from 84 to -216 for 11 and 1.
- **Palisade:** a segment costs 7 wood and the bastions are free.
- **Gate:** 25 wood, or 50 stone. The ability charges what that is above the piece, 18 wood for a palisade. `SlottedSplineReplacer` charges nothing, so the library takes the cost.

The library's [`Build`](../../../interface.md#building) places and charges all of these. `Entity_GetFenceEntityCount` gives the segments only (seen for a palisade), so the check before placing adds an end piece at each end.

Not tried: `core_convert_to_gate` on an unfinished stone segment; what the game gives back when a gate made by the ability is cancelled; the other `Planned` variants.

Confirm: a foundation per segment, the gate's blueprint on one of them, no gap between the ends, and the resources fall.

### Repair a building

1. [Pick](#pick-actors) villagers and the damaged building.
2. Order the repair.

| Tried | Status |
|---|---|
| `SquadEntityAbility(P, sg, eg, villager_repair, false, false)` | [Works](localcommand.md#abilities) |
| `SquadEntity(P, sg, SCMD_DefaultAction, eg, false)` | [Inconclusive](localcommand.md#command-types) |

Not tried: several villagers at once.

Confirm: the building's `hp` rises, and a little wood goes.

### Repair a ram or siege with villagers

1. [Pick](#pick-actors) villagers and the damaged siege engine.
2. Order the repair. The engine should stand still.

| Tried | Status |
|---|---|
| `SquadSquadAbility(P, sg, sg2, villager_repair, false, false)` | [Works](localcommand.md#abilities) |

It is the same ability as for [a building](#repair-a-building), but a ram is a squad, so the target form differs.

Not tried: other siege engines. Ottoman handcannoneers have `infantry_repair`, also for siege.

Confirm: the ram's `hp` rises, and a little wood goes.

### Build a ram with military units

1. Research siege engineering if the civ needs it (`upgrade_siege_engineers` at a blacksmith for the French), and [pick](#pick-actors) infantry.
2. Order the ram near the target.
3. Send more units to help.

| Step | Tried | Status |
|---|---|---|
| 1 | `EntityUpgrade(P, eg, upgrade_siege_engineers, false, false)` | [Works](localcommand.md#entity-functions) |
| 2 | `PlayerSquadConstructBuilding(P, sg, bp, pos, facingPos, false)`, a spearman, the entity blueprint `unit_ram_3_<civ>` | [Works](localcommand.md#player-functions): charged by `Build`, it was finished and took a move ([live 11][l11]) |
| 3 | `SquadSquad(P, sg, SCMD_BuildStructure, sg2, false)`, with the ram as `sg2` | [Works](localcommand.md#command-types). A player's right-click sends the same type |

Players built three rams each in 12-12 English and 12-22 Hard. In the first, archers built them. The solo games `game_0003` and `game_0005` have [field-built rams and mangonels](../../replay-files/recorder-issues.md#misleading-events) too.

Not tried: step 3 with `queued` `true`.

Confirm: a ram squad appears with the foundation, and its `hp` rises to the maximum. It [may come without a `GE_BuildItemComplete`](../../replay-files/recorder-issues.md#misleading-events).

### Age up

1. Check the cost and choose the option.
2. Use the civ's way of ageing up:

| Way | Civs | Order | Status |
|---|---|---|---|
| Build a landmark | most | [place a building](#place-a-building) with the landmark's blueprint and many builders | [Works](localcommand.md#player-functions): an HRE and a French landmark took the player to age 2, and an English one, charged, to age 4 ([live 11][l11]) |
| Choose a commandery | Templar | `EntityUpgrade` with `upgrade_age_<age>_com_<1,2,3>_tem`, at the town center | [Probably](localcommand.md#entity-functions): `upgrade_age_dark_com_1_tem` started and was charged. The user ended the game before it finished |
| Research a wing | Abbasid, Ayyubid | `EntityUpgrade` on the House of Wisdom | Player only |
| Upgrade the Golden Tent | Golden Horde | `EntityUpgrade` with `upgrade_tent_<age>_<1,2>`, or `EntityAbility` with `age_up_feudal_mon_ha_gol` and its siblings | Untested |

The user says the wings and the tent are the same function as the Templar age-up, `EntityUpgrade`, sent to a different building.

The [recorder's notes](../../replay-files/recorder-issues.md) have the player's age-ups for the civs that were run.

The game places no second landmark while one is being built.

Not tried: a commandery watched until it finishes; a wing; the Golden Tent.

Confirm: `GE_UpgradeStart`, then `GE_UpgradeComplete` for `feudal_age`, `castle_age` or `imperial_age`.

## Movement

### Move a scout into fog of war

1. [Pick](#pick-actors) the scout and a point in the fog.
2. Move it. To cover ground, send several points.

| Tried | Status |
|---|---|
| `SquadMovePos(P, sg, pos, false, false, false, 0)`, to points out of sight | [Works](localcommand.md#squad-functions) (recording) |

Not tried: a point inside a forest or cliff in the fog; several points with `queued` `true`.

Confirm: `position`, and `visible` on what the scout uncovers. The recording doesn't mark fog itself, only the ground a team has [explored](../../../codemap/gamemod/aoe4ai2/terrain.md#explored-ground).

### Reposition or retreat units

| Tried | Status |
|---|---|
| `SquadMovePos(P, sg, pos, false, false, false, 0)` | [Works](localcommand.md#squad-functions) |
| `SquadSquad(P, sg, SCMD_Move, sg2, false)`, to a unit | [Works](localcommand.md#command-types) |

Not tried: `SquadMovePosFacing` to set the direction; several squads at once, with and without the `BeginSendingSquadCommandsAsFormation` and `End…` wrapper.

Confirm: `position`.

### Patrol

| Tried | Status |
|---|---|
| `SquadPos(P, sg, SCMD_AddPatrolPoint, pos, false)` | [Works](localcommand.md#command-types) |

Not tried: a second `SCMD_AddPatrolPoint` for a longer route.

Confirm: `position` goes out and comes back.

### Hold or stop

1. [Pick](#pick-actors) the units.
2. Hold, to stay and fight in place, or stop, to drop the current order.

| Tried | Status |
|---|---|
| `SquadExt(P, sg, SCMD_HoldPosition, 1, false)`, an idle unit | [Works](localcommand.md#command-types) |
| `Squad(P, sg, SCMD_HoldPosition, false)` | [Failed](localcommand.md#command-types): the order needs the `1` |
| `Squad(P, sg, SCMD_Stop, false)` | [Works](localcommand.md#command-types), about 1 s into a move |

Not tried: `0` in place of `1`, which may turn hold off; hold on a moving unit.

Confirm: `Squad_IsHoldingPosition` for hold. For stop, the unit stops short of its target.

### Change formation

| Tried | Status |
|---|---|
| `SquadAbility(P, sg, core_formation_spread, false, false)`, the staggered formation | [Works](localcommand.md#abilities) |
| same, `core_formation_line` and `core_formation_wedge` | [Works](localcommand.md#abilities) (recording: the units moved) |

Next: turning a formation off. In a recorded game a player did it with [`SCMD_StopAbility`](localcommand.md#abilities).

Not tried: a larger group that moves after each change.

Confirm: `GE_AbilityExecuted`, then the units' positions relative to each other.

## Combat

### Attack a chosen unit or building

1. [Pick](#pick-actors) the attackers and a visible target.
2. Order the attack.

| Target | Tried | Status |
|---|---|---|
| Unit | `SquadSquad(P, sg, SCMD_Attack, sg2, false)` | [Works](localcommand.md#command-types), a scout onto a ram |
| Building | `SquadEntity(P, sg, SCMD_Attack, eg, false)` | [Works](localcommand.md#command-types), a scout onto a house |
| Unit, from a tower, keep or town center | `EntitySquad(P, eg, CMD_AttackForced, sg)` | [Works](localcommand.md#command-types), an outpost onto a villager |
| same | `EntitySquad` with `CMD_Attack` or `CMD_AttackFromHold` | [Failed](localcommand.md#command-types): it keeps its own target |

A wild animal is a squad too: see [hunting](#hunt-deer-or-eat-sheep-and-carcasses).

The outpost had a villager garrisoned in it, which made it fire ([live 6][l6]).

Not tried: a target in the fog; a group of attackers.

Confirm: the unit's `order` is `attack` with the target's ID, and the target's `hp` falls. A building's target isn't recorded, so other attackers nearby can blur its result.

### Attack-move

| Tried | Status |
|---|---|
| `SquadPos(P, sg, SCMD_AttackMove, pos, false)` | [Works](localcommand.md#command-types), past an enemy too: one spearman fought a scout on the way (recording) |
| `SquadAttackMovePos(P, sg, SCMD_AttackMove, pos, "", false, false)` | [Failed](localcommand.md#squad-functions) |

Not tried: a large group.

Confirm: `Squad_IsAttackMoving`, `position`, and a fight on the way.

### Attack the ground

1. [Pick](#pick-actors) ranged units or siege that can attack the ground.
2. Order the attack on a point.

| Tried | Status |
|---|---|
| `SquadPos(P, sg, SCMD_Attack, pos, false)`, a mangonel | [Works](localcommand.md#command-types) |
| `SquadPositionAttack(P, sg, pos, false, false, "", false)` | [Failed](localcommand.md#attacking-the-ground): a mangonel walked to the point |

Not tried: archers; a point next to an own building or a sheep, to see damage.

Confirm: the player sees shots land, or something at the point loses `hp`.

### Garrison units inside a ram

1. Check that the ram can carry units. The French field-built `unit_ram_3_fre` can. Base data gives an unload ability only to some others, such as `unit_ram_ayy`, `unit_ram_cru` and `unit_siege_ram_3_lan`.
2. Send the infantry into it.

| Tried | Status |
|---|---|
| `SquadSquad(P, sg, SCMD_Load, sg2, false)` | [Works](localcommand.md#command-types) |

Units can go into an unfinished ram, which lets nobody out until it is finished ([live 12][l12]).

Not tried: a ram that is already full.

Confirm: the units' `garrison` names the ram, and the ram's `contents` lists them.

### Ungarrison units from a ram

1. Move the ram to where the units should get out.
2. Unload it.

| Tried | Status |
|---|---|
| `SquadPos(P, sg, SCMD_UnloadSquads, pos, false)`, with the ram as `sg` | [Works](localcommand.md#command-types) |

With `queued` `true` behind the ram's move, as the library's `Ungarrison` sends it with a position, everyone comes out on arrival ([live 12][l12]).

Not tried: one of several units inside.

Confirm: the units' `garrison` goes away.

## Garrison and religion

### Garrison villagers in the nearest building

1. [Pick](#pick-actors) the villagers.
2. Send them to a building you choose, or let Seek Shelter choose. One Seek Shelter order can split the group over several buildings.

| Tried | Status |
|---|---|
| `SquadEntity(P, sg, SCMD_Load, eg, false)`, into one building | [Works](localcommand.md#command-types) |
| `SquadSquadAbility(P, sg, sg, villager_town_bell, false, false)`, Seek Shelter with the villagers as their own target | [Works](localcommand.md#abilities) (recording): 5 went into an outpost and 3 into the town center |
| `SquadAbility(P, sg, villager_town_bell, false, false)` | [Failed](localcommand.md#abilities): it fires and does nothing |
| `SquadEntityLoad(P, sg, SCMD_Load, eg, false, false)`, only after the first call | [Inconclusive](localcommand.md#squad-functions) |

Not tried: a full building; the town center's own bell, `EntityAbility(P, eg, town_center_town_bell, false, false)`.

Confirm: `garrison` names the building.

### Ungarrison and return to previous work

1. After Seek Shelter, fire `villager_return_to_work`: it does both steps.
2. After any other garrison, unload the building, then send each villager back to the `gather_target` it had before.

| Step | Tried | Status |
|---|---|---|
| 1 | `SquadSquadAbility(P, sg, sg, villager_return_to_work, false, false)`, the villagers as their own target | [Works](localcommand.md#abilities) (recording): all 8 went back to their own farms |
| 2 | `EntityPos(P, eg, CMD_UnloadSquads, pos)` | [Works](localcommand.md#command-types) |
| 2 | `SquadEntity(P, sg, SCMD_Gather, eg, false)`, one call per villager | [Works](localcommand.md#command-types) (recording) |
| 2 | `Entity(P, eg, CMD_UnloadSquads)`, what the player's button sends | [Works](localcommand.md#command-types) |
| 2 | `Entity(P, eg, CMD_Unload)` | [Inconclusive](localcommand.md#command-types): nothing came out |

After an ordinary garrison `villager_return_to_work` works too. Sent unqueued to one of two villagers inside, it brought out just that one ([live 11][l11]). Villagers that weren't gathering go back to where they were sent in from and stand there ([live 12][l12]). The walk back starts 5 to 12 ticks after they come out, later for each further one of up to five let out together; more weren't recorded. An order before that replaces it, also a queued one; queued later, it waits ([live 13][l13]).

A player's own ungarrison button, `EntityCommandType(20)` with no target, sends the units to the building's rally: at a town center rallied onto a tree, the villager went there and gathered (the game recorded as 2026-12-12 08-28-16, ticks 3107 to 3164). The library's [`Ungarrison`](../../../interface.md#letting-units-out) is made to give the same result.

Without a rally, units let out stand beside the building. Orders queued behind a garrison that came first aren't done once the units were inside, whether they are let out or return to work, and neither does a return to work follow the rally ([live 12][l12]). A house queued so is placed and paid for, and not built ([live 13][l13]).

Confirm: `garrison` is gone, then `gather_target` equals the remembered one.

#### Direct orders to a unit inside

A plain unqueued order, such as a move, doesn't bring a unit out, and is lost ([live 12][l12]). The mod [keeps the library's orders](../../../interface.md#letting-units-out) to units inside until they are out.

An order takes effect from the second tick outside. On the first, the game's own walk out replaces it; on the second, the order replaces the walk, queued or not. Units inside a building or ram that is destroyed come out alive on that tick. No event tells of a unit that came out (`GE_SquadUnloaded` never fires), so poll for it ([live 12][l12]).

- `villager_return_to_work`, unqueued, does bring out the one villager it is sent to. Queued orders are [dropped](../data/failed_translations.md#orders-to-a-unit-inside).
- No recording has a `GE_SquadCommandIssued` for a unit inside.
- AI villagers leave a town center one at a time while others stay: 2026-12-12 13-51-58, ticks 5482 and 5650; 2026-12-22 09-50-30, ticks 3228 and 3676; 2026-12-23 10-10-02, ticks 5202 and 5300. AI orders fire no event, so which order did it isn't known.

### Pick up and deposit a relic

1. Send a monk to the relic.
2. Send it to an own religious building, or drop the relic on the ground.

| Step | Call or ability | Status |
|---|---|---|
| 1 | `SquadEntityAbility(P, sg, eg, pickup_relic, false, false)` | [Works](localcommand.md#abilities) |
| 1 | `SquadEntity(P, sg, SCMD_PickUpSimItem, eg, false)` | [Failed](localcommand.md#command-types) |
| 2 | `SquadEntityAbility(P, sg, eg, monk_statetree_deposit_relic, false, false)` | [Works](localcommand.md#abilities). Sent with `queued` `true` after the pickup, it didn't deposit |
| 2 | `SquadPosAbility(P, sg, pos, monk_statetree_drop_relic, false, false)`, at the monk's position | [Works](localcommand.md#abilities) |

Units that carry relics without a monk may use other abilities.

Confirm: the monk's `contents` lists the relic. Dropped, it leaves `contents` and stays on the ground; deposited, the relic goes to [`null`](../../replay-files/recorder-issues.md#a-carried-relic-moves-with-its-carrier).

### Capture a holy site, convert or heal

| Goal | Call or ability | Status |
|---|---|---|
| Capture a holy site | `SquadMovePos(P, sg, pos, false, false, false, 0)`, a monk onto the site | [Works](localcommand.md#squad-functions) |
| Capture a holy site | `EntityEntity(P, eg, CMD_RallyPoint, eg2)`, the monk's building onto the site | [Works](localcommand.md#command-types): the new monk walked there and captured it |
| Capture a holy site | `monk_capture_holy_site`, onto the site | [Player only](localcommand.md#abilities) |
| Convert | `SquadSquadAbility(P, sg, sg, monk_conversion, false, false)`, a monk carrying a relic, as its own target | [Works](localcommand.md#abilities): an enemy villager changed sides about 6 s later |
| Convert | `SquadAbility(P, sg, monk_conversion, false, false)` | [Failed](localcommand.md#abilities): it fires and does nothing |
| Heal | none: a monk near hurt units heals them by itself, one at a time | [Works](localcommand.md#abilities) (recording) |
| Heal a chosen unit | `monk_heal_target`, onto a friendly unit | [Player only](localcommand.md#abilities) |

Not tried: conversion's range; `SquadSquadAbility(P, sg, sg2, monk_heal_target, false, false)` on a damaged unit; `SquadEntityAbility(P, sg, eg, monk_capture_holy_site, false, false)` from a monk already out.

Confirm: the site's `capture` rises for 30 s, then its `owner` is the player; the converted unit's `owner`; the healed unit's `hp`.

From script, a capture shows in two ways, both used by the game's own `religious.scar`:

- `GE_StrategicPointChanged`, with the context fields `strategicPointEntity`, `strategicPointOwner`, `instigatorSquad` and `changeType`: 1 reverting, 2 secured, 3 uncaptured, 4 seized, 5 started capture. In [live 7][l7] it came with 5 at the start, and with 0, which that script doesn't list, and the owner when the site was captured.
- `Player_GetStrategicPointCaptureProgress(player, site)`, which the script takes as -1 to 1. It went from 0 to 1 in live 7.

## Abilities and other

### Use a unit or building ability

The actor and the target decide the function:

| Target | From a unit | From a building |
|---|---|---|
| None or itself | `SquadAbility(P, sg, bp, false, false)`: [Works](localcommand.md#abilities) (formations) | `EntityAbility(P, eg, bp, false, false)`: [Works](localcommand.md#abilities) (a market trade, a palisade gate, a Guild Hall mode) |
| Point | `SquadPosAbility(P, sg, pos, bp, false, false)`: [Works](localcommand.md#abilities) (`monk_statetree_drop_relic`) | `EntityPosAbility(P, eg, pos, bp, false, false)`: Untested |
| Unit, or itself for some abilities | `SquadSquadAbility(P, sg, sg2, bp, false, false)`: [Works](localcommand.md#abilities) (`force_dropoff`, `villager_town_bell`, `monk_conversion`) | `EntityTargetSquadAbility(P, eg, squadId, bp, false, false)`: Untested |
| Building or object | `SquadEntityAbility(P, sg, eg, bp, false, false)`: [Works](localcommand.md#abilities) (`pickup_relic`, `monk_statetree_deposit_relic`, `scout_drop_off_herd_at_entity`) | `EntityTargetEntityAbility(P, eg, entityId, bp, false, false)`: Untested |

Some abilities that seem to need no target, such as `force_dropoff`, `villager_town_bell` and `monk_conversion`, fire through `SquadAbility` but do nothing. Send them, and `villager_return_to_work`, with `SquadSquadAbility` and the squads as their own target.

One working ability shows that the function works, not that every ability with that target does. Test each one a journey needs.

A few civs also have abilities the player owns, for which `PlayerAbility` ([Inconclusive](localcommand.md#player-functions)) and `PlayerPosAbility` (Untested) exist. To switch an ability off, players send `SCMD_StopAbility` or `CMD_StopAbility`; from script, `SquadAbility` again or the direct [`Squad_StopAbility`](other-channels.md#direct-state-functions) are the candidates.

Next: `PlayerAbility` with an ability the player owns, as part of the [per-civ checks](#use-civ-specific-buttons-and-abilities).

Confirm: `GE_AbilityExecuted`, then the ability's own effect.

### Use civ-specific buttons and abilities

Some of these are buttons on a unit or building. Others have no button: they fire from an aura, a unit nearby or another action, and need the unit in the right place instead of an order. The base data doesn't say which is which, so check each in the game.

By type:

| Type | Examples | Send with |
|---|---|---|
| Toggle or mode | Chinese automatic tax, Zhu Xi's Temple of the Sun, Golden Horde edicts, Byzantine shield wall and cistern | `SquadAbility` or `EntityAbility`; see [switching production](#switch-what-a-building-produces) |
| Burst with no target | English campfire, leader rallies, Rus Gallop, Malian festivals, Byzantine Triumph | `SquadAbility` or `EntityAbility` |
| Aimed at a point | English palings, Mongol signal arrows and falcon, Shinobi Shunshin | `SquadPosAbility` |
| Aimed at a unit or building | Chinese Supervise and Collect Tax, HRE Holy Inspiration, Jin Bribe | `SquadEntityAbility` or `SquadSquadAbility` |
| Buy or hire | Ayyubid trade wing, Templar pilgrim loans, Rus tributes | `EntityAbility` |
| Pack, unpack, transform | Mongol buildings, Golden Horde carts, Sengoku yatai, Ayyubid villager and trader swaps | `EntityAbility` or `SquadAbility` |
| Special added to the player UI | Ottoman vizier points | `PlayerUpgrade` |
| No button | auras, passive healing, automatic spawns | none: place the unit or building |

An upgrade that a building offers isn't one of these, even when it is a choice only one civ has: Abbasid wings and Templar commanderies are [age-ups](#age-up), sent like any [research](#research-a-technology).

The types, and the function for each, are inferred from the abilities' names and descriptions. [localcommand.md](localcommand.md#civ-abilities-seen-in-players-games) lists the ones seen in players' games.

By civ, from the [civ pages](../../../codemap/gamemod/aoe4ai2/civs/readme.md), which give each ability's blueprint, description and carriers. The columns are the base data's own kinds. Always-on abilities and naval ones are left out, and so are abilities most civs share. Some listed for a civ come from mercenaries it can hire, and some may be unused.

| Civ | Toggles | Timed | Modal |
|---|---|---|---|
| [Abbasid](../../../codemap/gamemod/aoe4ai2/civs/abbasid.md) |  | Proselytize |  |
| [Ayyubid](../../../codemap/gamemod/aoe4ai2/civs/ayyubid.md) | Desert Raider Bow, Desert Raider Blade, Swap Weapon (Incendiary), Swap Weapon (Kinetic) | Mass Heal, Structural Reinforcements | Buy Food, Hire Bedouin Skirmisher, Buy Stone, Hire Bedouin Swordsman, Hire Trader, Hire Villager, Buy Wood |
| [Byzantine](../../../codemap/gamemod/aoe4ai2/civs/byzantine.md) | Desert Raider Bow, Desert Raider Blade, Automatic Pilgrim Flask, Conscriptio, Dialecticus, Praesidium, Gathering, Setup Camp, Leave Shield Wall, Shield Wall | Activate Stealth, Akritoi Defense, Pilgrim Flask, Fortitude, Artillery Shot, Place Palings, Triumph, Gallop, Arrow Volley, Berserking | Trample, Deploy Pavise, Greek Fire |
| [Chinese](../../../codemap/gamemod/aoe4ai2/civs/chinese.md) | Automatic Tax Collection | Imperial Spies | Supervise, Collect Tax, Return Tax |
| [English](../../../codemap/gamemod/aoe4ai2/civs/english.md) | Setup Camp | Setup Camp, Place Palings, Armor, Charge, Movement, Reload Speed, Arrow Volley | `militarization_vil_equip_weapons_statetree_eng` |
| [French](../../../codemap/gamemod/aoe4ai2/civs/french.md) |  | Artillery Shot, Attack Speed, Armor, Healing, Movement, Sunder | Deploy Pavise |
| [Golden Horde](../../../codemap/gamemod/aoe4ai2/civs/golden_horde.md) | Beachhead, Disable Beachhead, Production Speed Edict, Defensive Aura Edict, Speed Aura Edict, Kharash Edict, Stockyard Edict | Call Rus Tributes, Golden Horde Rally, Horseman Ovoo Rally, Debuff Arrow, Glorious Charge, Scouting Falcon | Advance to the Castle Age (III), Advance to the Feudal Age (II), Advance to the Imperial Age (IV), Unload Garrison, Sacrifice Relic for Ovoo, Unpack Blacksmith, Unpack Stables, Unpack Barracks, Unpack Archery Range, Unpack Prayer Tent, Unpack Siege Workshop |
| [HRE](../../../codemap/gamemod/aoe4ai2/civs/hre.md) | Automatic Heal/Inspire | Caracole, Emergency Repairs | Holy Inspiration |
| [Japanese](../../../codemap/gamemod/aoe4ai2/civs/japanese.md) |  | Buddhist Conversion, Nehan Conversion | Sohei's Sutra, Place Yorishiro, Shunshin, Sabotage, Spy, Treasure Caravans, Build Trade Post, Five Mountain Ministries |
| [Jeanne d'Arc](../../../codemap/gamemod/aoe4ai2/civs/jeanne_darc.md) |  | Artillery Shot | Holy Wrath, Return of the Saint, Divine Arrow, Deploy Pavise |
| [Jin Dynasty](../../../codemap/gamemod/aoe4ai2/civs/jin_dynasty.md) |  | Spiritual Awakening | Bribe, Establish Tributary, Flower Garden |
| [Lancaster](../../../codemap/gamemod/aoe4ai2/civs/lancaster.md) |  | Setup Camp, Rally Once More | Synchronized Shot |
| [Macedonian](../../../codemap/gamemod/aoe4ai2/civs/macedonian.md) | Bogmaðr Production, Riddari Production, Atgeirmaðr Production, Varangian Guard Production | Artillery Shot, Berserking, Unwavering Focus, Thrown Axes, Stronger Together, Beserking | Cistern's Favor, Trample |
| [Malian](../../../codemap/gamemod/aoe4ai2/civs/malian.md) |  | Activate Stealth, Food Festival, Military Festival, Siege Festival |  |
| [Mongol](../../../codemap/gamemod/aoe4ai2/civs/mongol.md) | Pack Up, Unpack | Setup Camp, Construction, Imperial Falcon, Charge Arrow, Raiding Arrow, Production, Scouting Falcon, Attack Speed Arrow, Defense Arrow, Maneuver Arrow | `khan_drop_off_all_at_entity`, Herd Sheep to Building |
| [Order of the Dragon](../../../codemap/gamemod/aoe4ai2/civs/order_of_the_dragon.md) |  | Emergency Repairs | Holy Inspiration |
| [Ottoman](../../../codemap/gamemod/aoe4ai2/civs/ottoman.md) | Attack Drums, Melee Defense Drums, Ranged Defense Drums, `sipahi_weapon_change_ott` | Fortitude | Patch Job, Unload Garrison, Ungarrison All Units |
| [Rus](../../../codemap/gamemod/aoe4ai2/civs/rus.md) |  | Gallop, Gunpowder Reload Speed, Healing, Production, Double Time |  |
| [Sengoku](../../../codemap/gamemod/aoe4ai2/civs/sengoku.md) | `add_to_matsuri_jpn_ha_sen`, Change Retainer Production, Unpack into Matsuri | Buddhist Conversion, Redirect Yatai, `matsuri_call_yatai_toggle_off_jpn_ha_sen`, Nehan Conversion, Shinobi Scout, Shinobi Ambush | Set Home Matsuri |
| [Sultanate](../../../codemap/gamemod/aoe4ai2/civs/sultanate.md) |  | Forced March, Mapping |  |
| [Templar](../../../codemap/gamemod/aoe4ai2/civs/templar.md) |  | Charge, Pilgrim Loan (Large), Pilgrim Loan (Medium), Pilgrim Loan (Small), Relentless Attack, Templar Assault, The King's Rally | Pilgrim Destination |
| [Tughlaq](../../../codemap/gamemod/aoe4ai2/civs/tughlaq.md) |  | Appoint a Governor, Trample, Field Repair Site, Worker Elephant | Ajmer Benefactor, Bhakkar Benefactor, Jalor Benefactor, Multan Benefactor, Sehwan Benefactor, Uch Benefactor, Heal |
| [Zhu Xi](../../../codemap/gamemod/aoe4ai2/civs/zhu_xi.md) | Divine Defense, Divine Vitality, Divine Haste, Divine Charge, Automatic Tax Collection, Provincial Levy, Ranged Specialists, Imperial Retinue, City Guard | Ming Dynasty, Song Dynasty, Tang Dynasty, Yuan Dynasty | Supervise, Collect Tax, Return Tax |

Other civ actions that aren't in this list, because the base data files them as always-on or as upgrades: Abbasid golden ages, Ayyubid villager and trader swaps, French and Jeanne trade resource choice, Ottoman vizier points.

The Mongol row's Pack Up (`pack_landmark_mon`) and Unpack (`unpack_building_wonder_age3_stupa_mon`) are landmark abilities, and no Mongol unit or building carries them in the base data. Ordinary buildings use `pack_building_mon` and `unpack_building_*`, which the civ page doesn't list. In `game_0024` the player [ordered the unpacking](localcommand.md#civ-abilities-seen-in-players-games) on the packed building's squad with the building as target, which fits `SquadEntityAbility` (inferred).

| Tried | Status |
|---|---|
| `EntityAbility(P, eg, bp, false, false)` with the French Guild Hall's `toggle_guild_hall_resource_stone_fre` and `guild_hall_collect_resources_fre` | [Works](localcommand.md#abilities) (recording) |
| `PlayerUpgrade(P, upgrade_timariots_ott, false, false)`, an Ottoman vizier point | [Works](localcommand.md#player-functions) |

A vizier point can be spent while the player's [`command` resource](../../../codemap/gamemod/aoe4ai2/recorder.md#player-fields) is 1. The blueprint's name may not match the name in the game: `upgrade_timariots_ott` is Akinji System ([others](../data/run_report.md#live-session-4-2026-12-25-ottoman-age-i-to-ii-against-an-easy-ai)).

Next: civ by civ, each in its own issue, the abilities the player owns included. A first one to try is `SquadEntityAbility(P, sg, eg, official_supervise_building_target_chi, false, false)`, since the function works for relics.

Confirm: `GE_AbilityExecuted`, then the effect. For a vizier point, `GE_UpgradeComplete`, and `command` falls to 0. The [`toggle_*` modes](../../replay-files/recorder-issues.md#misleading-events) don't show in the state.

### Delete my own unit or building

| Tried | Status |
|---|---|
| `Squad(P, sg, SCMD_Destroy, false)`, a unit | [Works](localcommand.md#command-types) |
| `Entity(P, eg, CMD_Destroy)`, a finished building | [Works](localcommand.md#command-types) |

Not tried: `EntityAbility(P, eg, core_building_scuttle, false, false)` and `SquadAbility(P, sg, core_unit_death, false, false)`, to see whether both ways behave alike.

The game refunds a player's own delete of an unfinished building, but probably not one placed by `Build`, which it never charged for (inferred, not tested). So the library's [`Delete`](../../../interface.md#building) cancels it and gives the cost back.

Confirm: the item goes to `null`.

### Surrender

It ends the game, so it has to be the last step of a session.

| Tried, in games with no opponent | Status |
|---|---|
| `Surrender_OnSurrenderMatchRequested()`, the game's own function, after the `PlayerExt` call below | [Works](other-channels.md#network-events-and-game-scripts): the game ended as a loss |
| `PlayerExt(P, P, PCMD_Surrender, 1, false)` | [Inconclusive](localcommand.md#command-types): it marked the player as surrendered, but the game went on |
| `Player(P, P, PCMD_Surrender)` | [Inconclusive](localcommand.md#command-types): the surrender showed in the chat, but the game went on |

Not tried: `Surrender_OnSurrenderMatchRequested()` alone, which the [game's scripts](other-channels.md#how-a-surrender-runs) say is enough; the same with an opponent.

Confirm: the game ends with a loss. `Player_IsSurrendered` only shows that the player is marked as surrendered.

#### Surrender for another player

`Surrender_OnSurrenderMatchRequested()` works only for the local player. The library's `Surrender` sends `Surrender_Notify(P)`, which works for any. `SurrenderBy(way)` in [`commands.py`](../code/commands.py) sends the others, whose expected results are from the [game's scripts](other-channels.md#how-a-surrender-runs):

| # | `way` | Call | Status | Seen or expected |
|---|---|---|---|---|
| 1 | none: `Surrender` | `Surrender_Notify(P)` | Works | The player is defeated and loses everything, with all the log lines the Watcher reads, and the others play on ([live 11][l11]) |
| 2 | `defeated` | `Core_SetPlayerDefeated(P, Surrender_LoserPresentation, WR_SURRENDER)` | Untested | The same, without the "surrendered" message |
| 3 | `broadcast` | `Command_PlayerBroadcastMessage(P, P, network_events["Surrender_Notify"], "")` | Untested | The same as 1, and the only one that would reach every machine in multiplayer, if the game accepts a message for another player |
| 4 | `lose` | `World_SetPlayerLose(P)` | Untested | The `.api` says it sets the lose state and kills the player. No `Core_` lines, so the player is missing from the Watcher's `losers`, and the scripts still count it as active, so nobody wins |
| 5 | `kill` | `World_KillPlayer(P, KPR_Lost)` | Works, with gaps | Only the `killed` line, with the same gaps as 4. `Surrender_Notify(P)` after it adds the `defeated` line ([live 11][l11]) |

In multiplayer, 1, 2, 4 and 5 run on one machine only, which would probably desync the game. `PCMD_Surrender` isn't a candidate: it only marks the player.

[r1]: ../data/run_report.md#run-1-2026-11-23-hre-age-ii-no-opponent
[r2]: ../data/run_report.md#run-2-2026-11-24-japanese-monitor-only
[r3]: ../data/run_report.md#run-3-2026-11-24-byzantine-macedonian-and-english-age-iii
[l1]: ../data/run_report.md#live-session-1-2026-12-24-hre-age-i-to-ii-no-opponent
[l2]: ../data/run_report.md#live-session-2-2026-12-24-french-age-i-to-iii-no-opponent
[l3]: ../data/run_report.md#live-session-3-2026-12-24-templar-age-i-no-opponent
[l4]: ../data/run_report.md#live-session-4-2026-12-25-ottoman-age-i-to-ii-against-an-easy-ai
[l5]: ../data/run_report.md#live-session-5-2026-12-26-english-age-i-no-opponent
[l6]: ../data/run_report.md#live-session-6-2026-12-26-english-against-an-intermediate-ai
[l7]: ../data/run_report.md#live-session-7-2026-12-28-english-no-opponent
[l8]: ../data/run_report.md#live-session-8-2026-12-29-english-against-an-idle-ai
[l10]: ../data/run_report.md#live-session-10-2026-12-30-english-against-an-idle-ai
[l11]: ../data/run_report.md#live-session-11-2026-12-31-english-against-three-idle-ais
[l12]: ../data/run_report.md#live-session-12-2027-01-01-english-against-an-idle-ai
[l13]: ../data/run_report.md#live-session-13-2027-01-01-english-against-an-idle-french-ai
[l14]: ../data/run_report.md#live-session-14-2027-01-02-english-against-an-ai
