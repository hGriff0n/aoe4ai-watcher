# Check game run sheet

This check game was played on 2026-12-29 as `game_0092`, and its results are in [live session 8](../data/run_report.md#live-session-8-2026-12-29-english-against-an-idle-ai). `game_0093` then confirmed most of the fixes made after it ([live session 9](../data/run_report.md#live-session-9-2026-12-30-english-against-an-intermediate-ai)). This sheet holds only what is still to check:

| Still to check | Part |
|---|---|
| Whether ticks are written late in the first seconds: both games ran with a ring, which dropped those files | [2](#2-the-first-ticks) |
| `pending_orders` with a `garrison` queued behind a move, and on a new unit after a rally by hand | [3](#3-orders) |
| Whether each new unit gets its building's `unit_orders` | [4](#4-orders-for-a-buildings-units) |
| Whether the game shows an opponent what a ram or ship holds | [5](#5-an-opponents-ram-and-ship) |

## How to read

- **You** is the person playing: only they can do those steps. **Claude** sends and reads with `code/inject.py` ([live session](../readme.md#live-session)). **Expect** is what the recording should hold. Anything else is a finding: note the tick and go on.
- The game shows no coordinates, so you name places by what is there ("beside the barracks"), and Claude takes the numbers from the recording: the `position` of a unit you put there.
- "The recording" is `run/agent_null/gamestate.jsonl` once saved, and `data/runs/<date>/<time>/agent_null/gamestate.jsonl` in the aoe4-ai main checkout during the game. A tick holds only what changed, and `null` for what went away. The fields are in [recorder.md](../../../codemap/gamemod/aoe4ai2/recorder.md#entity-fields).
- `A`, `B`, `S`, `TC`, ... stand for ids: Claude gets them from `status` (the selection) or `find`.

Below, `send X` is `uv run python docs/research/command-probe/code/inject.py send "X"`. Put several commands in one call, each quoted: they run in order in one tick.

## 1. Setup

1. **You:** build and install the mod, then start the Watcher with `--observer-mode --ring-size 0`. With ring size 0 every tick keeps its file.
2. **You:** lobby: English against one Easy AI, starting age Castle (III), the highest starting resources. Turn the Agent Seats option **on for the AI's seat** and off for yours: that switches the AI off, and its units take our orders.
3. **Claude:** `status`: right seat, advancing, no "ticks missing" warning.
4. **You:** build two barracks next to each other (A and B).
5. **Claude:** if resources run short: `send ReadEntity(TC, 'Player_GiftResource(P, RT_Food, 20000)')`, and the same with `RT_Wood`, `RT_Gold`, `RT_Stone`.

## 2. The first ticks

**You:** say whether the first seconds stuttered. **Claude:** compare the write times of the first 30 tick files:

```bash
ls -tr --full-time "$HOME/Documents/My Games/Age of Empires IV/Scratch/aoe4ai/game_NNNN" | grep tick_ | head -30
```

**Expect:** steady gaps of 0.125 s.

## 3. Orders

What each field should do is in [orders.md](../../../codemap/gamemod/aoe4ai2/orders.md). A unit's fields follow up to about a second later.

| Who | Does | Expect |
|---|---|---|
| **Claude** | with a villager `S` outside, away from the town center: `send "Move([S], x, z)" "Garrison([S], TC, queued=True)"` | `pending_orders` with the `garrison` after the `move`, and `[]` once it is on its way in or inside |
| **You** | rally A by hand onto open ground, then train a spearman | its `pending_orders` missing |

## 4. Orders for a building's units

The rules are in [orders.md](../../../codemap/gamemod/aoe4ai2/orders.md#unit-orders). Pick the rally points and the moves at least 20 m apart, on open ground. **You** say where each unit walks. In every step a unit must reach the rally point before it follows the list: one that turns off earlier got its orders before its walk, so note the tick.

1. **One list for every unit.** **Claude:** `send "Rally(A, x, z)" "SetUnitOrders(A, [('move', x1, z1), ('move', x2, z2), ('garrison', TC)])"`.
    **Expect:** A's `unit_orders` has the three.
    **Claude:** after 10 s or more, `send "Train(A, 'spearman')"`. Once it is out, `send` three `Train`s in one call. Then train one more, timed just before another finishes.
    **Expect:** every spearman walks to the rally point, then both moves, then into the town center, with nothing more sent to A. Its `pending_orders` has the three from its first tick, then fewer. No `unit_orders` error.
2. **A villager's list.** **Claude:** the same at the town center, with `('gather', <gold>)` last, then `send "Train(TC, 'villager')"`.
    **Expect:** the villager ends up mining that gold.
3. **Two buildings at once.** **Claude:** give B its own rally and list, elsewhere. Once both queues are empty, `send "Train(A, 'spearman')" "Train(B, 'spearman')"`.
    **Expect:** both come out on the same tick, and each follows its own building's rally and list.
4. **A target that goes away.** **Claude:** `send "SetUnitOrders(A, [('move', x1, z1), ('garrison', <house>)])"`. **You:** delete that house. **Claude:** train two spearmen at A.
    **Expect:** both do the move and stop there. The errors name the house once, not twice.
5. **A script's rally clears.** **Claude:** `send "Rally(A, x, z)"`, then train a spearman.
    **Expect:** A's `unit_orders` `null`, and the spearman stops at the rally point.
6. **A rally by hand clears.** **You:** right-click a new rally for B, then train a spearman there.
    **Expect:** B's `unit_orders` `null`, and the spearman stops at the rally point.
7. **An empty list clears.** **Claude:** give A its list again as in step 1, then `send "SetUnitOrders(A, [])"` and train a spearman.
    **Expect:** A's `unit_orders` `null` and its `rally` unchanged, and the spearman stops at the rally point.

## 5. An opponent's ram and ship

The question is in [unknown_gameplay.md](../../unknown_gameplay.md). `<AI>` is the AI's seat: pass `--seat <AI>` with every command to its units.

1. **Claude:** have the AI [build a ram](journeys.md#build-a-ram-with-military-units) and [put soldiers in it](journeys.md#garrison-units-inside-a-ram).
    **Expect:** `garrison` on the soldiers, and `contents` on the ram.
2. **You:** bring a unit until the ram is in sight, and click the ram. Say whether the game shows a count, the units, or nothing.
3. The same with a transport ship. That needs a map with water, so it may take a second game.

## 6. Save the recording

Do this before starting another game or restarting the Watcher. Earlier recordings were lost, so copy, and don't rely on `data/runs/`.

**You** end the game by leaving to the menu, and leave the Watcher up until it has. **Claude** then copies, from the aoe4-ai main checkout, with the run's folder and the game's number from `status`:

```bash
dest="data/probe-game-NNNN"
docs="$HOME/Documents/My Games/Age of Empires IV"
mkdir -p "$dest"
cp -r "data/runs/<date>/<time>" "$dest/run"
cp -r "$docs/Scratch/aoe4ai/game_NNNN" "$dest/scratch"
cp -r "$docs/LogFiles/AoE4_<newest>" "$dest/log"
ls -lh "$dest/run/agent_null/gamestate.jsonl"
cmp "$dest/run/agent_null/terrain.json" "$dest/scratch/terrain.json" && echo "terrain saved"
```

**Expect:** a `gamestate.jsonl` of several MB, and `terrain saved`. An error from `cmp` means the null agent's copy is missing or differs: a finding, so look for `Terrain not saved` in `run/agent_null/agent.log`.

- `run/agent_null/gamestate.jsonl` is the whole game, with every read's answer in the ticks' `errors`. It is the one that matters. `terrain.json` beside it is the whole map.
- `scratch` holds `errors_*.json`, the same answers, which no ring overwrites, the mod's own `terrain.json`, and the tick files: all of them with ring size 0, else the last 256.
- `log` holds the scarlog and the session log.

Copy into a new folder each time: `cp -r` into one that exists puts the second copy inside the first.
