# Player journeys

What a player wants to do, the steps it takes, and which commands we have for each step. Use the index to see what isn't covered yet.

This file decides what works: its labels are the verdict on a journey, a step, or a call used for that step. [localcommand.md](localcommand.md) holds the facts they rest on. Its own labels are about a function, command type or ability in general, so they can differ from the label for one use here. The channels nobody has tried are in [ai.md](ai.md) and [other-channels.md](other-channels.md).

Naval play isn't covered for now: ships, docks, fishing, transports and naval abilities have no entries.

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

A journey's status is in the index only and covers the whole journey, so one with a working first step can still be "Partly".

## Index

**Economy**

| Journey | Status | What's missing |
|---|---|---|
| [Reassign villagers to a resource](#reassign-villagers-to-a-resource) | Works | Idle and busy villagers. Stone and farms weren't tried |
| [Force villagers to drop off](#force-villagers-to-drop-off) | Works | A gather order onto the drop-off building. The villagers then stand idle. The `force_dropoff` ability is inconclusive |
| [Hunt deer, or eat sheep and carcasses](#hunt-deer-or-eat-sheep-and-carcasses) | Partly | Sheep work. Deer, boar and carcasses were never sent from script |
| [Move or stop sheep by hand](#move-or-stop-sheep-by-hand) | Player only | Moving works on units. Stopping was sent only to units that were already idle. Neither was sent to a sheep |
| [Drop off the scout's sheep at a town center](#drop-off-the-scouts-sheep-at-a-town-center) | Untested | Never sent from script, nor seen from a human. AI opponents use the ability |
| [Buy or sell at the market](#buy-or-sell-at-the-market) | Partly | Buying works, one trade per script. Selling failed once and wasn't retried |
| [Run a trade route](#run-a-trade-route) | Works | Through the market's rally onto a trade post. The direct trade order wasn't sent |
| [Send tribute](#send-tribute) | Untested | The arguments aren't known. One recorded game had an ally (`game_0014`), and its notes mention no tribute |

**Production**

| Journey | Status | What's missing |
|---|---|---|
| [Queue villagers and rally them to a resource](#queue-villagers-and-rally-them-to-a-resource) | Works | Onto gold |
| [Queue military units and rally them to a point](#queue-military-units-and-rally-them-to-a-point) | Works | A rally into the fog or onto an enemy building wasn't tried |
| [Change a rally, or rally onto a friendly unit](#change-a-rally-or-rally-onto-a-friendly-unit) | Partly | Rallies to a point, a resource, a holy site and a trade post work. A rally onto a unit was sent but nothing could read it |
| [Keep buildings producing without a break](#keep-buildings-producing-without-a-break) | Partly | Queueing at several buildings in one script works. Queueing again as each queue empties wasn't tried |
| [Cancel a queued unit or research](#cancel-a-queued-unit-or-research) | Failed | Every player command tried did nothing, though players do this all the time |
| [Research a technology](#research-a-technology) | Works | At a barracks |
| [Switch what a building produces](#switch-what-a-building-produces) | Player only | Never sent from script |

**Building**

| Journey | Status | What's missing |
|---|---|---|
| [Place a building](#place-a-building) | Works | One villager, one house, open ground near the town center |
| [Build a house, then a mining camp with one villager](#build-a-house-then-a-mining-camp-with-one-villager) | Partly | The first building works. A queued second one was never sent |
| [Place several farms with many villagers](#place-several-farms-with-many-villagers) | Partly | Many builders on one building works. Several sites weren't tried |
| [Add builders to a foundation](#add-builders-to-a-foundation) | Player only | Never sent from script |
| [Cancel a foundation](#cancel-a-foundation) | Player only | Never sent from script |
| [Build a wall with a gate](#build-a-wall-with-a-gate) | Works | A palisade, with a segment converted to a gate before it was finished. Stone walls weren't tried |
| [Repair a building](#repair-a-building) | Inconclusive | The villager was already busy when both calls went out |
| [Repair a ram or siege with villagers](#repair-a-ram-or-siege-with-villagers) | Untested | No run or recorded game has it |
| [Build a ram with military units](#build-a-ram-with-military-units) | Player only | Never sent from script |
| [Age up](#age-up) | Partly | Building a landmark works. Ageing up by research wasn't tried |

**Movement**

| Journey | Status | What's missing |
|---|---|---|
| [Move a scout into fog of war](#move-a-scout-into-fog-of-war) | Probably | Moves work, but no run noted whether the target was in the fog |
| [Reposition or retreat units](#reposition-or-retreat-units) | Works | A plain move to a point or a friendly unit |
| [Patrol](#patrol) | Works | Between the unit and one point |
| [Hold or stop](#hold-or-stop) | Partly | Stop works on a moving unit. Hold was sent only to idle units |
| [Change formation](#change-formation) | Inconclusive | Two of the three were sent, and nothing reads formation |

**Combat**

| Journey | Status | What's missing |
|---|---|---|
| [Attack a chosen unit or building](#attack-a-chosen-unit-or-building) | Player only | The probe never had an opponent |
| [Attack-move](#attack-move) | Works | To a point |
| [Attack the ground](#attack-the-ground) | Works | A mangonel. Damage to a target wasn't checked |
| [Garrison units inside a ram](#garrison-units-inside-a-ram) | Untested | No run or recorded game has it |
| [Ungarrison units from a ram](#ungarrison-units-from-a-ram) | Untested | No run or recorded game has it |
| [Load or unload other siege](#load-or-unload-other-siege) | Player only | Never sent from script. Siege towers haven't been seen at all |

**Garrison and religion**

| Journey | Status | What's missing |
|---|---|---|
| [Garrison villagers in the nearest building](#garrison-villagers-in-the-nearest-building) | Works | One call. The town bell wasn't tried |
| [Ungarrison and return to previous work](#ungarrison-and-return-to-previous-work) | Partly | Unloading toward a point works. Going back to work wasn't tried |
| [Pick up and deposit a relic](#pick-up-and-deposit-a-relic) | Works | Dropping a relic on the ground wasn't tried |
| [Capture a holy site, convert or heal](#capture-a-holy-site-convert-or-heal) | Partly | A monk rallied onto a holy site captured it. Conversion fires, but its effect on an enemy wasn't seen. Healing wasn't tried |

**Abilities and other**

| Journey | Status | What's missing |
|---|---|---|
| [Use a unit or building ability](#use-a-unit-or-building-ability) | Works | With no target, from a unit or a building, and from a unit onto a building or object. Abilities aimed at a point or a unit weren't tried |
| [Use civ-specific buttons and abilities](#use-civ-specific-buttons-and-abilities) | Player only | Many were seen in players' games. None was sent from script |
| [Delete my own unit or building](#delete-my-own-unit-or-building) | Partly | Deleting a unit works. A building wasn't tried |
| [Surrender](#surrender) | Inconclusive | It showed in the chat, but a game with no other player went on |

## How to read an entry

Calls leave out the `LocalCommand_` prefix. `P` is the player, `sg` and `sg2` are SGroups, `eg` and `eg2` are EGroups, `pos` is a position and `bp` a blueprint. Booleans and other arguments are written as sent; [Arguments](localcommand.md#arguments) says what they mean. Each label links to the section of localcommand.md with the facts behind it. A call under "Next" has never been sent, or has never been sent in a way that shows a result.

Runs are [run 1][r1], [run 2][r2] and [run 3][r3], and the live session [live 1][l1]. Recorded games go by the names in [localcommand.md](localcommand.md#evidence).

## Shared steps

### Pick actors

Put squads in an SGroup and buildings in an EGroup; every function that takes actors wants a group. The probe picked them by control group, by selection and by type, nearest first, and all three worked. To take `X` villagers, prefer idle ones, then the nearest to the target.

Remember each villager's `gather_target` before moving it, if it has to go back to work later. No getter gives a unit's previous job.

### Find a target

- **Resources:** wood, food and gold nodes were found by type, nearest first. Trees, mines and berries are entities. Sheep, deer and their carcasses are squads, so they need the [`SquadSquad…` form](localcommand.md#command-types).
- **Neutral targets:** relics, trade posts and holy sites belong to no player.
- **Ground:** a position has to be on the map. For a building it also has to be free and visible. A site that isn't is turned down without an error ([live 1][l1]). Straggler trees don't block a site; forest trees do. Don't put the site exactly under the builder, which makes the facing degenerate.
- **Blueprints:** use the civ's own name, such as `building_econ_mining_camp_control_hre`. The generic name resolves but may not be buildable, and a short type name such as `mining_camp` can resolve to another building. A wrong blueprint, too, is turned down without an error.

`Misc_GetMouseOnTerrain` gives the map origin both from the dev console ([run 1][r1]) and from a command script ([live 1][l1]), so a target can't come from the mouse.

### Find a capable producer

Choose the building by what it can produce, and check it is finished. Don't use the selection, which [sent orders to the wrong building](localcommand.md#entity-functions) in run 3. To check a building took an item, compare `Entity_GetProductionQueueSize` before and after.

### Queued orders

A second order after the first, as with shift-click, needs `queued` set to `true`. The recordings don't mark shift-queued orders. In [live 1][l1], a garrison queued after a relic deposit worked. A deposit queued after a pickup, and a gather queued after `force_dropoff`, didn't visibly happen. The other way is to wait for the first order to finish and then send the next.

### Confirm the result

| Signal | Shows |
|---|---|
| `gather_target` | what a villager is gathering |
| `position` | movement, and garrisoning: a garrisoned squad sits at the building's centre |
| `garrison` | which building or unit a squad is inside |
| `rally` | a building's rally. A rally set by script shows only as a position, if at all ([live 1][l1]) |
| `held_item` | a carried relic |
| `hp` | repair and damage |
| player resources | cost, refund, market, tribute |
| `GE_ConstructionStart`, `GE_ConstructionComplete`, `GE_ConstructionCancelled` | buildings |
| `GE_UpgradeStart`, `GE_UpgradeComplete` | research and age-ups. `GE_UpgradeCancelled` counts only without a `GE_UpgradeComplete` on the same tick |
| `GE_BuildItemComplete` | a unit came out, but [not who ordered it](../../replay-files/recorder-issues.md#misleading-events) |
| `GE_AbilityExecuted` | the ability fired, not that it had an effect |
| `GE_*CommandIssued` | the player's own orders only: script orders fire none ([live 1][l1]) |
| `GE_TradeRouteCompleted` | a trader finished a trip |

Fields are described in [recorder.md](../../../codemap/gamemod/aoe4ai2/recorder.md#entity-fields). Nothing recorded shows an unfinished production queue, what a villager is carrying, a unit's current order or attack target, its shift-queued orders, or its formation. From script, `Squad_IsIdle`, `Squad_HasActiveCommand`, `Squad_IsHoldingPosition`, `Squad_IsAttacking`, `Squad_IsAttackMoving` and `Entity_GetProductionQueueSize` can fill some of those gaps.

## Economy

### Reassign villagers to a resource

1. [Pick](#pick-actors) `X` villagers and [find](#find-a-target) the resource.
2. Send them to gather.

| Tried | Status |
|---|---|
| `SquadEntity(P, sg, SCMD_Gather, eg, false)`, idle villagers | [Works](localcommand.md#command-types) |
| same, villagers already busy | [Inconclusive](localcommand.md#command-types) |
| `SquadSquad(P, sg, SCMD_Gather, sg2, false)`, villagers busy on wood, onto a sheep | [Works](localcommand.md#command-types) |

A villager's current order doesn't block the new one.

Next: stone; a farm.

Confirm: `gather_target` names a node of the new resource.

### Force villagers to drop off

1. [Pick](#pick-actors) villagers that carry something.
2. Fire the drop-off ability. Its description says they go to the nearest drop-off and then return to their current action.

| Tried | Status |
|---|---|
| `SquadEntity(P, sg, SCMD_Gather, eg, false)` onto the drop-off building | [Works](localcommand.md#command-types); the villagers then stand idle |
| `SquadAbility(P, sg, force_dropoff, false, false)` | [Inconclusive](localcommand.md#abilities): it fires, but no drop-off was seen |

Next: `force_dropoff` on villagers gathering far from their drop-off, watching whether they walk to it and back; a queued gather after the `SquadEntity` drop-off, to send them back to work.

Confirm: the player's resources rise as the villager reaches the building. The carried amount can't be read.

### Hunt deer, or eat sheep and carcasses

1. [Pick](#pick-actors) villagers and find the animal.
2. Send them to gather it.

| Target | Tried | Status |
|---|---|---|
| Own sheep (a squad) | `SquadSquad(P, sg, SCMD_Gather, sg2, false)` | [Works](localcommand.md#command-types) |
| Deer | not tried | [Player only](localcommand.md#command-types) |
| Boar | not tried | Untested |
| Carcass of a sheep or deer | not tried | [Player only](localcommand.md#command-types) |

Next: the sheep call on a deer, a boar and a carcass. A scout has its own `pickup_carcass`, `drop_attached_entity` and `scout_set_dropoff_target` abilities.

Confirm: `gather_target` names the animal or its carcass.

### Move or stop sheep by hand

1. Put the sheep's squad in an SGroup.
2. Move it, or stop it so that it no longer follows the scout.

Players give sheep both orders, `SCMD_Move` and `SCMD_Stop`: [Player only](localcommand.md#command-types).

Next: `SquadMovePos(P, sg, pos, false, false, false, 0)` and `Squad(P, sg, SCMD_Stop, false)` on a sheep that is following a scout.

Confirm: the sheep's `position` reaches the point, or stays put while the scout moves on.

### Drop off the scout's sheep at a town center

1. Take the scout that has sheep following it, and the town center, mill or other scout to leave them at.
2. Fire the scout's herd ability on that building.

The ability is `scout_drop_off_herd_at_entity`: [Untested](localcommand.md#abilities).

Next: `SquadEntityAbility(P, sg, eg, scout_drop_off_herd_at_entity, false, false)`. Its target can also be a scout, which would need `SquadSquadAbility`. Mongol khans have `khan_drop_off_herd_at_entity`. The plain alternative is to walk the scout to the town center and [stop the sheep](#move-or-stop-sheep-by-hand).

Confirm: the sheep's `position` settles by the building.

### Buy or sell at the market

1. Find an own, finished market.
2. Fire the market's ability for the resource.

| Tried | Status |
|---|---|
| `PlayerAbility(P, P, core_market_buy_food, false)`, and `core_market_sell_wood` | [Inconclusive](localcommand.md#player-functions), and can't do this step: the market owns these abilities, not the player |
| `EntityAbility(P, eg, core_market_sell_wood, false, false)` | [Failed](localcommand.md#abilities), on a single try |
| `EntityAbility(P, eg, core_market_buy_wood, false, false)` | [Works](localcommand.md#abilities), one trade per script |

Several calls in one script make only one trade, so each trade needs its own script.

Next: a sale again, now that buying works; several trades in one script with the `_bulk` abilities or with `queued` `true`.

Confirm: one resource falls and another rises.

### Run a trade route

1. Get a trader from a market.
2. Send it to a neutral trade post or an ally's market. It then repeats the trip itself.
3. For French and Abbasid traders, choose the resource they bring back, with a `toggle_trade_resource_<res>` ability.

| Tried | Status |
|---|---|
| `EntityEntity(P, eg, CMD_RallyPoint, eg2)`, the market onto a trade post, before the trader came out | [Works](localcommand.md#command-types) |
| `SquadEntity(P, sg, SCMD_Trade, eg, false)`, the order players send | not tried: [Player only](localcommand.md#command-types) |

Next: `SCMD_Trade` on a trader already out.

Confirm: `GE_TradeRouteCompleted`, and the income.

### Send tribute

1. Choose the ally, the resource and the amount.
2. Send the tribute.

Next: `PlayerExt(P, ally, PCMD_ResourceDonation, amount, false)`, though nothing says where the resource type goes; the game's own [tribute functions](other-channels.md#network-events-and-game-scripts).

Confirm: both players' resources. The tax may take a share.

## Production

### Queue villagers and rally them to a resource

1. [Find](#find-a-capable-producer) the town center.
2. Queue one villager per call, `X` times.
3. Rally the town center onto the resource, so new villagers start gathering. At a bare point they may stand idle.

| Step | Call | Status |
|---|---|---|
| 2 | `EntityBuildSquad(P, eg, bp)`, one villager | [Works](localcommand.md#entity-functions) |
| 3 | `EntityPos(P, eg, CMD_RallyPoint, pos)`, onto a point | [Works](localcommand.md#command-types) |
| 3 | `EntityEntity(P, eg, CMD_RallyPoint, eg2)`, onto a resource | [Works](localcommand.md#command-types), onto gold |

Next: step 2 repeated `X` times in one script; step 3 on a tree.

Confirm: the queue size grows by `X`, food falls, and the new villagers get a `gather_target`.

### Queue military units and rally them to a point

1. [Find](#find-a-capable-producer) a building that makes the unit.
2. Queue one unit per call, `X` times.
3. Rally the building to the point, such as the enemy town center.

| Step | Tried | Status |
|---|---|---|
| 2 | `EntityBuildSquad(P, eg, bp)`: a spearman at a barracks, a mangonel at a siege workshop | [Works](localcommand.md#entity-functions) |
| 3 | `EntityPos(P, eg, CMD_RallyPoint, pos)` | [Works](localcommand.md#command-types) |

Next: a rally to a point in the fog; a rally onto an enemy building with `EntityEntity`, which [a player did](localcommand.md#command-types).

Confirm: queue size, resources, then the new units' `position`.

### Change a rally, or rally onto a friendly unit

1. Choose the building and the new target.
2. Send the rally again. The new one replaces the old.

| Target | Call | Status |
|---|---|---|
| Point | `EntityPos(P, eg, CMD_RallyPoint, pos)` | [Works](localcommand.md#command-types) |
| Own unit | `EntitySquad(P, eg, CMD_RallyPoint, sg)` | [Inconclusive](localcommand.md#command-types) |
| Resource, holy site, trade post | `EntityEntity(P, eg, CMD_RallyPoint, eg2)` | [Works](localcommand.md#command-types) |
| Relic, own building, the building itself | same | [Player only](localcommand.md#command-types) |

Next: `EntitySquad` onto a scout that then moves, watching where new units go; `EntityEntity(P, eg, CMD_RallyPoint, eg)` with the building as its own target, which may clear the rally.

Confirm: where the next unit goes. `rally` shows a script's rally only as a position, if at all.

### Keep buildings producing without a break

The goal is constant production: no producing building stands idle while it could be making something.

1. List the finished buildings that should keep producing.
2. Queue the next unit you can afford at each.
3. Whenever a queue runs out, queue again.

Steps 1 and 2 are the two journeys above. Queueing at several buildings in one script [works](localcommand.md#entity-functions) ([live 1][l1]). Commit `4c9c647` in the aoe4-ai repo added a loop that queues villagers at every town center.

Step 3 needs to know when a queue runs out, which the recording doesn't show: count what was queued against `GE_BuildItemComplete`, or read `Entity_GetProductionQueueSize` from script.

Next: step 3 over several minutes; several buildings in one EGroup, to see whether one call queues a unit in each or in only one; what happens at the population cap and with too few resources.

Confirm: a steady flow of `GE_BuildItemComplete` from each building, with no gap longer than one unit's production time.

### Cancel a queued unit or research

1. Find the building and the place of the item in its queue.
2. Cancel it and get the refund.

| Tried, on units only | Status |
|---|---|
| `Entity(P, eg, CMD_CancelProduction)` | [Failed](localcommand.md#command-types) |
| `EntityExt(P, eg, CMD_CancelProduction, 0, false)`, and with `1` | [Failed](localcommand.md#command-types) |
| `Player(P, P, PCMD_CancelProduction)` | [Failed](localcommand.md#command-types) |

Next: `EntityExt` with a larger `cmdparam`, in case it is an item ID and not an index; `PlayerEntity(P, P, PCMD_CancelProduction, eg)`; `EntityExt` with `queued` `true`. As a last resort, the direct [`Entity_CancelProductionQueueItem`](other-channels.md#direct-state-functions), which isn't a player command.

Confirm: the queue shrinks and the resources come back. For research, a `GE_UpgradeCancelled` with no `GE_UpgradeComplete`.

### Research a technology

1. [Find](#find-a-capable-producer) the building that offers the technology.
2. Order the research.

| Tried | Status |
|---|---|
| `EntityUpgrade(P, eg, upgrade_unit_spearman_2, false, false)`, at a barracks | [Works](localcommand.md#entity-functions) |
| `EntityUpgrade(P, eg, upgrade_econ_resource_food_harvest_rate_2, false, false)`, at a building that may not have been a mill | [Inconclusive](localcommand.md#entity-functions) |
| `PlayerUpgrade(P, upgrade_econ_resource_food_harvest_rate_2, false, false)` | [Inconclusive](localcommand.md#player-functions) |

Next: `PlayerUpgrade` with an upgrade players send that way, such as an Ottoman Imperial Council one.

Confirm: `GE_UpgradeStart`, then `GE_UpgradeComplete`.

### Switch what a building produces

1. Find the building with a production mode, such as the Ottoman military school.
2. Fire the ability for the wanted unit or mode.

The military school's ability is `military_school_<unit>_production_ott`: [Player only](localcommand.md#abilities). Zhu Xi's Prefecture (`toggle_jiangnan_*`) and Macedonian Varangian production work the same way. For an ordinary building, "switching" means [cancelling](#cancel-a-queued-unit-or-research) and queueing something else.

Next: `EntityAbility(P, eg, military_school_horsemen_production_ott, false, false)`; the same call on a toggle that is already on.

Confirm: `GE_AbilityExecuted`, then the unit that comes out. The mode itself isn't recorded.

## Building

### Place a building

1. [Pick](#pick-actors) a builder and find free, visible ground.
2. Send the build order with the civ's blueprint.

| Tried | Status |
|---|---|
| `PlayerSquadConstructBuilding(P, sg, bp, pos, facingPos, false)` | [Works](localcommand.md#player-functions), with one builder or several, on a free site |
| `PlayerPlaceAndConstructEntitiesPlanned(P, bp, pos, facingPos, false, false)`, at the map centre | [Inconclusive](localcommand.md#player-functions) |

A blocked site or a wrong blueprint is turned down without an error, so the caller has to know the building's footprint and a free spot for it. [`AI_FindConstructionLocation`](ai.md#helpers-that-dont-give-orders) may find a legal spot.

Next: the `Planned` call on free, visible ground; a site in fog, or without the resources; where the footprint of each blueprint comes from.

Confirm: `GE_ConstructionStart`, and the resources fall.

### Build a house, then a mining camp with one villager

1. [Place](#place-a-building) the house.
2. Order the mining camp with the same villager, to start when the house is done.
3. Optionally, queue a gather order on the gold.

Next: `PlayerSquadConstructBuilding(P, sg, bp, pos, facingPos, true)` for step 2, and `SquadEntity(P, sg, SCMD_Gather, eg, true)` for step 3. See [Queued orders](#queued-orders). If `queued` fails, wait for `GE_ConstructionComplete` and send the next order then.

Confirm: two foundations, finished in order by one villager.

### Place several farms with many villagers

1. Choose the sites around the mill or town center.
2. Either order one farm per villager, or give the whole group each farm with the later ones queued.
3. Each builder should start farming when its farm is done.

| Tried | Status |
|---|---|
| `PlayerSquadConstructBuilding(P, sg, bp, pos, facingPos, false)`, many villagers in `sg`, one building | [Works](localcommand.md#player-functions) |

Next: one `PlayerSquadConstructBuilding` per villager, all in one script; several farms with `queued` `true`; `PlayerSquadConstructField(P, sg, bp, posStart, posEnd, false)`, which may not apply to AoE4 farms.

Confirm: one foundation per farm, then each villager's `gather_target` names its own farm.

### Add builders to a foundation

1. [Pick](#pick-actors) villagers.
2. Send them to the existing foundation.

The order is `SCMD_BuildStructure`: [Player only](localcommand.md#command-types).

Next: `SquadEntity(P, sg, SCMD_BuildStructure, eg, false)`; `SCMD_DefaultAction` with the same arguments.

Confirm: the foundation's `hp` rises faster. The new builders' `position` is at the site.

### Cancel a foundation

1. Take the unfinished building.
2. Cancel it and get the refund.

The order is `CMD_CancelConstruction`: [Player only](localcommand.md#command-types).

Next: `Entity(P, eg, CMD_CancelConstruction)`, with the foundation as `eg`.

Confirm: `GE_ConstructionCancelled` and the refund.

### Build a wall with a gate

The goal is a wall from a forest edge to the map edge with a gate in it.

1. Find the two ends. The forest end comes from the tree positions, the map end from the map size.
2. Order the wall from one end to the other.
3. Turn one segment into a gate, or place a gate on it.
4. Check for gaps.

| Step | Tried | Status |
|---|---|---|
| 2 | `PlayerSquadConstructFence(P, sg, bp, posStart, posEnd, false)` with `building_defense_palisade_hre` | [Works](localcommand.md#player-functions): segments and bastions, no gap |
| 2 | `PlayerSquadConstructSlottedSpline(P, sg, bp, posStart, posEnd, false)` with the generic `building_defense_palisade` | [Inconclusive](localcommand.md#player-functions) |
| 3 | `EntityAbility(P, eg, core_convert_to_palisade_gate, false, false)` on an unfinished segment | [Works](localcommand.md#abilities): the gate opens |

Players have built walls with gates. In the solo games `game_0003` and `game_0005` they [converted a wall](../../replay-files/recorder-issues.md#blueprint-changes-in-place-are-not-recorded), which keeps the segment's ID and changes its blueprint, for example from `building_defense_palisade_abb` to `building_defense_palisade_gate_abb`. In `game_0006` a gate was placed directly. An AI built 43 segments and 6 gates in 12-12 Ottoman.

Next: a stone wall, and `core_convert_to_gate` on it; the conversion on a finished segment; `PlayerSquadConstructSlottedSplineReplacer` with `building_defense_palisade_gate_<civ>`; then the `Planned` variants.

Confirm: a foundation per segment, the gate's blueprint on one of them, and no gap between the ends.

### Repair a building

1. [Pick](#pick-actors) villagers and the damaged building.
2. Order the repair.

| Tried | Status |
|---|---|
| `SquadEntityAbility(P, sg, eg, villager_repair, false, false)` | [Inconclusive](localcommand.md#abilities) |
| `SquadEntity(P, sg, SCMD_DefaultAction, eg, false)` | [Inconclusive](localcommand.md#command-types) |

Next: each call alone, with an idle villager and a building at half health.

Confirm: the building's `hp` rises and resources fall.

### Repair a ram or siege with villagers

1. [Pick](#pick-actors) villagers and the damaged siege engine.
2. Order the repair. The engine should stand still.

The ability is [`villager_repair`](localcommand.md#abilities) again. A ram is a squad, not a building, so the target form differs from [repairing a building](#repair-a-building).

Next: `SquadSquadAbility(P, sg, sg2, villager_repair, false, false)`; `SquadEntityAbility` with the ram's member entity in the EGroup; `SquadSquad(P, sg, SCMD_DefaultAction, sg2, false)`. Ottoman handcannoneers have `infantry_repair`, also for siege.

Confirm: the ram's `hp` rises.

### Build a ram with military units

1. Research siege engineering if the civ needs it, and [pick](#pick-actors) infantry.
2. Order the ram near the target.
3. Send more units to help.

Players built three rams each in 12-12 English and 12-22 Hard. In the first, archers built them. The solo games `game_0003` and `game_0005` have [field-built rams and mangonels](../../replay-files/recorder-issues.md#misleading-events) too.

Next: `PlayerSquadConstructBuilding(P, sg, bp, pos, facingPos, false)` with infantry as `sg` and the ram's field-construction blueprint, whose name has to be found first; then [add builders](#add-builders-to-a-foundation).

Confirm: a ram squad appears. It [may come without a `GE_BuildItemComplete`](../../replay-files/recorder-issues.md#misleading-events).

### Age up

1. Check the cost and choose the option.
2. Use the civ's way of ageing up:

| Way | Civs | Order | Status |
|---|---|---|---|
| Build a landmark | most | [place a building](#place-a-building) with the landmark's blueprint and many builders | [Works](localcommand.md#player-functions): HRE's Aachen Chapel took the player to age 2 |
| Research a wing | Abbasid, Ayyubid | `EntityUpgrade` on the House of Wisdom | Player only |
| Upgrade the Golden Tent | Golden Horde | `EntityUpgrade` with `upgrade_tent_<age>_<1,2>`, or `EntityAbility` with `age_up_feudal_mon_ha_gol` and its siblings | Untested |
| Choose a commandery | Templar | `EntityUpgrade` or `PlayerUpgrade` with `upgrade_age_<age>_com_<1,2,3>` | Untested |

The [recorder's notes](../../replay-files/recorder-issues.md) have the player's age-ups for the civs that were run.

Next: a wing; the Golden Tent; a commandery.

Confirm: `GE_UpgradeComplete` for `feudal_age`, `castle_age` or `imperial_age`.

## Movement

### Move a scout into fog of war

1. [Pick](#pick-actors) the scout and a point in the fog.
2. Move it. To cover ground, send several points.

| Tried | Status |
|---|---|
| `SquadMovePos(P, sg, pos, false, false, false, 0)` | [Works](localcommand.md#squad-functions) as a move, Probably into fog |

Next: a point known to be unexplored; a point inside a forest or cliff in the fog; several points with `queued` `true`.

Confirm: `position`, and `visible` on what the scout uncovers.

### Reposition or retreat units

| Tried | Status |
|---|---|
| `SquadMovePos(P, sg, pos, false, false, false, 0)` | [Works](localcommand.md#squad-functions) |
| `SquadSquad(P, sg, SCMD_Move, sg2, false)`, to a unit | [Works](localcommand.md#command-types) |

Next: `SquadMovePosFacing` to set the direction; several squads at once, with and without the `BeginSendingSquadCommandsAsFormation` and `End…` wrapper.

Confirm: `position`.

### Patrol

| Tried | Status |
|---|---|
| `SquadPos(P, sg, SCMD_AddPatrolPoint, pos, false)` | [Works](localcommand.md#command-types) |

Next: a second `SCMD_AddPatrolPoint` for a longer route.

Confirm: `position` goes out and comes back.

### Hold or stop

1. [Pick](#pick-actors) the units.
2. Hold, to stay and fight in place, or stop, to drop the current order.

| Tried | Status |
|---|---|
| `Squad(P, sg, SCMD_HoldPosition, false)` | [Inconclusive](localcommand.md#command-types) |
| `Squad(P, sg, SCMD_Stop, false)` | [Works](localcommand.md#command-types), about 1 s into a move |

Next: hold within a second of a long move, and read `Squad_IsHoldingPosition`.

Confirm: the unit stops short of its target.

### Change formation

| Tried | Status |
|---|---|
| `SquadAbility(P, sg, core_formation_wedge, false, false)` | [Inconclusive](localcommand.md#abilities) |
| `SquadAbility(P, sg, core_formation_line, false, false)` | [Inconclusive](localcommand.md#abilities) |

Next: wedge and line again, then `core_formation_spread`, on a group of ten units that moves after each change; turning a formation off.

Confirm: `GE_AbilityExecuted`, then the units' positions relative to each other.

## Combat

### Attack a chosen unit or building

1. [Pick](#pick-actors) the attackers and a visible target.
2. Order the attack.

The order is `SCMD_Attack`, onto a unit or a building: [Player only](localcommand.md#command-types).

Next: `SquadSquadAttack(P, sg, sg2, false, false, "", false)` for a unit and `SquadEntityAttack(P, sg, eg, false, false, "", false)` for a building; then `SquadSquad` and `SquadEntity` with `SCMD_Attack`. For a tower or keep, the [`CMD_Attack` calls](localcommand.md#command-types). Test a target in the fog too.

Confirm: the target's `hp` falls. The attacker's target isn't recorded, so other units nearby can blur this.

### Attack-move

| Tried | Status |
|---|---|
| `SquadPos(P, sg, SCMD_AttackMove, pos, false)` | [Works](localcommand.md#command-types) as a move, never past an enemy |
| `SquadAttackMovePos(P, sg, SCMD_AttackMove, pos, "", false, false)` | [Failed](localcommand.md#squad-functions) |

Next: an attack-move past an enemy; a large group.

Confirm: `Squad_IsAttackMoving`, `position`, and a fight on the way.

### Attack the ground

1. [Pick](#pick-actors) ranged units or siege that can attack the ground.
2. Order the attack on a point.

| Tried | Status |
|---|---|
| `SquadPos(P, sg, SCMD_Attack, pos, false)`, a mangonel | [Works](localcommand.md#command-types) |
| `SquadPositionAttack(P, sg, pos, false, false, "", false)` | [Failed](localcommand.md#attacking-the-ground): a mangonel walked to the point |

Next: archers; a point next to an own building or a sheep, to see damage.

Confirm: the player sees shots land, or something at the point loses `hp`.

### Garrison units inside a ram

1. Check that the ram can carry units. Base data gives the unload ability to some rams, such as `unit_ram_ayy`, `unit_ram_cru` and `unit_siege_ram_3_lan`; which others can carry isn't established.
2. Send the infantry into it.

Next: `SquadSquad(P, sg, SCMD_Load, sg2, false)`, which matches the order players send [onto a mangonel](#load-or-unload-other-siege); then `SquadSquadLoad(P, sg, SCMD_Load, sg2, false, false)`.

Confirm: the unit's `garrison` names the ram.

### Ungarrison units from a ram

1. Move the ram to where the units should get out.
2. Unload it.

Next: `SquadPosAbility(P, sg, pos, siege_tower_hold_unload, false, false)` for rams that carry it, or `beachhead_ram_hold_unload` for the Golden Horde and `siege_hold_unload_ott` or `siege_unload_all_ott` for the Ottomans; `SquadPos(P, sg, SCMD_UnloadSquads, pos, false)`; `Squad(P, sg, SCMD_Unload, false)`.

Confirm: `garrison` is gone from the units.

### Load or unload other siege

1. Send the units into the siege engine: a siege tower, or a mangonel that can be manned.
2. For a tower, move it to the wall.
3. Unload onto the wall or the ground.

Step 1 with a mangonel, `SCMD_Load`: [Player only](localcommand.md#command-types). Step 3 hasn't been seen.

Next: `SquadSquad(P, sg, SCMD_Load, sg2, false)` on both; `SquadEntityAbility(P, sg, eg, siege_tower_unload_on_wall, false, false)` for the wall; the [ram](#ungarrison-units-from-a-ram) unload calls for the ground.

Confirm: `garrison` appears and goes, and the units' `position` is on the wall.

## Garrison and religion

### Garrison villagers in the nearest building

1. [Pick](#pick-actors) the villagers and remember each one's `gather_target`.
2. Find the nearest own town center, keep or tower with room.
3. Send them in. For a raid, the town bell sends everyone at once.

| Tried | Status |
|---|---|
| `SquadEntity(P, sg, SCMD_Load, eg, false)` alone | [Works](localcommand.md#command-types) |
| `SquadEntityLoad(P, sg, SCMD_Load, eg, false, false)`, only after the call above | [Inconclusive](localcommand.md#squad-functions) |

Next: a keep, a tower and a full building; the bell, `EntityAbility(P, eg, town_center_town_bell, false, false)`.

Confirm: `garrison` names the building.

### Ungarrison and return to previous work

1. Unload the building.
2. Send each villager back to the `gather_target` it had before, or let the game do it.

| Step | Tried | Status |
|---|---|---|
| 1 | `EntityPos(P, eg, CMD_UnloadSquads, pos)` | [Works](localcommand.md#command-types) |
| 1 | `Entity(P, eg, CMD_Unload)` | [Inconclusive](localcommand.md#command-types): nothing came out |

The ability that ends the town bell is `villager_return_to_work`: [Player only](localcommand.md#abilities).

Next: ringing the bell a second time; `SquadAbility(P, sg, villager_return_to_work, false, false)`; `hold_return_to_work` and `global_return_to_work`, whose actors aren't known. The sure way is [gathering](#reassign-villagers-to-a-resource) again.

Confirm: `garrison` is gone, then `gather_target` equals the remembered one.

### Pick up and deposit a relic

1. Send a monk to the relic.
2. Send it to an own religious building, or drop the relic on the ground.

| Step | Call or ability | Status |
|---|---|---|
| 1 | `SquadEntityAbility(P, sg, eg, pickup_relic, false, false)` | [Works](localcommand.md#abilities) |
| 1 | `SquadEntity(P, sg, SCMD_PickUpSimItem, eg, false)` | [Failed](localcommand.md#command-types) |
| 2 | `SquadEntityAbility(P, sg, eg, monk_statetree_deposit_relic, false, false)` | [Works](localcommand.md#abilities). Sent with `queued` `true` after the pickup, it didn't deposit |
| 2 | `monk_statetree_drop_relic`, onto a point | [Player only](localcommand.md#abilities) |

Next: `SquadPosAbility(P, sg, pos, monk_statetree_drop_relic, false, false)`. Units that carry relics without a monk may use other abilities.

Confirm: `held_item` becomes 1, then 0 at the building.

### Capture a holy site, convert or heal

| Goal | Call or ability | Status |
|---|---|---|
| Capture a holy site | `EntityEntity(P, eg, CMD_RallyPoint, eg2)`, the monk's building onto the site | [Works](localcommand.md#command-types): the new monk walked there and captured it |
| Capture a holy site | `monk_capture_holy_site`, onto the site | [Player only](localcommand.md#abilities) |
| Convert | `SquadAbility(P, sg, monk_conversion, false, false)` | [Probably](localcommand.md#abilities): it fires only while the monk carries a relic, with no visual or sound, and there was no enemy to convert |
| Heal | `monk_heal_target`, onto a friendly unit | [Player only](localcommand.md#abilities) |

Next: conversion next to an enemy unit, and why it shows no visual or sound; `SquadSquadAbility(P, sg, sg2, monk_heal_target, false, false)` on a damaged unit; `SquadEntityAbility(P, sg, eg, monk_capture_holy_site, false, false)` from a monk already out.

Confirm: the player sees the capture, since the recording showed neither a change on the site nor an event for it ([live 1][l1]); the converted unit's `owner`; the healed unit's `hp`.

## Abilities and other

### Use a unit or building ability

The actor and the target decide the function:

| Target | From a unit | From a building |
|---|---|---|
| None or itself | `SquadAbility(P, sg, bp, false, false)`: [Works](localcommand.md#abilities) (`monk_conversion` fires) | `EntityAbility(P, eg, bp, false, false)`: [Works](localcommand.md#abilities) (a market purchase, a palisade gate) |
| Point | `SquadPosAbility(P, sg, pos, bp, false, false)`: [Player only](localcommand.md#abilities) (relic drop) | `EntityPosAbility(P, eg, pos, bp, false, false)`: Untested |
| Unit | `SquadSquadAbility(P, sg, sg2, bp, false, false)`: [Player only](localcommand.md#abilities) (heal) | `EntityTargetSquadAbility(P, eg, squadId, bp, false, false)`: Untested |
| Building or object | `SquadEntityAbility(P, sg, eg, bp, false, false)`: [Works](localcommand.md#abilities) (`pickup_relic`, `monk_statetree_deposit_relic`) | `EntityTargetEntityAbility(P, eg, entityId, bp, false, false)`: Untested |

One working ability shows that the function works, not that every ability with that target does. Test each one a journey needs.

A few civs also have abilities the player owns, for which `PlayerAbility` and `PlayerPosAbility` exist. To switch an ability off, players send `SCMD_StopAbility` or `CMD_StopAbility`; from script, `SquadAbility` again or the direct [`Squad_StopAbility`](other-channels.md#direct-state-functions) are the candidates.

Confirm: `GE_AbilityExecuted`, then the ability's own effect.

### Use civ-specific buttons and abilities

Some of these are buttons on a unit or building. Others have no button: they fire from an aura, a unit nearby or another action, and need the unit in the right place instead of an order. The base data doesn't say which is which, so check each in the game.

By type:

| Type | Examples | Send with |
|---|---|---|
| Toggle or mode | Chinese automatic tax, Zhu Xi's Temple of the Sun, Golden Horde edicts, Byzantine shield wall and cistern | `SquadAbility` or `EntityAbility`; see [switching production](#switch-what-a-building-produces) |
| Burst with no target | English palings and campfire, leader rallies, Rus Gallop, Malian festivals, Byzantine Triumph | `SquadAbility` or `EntityAbility` |
| Aimed at a point | Mongol signal arrows and falcon, Shinobi Shunshin | `SquadPosAbility` |
| Aimed at a unit or building | Chinese Supervise and Collect Tax, HRE Holy Inspiration, Jin Bribe | `SquadEntityAbility` or `SquadSquadAbility` |
| Buy or hire | Ayyubid trade wing, Templar pilgrim loans, Rus tributes | `EntityAbility` |
| Pack, unpack, transform | Mongol buildings, Golden Horde carts, Sengoku yatai, Ayyubid villager and trader swaps | `EntityAbility` or `SquadAbility` |
| Upgrade as a choice | Ottoman Imperial Council, wings, commanderies | `EntityUpgrade` or `PlayerUpgrade` |
| No button | auras, passive healing, automatic spawns | none: place the unit or building |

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

Other civ actions that aren't in this list, because the base data files them as always-on or as upgrades: Abbasid golden ages and wings, Ayyubid villager and trader swaps, French and Jeanne trade resource choice, Ottoman vizier points.

The Mongol row's Pack Up (`pack_landmark_mon`) and Unpack (`unpack_building_wonder_age3_stupa_mon`) are landmark abilities, and no Mongol unit or building carries them in the base data. Ordinary buildings use `pack_building_mon` and `unpack_building_*`, which the civ page doesn't list. In `game_0024` the player [ordered the unpacking](localcommand.md#civ-abilities-seen-in-players-games) on the packed building's squad with the building as target, which fits `SquadEntityAbility` (inferred).

Next: one ability per type, starting with `SquadEntityAbility(P, sg, eg, official_supervise_building_target_chi, false, false)`, since the function works for relics.

Confirm: `GE_AbilityExecuted`, then the effect. The [`toggle_*` modes](../../replay-files/recorder-issues.md#misleading-events) don't show in the state.

### Delete my own unit or building

| Tried | Status |
|---|---|
| `Squad(P, sg, SCMD_Destroy, false)` | [Works](localcommand.md#command-types) |

Next: `Entity(P, eg, CMD_Destroy)` on a building; `EntityAbility(P, eg, core_building_scuttle, false, false)`; `SquadAbility(P, sg, core_unit_death, false, false)`, to see whether both ways behave alike.

Confirm: the item goes to `null`.

### Surrender

It ends the game, so it has to be the last step of a session.

| Tried | Status |
|---|---|
| `Player(P, P, PCMD_Surrender)`, a game with no other player | [Inconclusive](localcommand.md#command-types): the surrender showed in the chat, but the game went on |

Next: the same call in a game with an opponent; then the game's own [surrender functions](other-channels.md#network-events-and-game-scripts).

Confirm: the game ends with a loss.

[r1]: ../data/run_report.md#run-1-2026-11-23-hre-age-ii-no-opponent
[r2]: ../data/run_report.md#run-2-2026-11-24-japanese-monitor-only
[r3]: ../data/run_report.md#run-3-2026-11-24-byzantine-macedonian-and-english-age-iii
[l1]: ../data/run_report.md#live-session-1-2026-12-24-hre-age-i-to-ii-no-opponent
