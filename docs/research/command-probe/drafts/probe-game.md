# Check game run sheet

This check game was played on 2026-12-29 as `game_0092`, and its results are in [live session 8](../data/run_report.md#live-session-8-2026-12-29-english-against-an-idle-ai). This sheet holds only what is still to check:

| Still to check | Part |
|---|---|
| Whether ticks are written late in the first seconds: these games ran with a ring, which dropped those files | [2](#2-the-first-ticks) |
| Whether the game shows an opponent what a ram or ship holds | [3](#3-an-opponents-ram-and-ship) |

## How to read

- **You** is the person playing: only they can do those steps. **Claude** sends and reads with `code/inject.py` ([live session](../readme.md#live-session)). **Expect** is what the recording should hold. Anything else is a finding: note the tick and go on.
- The game shows no coordinates, so you name places by what is there ("beside the barracks"), and Claude takes the numbers from the recording: the `position` of a unit you put there.
- "The recording" is `run/agent_null/gamestate.jsonl` once saved, and `data/runs/<date>/<time>/agent_null/gamestate.jsonl` in the aoe4-ai main checkout during the game. A tick holds only what changed, and `null` for what went away. The fields are in [recorder.md](../../../codemap/gamemod/aoe4ai2/recorder.md#entity-fields).
- `TC`, `<AI>`, ... stand for ids: Claude gets them from `status` (the selection) or `find`.

Below, `send X` is `uv run python docs/research/command-probe/code/inject.py send "X"`. Put several commands in one call, each quoted: they run in order in one tick.

## 1. Setup

1. **You:** build and install the mod, then start the Watcher with `--observer-mode --ring-size 0`. With ring size 0 every tick keeps its file.
2. **You:** lobby: English against one Easy AI, starting age Castle (III), the highest starting resources. Take the lobby's top row. Turn the Agent Seats option **on for the AI's row** ("Agent plays Player 2" for the second) and off for yours: that switches the AI off, and its units take our orders.
3. **Claude:** `status`: seat 1, advancing, no "ticks missing" warning.
4. **Claude:** if resources run short: `send ReadEntity(TC, 'Player_GiftResource(P, RT_Food, 20000)')`, and the same with `RT_Wood`, `RT_Gold`, `RT_Stone`.

## 2. The first ticks

**You:** say whether the first seconds stuttered. **Claude:** compare the write times of the first 30 tick files:

```bash
ls -tr --full-time "$HOME/Documents/My Games/Age of Empires IV/Scratch/aoe4ai/game_NNNN" | grep tick_ | head -30
```

**Expect:** steady gaps of 0.125 s.

## 3. An opponent's ram and ship

The question is in [unknown_gameplay.md](../../unknown_gameplay.md). `<AI>` is the AI's seat: pass `--seat <AI>` with every command to its units.

1. **Claude:** have the AI [build a ram](journeys.md#build-a-ram-with-military-units) and [put soldiers in it](journeys.md#garrison-units-inside-a-ram).
    **Expect:** `garrison` on the soldiers, and `contents` on the ram.
2. **You:** bring a unit until the ram is in sight, and click the ram. Say whether the game shows a count, the units, or nothing.
3. The same with a transport ship. That needs a map with water, so it may take a second game.

## 4. Save the recording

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
