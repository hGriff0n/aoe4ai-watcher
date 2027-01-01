# Command game run sheet

What the next game tests: the warnings about a garrison in a queue, and orders behind a return to work, as the mod [handles them now](../../../interface.md#commandsender-aoe4aigameshimcommands). What the games played so far showed is in the live sessions [11](../data/run_report.md#live-session-11-2026-12-31-english-against-three-idle-ais), [12](../data/run_report.md#live-session-12-2027-01-01-english-against-an-idle-ai) and [13](../data/run_report.md#live-session-13-2027-01-01-english-against-an-idle-french-ai).

## 1. Setup

- **You** is the person playing. **Claude** sends and reads with `code/inject.py` ([live session](../readme.md#live-session)).
- `send X` is `uv run python docs/research/command-probe/code/inject.py send "X"`. Several commands in one send, each quoted, run in order in one tick.
- `V1`, `V2`, ... and `TC` are ids from `status` (the selection) or `find`. `x, z` and `x2, z2` are free, flat spots, 30 m or more from TC and on different sides of it.

**You:** build and install the mod, and restart the Watcher with `--observer-mode --ring-size 0`. Any civ and age, one AI of any kind. Keep as many villagers free as the town center, TC, holds, V1, V2, ..., more than five in any case, and set no rally on it. Have a house.

**Claude:** `status`: advancing, no "ticks missing". After each row, let the villagers out with `Ungarrison([TC])` if they are inside, and wait until they stand still.

## 2. A garrison in a queue

| # | Send | Pass |
|---|---|---|
| 1 | In one send `Move([V1, V2], x, z)`, `Garrison([V1, V2], TC, queued=True)`, `Move([V1, V2], x2, z2, queued=True)` | One line, `warning: #2 Garrison: probably skipped, as it is between other orders: <V1>, <V2>`. Both go to `x, z`, then to `x2, z2`, and not in |
| 2 | The first two of row 1. While they walk to `x, z`, `Move([V1, V2], x2, z2, queued=True)` | The same way, with `warning: #1 Move: the garrison before it is probably skipped, as it is between other orders: <V1>, <V2>` from the second send only |
| 3 | The first two of row 1, and nothing else | No warning. They go to `x, z`, then in |
| 4 | With both idle, in one send `Garrison([V1, V2], TC, queued=True)`, `Move([V1, V2], x2, z2, queued=True)` | `warning: #2 Move: won't be done, as it is queued behind going inside: <V1>, <V2>`. They go in. Let out, they stand beside TC |
| 5 | With both idle and some way off, `Move([V1, V2], hx, hz)`, the house's exact `position` in the recording. While they walk, `Move([V1, V2], x2, z2, queued=True)`. Then the same with TC's `position` | House: `order` is `move` and never `garrison`, there is no warning, and they go on to `x2, z2`. TC, to compare: `order` is `garrison`, with `target` TC, and the second send gives `warning: #1 Move: won't be done, as it is queued behind going inside: <V1>, <V2>`. Note whether they go in |

## 3. Orders behind a return to work

Before each row, send the row's villagers to `x, z` with a `Move`, and once they stand there idle, into TC with a `Garrison`, so that the way back ends at `x, z`. Wait until all are in. Row 1 takes all the villagers that fit, `[V1, V2, ...]`; leave out of its sends any that stay outside. Rows 2 and 3 take V1 and V2.

| # | Send | Pass |
|---|---|---|
| 1 | In one send `ReturnToWork([TC])`, `Move([V1, V2, ...], x2, z2, queued=True)` | Every one walks back to `x, z` first, then to `x2, z2`, also the last to start. Note the tick each starts on, against the one they came out on |
| 2 | `ReturnToWork([TC])`, then `Move([V1, V2], x2, z2, queued=True)` within about 5 ticks (0.6 s) after they are out. Have the second send ready, and read both ticks in the recording | They walk back to `x, z` first, then to `x2, z2` |
| 3 | `ReturnToWork([TC])`, then at once `Move([V1, V2], x2, z2)` | They turn straight to `x2, z2`, and don't go back to `x, z` afterwards |

## 4. Save the recording

Before another game or a Watcher restart, as in [the other run sheet](probe-game.md#6-save-the-recording), into `data/command-game-NNNN`.
