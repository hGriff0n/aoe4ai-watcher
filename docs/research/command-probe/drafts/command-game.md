# Command game run sheet

What the next game tests: the warnings about a garrison in a queue, and orders behind a return to work, as the mod [handles them now](../../../interface.md#commandsender-aoe4aigameshimcommands). What the games played so far showed is in the live sessions [11](../data/run_report.md#live-session-11-2026-12-31-english-against-three-idle-ais), [12](../data/run_report.md#live-session-12-2027-01-01-english-against-an-idle-ai) and [13](../data/run_report.md#live-session-13-2027-01-01-english-against-an-idle-french-ai).

## 1. Setup

- **You** is the person playing. **Claude** sends and reads with `code/inject.py` ([live session](../readme.md#live-session)).
- `send X` is `uv run python docs/research/command-probe/code/inject.py send "X"`. Several commands in one send, each quoted, run in order in one tick.
- `V1`, `V2` and `TC` are ids from `status` (the selection) or `find`. `x, z` and `x2, z2` are free, flat spots, 30 m or more from TC and on different sides of it.

**You:** build and install the mod, and restart the Watcher with `--observer-mode --ring-size 0`. Any civ and age, one AI of any kind. Keep two villagers, V1 and V2, free, and set no rally on the town center, TC.

**Claude:** `status`: advancing, no "ticks missing". After each row, let the villagers out with `Ungarrison([TC])` if they are inside, and wait until they stand still.

## 2. A garrison in a queue

| # | Send | Pass |
|---|---|---|
| 1 | In one send `Move([V1, V2], x, z)`, `Garrison([V1, V2], TC, queued=True)`, `Move([V1, V2], x2, z2, queued=True)` | One line, `warning: #2 Garrison: probably skipped, as it is between other orders: <V1>, <V2>`. Both go to `x, z`, then to `x2, z2`, and not in |
| 2 | The first two of row 1. While they walk to `x, z`, `Move([V1, V2], x2, z2, queued=True)` | The same way, with `warning: #1 Move: the garrison before it is probably skipped, as it is between other orders: <V1>, <V2>` from the second send only |
| 3 | The first two of row 1, and nothing else | No warning. They go to `x, z`, then in |
| 4 | With both idle, in one send `Garrison([V1, V2], TC, queued=True)`, `Move([V1, V2], x2, z2, queued=True)` | `warning: #2 Move: won't be done, as it is queued behind going inside: <V1>, <V2>`. They go in. Let out, they stand beside TC |

## 3. Orders behind a return to work

Before each row, `Move([V1, V2], x, z)`, and once they stand there idle, `Garrison([V1, V2], TC)`, so that the way back ends at `x, z`. Wait until both are in.

| # | Send | Pass |
|---|---|---|
| 1 | In one send `ReturnToWork([TC])`, `Move([V1, V2], x2, z2, queued=True)` | They walk back to `x, z` first, then to `x2, z2` |
| 2 | `ReturnToWork([TC])`, then `Move([V1, V2], x2, z2, queued=True)` within about 5 ticks (0.6 s) after they are out. Have the second send ready, and read both ticks in the recording | As row 1 |
| 3 | `ReturnToWork([TC])`, then at once `Move([V1, V2], x2, z2)` | They turn straight to `x2, z2`, and don't go back to `x, z` afterwards |

## 4. Save the recording

Before another game or a Watcher restart, as in [the other run sheet](probe-game.md#6-save-the-recording), into `data/command-game-NNNN`.
