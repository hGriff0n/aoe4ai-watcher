# Player journeys

What a player wants to do, the steps it takes, and which commands we have for each step. Use the index to see what isn't covered yet.

Each fact has one home. This file holds steps, results and what to test next. The evidence for each function is in [localcommand.md](localcommand.md), and the channels nobody has tried are in [ai.md](ai.md) and [other-channels.md](other-channels.md).

Naval play isn't covered for now: ships, docks, fishing, transports and naval abilities have no entries.

A combination, such as "hide villagers during a raid, then resume work", is a sequence of these journeys and has no entry of its own.

## Status

| Status | Meaning |
|---|---|
| Works | The script sent it and the effect was confirmed, by the probe's check or by the player watching |
| Probably | The script sent it, but the evidence is weak. The entry says why |
| Partly | Some steps are confirmed and others aren't |
| Player only | Seen as a player's own order. Not confirmed from script |
| Untested | Not sent from script, nor seen as a human player's order |
| Blocked | Every variant the script sent had no effect or raised an error |

A journey's status covers the whole journey, so one with a working first step can still be "Partly".

## Index

**Economy**

| Journey | Status | What's missing |
|---|---|---|
| [Reassign villagers to a resource](#reassign-villagers-to-a-resource) | Partly | Idle villagers start gathering. Moving busy ones to another resource was sent but not confirmed |
| [Force villagers to drop off](#force-villagers-to-drop-off) | Player only | Never sent from script |
| [Hunt deer, or eat sheep and carcasses](#hunt-deer-or-eat-sheep-and-carcasses) | Probably | The sheep order was sent to a villager that was already busy. Deer and carcasses weren't tried |
| [Move or stop sheep by hand](#move-or-stop-sheep-by-hand) | Player only | The same calls work on units, but none was sent to a sheep |
| [Drop off the scout's sheep at a town center](#drop-off-the-scouts-sheep-at-a-town-center) | Untested | Never sent from script, nor seen from a human. AI opponents use the ability |
| [Buy or sell at the market](#buy-or-sell-at-the-market) | Blocked | The player form raises an error. The market form was sent once and changed nothing |
| [Run a trade route](#run-a-trade-route) | Player only | No run had a trader |
| [Send tribute](#send-tribute) | Untested | The arguments aren't known, and no recorded game had an ally |

**Production**

| Journey | Status | What's missing |
|---|---|---|
| [Queue villagers and rally them to a resource](#queue-villagers-and-rally-them-to-a-resource) | Partly | Queueing and a rally to a point work. A rally onto a resource was never sent |
| [Queue military units and rally them to a point](#queue-military-units-and-rally-them-to-a-point) | Partly | The function works for villagers and the rally to a point works. No military unit has been queued from script |
| [Change a rally, or rally onto a friendly unit](#change-a-rally-or-rally-onto-a-friendly-unit) | Partly | A rally to a point works. A rally onto a unit was sent but nothing could read it |
| [Keep several buildings producing](#keep-several-buildings-producing) | Partly | One building queued from script works. Several at once wasn't checked |
| [Cancel a queued unit or research](#cancel-a-queued-unit-or-research) | Blocked | Every player command tried did nothing, though players do this all the time |
| [Research a technology](#research-a-technology) | Player only | Sent once, to a building that may have been the wrong one |
| [Switch what a building produces](#switch-what-a-building-produces) | Player only | Never sent from script |

**Building**

| Journey | Status | What's missing |
|---|---|---|
| [Place a building](#place-a-building) | Works | One villager, one house, open ground near the town center |
| [Build a house, then a mining camp with one villager](#build-a-house-then-a-mining-camp-with-one-villager) | Partly | The first building works. A queued second one was never sent |
| [Place several farms with many villagers](#place-several-farms-with-many-villagers) | Partly | One building with one villager works. Many builders and several sites weren't tried |
| [Add builders to a foundation](#add-builders-to-a-foundation) | Player only | Never sent from script |
| [Cancel a foundation](#cancel-a-foundation) | Player only | Never sent from script |
| [Build a wall with a gate](#build-a-wall-with-a-gate) | Blocked | Both palisade calls did nothing, but with the generic blueprint. Gates weren't tried |
| [Repair a building](#repair-a-building) | Probably | The villager was already busy when both calls went out |
| [Repair a ram or siege with villagers](#repair-a-ram-or-siege-with-villagers) | Untested | No run or recorded game has it |
| [Build a ram with military units](#build-a-ram-with-military-units) | Player only | Never sent from script |
| [Age up](#age-up) | Player only | Never sent from script |

**Movement**

| Journey | Status | What's missing |
|---|---|---|
| [Move a scout into fog of war](#move-a-scout-into-fog-of-war) | Probably | Moves work, but no run noted whether the target was in the fog |
| [Reposition or retreat units](#reposition-or-retreat-units) | Works | A plain move to a point or a friendly unit |
| [Patrol](#patrol) | Works | Between the unit and one point |
| [Hold or stop](#hold-or-stop) | Player only | The script sent both, but only to units that were already idle |
| [Change formation](#change-formation) | Probably | Two of the three were sent, and nothing reads formation |

**Combat**

| Journey | Status | What's missing |
|---|---|---|
| [Attack a chosen unit or building](#attack-a-chosen-unit-or-building) | Player only | The probe never had an opponent |
| [Attack-move](#attack-move) | Works | To a point |
| [Attack the ground](#attack-the-ground) | Probably | The call was sent and gave archers an order. Nothing shows they attacked |
| [Garrison units inside a ram](#garrison-units-inside-a-ram) | Untested | No run or recorded game has it |
| [Ungarrison units from a ram](#ungarrison-units-from-a-ram) | Untested | No run or recorded game has it |
| [Load or unload other siege](#load-or-unload-other-siege) | Player only | Never sent from script. Siege towers haven't been seen at all |

**Garrison and religion**

| Journey | Status | What's missing |
|---|---|---|
| [Garrison villagers in the nearest building](#garrison-villagers-in-the-nearest-building) | Works | Into a town center. Which of two calls did it is open |
| [Ungarrison and return to previous work](#ungarrison-and-return-to-previous-work) | Probably | The unload was sent and may have worked. Going back to work wasn't tried |
| [Pick up and deposit a relic](#pick-up-and-deposit-a-relic) | Partly | The pickup works. The deposit was never sent |
| [Capture a holy site, convert or heal](#capture-a-holy-site-convert-or-heal) | Player only | Never sent from script. Healing wasn't seen as an order |

**Abilities and other**

| Journey | Status | What's missing |
|---|---|---|
| [Use a unit or building ability](#use-a-unit-or-building-ability) | Partly | One targeted unit ability works. The other forms are weaker |
| [Use civ-specific buttons and abilities](#use-civ-specific-buttons-and-abilities) | Player only | Many were seen from players. None was sent from script |
| [Delete my own unit or building](#delete-my-own-unit-or-building) | Partly | Deleting a unit works. A building wasn't tried |
| [Surrender](#surrender) | Untested | No run or recorded game has it |

## How to read an entry

Calls leave out the `LocalCommand_` prefix. `P` is the player, `sg` and `sg2` are SGroups, `eg` and `eg2` are EGroups, `pos` is a position and `bp` a blueprint. Booleans and other arguments are written as sent; [Arguments](localcommand.md#arguments) says what they mean. A call under "Next" has never been sent, or has never been sent in a way that shows a result.

Runs are [run 1][r1], [run 2][r2] and [run 3][r3]. Recorded games go by the names in [localcommand.md](localcommand.md#evidence).

## Shared steps

### Pick actors

Put squads in an SGroup and buildings in an EGroup; every function that takes actors wants a group. The probe picked them by control group, by selection and by type, nearest first, and all three worked. To take `X` villagers, prefer idle ones, then the nearest to the target.

Remember each villager's `gather_target` before moving it, if it has to go back to work later. No getter gives a unit's previous job.

### Find a target

- **Resources:** wood, food and gold nodes were found by type, nearest first. Trees, mines and berries are entities. Sheep are squads, so they need the `SquadSquad…` form ([run 2][r2]).
- **Neutral targets:** relics, trade posts and holy sites belong to no player.
- **Ground:** a position has to be on the map. For a building it also has to be free and visible.
- **Blueprints:** use the civ's own name, such as `building_defense_palisade_eng`. The generic name resolves but may not be buildable.

The dev console blocks mouse input, so a target can't come from the mouse there ([run 1][r1]).

### Find a capable producer

Choose the building by what it can produce, and check it is finished. Don't use the selection: in [run 3][r3] it sent a spearman to the selected town center and a technology to a building that already had something queued. The probe tried 15 buildings one by one for a spearman and none took it; whether a barracks was among them isn't known. To check a building took an item, compare `Entity_GetProductionQueueSize` before and after.

### Queued orders

A second order after the first, as with shift-click, needs `queued` set to `true`. No run has sent `true`, and the recordings don't mark shift-queued orders, so this is untested everywhere. The other way is to wait for the first order to finish and then send the next.

### Confirm the result

| Signal | Shows |
|---|---|
| `gather_target` | what a villager is gathering |
| `position` | movement, and garrisoning: a garrisoned squad sits at the building's centre |
| `garrison` | which building or unit a squad is inside |
| `rally` | a building's rally. For a rally set by script it may show only a position |
| `held_item` | a carried relic |
| `hp` | repair and damage |
| player resources | cost, refund, market, tribute |
| `GE_ConstructionStart`, `GE_ConstructionComplete`, `GE_ConstructionCancelled` | buildings |
| `GE_UpgradeStart`, `GE_UpgradeComplete` | research and age-ups. `GE_UpgradeCancelled` counts only without a `GE_UpgradeComplete` on the same tick |
| `GE_BuildItemComplete` | a unit came out, but [not who ordered it](../../replay-files/recorder-issues.md#misleading-events) |
| `GE_AbilityExecuted` | the ability fired, not that it had an effect |
| `GE_TradeRouteCompleted` | a trader finished a trip |

Fields are described in [recorder.md](../../../codemap/gamemod/aoe4ai2/recorder.md#entity-fields). Nothing recorded shows an unfinished production queue, what a villager is carrying, a unit's current order or attack target, its shift-queued orders, or its formation. From script, `Squad_IsIdle`, `Squad_HasActiveCommand`, `Squad_IsHoldingPosition`, `Squad_IsAttacking`, `Squad_IsAttackMoving` and `Entity_GetProductionQueueSize` can fill some of those gaps.

## Economy

### Reassign villagers to a resource

**Partly.** Idle villagers start gathering. Moving busy ones to another resource was sent but not confirmed

1. [Pick](#pick-actors) `X` villagers and [find](#find-a-target) the resource.
2. Send them to gather.

| Tried | Result |
|---|---|
| `SquadEntity(P, sg, SCMD_Gather, eg, false)` on wood, three idle villagers | Works ([run 1][r1]) |
| same, on berries, one idle villager | Works ([run 3][r3]) |
| same, on food or gold, villagers already busy | Sent. The check reads only idle against busy, so it shows nothing (runs 1 and 3) |

Next: move busy villagers from food to gold and read `gather_target`; stone; a farm.

Confirm: `gather_target` names a node of the new resource.

### Force villagers to drop off

**Player only.** Never sent from script

1. [Pick](#pick-actors) villagers that carry something.
2. Fire the drop-off ability. Its description says they go to the nearest drop-off and then return to their current action.

Players use `force_dropoff` often, 59 times in one game.

Next: `SquadAbility(P, sg, force_dropoff, false, false)`. If that fails, `SquadEntity(P, sg, SCMD_Gather, eg, false)` onto the drop-off building: a player sent that four times onto their own town center (12-12 English), probably to drop off.

Confirm: the player's resources rise as the villager reaches the building. The carried amount can't be read.

### Hunt deer, or eat sheep and carcasses

**Probably.** The sheep order was sent to a villager that was already busy. Deer and carcasses weren't tried

1. [Pick](#pick-actors) villagers and find the animal.
2. Send them to gather it.

| Target | Tried | Result |
|---|---|---|
| Own sheep (a squad) | `SquadSquad(P, sg, SCMD_Gather, sg2, false)` | Probably ([run 3][r3]). Players send the same type onto the sheep's squad ([run 2][r2]) |
| Deer or boar | not tried | Untested |
| Carcass | not tried | Untested |

Next: the sheep call with idle villagers; `SquadEntity(P, sg, SCMD_Gather, eg, false)` on a deer and on a carcass. A scout has its own `pickup_carcass`, `drop_attached_entity` and `scout_set_dropoff_target` abilities.

Confirm: `gather_target` names the animal or its carcass.

### Move or stop sheep by hand

**Player only.** The same calls work on units, but none was sent to a sheep

1. Put the sheep's squad in an SGroup.
2. Move it, or stop it so that it no longer follows the scout.

A player sent sheep 20 `SCMD_Move` and 22 `SCMD_Stop` orders in one game (12-09).

Next: `SquadMovePos(P, sg, pos, false, false, false, 0)` and `Squad(P, sg, SCMD_Stop, false)` on a sheep that is following a scout.

Confirm: the sheep's `position` reaches the point, or stays put while the scout moves on.

### Drop off the scout's sheep at a town center

**Untested.** Never sent from script, nor seen from a human. AI opponents use the ability

1. Take the scout that has sheep following it, and the town center, mill or other scout to leave them at.
2. Fire the scout's herd ability on that building.

The AI opponent's scout uses `scout_drop_off_herd_at_entity` in all four recorded games with an opponent. No human's scout does. In 12-09 the human's scout got one `SCMD_Ability` order onto a village, but the event doesn't name the ability and none followed it.

Next: `SquadEntityAbility(P, sg, eg, scout_drop_off_herd_at_entity, false, false)`. Its target can also be a scout, which would need `SquadSquadAbility`. Mongol khans have `khan_drop_off_herd_at_entity`. The plain alternative is to walk the scout to the town center and [stop the sheep](#move-or-stop-sheep-by-hand).

Confirm: the sheep's `position` settles by the building.

### Buy or sell at the market

**Blocked.** The player form raises an error. The market form was sent once and changed nothing

1. Find an own, finished market.
2. Fire the market's ability for the resource.

| Tried | Result |
|---|---|
| `PlayerAbility(P, P, core_market_buy_food, false)`, and `core_market_sell_wood` | Error: the player doesn't own the ability (run 1 log) |
| `EntityAbility(P, eg, core_market_sell_wood, false, false)` | No change in any resource after 1 s, nor 6 s later ([run 3][r3] and its log) |

Players do this through the same market ability ([run 2][r2], 12-09), so `EntityAbility` is still the best candidate and one failed try is thin evidence.

Next: the same call for a buy, with a check of the market's age and the traded amount, and a look for `GE_AbilityExecuted`; the `_bulk` abilities.

Confirm: one resource falls and another rises.

### Run a trade route

**Player only.** No run had a trader

1. Get a trader from a market.
2. Send it to a neutral trade post or an ally's market. It then repeats the trip itself.
3. For French and Abbasid traders, choose the resource they bring back, with a `toggle_trade_resource_<res>` ability.

A player sent `SCMD_Trade` onto a neutral trade post ([run 2][r2]). Run 1 looked for a trader and run 3 for a trade cart, and neither found one.

Next: `SquadEntity(P, sg, SCMD_Trade, eg, false)`; rallying a market onto a trade post with `EntityEntity(P, eg, CMD_RallyPoint, eg2)`.

Confirm: `GE_TradeRouteCompleted`, and the income.

### Send tribute

**Untested.** The arguments aren't known, and no recorded game had an ally

1. Choose the ally, the resource and the amount.
2. Send the tribute.

Next: `PlayerExt(P, ally, PCMD_ResourceDonation, amount, false)`, though nothing says where the resource type goes; the game's own [tribute functions](other-channels.md#network-events-and-game-scripts).

Confirm: both players' resources. The tax may take a share.

## Production

### Queue villagers and rally them to a resource

**Partly.** Queueing and a rally to a point work. A rally onto a resource was never sent

1. [Find](#find-a-capable-producer) the town center.
2. Queue one villager per call, `X` times.
3. Rally the town center onto the resource, so new villagers start gathering.

| Step | Tried | Result |
|---|---|---|
| 2 | `EntityBuildSquad(P, eg, bp)` | Works for one villager (runs 1 and 3) |
| 3 | `EntityPos(P, eg, CMD_RallyPoint, pos)` | Works for a point ([run 1][r1]). Villagers may stand idle at a bare point |
| 3 | rally onto a resource, `EntityEntity(P, eg, CMD_RallyPoint, eg2)` | Not sent. Players do it (12-09) |

Next: step 2 repeated `X` times in one tick; step 3's `EntityEntity` on a tree.

Confirm: the queue size grows by `X`, food falls, and the new villagers get a `gather_target`.

### Queue military units and rally them to a point

**Partly.** The function works for villagers and the rally to a point works. No military unit has been queued from script

1. [Find](#find-a-capable-producer) a building that makes the unit.
2. Queue one unit per call, `X` times.
3. Rally the building to the point, such as the enemy town center.

| Step | Tried | Result |
|---|---|---|
| 2 | `EntityBuildSquad(P, eg, bp)` with a spearman | Nothing queued in runs 1 and 3. It went to the selected town center, or to buildings that may not have included a barracks |
| 3 | `EntityPos(P, eg, CMD_RallyPoint, pos)` | Works ([run 1][r1]) |

Players queue at barracks with the same command type ([run 2][r2]).

Next: a spearman at a known barracks; a rally to a point in the fog; a rally onto an enemy building with `EntityEntity`, which a player did once (12-22 Hardest).

Confirm: queue size, resources, then the new units' `position`.

### Change a rally, or rally onto a friendly unit

**Partly.** A rally to a point works. A rally onto a unit was sent but nothing could read it

1. Choose the building and the new target.
2. Send the rally again. The new one replaces the old.

| Target | Tried | Result |
|---|---|---|
| Point | `EntityPos(P, eg, CMD_RallyPoint, pos)` | Works ([run 1][r1]) |
| Own unit | `EntitySquad(P, eg, CMD_RallyPoint, sg)` | Probably (runs 1 and 3). The check reads nothing |
| Relic, own building, the building itself | not sent | Player only (12-09) |

Next: `EntitySquad` onto a scout that then moves, watching where new units go; `EntityEntity(P, eg, CMD_RallyPoint, eg)` with the building as its own target, which may clear the rally.

Confirm: `rally`, and where the next unit goes.

### Keep several buildings producing

**Partly.** One building queued from script works. Several at once wasn't checked

1. List the finished buildings that can produce.
2. For each one with an empty or short queue, queue the next unit you can afford.
3. Repeat.

This is steps 1 and 2 of the two journeys above, in a loop. The villager auto-queue uses the same function.

Next: several buildings in one EGroup, to see whether one call queues a unit in each or in only one; two buildings in one tick; what happens at the population cap and with too few resources.

Confirm: each building's queue size, or a steady flow of `GE_BuildItemComplete`.

### Cancel a queued unit or research

**Blocked.** Every player command tried did nothing, though players do this all the time

1. Find the building and the place of the item in its queue.
2. Cancel it and get the refund.

| Tried | Result |
|---|---|
| `Entity(P, eg, CMD_CancelProduction)` | No change, no refund (runs 1 and 3) |
| `EntityExt(P, eg, CMD_CancelProduction, 0, false)`, and with `1` | No change ([run 3][r3]) |
| `Player(P, P, PCMD_CancelProduction)` | No change (runs 1 and 3) |

Players send `CMD_CancelProduction` too, but the event doesn't show its extra data. Only units were tried, not research.

Next: `EntityExt` with a larger `cmdparam`, in case it is an item ID and not an index; `PlayerEntity(P, P, PCMD_CancelProduction, eg)`; `EntityExt` with `queued` `true`. As a last resort, the direct [`Entity_CancelProductionQueueItem`](other-channels.md#direct-state-functions), which isn't a player command.

Confirm: the queue shrinks and the resources come back. For research, a `GE_UpgradeCancelled` with no `GE_UpgradeComplete`.

### Research a technology

**Player only.** Sent once, to a building that may have been the wrong one

1. [Find](#find-a-capable-producer) the building that offers the technology.
2. Order the research.

| Tried | Result |
|---|---|
| `EntityUpgrade(P, eg, upgrade_econ_resource_food_harvest_rate_2, false, false)` | Nothing queued, on the selected building, which already had one item queued ([run 3][r3]) |
| `PlayerUpgrade(P, upgrade_econ_resource_food_harvest_rate_2, false, false)` | Same |

Next: `EntityUpgrade` on a known mill or blacksmith with an empty queue.

Confirm: `GE_UpgradeStart`, then `GE_UpgradeComplete`.

### Switch what a building produces

**Player only.** Never sent from script

1. Find the building with a production mode, such as the Ottoman military school.
2. Fire the ability for the wanted unit or mode.

A player switched military schools to horsemen, archers and handcannoneers (12-12 Ottoman). A new school starts on spearmen without an order. Zhu Xi's Prefecture (`toggle_jiangnan_*`) and Macedonian Varangian production work the same way. For an ordinary building, "switching" means [cancelling](#cancel-a-queued-unit-or-research) and queueing something else.

Next: `EntityAbility(P, eg, military_school_horsemen_production_ott, false, false)`; the same call on a toggle that is already on.

Confirm: `GE_AbilityExecuted`, then the unit that comes out. The mode itself isn't recorded.

## Building

### Place a building

**Works.** One villager, one house, open ground near the town center

1. [Pick](#pick-actors) a builder and find free, visible ground.
2. Send the build order with the civ's blueprint.

| Tried | Result |
|---|---|
| `PlayerSquadConstructBuilding(P, sg, bp, pos, facingPos, false)` | Works ([run 3][r3]) |
| same, at the map centre | No foundation in 5 s (run 1 log). The site may have been too far or blocked |
| `PlayerPlaceAndConstructEntitiesPlanned(P, bp, pos, facingPos, false, false)`, at the map centre | Same |

Next: several builders in `sg`; what happens on blocked ground, in fog, or without the resources. [`AI_FindConstructionLocation`](ai.md#helpers-that-dont-give-orders) may find a legal spot.

Confirm: `GE_ConstructionStart`, and the resources fall.

### Build a house, then a mining camp with one villager

**Partly.** The first building works. A queued second one was never sent

1. [Place](#place-a-building) the house.
2. Order the mining camp with the same villager, to start when the house is done.
3. Optionally, queue a gather order on the gold.

Next: `PlayerSquadConstructBuilding(P, sg, bp, pos, facingPos, true)` for step 2, and `SquadEntity(P, sg, SCMD_Gather, eg, true)` for step 3. See [Queued orders](#queued-orders). If `queued` fails, wait for `GE_ConstructionComplete` and send the next order then.

Confirm: two foundations, finished in order by one villager.

### Place several farms with many villagers

**Partly.** One building with one villager works. Many builders and several sites weren't tried

1. Choose the sites around the mill or town center.
2. Either order one farm per villager, or give the whole group each farm with the later ones queued.
3. Each builder should start farming when its farm is done.

Next: one `PlayerSquadConstructBuilding` per villager, all in one tick; one call with many villagers in `sg`; `PlayerSquadConstructField(P, sg, bp, posStart, posEnd, false)`, which may not apply to AoE4 farms.

Confirm: one foundation per farm, then each villager's `gather_target` names its own farm.

### Add builders to a foundation

**Player only.** Never sent from script

1. [Pick](#pick-actors) villagers.
2. Send them to the existing foundation.

Players send `SCMD_BuildStructure` onto the foundation in all five recorded games.

Next: `SquadEntity(P, sg, SCMD_BuildStructure, eg, false)`; `SCMD_DefaultAction` with the same arguments.

Confirm: the foundation's `hp` rises faster. The new builders' `position` is at the site.

### Cancel a foundation

**Player only.** Never sent from script

1. Take the unfinished building.
2. Cancel it and get the refund.

Players send `CMD_CancelConstruction` in all five recorded games.

Next: `Entity(P, eg, CMD_CancelConstruction)`, with the foundation as `eg`.

Confirm: `GE_ConstructionCancelled` and the refund.

### Build a wall with a gate

**Blocked.** Both palisade calls did nothing, but with the generic blueprint. Gates weren't tried

The goal is a wall from a forest edge to the map edge with a gate in it.

1. Find the two ends. The forest end comes from the tree positions, the map end from the map size.
2. Order the wall from one end to the other.
3. Turn one segment into a gate, or place a gate on it.
4. Check for gaps.

| Step | Tried | Result |
|---|---|---|
| 2 | `PlayerSquadConstructFence(P, sg, bp, posStart, posEnd, false)` with `building_defense_palisade` | No new building in 5 s ([run 3][r3]) |
| 2 | `PlayerSquadConstructSlottedSpline(P, sg, bp, posStart, posEnd, false)`, same blueprint | Same |

The English player should have used `building_defense_palisade_eng`, so the blueprint may be the only fault. No recorded human built a wall; an AI built 43 segments and 6 gates (12-12 Ottoman), which shows how the finished pieces look.

Next: both calls with the civ's blueprint; the `core_convert_to_palisade_gate` and `core_convert_to_gate` abilities on a finished segment with `EntityAbility`; `PlayerSquadConstructSlottedSplineReplacer` with `building_defense_palisade_gate_<civ>`; then the `Planned` variants.

Confirm: a foundation per segment, the gate's blueprint on one of them, and no gap between the ends.

### Repair a building

**Probably.** The villager was already busy when both calls went out

1. [Pick](#pick-actors) villagers and the damaged building.
2. Order the repair.

| Tried | Result |
|---|---|
| `SquadEntityAbility(P, sg, eg, villager_repair, false, false)` | No change seen, already busy ([run 3][r3]) |
| `SquadEntity(P, sg, SCMD_DefaultAction, eg, false)`, 3 s later | Same |

The target was the house from an earlier step, which may have been unfinished and not damaged. No recorded game has a player's repair.

Next: each call alone, with an idle villager and a building at half health.

Confirm: the building's `hp` rises and resources fall.

### Repair a ram or siege with villagers

**Untested.** No run or recorded game has it

1. [Pick](#pick-actors) villagers and the damaged siege engine.
2. Order the repair. The engine should stand still.

`villager_repair` says it repairs siege engines. A ram is a squad, not a building, so the target form differs from [repairing a building](#repair-a-building).

Next: `SquadSquadAbility(P, sg, sg2, villager_repair, false, false)`; `SquadEntityAbility` with the ram's member entity in the EGroup; `SquadSquad(P, sg, SCMD_DefaultAction, sg2, false)`. Ottoman handcannoneers have `infantry_repair`, also for siege.

Confirm: the ram's `hp` rises.

### Build a ram with military units

**Player only.** Never sent from script

1. Research siege engineering if the civ needs it, and [pick](#pick-actors) infantry.
2. Order the ram near the target.
3. Send more units to help.

Players built three rams each in 12-12 English and 12-22 Hard. In the first, archers built them and extra units joined with `SCMD_BuildStructure`.

Next: `PlayerSquadConstructBuilding(P, sg, bp, pos, facingPos, false)` with infantry as `sg` and the ram's field-construction blueprint, whose name has to be found first; then [add builders](#add-builders-to-a-foundation).

Confirm: a ram squad appears. It [may come without a `GE_BuildItemComplete`](../../replay-files/recorder-issues.md#misleading-events).

### Age up

**Player only.** Never sent from script

1. Check the cost and choose the option.
2. Use the civ's way of ageing up:

| Way | Civs | Order | Status |
|---|---|---|---|
| Build a landmark | most | [place a building](#place-a-building) with the landmark's blueprint and many builders | Player only |
| Research a wing | Abbasid, Ayyubid | `EntityUpgrade` on the House of Wisdom | Player only |
| Upgrade the Golden Tent | Golden Horde | `EntityUpgrade` with `upgrade_tent_<age>_<1,2>`, or `EntityAbility` with `age_up_feudal_mon_ha_gol` and its siblings | Untested |
| Choose a commandery | Templar | `EntityUpgrade` or `PlayerUpgrade` with `upgrade_age_<age>_com_<1,2,3>` | Untested |

The [recorder's notes](../../replay-files/recorder-issues.md) have the player's age-ups for the civs that were run.

Next: a landmark with `PlayerSquadConstructBuilding`, since the same call already builds a house; then a wing.

Confirm: `GE_UpgradeComplete` for `feudal_age`, `castle_age` or `imperial_age`.

## Movement

### Move a scout into fog of war

**Probably.** Moves work, but no run noted whether the target was in the fog

1. [Pick](#pick-actors) the scout and a point in the fog.
2. Move it. To cover ground, send several points.

| Tried | Result |
|---|---|
| `SquadMovePos(P, sg, pos, false, false, false, 0)`, scout to the map centre | Works as a move ([run 1][r1]) |

Run 3 had the fog removed by a cheat, so its moves say nothing about fog.

Next: a point known to be unexplored; a point inside a forest or cliff in the fog; several points with `queued` `true`.

Confirm: `position`, and `visible` on what the scout uncovers.

### Reposition or retreat units

**Works.** A plain move to a point or a friendly unit

| Tried | Result |
|---|---|
| `SquadMovePos(P, sg, pos, false, false, false, 0)` | Works (runs 1 and 3) |
| `SquadSquad(P, sg, SCMD_Move, sg2, false)`, to a unit | Works ([run 1][r1]) |

Next: `SquadMovePosFacing` to set the direction; several squads at once, with and without the `BeginSendingSquadCommandsAsFormation` and `End…` wrapper.

Confirm: `position`.

### Patrol

**Works.** Between the unit and one point

| Tried | Result |
|---|---|
| `SquadPos(P, sg, SCMD_AddPatrolPoint, pos, false)` | Works ([run 3][r3]) |

Next: a second `SCMD_AddPatrolPoint` for a longer route.

Confirm: `position` goes out and comes back.

### Hold or stop

**Player only.** The script sent both, but only to units that were already idle

1. [Pick](#pick-actors) the units.
2. Hold, to stay and fight in place, or stop, to drop the current order.

| Tried | Result |
|---|---|
| `Squad(P, sg, SCMD_HoldPosition, false)` | Sent in runs 1 and 3 to an idle squad, so nothing could change |
| `Squad(P, sg, SCMD_Stop, false)` | Same |

Run 3 moved the squad first, but it was idle again before each of the two orders went out.

Next: send each within a second of a long move, and read `Squad_IsHoldingPosition`.

Confirm: the unit stops short of its target.

### Change formation

**Probably.** Two of the three were sent, and nothing reads formation

| Tried | Result |
|---|---|
| `SquadAbility(P, sg, core_formation_wedge, false, false)` | Sent ([run 3][r3]) |
| `SquadAbility(P, sg, core_formation_line, false, false)` | Sent ([run 3][r3]) |

Players use line and spread too. One switched line off again with `SCMD_StopAbility` (12-22 Hard), so a formation may be a toggle.

Next: `core_formation_spread`; a group of ten units, moved after each change; turning a formation off.

Confirm: `GE_AbilityExecuted`, then the units' positions relative to each other.

## Combat

### Attack a chosen unit or building

**Player only.** The probe never had an opponent

1. [Pick](#pick-actors) the attackers and a visible target.
2. Order the attack.

Players send `SCMD_Attack` onto units and buildings in every recorded game with an opponent.

Next: `SquadSquadAttack(P, sg, sg2, false, false, "", false)` for a unit and `SquadEntityAttack(P, sg, eg, false, false, "", false)` for a building; then `SquadSquad` and `SquadEntity` with `SCMD_Attack`. For a tower or keep, the [`CMD_Attack` calls](localcommand.md#command-types). Test a target in the fog too.

Confirm: the target's `hp` falls. The attacker's target isn't recorded, so other units nearby can blur this.

### Attack-move

**Works.** To a point

| Tried | Result |
|---|---|
| `SquadPos(P, sg, SCMD_AttackMove, pos, false)` | Works ([run 1][r1]), as a move. No enemy was there to fight |
| `SquadAttackMovePos(P, sg, SCMD_AttackMove, pos, "", false, false)` | No effect |

Next: an attack-move past an enemy; a large group. A player moved up to 60 squads this way.

Confirm: `Squad_IsAttackMoving`, `position`, and a fight on the way.

### Attack the ground

**Probably.** The call was sent and gave archers an order. Nothing shows they attacked

1. [Pick](#pick-actors) ranged units or siege that can attack the ground.
2. Order the attack on a point.

| Tried | Result |
|---|---|
| `SquadPositionAttack(P, sg, pos, false, false, "", false)`, archers | An idle squad started an order ([run 1][r1], log id=17) |
| same, spearmen | No evidence either way (log id=16) |

[localcommand.md](localcommand.md#attacking-the-ground) says what the check read and what it leaves open. There was no opponent and nothing at the target, so no damage could have shown.

Next: a mangonel, aimed at a point next to an own building or a sheep, watched by the player.

Confirm: the player sees shots land, or something at the point loses `hp`.

### Garrison units inside a ram

**Untested.** No run or recorded game has it

1. Check that the ram can carry units. Base data gives the unload ability to some rams, such as `unit_ram_ayy`, `unit_ram_cru` and `unit_siege_ram_3_lan`; which others can carry isn't established.
2. Send the infantry into it.

Next: `SquadSquad(P, sg, SCMD_Load, sg2, false)`, which matches the order players send [onto a mangonel](#load-or-unload-other-siege); then `SquadSquadLoad(P, sg, SCMD_Load, sg2, false, false)`.

Confirm: the unit's `garrison` names the ram.

### Ungarrison units from a ram

**Untested.** No run or recorded game has it

1. Move the ram to where the units should get out.
2. Unload it.

Next: `SquadPosAbility(P, sg, pos, siege_tower_hold_unload, false, false)` for rams that carry it, or `beachhead_ram_hold_unload` for the Golden Horde and `siege_hold_unload_ott` or `siege_unload_all_ott` for the Ottomans; `SquadPos(P, sg, SCMD_UnloadSquads, pos, false)`; `Squad(P, sg, SCMD_Unload, false)`.

Confirm: `garrison` is gone from the units.

### Load or unload other siege

**Player only.** Never sent from script. Siege towers haven't been seen at all

1. Send the units into the siege engine: a siege tower, or a mangonel that can be manned.
2. For a tower, move it to the wall.
3. Unload onto the wall or the ground.

| Step | Seen |
|---|---|
| 1 | A player sent archers and handcannoneers onto mangonels with `SCMD_Load` (12-12 Ottoman) |
| 3 | Not seen |

Next: `SquadSquad(P, sg, SCMD_Load, sg2, false)` on both; `SquadEntityAbility(P, sg, eg, siege_tower_unload_on_wall, false, false)` for the wall; the [ram](#ungarrison-units-from-a-ram) unload calls for the ground.

Confirm: `garrison` appears and goes, and the units' `position` is on the wall.

## Garrison and religion

### Garrison villagers in the nearest building

**Works.** Into a town center. Which of two calls did it is open

1. [Pick](#pick-actors) the villagers and remember each one's `gather_target`.
2. Find the nearest own town center, keep or tower with room.
3. Send them in. For a raid, the town bell sends everyone at once.

| Tried | Result |
|---|---|
| `SquadEntity(P, sg, SCMD_Load, eg, false)`, then `SquadEntityLoad(P, sg, SCMD_Load, eg, false, false)` 3 s later | Works, seen ([run 1][r1]). Sent the same way in [run 3][r3], with no check that could see it |

Players send the first form.

Next: each call alone; a keep, a tower and a full building; the bell, `EntityAbility(P, eg, town_center_town_bell, false, false)`.

Confirm: `garrison` names the building.

### Ungarrison and return to previous work

**Probably.** The unload was sent and may have worked. Going back to work wasn't tried

1. Unload the building.
2. Send each villager back to the `gather_target` it had before, or let the game do it.

| Step | Tried | Result |
|---|---|---|
| 1 | `Entity(P, eg, CMD_Unload)`, to every own `town_center` | Sent in runs 1 and 3. The check can't see it |
| 1 | `EntityPos(P, eg, CMD_UnloadSquads, pos)`, aimed at the map centre | Same |

After the town bell, `villager_return_to_work` fires and the villagers come out (`game_0011`). An AI's villagers went back to their earlier target 73 times and to another one 50 times (12-22 Hard), so returning isn't guaranteed.

Next: each unload call alone; ringing the bell a second time; `SquadAbility(P, sg, villager_return_to_work, false, false)`; `hold_return_to_work` and `global_return_to_work`, whose actors aren't known. The sure way is [gathering](#reassign-villagers-to-a-resource) again.

Confirm: `garrison` is gone, then `gather_target` equals the remembered one.

### Pick up and deposit a relic

**Partly.** The pickup works. The deposit was never sent

1. Send a monk to the relic.
2. Send it to an own religious building, or drop the relic on the ground.

| Step | Tried | Result |
|---|---|---|
| 1 | `SquadEntityAbility(P, sg, eg, pickup_relic, false, false)` | Works ([run 1][r1]) |
| 1 | `SquadEntity(P, sg, SCMD_PickUpSimItem, eg, false)` | No effect |
| 2 | `monk_statetree_deposit_relic`, onto a building | Player only (12-12 Ottoman) |
| 2 | `monk_statetree_drop_relic`, onto a point | Player only ([run 2][r2]) |

Next: `SquadEntityAbility(P, sg, eg, monk_statetree_deposit_relic, false, false)` and `SquadPosAbility(P, sg, pos, monk_statetree_drop_relic, false, false)`. Units that carry relics without a monk may use other abilities.

Confirm: `held_item` becomes 1, then 0 at the building.

### Capture a holy site, convert or heal

**Player only.** Never sent from script. Healing wasn't seen as an order

| Goal | Ability | Seen |
|---|---|---|
| Capture a holy site | `monk_capture_holy_site`, onto the site | 12-12 Ottoman: ordered at least once. The ability fired four times, on two monks |
| Convert | `monk_conversion`, no target: it takes enemies in range | 12-12 Ottoman, once |
| Heal | `monk_heal_target`, onto a friendly unit | Untested. It fired once on a player's monk with no order for it (12-12 Ottoman), so the monk probably healed by itself |

Next: `SquadEntityAbility(P, sg, eg, monk_capture_holy_site, false, false)`; `SquadAbility(P, sg, monk_conversion, false, false)`; `SquadSquadAbility(P, sg, sg2, monk_heal_target, false, false)`. Walking a monk onto the site may be enough to capture it.

Confirm: the site's owner; the converted unit's `owner`; the healed unit's `hp`.

## Abilities and other

### Use a unit or building ability

**Partly.** One targeted unit ability works. The other forms are weaker

The actor and the target decide the function:

| Target | From a unit | From a building |
|---|---|---|
| None or itself | `SquadAbility(P, sg, bp, false, false)`: Probably (formations, [run 3][r3]) | `EntityAbility(P, eg, bp, false, false)`: sent once, [no effect](#buy-or-sell-at-the-market) |
| Point | `SquadPosAbility(P, sg, pos, bp, false, false)`: Player only (relic drop, [run 2][r2]) | `EntityPosAbility(P, eg, pos, bp, false, false)`: Untested |
| Unit | `SquadSquadAbility(P, sg, sg2, bp, false, false)`: Untested | `EntityTargetSquadAbility(P, eg, squadId, bp, false, false)`: Untested |
| Building or object | `SquadEntityAbility(P, sg, eg, bp, false, false)`: Works (`pickup_relic`, [run 1][r1]) | `EntityTargetEntityAbility(P, eg, entityId, bp, false, false)`: Untested |

One working ability shows that the function works, not that every ability with that target does. Test each one a journey needs.

A few civs also have abilities the player owns, for which `PlayerAbility` and `PlayerPosAbility` exist. To switch an ability off, players send `SCMD_StopAbility` or `CMD_StopAbility`; from script, `SquadAbility` again or the direct [`Squad_StopAbility`](other-channels.md#direct-state-functions) are the candidates.

Confirm: `GE_AbilityExecuted`, then the ability's own effect.

### Use civ-specific buttons and abilities

**Player only.** Many were seen from players. None was sent from script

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

The types, and the function for each, are inferred from the abilities' names and descriptions. Seen from players: Supervise and Collect Tax (12-09), military school output (12-12 Ottoman), Setup Camp (both 12-22 games), Place Palings (12-22 Hardest), Yorishiro deposit ([run 2][r2]).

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

Other civ actions that aren't in this list, because the base data files them as always-on or as upgrades: Abbasid golden ages and wings, Ayyubid villager and trader swaps, French and Jeanne trade resource choice, Ottoman vizier points, Mongol packing.

Next: one ability per type, starting with `SquadEntityAbility(P, sg, eg, official_supervise_building_target_chi, false, false)`, since the function works for relics.

Confirm: `GE_AbilityExecuted`, then the effect. The [`toggle_*` modes](../../replay-files/recorder-issues.md#misleading-events) don't show in the state.

### Delete my own unit or building

**Partly.** Deleting a unit works. A building wasn't tried

| Tried | Result |
|---|---|
| `Squad(P, sg, SCMD_Destroy, false)` | Works ([run 1][r1]) |

Players' deletes appear as the `core_unit_death` ability.

Next: `Entity(P, eg, CMD_Destroy)` on a building; `EntityAbility(P, eg, core_building_scuttle, false, false)`; `SquadAbility(P, sg, core_unit_death, false, false)`, to see whether both ways behave alike.

Confirm: the item goes to `null`.

### Surrender

**Untested.** No run or recorded game has it

It ends the game, so it has to be the last step of a session.

Next: `Player(P, P, PCMD_Surrender)`; then the game's own [surrender functions](other-channels.md#network-events-and-game-scripts).

Confirm: the game ends with a loss.

[r1]: ../data/run_report.md#run-1-2026-11-23-hre-age-ii-no-opponent
[r2]: ../data/run_report.md#run-2-2026-11-24-japanese-monitor-only
[r3]: ../data/run_report.md#run-3-2026-11-24-byzantine-macedonian-and-english-age-iii
