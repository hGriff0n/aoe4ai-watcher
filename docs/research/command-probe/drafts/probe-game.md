# Check game run sheet

This check game was played on 2026-12-29 as `game_0092`, and its results are in [live session 8](../data/run_report.md#live-session-8-2026-12-29-english-against-an-idle-ai). This sheet holds only what that game left to check:

| Still to check | Part |
|---|---|
| Whether ticks are written late in the first seconds: `game_0092` ran with a ring, which dropped those files | [2](#2-the-first-ticks) |
| The recorder's fixes made after `game_0092`: `garrison` orders, and `pending_orders` inside a building, on new units and after a group order | [3](#3-orders) |
| Whether the game shows an opponent what a ram or ship holds | [4](#4-an-opponents-ram-and-ship) |

## How to read

- **You** is the person playing: only they can do those steps. **Claude** sends and reads with `code/inject.py` ([live session](../readme.md#live-session)). **Expect** is what the recording should hold. Anything else is a finding: note the tick and go on.
- The game shows no coordinates, so you name places by what is there ("beside the barracks"), and Claude takes the numbers from the recording: the `position` of a unit you put there.
- "The recording" is `run/agent_null/gamestate.jsonl` once saved, and `data/runs/<date>/<time>/agent_null/gamestate.jsonl` in the aoe4-ai main checkout during the game. A tick holds only what changed, and `null` for what went away. The fields are in [recorder.md](../../../codemap/gamemod/aoe4ai2/recorder.md#entity-fields).
- `A`, `S`, `TC`, ... stand for ids: Claude gets them from `status` (the selection) or `find`.

Below, `send X` is `uv run python docs/research/command-probe/code/inject.py send "X"`. Put several commands in one call, each quoted: they run in order in one tick.

## 1. Setup

1. **You:** build and install the mod, then start the Watcher with `--observer-mode --ring-size 0`. With ring size 0 every tick keeps its file.
2. **You:** lobby: English against one Easy AI, starting age Castle (III), the highest starting resources. Turn the Agent Seats option **on for the AI's seat** and off for yours: that switches the AI off, and its units take our orders.
3. **Claude:** `status`: right seat, advancing, no "ticks missing" warning.
4. **You:** build a barracks (A).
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
| **You** | send a villager `S` into the town center from a distance | `order` type `garrison` with the town center as `target` on the way, then `garrison` the town center and `order` `null` once inside |
| **Claude** | once `S` is out again: `send "Move([S], x, z)" "Garrison([S], TC, queued=True)"` | `pending_orders` with the `garrison` after the `move`, and `[]` once it is on its way in or inside |
| **Claude** | `send "Rally(A, x, z)" "Train(A, 'spearman')"` | the new spearman's `pending_orders` `[]` |
| **Claude** | while it walks to the rally point: `send "Move([<spearman>], x1, z1, queued=True)" "Move([<spearman>], x2, z2, queued=True)"` | two entries in `pending_orders`, then fewer as each point's turn comes, then `[]` |
| **You** | rally A by hand onto open ground, then train a spearman | its `pending_orders` missing |

Then a group order:

1. **You:** gather 5 soldiers or villagers on open ground, and select them.
2. **Claude:** pick three points at least 20 m apart, and send in one call:
    `send "Move([S1, S2, S3, S4, S5], x1, z1)" "Move([S1, S2, S3, S4, S5], x2, z2, queued=True)" "Move([S1, S2, S3, S4, S5], x3, z3, queued=True)"`
3. **You:** a few seconds later, while they still walk to the first point, right-click once, far from all three points.
    **Expect:** `pending_orders` `null` for every one of the five, within about a second.

## 4. An opponent's ram and ship

The question is in [unknown_gameplay.md](../../unknown_gameplay.md). `<AI>` is the AI's seat: pass `--seat <AI>` with every command to its units.

1. **Claude:** have the AI [build a ram](journeys.md#build-a-ram-with-military-units) and [put soldiers in it](journeys.md#garrison-units-inside-a-ram).
    **Expect:** `garrison` on the soldiers, and `contents` on the ram.
2. **You:** bring a unit until the ram is in sight, and click the ram. Say whether the game shows a count, the units, or nothing.
3. The same with a transport ship. That needs a map with water, so it may take a second game.

## 5. Save the recording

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
