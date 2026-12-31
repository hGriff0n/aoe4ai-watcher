# Command game run sheet

This game was played on 2026-12-31 as `game_0095`, and its results are in [live session 11](../data/run_report.md#live-session-11-2026-12-31-english-against-three-idle-ais). The numbers in brackets there, such as 3.1, are the checks of the sheet as it was played. This sheet holds only what is still to try ([why](../../unknown_gameplay.md#uses-of-the-librarys-commands-not-tried-in-a-game)).

## How to read

- **You** is the person playing. **Claude** sends and reads with `code/inject.py` ([live session](../readme.md#live-session)). **Pass** is what passing looks like. Anything else is a finding: note the tick and go on.
- `send X` is `uv run python docs/research/command-probe/code/inject.py send "X"`, from your seat. Several commands in one send, each quoted, run in order in one tick.
- `V1`, `S1`, `TC`, ... are ids from `status` (the selection) or `find`. `x, z` are free, flat spots, read from the position of a unit you put there.

## 1. Setup

**You:**

1. Build and install the mod. Start the Watcher with `--observer-mode --ring-size 0`.
2. Lobby: English against one Easy AI, starting age Castle (III), highest starting resources. Agent Seats **on** for the AI's row, which switches the AI off, and off for yours. No cheats.
3. Build a barracks, a blacksmith, a mill and a monastery. Research Siege Engineering, and Professional Scouts at the mill. Train 4 spearmen, S1 to S4, a scout, C1, and a monk, M1.
4. Find deer near the town center, a relic, and an enemy unit and building, and keep each in sight.

**Claude:** `status`: advancing, no "ticks missing". Then a ram, `send "Build([S1, S2, S3, S4], 'unit_ram_3_eng', x, z)"`, and a palisade, `send "Build([V1, V2], 'building_defense_palisade_eng', x, z, to=(x2, z2))"`, 15 m long. Wait until both are finished.

## 2. Units let out

Units come out 2 to 3 ticks after the command. The mod sends what is kept for them on the first tick they are outside ([orders for units inside](../../../codemap/gamemod/aoe4ai2/orders.md#orders-for-units-inside)). This section checks that this works, and looks for an earlier moment.

**Prepare:** `send "Watch()"` once, then `send "Rally(TC, <gold>)"`. Fill the holders with `Garrison([V1, V2, S1, S2], TC)` and `Garrison([S3, S4], RAM)`. Before each row, fill whichever is empty again and wait until all are inside. `x, z` is a free spot about 20 m from the holder, on the side away from the gold, and `gx, gz` is the gold's position.

**Send:** what a cell shows is what follows `send`. "Then" starts another send. After each row, `send "Watched()"` and note its lines; as every read does, it shows as an `ERROR` line.

**Read the recording:** `garrison` and `position` are written every tick. `order` is read only once a second for each unit, and these probe orders don't update `pending_orders`, so go by `position` for what a unit does. An event's `tick` is the recording tick that comes right after it.

Rows c to e let the units out with the probe's own `unload`, which the mod isn't told of. So it sends them nothing, and without an order of ours they only walk out toward `gx, gz`.

| # | Send to the town center | Send to the ram | What to look for |
|---|---|---|---|
| a | `"Ungarrison([TC])"` | `"Ungarrison([RAM])"` | Timing and payload. The tick of `GE_SquadUnloaded` for each unit, against the first tick with its `garrison` null. The payload's fields, and whether the unit reads as still inside, where, and idle |
| b | `"ReadSquad(<V1>, 'order(s, SCMD_Move, World_Pos(x, 0, z))')"`, then `"ReadSquad(<V2>, 'order(s, SCMD_Gather, <tree>)')"`, then `"ReadSquad(<S1>, 'order(s, SCMD_Attack, <deer>)')"` | `"ReadSquad(<S3>, 'order(s, SCMD_Move, World_Pos(x, 0, z))')"` | A direct unqueued order, with nobody let out. Whether each comes out alone and does it, how many ticks later, and that S2 and S4 stay. The report ends in `= nil` when the call didn't raise, and has `failed:` when it did |
| c | `"ReadEntity(<TC>, 'unload(e, World_Pos(gx, 0, gz))')" "ReadSquad(<V1>, 'order(s, SCMD_Move, World_Pos(x, 0, z))')" "ReadSquad(<V2>, 'order(s, SCMD_Gather, <tree>)')" "ReadSquad(<S1>, 'order(s, SCMD_Attack, <deer>)')"` | `"ReadSquad(<RAM>, 'unload(s, World_Pos(gx, 0, gz))')" "ReadSquad(<S3>, 'order(s, SCMD_Move, World_Pos(x, 0, z))')"` | The same right behind an unload, whose report ends in `= nil` too. V1, V2, S1 and S3 do their order from the first tick out, or walk toward `gx, gz` as S2 and S4 do |
| d | `"MoveOnUnload(<V1>, x, z)" "ReadEntity(<TC>, 'unload(e, World_Pos(gx, 0, gz))')"` | `"MoveOnUnload(<S3>, x, z)" "ReadSquad(<RAM>, 'unload(s, World_Pos(gx, 0, gz))')"` | An unqueued order from the event. `Watched` has a `MoveOnUnload` line ending in `move: sent`, or in `failed:` and the error; `still waits` means no event named the unit. V1 and S3 go to `x, z` at once and stay: the order replaced the walk out. They go on toward `gx, gz`: the walk out replaced the order |
| e | `"MoveOnUnload(<V1>, x, z, queued=True)" "ReadEntity(<TC>, 'unload(e, World_Pos(gx, 0, gz))')"` | `"MoveOnUnload(<S3>, x, z, queued=True)" "ReadSquad(<RAM>, 'unload(s, World_Pos(gx, 0, gz))')"` | A queued order from the event. V1 and S3 go toward `gx, gz`, then to `x, z`: it joined the walk out. Straight to `x, z`: there was no walk to join yet. They stay near `gx, gz`: the order was lost |
| f | `"Rally(TC, <gold>)" "Ungarrison([TC])" "Move([V1, V2], x, z)"` | | The mod's own order. `pending_orders` of V1 and V2 on the first tick their `garrison` is null, which should hold the move, and whether they turn straight to `x, z` or first walk toward the gold |

## 3. Checks

In this order. Each row's sends are separate unless it says otherwise. An order to units inside has to name every unit of a blueprint in there, so garrison only the units a row names.

| # | Send | Pass |
|---|---|---|
| 1 | `Move([S1, S2], x, z)`; `Attack([S1, S2], <deer or sheep>)`; `Gather([V1, V2], <tree>)` | the units really do each one, and there is no script error. The script destroys its groups right after the order. If this fails, stop: every other check depends on it |
| 2 | `Build([V1], 'building_defense_palisade_gate_eng', target=<finished palisade piece>)`, not an end piece | V1 builds the gate, and 25 wood is taken once |
| 3 | `Garrison([S1, S2], RAM)`. Once they are in: `Ungarrison([RAM], x, z)`, 20 m away | the ram drives there, and only then both come out |
| 4 | `Garrison([V1, V2, S1], TC)`. Once they are in: `Rally(TC, <gold>)`, `Ungarrison([TC])` in one send | all come out toward the gold. V1 and V2 mine it, S1 stands there |
| 5 | the same garrison. Once they are in: `Ungarrison([TC])`, `Move([V1, V2], x, z)` in one send, with `x, z` away from the gold | V1 and V2 go to `x, z` and stay. S1 walks to the gold and stands there |
| 6 | `Gather([V1], <gold>)`, `Gather([V2], <tree>)`. Once both work: `Garrison([V1, V2], TC)`, and once in, `ReturnToWork([TC])` | V1 goes back to the gold, V2 to the tree |
| 7 | `Move([S1, S2, S3], x, z)`, `HoldPosition([S1])` in one send | S2 and S3 walk, S1 stays. One line `warning: #1 Move: left out, for #2 HoldPosition: <S1>` |
| 8 | `Garrison([V1, V2], TC)`. Once they are in: `Move([V1, V2], x, z)` alone. About 20 s later: `Ungarrison([TC])` | nothing comes out and there is no error after the `Move`. After the `Ungarrison` both go to `x, z`, not to the rally |
| 9 | the same garrison. Once they are in: `Move([V1], x, z)` | nobody comes out, and one error: `skipped #1 Move: <V1> is inside <TC>, where an order is for every <blueprint>: add <V2>` |

## 4. Rallies

What a unit does at a rally onto something other than a resource, first for units a building makes, then for units let out, which the mod [orders there itself](../../../codemap/gamemod/aoe4ai2/orders.md#units-let-out). `<spearman>` is the blueprint of S1.

| # | Send | Look for |
|---|---|---|
| 1 | `Rally(TC, <deer>)`, `Train(TC, 'unit_scout_1_eng')` | The scout goes to the deer, kills it, and picks up and carries the carcass. In the recording, the town center's `rally` before and after the deer dies, and the scout's `order`, `pending_orders` and `contents` |
| 2 | `Rally(TC, <another deer>)`, `SetUnitOrders(TC, [Move([], x, z)])`, `Train(TC, 'unit_scout_1_eng')` in one send | Whether the scout still hunts before it goes to `x, z`, and whether it has the carcass with it. The same fields |
| 3 | `Rally(<barracks>, <enemy unit>)`, `Train(<barracks>, <spearman>)`. Then the same with `<enemy building>` | The spearman attacks it, or walks there and stands |
| 4 | `Rally(<monastery>, <relic>)`, `Train(<monastery>, 'unit_monk_3_eng')` | The monk picks the relic up, or stands beside it |
| 5 | `Garrison([C1], TC)`. Once it is in: `Rally(TC, <deer>)`, `Ungarrison([TC])` in one send | As row 1. The mod sends an attack on the deer: whether the scout then picks up the carcass |
| 6 | as row 5 with S1, onto an enemy unit, an enemy building and a deer in turn | It attacks each |
| 7 | as row 5 with M1, onto a relic | It picks the relic up |

## 5. Optional

- **Units let out with orders:** garrison V1 and S1 in the town center, then `Rally(TC, (x, z))`, `SetUnitOrders(TC, [Move([], x2, z2)])`, `Ungarrison([TC])`. Each walks to the rally point, then to the second one.
- **A holder's end:** garrison V1 and V2 in a house or outpost that can hold them, `Move([V1, V2], x, z)`, then `Delete([<building>])`. Both go to `x, z`.
- **Help with siege, queued:** while a ram is being built, `Move([S4], x, z)`, `Build([S4], target=RAM, queued=True)`. S4 walks to the point, then helps.
- **A landmark without builders:** `Build([], 'building_landmark_age3_whitehall_palace_eng', x, z)`, with no other landmark being built. It is placed and charged once.
- **Age-ups of other civs,** each in its own game. `age` goes up when it is done:
    - Abbasid, age I: `AgeUp('upgrade_add_economy_wing', building=<House of Wisdom>)`
    - Knights Templar, age I: `AgeUp('upgrade_age_dark_com_1_tem', building=<town center>)`
    - Golden Horde: `AgeUp('upgrade_tent_dark_2_cart_mon_ha_gol', building=<Golden Tent>)`. If it does nothing, `UseAbility([<Golden Tent>], 'age_up_feudal_mon_ha_gol')`
- **An ability a player owns, and a building's ability with a target,** in a game with a civ that has one; we know of none for the English: `PlayerAbility(<name>)`, and `UseAbility([<building>], <name>, <target>)`.

## 6. Save the recording

As in [the other run sheet](probe-game.md#6-save-the-recording), before another game or a Watcher restart, into `data/command-game-NNNN`.
