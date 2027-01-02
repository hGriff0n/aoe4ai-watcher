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
| 1 | `Move([V1, V2], target=TC)`, then the same with TC's exact `position` | They go in both times. `order` is `garrison` on the way |
| 2 | `Move([V1, V2], target=<foundation>)` | They build it. `order` is `build` |
| 3 | `Move([S2], target=<enemy building>)` | S2 attacks it. `order` is `attack` |
| 4 | `Move([V1, V2], target=<house>)` | They walk to it. `order` is `move`, never `garrison` |
| 5 | `Garrison([V1, V2, ...], TC)`, with more villagers than TC holds | It fills. Note what `order` reads for those left outside, and where they stand |
| 6 | With TC full, `Move([V1], target=TC)` with a villager left outside | V1 walks there. `order` is `move` |

## 3. Orders to units inside and just out

| # | Send | Pass |
|---|---|---|
| 7 | V1 inside TC, V2 outside: `Move([V1, V2], x, z)` | The error `#1 Move: inside <TC>, where units take no orders: <V1>`. V2 walks, V1 stays in |
| 8 | V1 inside TC: `Ungarrison([TC])` and `Move([V1], x, z)` in one send | The same error, starting with `skipped`. V1 comes out and stands beside TC |
| 9 | V1 inside TC: `Ungarrison([TC])`, then `Move([V1], x, z)` in a send of its own on each of the next ticks | `only just out of <TC>` on the first tick V1's `garrison` is gone. The one after it is carried out. Repeat when no send hits that tick |
| 10 | V1 and S2 inside TC: `Rally(TC, (x, z))` and `Ungarrison([TC])` in one send. Then the same with a tree as the target, and with the enemy building | Ground: both walk there. Tree: V1 gathers it, S2 walks there. Enemy building: S2 attacks it |
| 11 | V1 gathering, then `Garrison([V1], TC)`, `ReturnToWork([TC])`, and once V1's `garrison` is `null`, `Move([V1], x, z)` | V1 goes to `x, z` and stays there |

## 4. What they did before

| # | Send | Pass |
|---|---|---|
| 12 | V1 gathering a tree, V2 walking to `x, z`: `Garrison([V1, V2], TC)` | While they are inside, `before_garrison` has V1's `gather` with its tree and V2's `move` with its spot, each with where it stood at the send. `null` once out |
| 13 | The same, sent in by **your** right-click on TC | The same, from up to 8 ticks before |
| 14 | Optional, with a ram: S2 walking, `Garrison([S2], <ram>)`, then by your click | As 12 and 13. Note what `order` reads on the way in |
| 15 | Optional: V1 gathering, `Garrison([V1])` | As 12. Note what `order` reads on the way in |

## 5. One order per unit

| # | Send | Pass |
|---|---|---|
| 16 | In one send `Move([S2, S3], x, z)`, `Move([S3, V1], x2, z2)` | S2 goes to `x, z`, the others to `x2, z2`. `warning: #1 Move: left out, for #2 Move: <S3>` |
| 17 | `Move([S2, S3], x, z)`, and while they walk `UseAbility([S2, S3], 'core_formation_line')` | They walk on to `x, z` |
| 18 | `Move([S1], x, z)`, and while it walks `UseAbility([S1], 'deploy_campfire_eng')`. Then again aimed at a position, `target=(x2, z2)` | S1 walks on to `x, z` both times |

## 6. Save the recording

Before another game or a Watcher restart, as in [the other run sheet](probe-game.md#4-save-the-recording), into `data/command-game-NNNN`.
