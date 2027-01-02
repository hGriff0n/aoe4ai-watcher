# Command game run sheet

What the next game tests: orders [held behind a garrison](../../../codemap/gamemod/aoe4ai2/orders.md#orders-behind-a-garrison), and a `Move` [onto a building](../../../codemap/gamemod/aoe4ai2/orders.md#orders-onto-a-building). The last game is [live session 14](../data/run_report.md#live-session-14-2027-01-02-english-against-an-ai).

## 1. Setup

- **You** is the person playing. **Claude** sends and reads with `code/inject.py` ([live session](../readme.md#live-session)).
- `send X` is `uv run python docs/research/command-probe/code/inject.py send "X"`. Several commands in one send, each quoted, run in order in one tick.
- `V1`, `S1`, `TC`, ... are ids from `status` (the selection) or `find`. `x, z` and `x2, z2` are free, flat spots, 30 m or more from TC and on different sides of it.

**You:** build and install the mod, and restart the Watcher with `--observer-mode --ring-size 0`. Any civ, one AI of any kind. Have more villagers free than the town center, TC, holds (15 filled it in the last game), a soldier, S1, a house and, for row 9, a building's foundation that nobody works on. Set no rally on TC. Keep an enemy building in sight, for row 10.

**Claude:** `status`: advancing, no "ticks missing". Before each row, have the units idle and some 30 m from TC, which is empty. Let them out with `Ungarrison([TC])` after it.

## 2. Orders held behind a garrison

The warning in rows 1, 2, 4 and 11 is `warning: #<i> Move: done only by units that don't get in, as it is queued behind going inside: <ids>`.

| # | Send | Pass |
|---|---|---|
| 1 | In one send `Garrison([V1, V2], TC)`, `Move([V1, V2], x, z, queued=True)` | The warning. Both go in. Until then `pending_orders` has the move with `may_drop`, and it is `[]` once they are inside. After `Ungarrison` they stand beside TC |
| 2 | `Garrison([V1, V2], TC)`, and the `Move` of row 1 in a second send one tick later | As row 1. Read both ticks in the recording |
| 3 | Row 1, and while they walk, `Move([V1, V2], x2, z2)` | They turn to `x2, z2` and stay there. `pending_orders` loses the held move at once |
| 4 | In one send `Garrison([V1, V2, ...], TC)`, `Move([V1, V2, ...], x, z, queued=True)`, with more villagers than TC holds | Those that get in stay in. The others go to `x, z`, and from the tick they are sent `may_drop` is gone. Note how many ticks they stood at TC |
| 5 | The `Garrison` of row 4 alone | Note what `order` reads for those left outside, and where they stand |

## 3. A move onto a building

| # | Send | Pass |
|---|---|---|
| 6 | `Move([V1, V2], target=TC)` | They go in. `order` is `garrison` on the way |
| 7 | `Move([V1, V2], tx, tz)`, TC's exact `position` in the recording | As row 6 |
| 8 | `Move([V1, V2], target=<house>)` | They walk to the house. `order` is `move`, never `garrison` |
| 9 | `Move([V1, V2], target=<foundation>)` | They build it. `order` is `build` |
| 10 | `Move([S1], target=<enemy building>)` | S1 attacks it. `order` is `attack` |
| 11 | In one send `Move([V1, V2], target=TC)`, `Move([V1, V2], x, z, queued=True)` | As row 1 |
| 12 | Optional, with a ram: `Garrison([S1], <ram>)`, `Move([S1], x, z, queued=True)` in one send | S1 gets in and the move is dropped. Note what `order` reads on the way |

## 4. Save the recording

Before another game or a Watcher restart, as in [the other run sheet](probe-game.md#6-save-the-recording), into `data/command-game-NNNN`.
