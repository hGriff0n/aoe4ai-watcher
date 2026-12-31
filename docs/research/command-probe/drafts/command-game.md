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
3. Build a barracks and a blacksmith, and research Siege Engineering. Train 4 spearmen, S1 to S4.

**Claude:** `status`: advancing, no "ticks missing". Then a ram, `send "Build([S1, S2, S3, S4], 'unit_ram_3_eng', x, z)"`, and a palisade, `send "Build([V1, V2], 'building_defense_palisade_eng', x, z, to=(x2, z2))"`, 15 m long. Wait until both are finished.

## 2. Units let out

Units come out 2 to 3 ticks after the command, and the mod then waits 2 more (`_WALK` in `orders.scar`) before it sends what a batch held for them. This section looks for a way without that wait.

**Prepare:** `send "Watch()"` once, then `send "Rally(TC, <gold>)"`. Fill the holders with `Garrison([V1, V2, S1, S2], TC)` and `Garrison([S3, S4], RAM)`. Before each row, fill whichever is empty again and wait until all are inside. `x, z` is a free spot about 20 m from the holder, on the side away from the gold.

**Send:** what a cell shows is what follows `send`. "Then" starts another send. After each row, `send "Watched()"` and note its lines; as every read does, it shows as an `ERROR` line.

**Read the recording:** `garrison` and `position` are written every tick. `order` is read only once a second for each unit, and these probe orders don't update `pending_orders`, so go by `position` for what a unit does. An event's `tick` is the recording tick that comes right after it.

The probe orders drop what the mod itself would send the unit after it comes out, so the mod's wait doesn't blur the result. The other units behave as the library has them.

| # | Send to the town center | Send to the ram | What to look for |
|---|---|---|---|
| a | `"Ungarrison([TC])"` | `"Ungarrison([RAM])"` | Timing and payload. The tick of `GE_SquadUnloaded` for each unit, against the first tick with its `garrison` null. The payload's fields, and whether the unit reads as still inside, where, and idle |
| b | `"ReadSquad(<V1>, 'order(s, SCMD_Move, World_Pos(x, 0, z))')"`, then `"ReadSquad(<V2>, 'order(s, SCMD_Gather, <tree>)')"`, then `"ReadSquad(<S1>, 'order(s, SCMD_Attack, <deer>)')"` | `"ReadSquad(<S3>, 'order(s, SCMD_Move, World_Pos(x, 0, z))')"` | A direct unqueued order, with nobody let out. Whether each comes out alone and does it, how many ticks later, and that S2 and S4 stay. The report ends in `= nil` when the call didn't raise, and has `failed:` when it did |
| c | `"Ungarrison([TC])" "ReadSquad(<V1>, 'order(s, SCMD_Move, World_Pos(x, 0, z))')" "ReadSquad(<V2>, 'order(s, SCMD_Gather, <tree>)')" "ReadSquad(<S1>, 'order(s, SCMD_Attack, <deer>)')"` | `"Ungarrison([RAM])" "ReadSquad(<S3>, 'order(s, SCMD_Move, World_Pos(x, 0, z))')"` | The same right behind an unload. V1, V2, S1 and S3 do their order from the first tick out, or V1, V2 and S1 go to the rally as S2 does |
| d | `"MoveOnUnload(<V1>, x, z)" "Ungarrison([TC])"` | `"MoveOnUnload(<S3>, x, z)" "Ungarrison([RAM])"` | An unqueued order from the event. `Watched` has a `MoveOnUnload` line ending in `move: sent`, or in `failed:` and the error; `still waits` means no event named the unit. V1 goes to `x, z` at once and stays: the order replaced the rally walk. V1 turns to the gold: the rally walk replaced the order. The ram has no rally, so S3 just walks to `x, z` |
| e | `"MoveOnUnload(<V1>, x, z, queued=True)" "Ungarrison([TC])"` | `"MoveOnUnload(<S3>, x, z, queued=True)" "Ungarrison([RAM])"` | A queued order from the event. V1 goes to the rally point, then `x, z`: it joined the walk. Straight to `x, z`: there was no walk to join yet. Stays at the rally point: the order was lost |

## 3. Checks

In this order. Each row's sends are separate unless it says otherwise.

| # | Send | Pass |
|---|---|---|
| 1 | `Move([S1, S2], x, z)`; `Attack([S1, S2], <deer or sheep>)`; `Gather([V1, V2], <tree>)` | the units really do each one, and there is no script error. The script destroys its groups right after the order. If this fails, stop: every other check depends on it |
| 2 | `Build([V1], 'building_defense_palisade_gate_eng', target=<finished palisade piece>)`, not an end piece | V1 builds the gate, and 25 wood is taken once |
| 3 | `Garrison([S1, S2], RAM)`. Once they are in: `Ungarrison([RAM], x, z)`, 20 m away | the ram drives there, and only then both come out |
| 4 | `Garrison([V1, V2, S1], TC)`. Once they are in: `Rally(TC, <gold>)`, `Ungarrison([TC])` in one send | all come out toward the gold. V1 and V2 mine it, S1 stands there |
| 5 | the same garrison. Once they are in: `Ungarrison([TC])`, `Move([V1], x, z)` in one send, with `x, z` away from the gold | V1 goes to `x, z` and stays. V2 mines the gold, S1 stands there |
| 6 | `Gather([V1], <gold>)`, `Gather([V2], <tree>)`. Once both work: `Garrison([V1, V2], TC)`, and once in, `ReturnToWork([TC])` | V1 goes back to the gold, V2 to the tree |
| 7 | `Move([S1, S2, S3], x, z)`, `HoldPosition([S1])` in one send | S2 and S3 walk, S1 stays. One line `warning: #1 Move: left out, for #2 HoldPosition: <S1>` |

## 4. Optional

- **Units let out with orders:** garrison V1 and S1 in the town center, then `Rally(TC, (x, z))`, `SetUnitOrders(TC, [Move([], x2, z2)])`, `Ungarrison([TC])`. Each walks to the rally point, then to the second one.
- **Help with siege, queued:** while a ram is being built, `Move([S4], x, z)`, `Build([S4], target=RAM, queued=True)`. S4 walks to the point, then helps.
- **A landmark without builders:** `Build([], 'building_landmark_age3_whitehall_palace_eng', x, z)`, with no other landmark being built. It is placed and charged once.
- **Age-ups of other civs,** each in its own game. `age` goes up when it is done:
    - Abbasid, age I: `AgeUp('upgrade_add_economy_wing', building=<House of Wisdom>)`
    - Knights Templar, age I: `AgeUp('upgrade_age_dark_com_1_tem', building=<town center>)`
    - Golden Horde: `AgeUp('upgrade_tent_dark_2_cart_mon_ha_gol', building=<Golden Tent>)`. If it does nothing, `UseAbility([<Golden Tent>], 'age_up_feudal_mon_ha_gol')`
- **An ability a player owns, and a building's ability with a target,** in a game with a civ that has one; we know of none for the English: `PlayerAbility(<name>)`, and `UseAbility([<building>], <name>, <target>)`.

## 5. Save the recording

As in [the other run sheet](probe-game.md#6-save-the-recording), before another game or a Watcher restart, into `data/command-game-NNNN`.
