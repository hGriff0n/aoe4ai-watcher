# Command game run sheet

One game that tries what the library's commands do that no game has shown yet ([the list](../../unknown_gameplay.md#uses-of-the-librarys-commands-not-tried-in-a-game)), and which call makes a seat other than the local player's surrender. The most important and cheapest checks come first, surrender last. Checks in one part run at the same time. Not played yet.

## How to read

- **You** is the person playing. **Claude** sends and reads with `code/inject.py` ([live session](../readme.md#live-session)). **Pass** is what passing looks like. Anything else is a finding: note the tick and go on.
- `send X` is `uv run python docs/research/command-probe/code/inject.py send "X"`, from seat 1, yours. `send --seat 2 X` sends for an AI's seat. Several commands in one send, each quoted, run in order in one tick.
- `V1`, `S1`, `TC`, ... are ids from `status` (the selection) or `find`. `x, z` are free, flat spots at least 15 m apart, read from the position of a unit you put there.
- "Stock" is `players.<you>.resources` in `run/agent_null/gamestate.jsonl`. The answer to a `Read...` comes back as an `ERROR` line.
- "The pieces" of a wall are the new `building_defense_*` items in the recording on that tick.

## 1. Setup

**You:**

1. Build and install the mod. Start the Watcher with `--observer-mode --ring-size 0`.
2. Lobby: a dry, open land map with relics, such as Dry Arabia. You in the top row and **three Easy AIs** below, all four English, each on a **different team**. Starting age Castle (III), highest starting resources, standard victory conditions. Agent Seats **on** for the three AI rows, which switches the AIs off, and off for yours.
3. No cheats: instant build would spoil parts 2 to 4.
4. In the game: leave the first villagers idle, so nothing but the commands moves the stock. Build a barracks, a monastery, a market and a blacksmith. Train villagers up to 12, 10 spearmen and a monk. Research Siege Engineering at the blacksmith. Then stop all villagers.

**Claude:** `status`: seat 1, advancing, no "ticks missing". If stock runs short: `send "ReadEntity(TC, 'Player_GiftResource(P, RT_Stone, 5000)')"`, and the same with the other types.

## 2. Placing and paying

One send each, 2 ticks apart. Read the stock on the tick before and for the 80 ticks after.

| # | Send | Pass |
|---|---|---|
| 2.1 | `Build([V1], 'building_house_control_eng', x, z)` | no error; the house is in the same tick as `executed_script`; the stock falls by the house's cost once, and not again as V1 arrives and builds |
| 2.2 | `Build([], 'building_house_control_eng', x, z)` | the same with nobody building, and no second charge. Then `Build([V2, V3], target=<it>)`: both build it, for free |
| 2.3 | `Build([], 'building_resource_farm_eng', x, z)` | as 2.2 |
| 2.4 | `Build([V4], 'building_house_control_eng', <TC x>, <TC z>)` | error `the site is blocked`, stock unchanged |
| 2.5 | `Build([V1], 'building_house_control_eng', x, z)`, then on the next tick `Cancel(<it>)` | the house goes, one refund, stock as before |
| 2.6 | the same, with `Delete([<it>])` | the same |

If 2.1 says `the game placed nothing` while a house appears, stop: `Build` can't charge, and the rest of parts 2 and 3 with it.

## 3. Walls, the gate and siege

First, without placing anything: `send "ReadEntity(TC, 'Entity_GetFenceEntityCount(BP_GetEntityBlueprint([[building_defense_palisade_eng]]), World_Pos(x1, 0, z1), World_Pos(x2, 0, z2))')"`, with the ends of 3.1.

| # | Send | Pass |
|---|---|---|
| 3.1 | `Build([V1, V2], 'building_defense_palisade_eng', x1, z1, to=(x2, z2))`, 12 m long | the pieces appear at once, each charged once. Note whether the count read above is the segments only, or the segments and the bastions |
| 3.2 | `Build([], 'building_defense_palisade_eng', x1, z1, to=(x2, z2))` | the pieces appear with nobody building, charged once. Then `Build([V3], target=<piece>)`: no second charge |
| 3.3 | `Build([V4, V5], 'building_defense_wall_eng', x1, z1, to=(x2, z2))` | a stone wall, charged stone per piece |
| 3.4 | `UseAbility([<finished palisade segment>], 'core_convert_to_palisade_gate')`, and once on an unfinished one | it becomes a gate. Note what the stock pays, if anything, and when |
| 3.5 | `Build([S1, S2, S3, S4], 'unit_ram_3_eng', x, z)` | no `site is blocked` and no `gives no cost`; the ram's cost taken once; a ram comes out that takes a `Move` |
| 3.6 | `Build([], 'unit_ram_3_eng', x, z)` | either placed and charged once, or refused with the stock unchanged |
| 3.7 | while 3.5 is built: `send "ReadEntity(TC, 'Player_GetEntityBPCost(P, BP_GetEntityBlueprint([[unit_ram_3_eng]]))')"` | the ram's usual cost |

**You:** while the ram of 3.5 is half built, right-click it with two other spearmen. **Claude:** note the order their `GE_SquadCommandIssued` shows: that is the call for helping with siege.

## 4. Landmark

`AgeUp('building_landmark_age3_whitehall_palace_eng', [V7, V8, V9, V10, V11, V12], x, z)`

**Pass:** placed, charged once, and `players.<you>.age` goes up when it is finished. It can go on during parts 5 to 7, which don't use these villagers. Then, if there is room, `Build([], 'building_landmark_age3_windsor_castle_eng', x, z)` **before** it finishes: note whether the game places a second one, and `Cancel` it.

## 5. Groups with the gone and the foreign

`D` is a spearman deleted first with `Delete([D])`, `A` a villager of seat 2, `B` seat 2's town center.

| # | Send | Pass |
|---|---|---|
| 5.1 | `Move([S1, D, A, S2], x, z)` | S1 and S2 walk, A doesn't. Errors: `#1 Move: no squad or entity D` and `#1 Move: not the player's: A` |
| 5.2 | `Move([D, A], x, z)` | nobody walks; both errors start with `skipped` |
| 5.3 | `Attack([S1, D], B)` | S1 sets off toward B: a target may be another player's. Then `Stop([S1])` |
| 5.4 | `Gather([V1, D], <relic>)`, sent with the monk for V1 | the monk picks it up, although nobody owns the relic |
| 5.5 | `Gather([V2, D], <deer or boar>)` | V2 goes hunting |
| 5.6 | `Rally(B, (x, z))` | `skipped`, and seat 2's rally stays |

## 6. Queued orders

Send all rows in one go, each with its own unit. Each unit first gets `Move([U], x, z)` to a point 20 m away; the second order is queued behind it.

| Unit | Queued behind the `Move` | Pass: only once it is there |
|---|---|---|
| S1 | `AttackMove([S1], x2, z2, queued=True)` | it goes on to the second point |
| S2 | `Patrol([S2], x2, z2, queued=True)` | it patrols. Note its `order` type: `move`, or something else |
| S3 | `Attack([S3], <wild animal>, queued=True)` | it attacks |
| S4 | `Stop([S4], queued=True)`, then `Move([S4], x2, z2, queued=True)` | note whether the stop drops the last move |
| S5 | `HoldPosition([S5], queued=True)` | it holds: **Claude** reads `ReadSquad(S5, 'orders')` |
| V1 | `Repair([V1], <a damaged building>, queued=True)` | it repairs |
| V2, carrying | `DropOff([V2], queued=True)` | it drops off at the nearest building, then goes back to work |
| V3, carrying | `DropOff([V3], TC, queued=True)` | it drops off, and stands idle |
| V4 | `Garrison([V4], queued=True)` | it goes in. Then `Ungarrison([V4], queued=True)`: it comes out to work |
| the monk, with the relic | `DropOff([M], (x2, z2), queued=True)` | the relic lies at the second point, not where the monk stood |
| S6 | `UseAbility([S6], 'core_formation_line', queued=True)` | it goes through without an error |

**You** give the villagers something to carry first, and damage a building: have two spearmen attack your own house for a moment.

Then, at buildings and without a queue:

| # | Send | Pass |
|---|---|---|
| 6.1 | `Move([S7], target=TC)` | S7 walks up to the town center and stops outside |
| 6.2 | `UseAbility([MARKET], 'core_market_buy_wood', queued=True)` | one lot of wood bought |
| 6.3 | `Garrison([V1, V2, V3], TC)`, `Garrison([V4, V5], <house or second holder>)`, then `Ungarrison([TC, <the other>], x, z)` | both let everyone out |
| 6.4 | `Delete([<house>, <house>])`, two finished ones | both go |
| 6.5 | `send --seat 2 "Build([], 'building_house_control_eng', x, z)"`, `x, z` in reach of your town center's arrows with villagers inside, then `Attack([TC], <that house>)` | the town center fires at it. If the game places nothing there, skip it |

## 7. Production

| # | Send | Pass |
|---|---|---|
| 7.1 | `Train(BARRACKS, 'unit_spearman_2_eng')` 20 times in one send | 20 in the `queue`, or note where it stops: the queue's limit. The stock falls by 20 times the cost that no error names |
| 7.2 | `Cancel(BARRACKS, 19)` and `ReadEntity(BARRACKS, 'Player_GetResource(P, RT_Food)')` in one send | the read already has the refund |
| 7.3 | `ReadEntity(TC, 'Player_GiftResource(P, RT_Food, -N)')`, with `N` so that 10 food is left; then `Train(TC, 'unit_villager_1_eng')` | the error says it costs more food than there is, and the villager is **not** in the `queue`. Give the food back |
| 7.4 | `Research(MARKET or BLACKSMITH, <an upgrade it offers>)` | the stock falls by what `Player_GetUpgradeBPCost` gives |
| 7.5 | on an unfinished barracks: `ReadEntity(<it>, 'Entity_HasProductionQueue(e)')`, then `Train` there | `false`, and `makes nothing`. If `true`, the `Train` disappears without a word |
| 7.6 | on an unfinished palisade piece: `ReadEntity(<it>, 'Entity_IsBuilding(e)')` | either: the script goes by the name too |
| 7.7 | `Rally(TC, (x, z))`, `SetUnitOrders(TC, [Gather([], <gold>)])`, `Train(TC, 'unit_villager_1_eng')` | the villager reaches the point, then mines |
| 7.8 | `Rally(BARRACKS, S8)`, then `Delete([S8])`, then `Train` a spearman | it walks to where S8 was. Note the building's `rally` |

## 8. Surrender

Why these calls: [Surrender for another player](journeys.md#surrender-for-another-player). Three AI seats, so a seat can go without ending the game. **Before each**, note the seat's number of units and buildings. **After each**, wait 80 ticks and read, in the newest `warnings.*.txt` of the game's `LogFiles`, every line with `Core_`, `killed on` or `GAME OVER`; and in the recording that player's `alive`, and what is left of its units and buildings.

| # | Send | Pass |
|---|---|---|
| 8.1 | `send --seat 4 "SurrenderBy('notify')"` | log: `Core_SetPlayerDefeated() - Player <n> defeated. Reason = 12`, then `Player [...] killed ... due to [loss]`; no `Core_SetPlayerVictorious`; the game goes on. **You:** the message "... surrendered" shows |
| 8.2 | `send --seat 3 "SurrenderBy('kill')"` | the `killed` line only, without `defeated`: the player would be missing from `losers` |
| 8.3 | `send --seat 3 "SurrenderBy('notify')"` | the `defeated` line too. Needed all the same: until then the game still counts seat 3 as your enemy, and 8.4 can't end it |
| 8.4 | `send --seat 2 "SurrenderBy('broadcast')"`. Nothing within 40 ticks: `SurrenderBy('notify')` | as 8.1, then `Core_SetPlayerVictorious() - Player <you> wins`, `GAME OVER`, and your victory screen. The Watcher prints `game_over reason=match_end`; its `winners` and `losers` are the players of the `Victorious` and `Defeated` lines |

If 8.1 does nothing, try `defeated`, then `lose`, on seat 4 before going on.

## 9. Save the recording

As in [the other run sheet](probe-game.md#6-save-the-recording), before another game or a Watcher restart, into `data/command-game-NNNN`. **You** stay on the victory screen until Claude says so.

## Optional: another game

Only for what this game can't show. Each needs its own civ or a new game.

- **Your own surrender.** Any game with one AI: `send "Surrender()"`. Pass: your defeat, with no `PCMD_Surrender` sent before.
- **Abbasid**, age I to II: `AgeUp('upgrade_add_economy_wing', building=<House of Wisdom>)`. Pass: the wing finishes and `age` goes up.
- **Knights Templar**, age I to II: `AgeUp('upgrade_age_dark_com_1_tem', building=<town center>)`. The same.
- **Golden Horde**: `AgeUp('upgrade_tent_dark_2_cart_mon_ha_gol', building=<Golden Tent>)`. If it does nothing, `UseAbility([<Golden Tent>], 'age_up_feudal_mon_ha_gol')`.
- **An ability a player owns, and a building's ability with a target.** We know of none for the English. In a game with a civ that has one: `PlayerAbility(<name>)`, and `UseAbility([<building>], <name>, <target>)`, plain and queued.
