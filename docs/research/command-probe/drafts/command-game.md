# Command game run sheet

What the next game tests: what the library's commands do that no game has shown yet. The open points are in [unknown_gameplay.md](../../unknown_gameplay.md#uses-of-the-librarys-commands-not-tried-in-a-game), the intended behavior in [interface.md](../../../interface.md#commandsender-aoe4aigameshimcommands). The last game is [live session 14](../data/run_report.md#live-session-14-2027-01-02-english-against-an-ai).

## 1. Setup

- **You** is the person playing. **Claude** sends and reads with `code/inject.py` ([live session](../readme.md#live-session)).
- `send X` is `uv run python docs/research/command-probe/code/inject.py send "X"`. Several commands in one send, each quoted, run in one tick.
- `V1`, `S1`, `TC`, ... are ids from `status` (the selection) or `find`. `x, z` and `x2, z2` are free, flat spots, 30 m or more from TC and on different sides of it.

**You:** build and install the mod, and restart the Watcher with `--observer-mode --ring-size 0`. English, one AI of any kind. Have more villagers than the town center, TC, holds (15 filled it in the last game), a scout, S1, two spearmen, S2 and S3, a house, and a foundation that nobody works on. Keep an enemy building in sight.

**Claude:** `status`: advancing, no "ticks missing". Before each row, have the units outside and some 30 m from TC, which is empty.

## 2. A move onto a building

| # | Send | Pass |
|---|---|---|
| 1 | `Move([V1, V2], target=TC)`, then the same with TC's exact `position` | They go in both times. `order` and `activity` are `garrison` on the way |
| 2 | `Move([V1, V2], target=<foundation>)` | They build it. `order` and `activity` are `build` with it as `target`. Once it is done, both are `idle`, or what they go on to by themselves |
| 3 | `Move([S2], target=<enemy building>)` | S2 attacks it. Both are `attack` |
| 4 | `Move([V1, V2], target=<house>)` | They walk to it. Both are `move`, never `garrison` |
| 5 | `Garrison([V1, V2, ...], TC)`, with more villagers than TC holds | It fills. Note what `activity` reads for those left outside, and where they stand. Once it is `idle`, so is `order` |
| 6 | With TC full, `Move([V1], target=TC)` with a villager left outside | V1 walks there. Both are `move` |

## 3. Orders to units inside and just out

| # | Send | Pass |
|---|---|---|
| 7 | V1 inside TC, V2 outside: `Move([V1, V2], x, z)` | The error `#1 Move: inside <TC>, where units take no orders: <V1>`. V2 walks, V1 stays in |
| 8 | V1 inside TC: `Ungarrison([TC])` and `Move([V1], x, z)` in one send | The same error, starting with `skipped`. V1 comes out and stands beside TC |
| 9 | V1 inside TC: `Ungarrison([TC])`, then `Move([V1], x, z)` in a send of its own on each of the next ticks | `only just out of <TC>` on the first tick V1's `garrison` is gone. The one after it is carried out. Repeat when no send hits that tick |
| 10 | V1 and S2 inside TC: `Rally(TC, (x, z))` and `Ungarrison([TC])` in one send. Then the same with a tree as the target, and with the enemy building | Ground: both walk there. Tree: V1 gathers it, S2 walks there. Enemy building: S2 attacks it |

## 4. What a unit is told and what it does

| # | Send | Pass |
|---|---|---|
| 11 | `Gather([V1], <gold>)`, with the gold 40 m or more away | `order` is `gather` with the gold from the send on, through the walk and two trips to the drop-off. `activity` is `gather` during the walk, and turns to `drop_off` and back on the trips |
| 12 | `Gather([V1], <gold>)` from the same distance and `Move([V2], x, z)`, and while both walk `Garrison([V1, V2], TC)` | While they are inside, `before_garrison` has V1's `gather` with the gold and V2's `move` with its spot, each with where it stood at that send. `order` and `activity` are `null` |
| 13 | After row 12 `ReturnToWork([TC])`. Once V1 gathers, `Move([V1], x, z)` | From the first tick outside `order` is V1's `gather` and V2's `move` again, and `before_garrison` is `null`. Note what `activity` reads until they start back. V1 then goes to `x, z` and stays there |
| 14 | Row 12, sent in by **your** right-click on TC | The same `before_garrison` |
| 15 | S2 idle and `Move([S3], x, z)`, both where an enemy unit attacks them | S2 fights back with `order` `idle`, S3's stays `move`. Note what `activity` reads for each |
| 16 | Optional: row 12 with S2 into a ram, and with `Garrison([V1])` | The same `before_garrison`. Note what `activity` reads on the way in |

## 5. One order per unit

| # | Send | Pass |
|---|---|---|
| 17 | In one send `Move([S2, S3], x, z)`, `Move([S3, V1], x2, z2)`. While they walk, `UseAbility([S2], 'core_formation_line')` | S2 walks on to `x, z`, the others to `x2, z2`. `warning: #1 Move: left out, for #2 Move: <S3>` |
| 18 | `Move([S1], x, z)`, and while it walks `UseAbility([S1], 'deploy_campfire_eng')`. Then again aimed at a position, `target=(x2, z2)` | S1 walks on to `x, z` both times, with `order` `move` |

## 6. Save the recording

Before another game or a Watcher restart, as in [the other run sheet](probe-game.md#4-save-the-recording), into `data/command-game-NNNN`.
