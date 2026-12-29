# Check game run sheet

Played on 2026-12-29 as `game_0092`; the results are in [live session 8](../data/run_report.md#live-session-8-2026-12-29-english-against-an-idle-ai). The parts below say what to expect now, for playing it again.

| Question | Answer |
|---|---|
| Part 3: what a unit walking to garrison shows | a move to the building's exact middle, now recorded as `order` type `garrison` |
| Part 5: whether a group order names every squad | no, one only |
| Part 8: which building made a unit | the one whose queue got shorter, and the nearest when two finish on one tick |
| Part 9: a scout's carcass slot after a move | empty, though the scout still carries it |
| Part 11: cancelling a queued upgrade | works, with the whole cost back |
| Part 12: what an opponent sees of a garrison | the count and the units, for a town center in sight |

Still to check in a game: the fixes that came out of it (`garrison` orders, and `pending_orders` inside a building, on new units and after a group order), the first ticks' write times, which need ring size 0, and an opponent's rams and ships.

One short English game that checks what the recorder of this branch writes against what you see, and looks for [which building made a unit](#8-which-building-made-the-unit). It follows [live session 7](../data/run_report.md#live-session-7-2026-12-28-english-no-opponent), whose findings the recorder is built on. Allow 20 to 25 minutes without [part 12](#12-optional-an-opponent) (a guess).

## How to read

- **You** is the person playing: only they can do those steps. **Claude** sends and reads with `code/inject.py` ([live session](../readme.md#live-session)). **Expect** is what the recording should hold. Anything else is a finding: note the tick and go on.
- The game shows no coordinates, so you name places by what is there ("the river's edge", "beside barracks A"), and Claude takes the numbers from the recording: the `position` of a unit you put there.
- "The recording" is `run/agent_null/gamestate.jsonl` once saved, and `data/runs/<date>/<time>/agent_null/gamestate.jsonl` in the aoe4-ai main checkout during the game. A tick holds only what changed, and `null` for what went away. The fields are in [recorder.md](../../../codemap/gamemod/aoe4ai2/recorder.md#entity-fields).
- `A`, `B`, `S`, `TC`, ... stand for ids: Claude gets them from `status` (the selection) or `find`. "Select it" means you click it and say so.
- A read answers on an `ERROR` line, because an error is the only way a script can answer. `failed:` after a name means that getter is missing or raised; the others on the line still count.
- For another getter on the spot: `ReadSquad(S, "<Lua of s, e and P>")` or `ReadEntity(B, "...")`.

Below, `send X` is `uv run python docs/research/command-probe/code/inject.py send "X"`. Put several commands in one call, each quoted: they run in order in one tick. Write a double quote inside `X` as `\"`, or the shell drops it.

Units take a while to come out, so give the next part's first order while one is being made.

## 1. Setup

1. **You:** build and install the mod from this branch, then start the Watcher with `--observer-mode --ring-size 0`. With ring size 0 every tick keeps its file. Without it, `Scratch` keeps only the last 256 ticks (32 s).
2. **You:** lobby: English against one Easy AI, map Mongolian Heights, starting age Castle (III), the highest starting resources, map visibility concealed: neither explored nor revealed, or [part 2](#2-start-and-terrain) has nothing to show. Turn the Agent Seats option **on for the AI's seat** and off for yours: that switches the AI off, and its units take our orders. No instant-build cheat: it hides which building made a unit.
3. **You:** as the game starts, watch the first seconds for stutter, for [part 2](#2-start-and-terrain).
4. **Claude:** `status`: right seat, advancing, no "ticks missing" warning. Then `send Watch()`.
5. **You:** start what takes time: two barracks right next to each other (A and B), a mill and a monastery, all on ground in sight. Leave the scout where it is until [part 2](#2-start-and-terrain). Then research Professional Scouts at the mill, since a scout can't pick up a carcass without it, and train a monk.
    **Expect:** `queue` on the mill lists `upgrade_scout_forester`, and on the monastery the monk, within about a second.
6. **Claude:** if resources run short: `send ReadEntity(TC, 'Player_GiftResource(P, RT_Food, 20000)')`, and the same with `RT_Wood`, `RT_Gold`, `RT_Stone`.

## 2. Start and terrain

1. **You:** say whether the first seconds stuttered.
    **Claude:** compare the write times of the first 30 tick files. 0.125 s apart is no delay.

    ```bash
    ls -tr --full-time "$HOME/Documents/My Games/Age of Empires IV/Scratch/aoe4ai/game_NNNN" | grep tick_ | head -30
    ls -l --full-time "$HOME/Documents/My Games/Age of Empires IV/Scratch/aoe4ai/game_NNNN/terrain.json"
    ```

    **Expect:** steady gaps, and `terrain.json` written about 11 ticks after the first tick with a villager. Until then it is `{}`.
2. **Explored ground.** `terrain.json` holds the whole map from the start, but an agent gets only what its team has explored. **Claude:** before the scout goes anywhere, print the agent's view, high z on top, `?` for unexplored, with your player ID from `status`:

    ```bash
    uv run python -c "import sys, json; from pathlib import Path; from aoe4ai.gameshim.terrain import add_explored, load_terrain; d = Path(sys.argv[1]); e = {}; [add_explored(e, json.loads(l).get('players', {}).get(sys.argv[2], {}).get('explored', {})) for l in open(d / 'gamestate.jsonl', encoding='utf-8') if 'explored' in l and l.endswith('\n')]; print('\n'.join(reversed(load_terrain(d / 'terrain.json').only(e).ground)))" "<aoe4-ai main checkout>/data/runs/<date>/<time>/agent_null" <player ID>
    ```

    The run's `agent_null` folder is enough: the null agent copies the game's `terrain.json` there once the mod has written it. After the game, give the saved `run/agent_null` instead.

    **Expect:** ground only around your start, and `players[<player ID>].explored` in the recording with only those rows.
    **You:** send the scout across dark ground, toward the first place of step 4, and say which way it went and which part of the map is still black.
    **Claude:** print it again while the scout walks, and once it has stopped.
    **Expect:** known ground growing along its path, within about 4 s of it seeing the ground, and `?` (0 in `explored`) wherever nothing has been. A thin strip missing at the edge of its sight is expected.
3. **Claude:** print the whole map's ground, high z on top, and look for the river and the cliffs:

    ```bash
    uv run python -c "import sys, json; print('\n'.join(reversed(json.load(open(sys.argv[1]))['ground'])))" "$HOME/Documents/My Games/Age of Empires IV/Scratch/aoe4ai/game_NNNN/terrain.json"
    ```

4. **You:** put the scout at each of these in turn, and say when it stands there and which way the water or the cliff is: the edge of the river, a ford, the foot of the cliff above your town center, the top of that cliff, among trees.
    **Claude:** look up the scout's cell and those around it:

    ```bash
    uv run python -c "import sys; from pathlib import Path; from aoe4ai.gameshim.terrain import load_terrain; t = load_terrain(Path(sys.argv[1])); x, z = map(float, sys.argv[2:]); [print(*(g[0] + str(g[1]) if (g := t.at(x + dx, z + dz)) else '-' for dx in (-8, -4, 0, 4, 8)), sep='\t') for dz in (8, 4, 0, -4, -8)]" "$HOME/Documents/My Games/Age of Empires IV/Scratch/aoe4ai/game_NNNN/terrain.json" <x> <z>
    ```

    | Place | Expect at the scout | Expect beside it |
    |---|---|---|
    | the river's edge | `.` | `=` or `~` toward the water |
    | a ford | `~` | |
    | the foot of the cliff | `.` | `#` toward the cliff |
    | the top of the cliff | `.`, and a height well above the foot's | `#` toward the drop |
    | among trees | `.` | `.` |

## 3. A villager

**You** give one villager `S` each order by hand, and say which. **Claude** reads its fields in the recording, up to about a second later.

| You | Expect |
|---|---|
| let it stand idle | `order` `{type: idle}` |
| send it to gold | `order` type `gather` with the gold's ID as `target`, and `gather_target` the same |
| let it mine | `carried_resources` `{gold: n}`, rising to 10 |
| watch it drop off | `order` type `drop_off` with the building as `target`, then `carried_resources` `null` |
| have it build a house beside the town center | `order` type `build` with the foundation as `target` |
| send it into the town center | `garrison` the town center and `order` `null` once it is inside. On the way `order` is type `garrison` with the town center as `target` |

Then **you** let it out again.

## 4. A soldier

**You** train a spearman at A and find a deer or another wild animal with the scout: Claude can say where one is with `find huntable`, which also lists animals you can't see. Give the spearman each order by hand, and say which.

| You | Expect |
|---|---|
| move it beside the mill | `order` type `move` with a `position`, then `idle` once it stands there |
| attack-move it back | `order` type `attack_move` with a `position` |
| attack the animal, once it is in sight | `order` type `attack` with the animal's ID as `target` |
| stop it | `order` type `idle` |

`pending_orders` is `null` or missing after each: a player's order makes the list unknown.

## 5. Queued moves

1. **You:** gather 5 soldiers or villagers on open ground, and select them.
2. **Claude:** pick three points at least 20 m apart on explored `.` ground, and send in one call:
    `send "Move([S1, S2, S3, S4, S5], x1, z1)" "Move([S1, S2, S3, S4, S5], x2, z2, queued=True)" "Move([S1, S2, S3, S4, S5], x3, z3, queued=True)"`
    **You:** say whether they walk to three places.
    **Expect:** `pending_orders` on each of the five: three entries, then fewer as each point's turn comes, then `[]`.
3. **Claude:** send the same again. **You:** while they walk, with all 5 selected, right-click once elsewhere.
    **Expect:** `pending_orders` `null` for every one of the five.
    **Claude:** count the `GE_SquadCommandIssued` events of that click and the squads they name. A group order names one squad only; the others' lists turn `null` once their own `order` changes, up to about a second later.

## 6. Rallies

| Who | Does | Expect |
|---|---|---|
| **You** | select A, right-click open ground | A's `rally` has that `position` |
| **You** | shift-right-click a second place, then train a spearman at A | `rally` stays the first place. The spearman walks to both |
| **You** | right-click A itself, which clears the rally | `rally` `null` |
| **You** | select the town center, right-click open ground | the town center's `rally` has that `position` after about a second |
| **Claude** | `send Rally(TC, x, z)`, to somewhere else | `rally` follows after about a second. **You** say whether the flag moved |
| **Claude** | `send ReadEntity(TC, 'rally')` | `{}`, though `rally` is right: the game gives no point for a town center |

## 7. Orders for a building's units

The mod keeps these and records them. **No unit follows them yet**, so nothing in the game changes.

1. **Claude:** put orders on A: a move to open ground, then gathering the gold `G`. The `[[ ]]` are Lua strings, so nothing needs escaping:
    `send "ReadEntity(A, 'AoE4AI_SetUnitOrders(egroup([[b]], {A}), {{[[move]], World_Pos(X, 0, Z)}, {[[gather]], Entity_FromID(G)}})')"`
    **You:** nothing.
    **Expect:** the answer ends `= nil`, which here means it ran. A's `unit_orders` has a `move` with the `position` and a `gather` with `G` as `target`.
2. **Claude:** clear them: `send "ReadEntity(A, 'AoE4AI_SetUnitOrders(egroup([[b]], {A}), {})')"`.
    **Expect:** A's `unit_orders` `null`.
3. **Claude:** send step 1 again. Part 8 needs them.

## 8. Which building made the unit

`GE_BuildItemComplete` names no building. This part finds what tells: the distance, the queue, or neither.

1. **You:** say when A's and B's queues are empty. Rally A to something recognizable on A's side and B to something on B's side, far apart, on ground you have explored. Where a unit walks is then the truth.
2. **Claude:** `send WatchBuilds([A, B])`.
3. **(a) One unit.** **Claude:** `send "Train(A, 'spearman')"`. **You:** say which of the two it walks to.
4. **(b) Two on one tick.** **Claude:** once it is out, `send "Train(A, 'spearman')" "Train(B, 'spearman')" "Train(B, 'spearman')"`. **You:** say where each walks.
    **Expect:** the first unit of A and of B on the same tick, and B's second one alone, later.
5. **(c) The worst case for "nearest".** **You:** swap the rallies, so each barracks' units come out toward the other one. **Claude:** send step 4 again. **You:** say where each walks.
6. **Claude:** `send Watched()`. Each `built` line has the unit's position and, for A and for B, the distance (`away`), the `queue` and the `orders`, all as the event arrived. Compare them with the unit's first `position` in the recording, and with `queue` there, which is up to 1 s late.

| Outcome | Meaning |
|---|---|
| The nearest building is right every time, (c) included | distance is enough |
| The right building's `queue` is already shorter in the `built` line | the queue tells, if the mod remembers the one before. With both shorter on one tick, distance has to split them |
| `queue` is still the old one | the mod has to look again a tick later |
| Neither tells on a shared tick | match the unit's walk with the buildings' rallies |

`orders` isn't expected to name the building. It only says which buildings' units need any: A has `unit_orders`, B doesn't.

Now **Claude** copies `errors_*.json` and the run folder once, as in [part 13](#13-save-the-recording), in case the game crashes.

## 9. A deer

1. **You:** find a deer (`find huntable` helps, as in part 4), kill it with the scout `S` and pick up the carcass.
    **Expect:** `contents` on the scout with the carcass's ID.
2. **You:** before it reaches a drop-off, move it somewhere else, away from the mill and the town center.
    **Expect:** `contents` keeps the same ID, since a move doesn't make it drop the carcass (the user's statement).
    **Claude:** while it walks, `send ReadSquad(S, 'held')`. The slot `COMMITTED_ABILITY` is empty after the move.
3. **You:** have it drop the carcass at the mill or the town center.
    **Expect:** the entry in `contents` `null`.

## 10. A monk

1. **You:** explore a relic and a holy site with the scout first: Claude can say where they are with `find relic` and `find holy_site`. Pick up the relic with the monk, then move it.
    **Expect:** `contents` on the monk with the relic's ID, also after the move.
2. **You:** drop the relic.
    **Expect:** the entry in `contents` `null`.
3. **You:** walk the monk onto a holy site with a plain move.
    **Expect:** on the site, `capture` with your player ID, rising from 0 to 1 over 30 s. Then `capture` `null` and `owner` you.

## 11. A queued upgrade

1. **You:** at the town center, queue a villager and an upgrade behind it, and say which upgrade.
    **Expect:** the town center's `queue` lists the villager, then the upgrade, within about a second.
2. **Claude:** note your player's `resources` and the upgrade's place in `queue`, 0 being the item in production, then `send "CancelQueueItem(TC, 1)"` before the villager is done.
    **You:** say whether the upgrade left the queue.
    **Expect:** on the tick that ran it, the whole cost back in `resources`, apart from what villagers drop off on that tick, and `GE_UpgradeCancelled` with no `GE_UpgradeComplete`. The upgrade is gone from `queue` within about a second, since `queue` is read once a second, and the villager keeps its progress.

## 12. Optional: an opponent

Still in the same game. `<AI>` is the AI's seat.

1. **Claude:** `find "town center"` and `find villager` for the AI's ids, then `send "Garrison([V1, V2, V3], <the AI's town center>)" --seat <AI>`.
    **Expect:** `garrison` on the three, and `contents` on the town center.
    **You:** send a unit until the AI's town center is in sight, and click it. Move the unit away until it is out of sight, and click it again. Say whether the game shows a count, the units, or nothing.
2. **Claude:** build the AI a monastery near the holy site you hold. A site in the fog is [untried](journeys.md#place-a-building), so first `send "Move([V4], x, z)" --seat <AI>` and wait until it stands there. Then `send "Build(V4, 'monastery', x, z)" --seat <AI>`, then `send "Train(M, 'monk')" --seat <AI>` and `send "Move([<its monk>], x, z)" --seat <AI>` onto the site. Its resources can be topped up as in part 1, with `--seat <AI>`.
    **You:** move your monk away first, and say what the site shows.
    **Expect:** `capture` with the AI's player ID, and `owner` changing. **Claude:** `send Watched()` for the `changeType` of each `GE_StrategicPointChanged`.

## 13. Save the recording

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

- `run/agent_null/gamestate.jsonl` is the whole game, with every read's answer in the ticks' `errors`. It is the one that matters. `terrain.json` beside it is the whole map, so `run` alone gives the terrain and what each player explored: use it for the commands of [part 2](#2-start-and-terrain) after the game.
- `scratch` holds `errors_*.json`, the same answers, which no ring overwrites, the mod's own `terrain.json`, and the tick files: all of them with ring size 0, else the last 256.
- `log` holds the scarlog and the session log.

After the copy during the game, copy into a new folder: `cp -r` into one that exists puts the second copy inside the first.
