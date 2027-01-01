# Command game run sheet

What the next game tests: the fixes that came out of `game_0096`, as the mod ships them, and what is [still unknown](../../unknown_gameplay.md#uses-of-the-librarys-commands-not-tried-in-a-game). What passed in the games played so far is in [live session 11](../data/run_report.md#live-session-11-2026-12-31-english-against-three-idle-ais) and [live session 12](../data/run_report.md#live-session-12-2027-01-01-english-against-an-idle-ai).

## 1. Setup

- **You** is the person playing. **Claude** sends and reads with `code/inject.py` ([live session](../readme.md#live-session)).
- `send X` is `uv run python docs/research/command-probe/code/inject.py send "X"`, from your seat. Several commands in one send, each quoted, run in order in one tick; "then" starts another send. `--seat N`, the AI's lobby slot, makes a command act for the AI.
- `V1`, `S1`, `TC`, ... are ids from `status` (the selection) or `find`. `x, z`, `x2, z2` and `rx, rz` are free, flat spots, well apart.

**You:**

1. Build and install the mod. Restart the Watcher with `--observer-mode --ring-size 0`.
2. Lobby: English against one Easy AI of any civ, starting age Castle (III), highest starting resources. Agent Seats **on** for the AI's row, which switches the AI off, and off for yours. No cheats.
3. Build a barracks, a blacksmith and an outpost, OP1, out of range of the town center's arrows. Research Siege Engineering. Train 4 spearmen, S1 to S4. Keep the starting scout, C1, and about 6 villagers free, V1 to V6.

**Claude:**

1. `status`: advancing, no "ticks missing".
2. A second outpost, OP2, `send "Build([V1, V2], 'building_defense_outpost_eng', x, z)"`, and a mill, `send "Build([V3, V4], 'building_econ_food_control_eng', x2, z2)"`. Once the mill stands, `send "Research(<mill>, 'upgrade_scout_forester')"`: a scout carries carcasses only with Professional Scouts.
3. A ram, RAM, out of range of the town center's arrows: `send "Build([S1, S2, S3, S4], 'unit_ram_3_eng', x, z)"`. Wait until it is finished: units can go into an unfinished one, but not out.
4. Scout with C1 for deer near the town center and a neutral trade post, POST. `find trade_post` lists it as `world`.
5. The AI's spearmen, early, as this takes longest. All with `--seat N`:
    1. `find town_center` and `find villager` give its units, shown as `mine`, and its blueprints' suffix. `<suf>` is the civ's, such as `eng` or `hre_ha_01`.
    2. Gather at once, half on wood, half on food: `Gather([E1, E2, E3], <tree>)`, `Gather([E4, E5, E6], <sheep or berries>)`. The AI can start in age I and short of wood; `status` doesn't show its resources, the recording does.
    3. `Build([E1, E2], 'building_unit_infantry_control_<suf>', ex, ez)`, and a house, `building_house_control_<suf>`, for each 10 population needed.
    4. Once the barracks, EB, stands: `Rally(EB, (x4, z4))`, a spot near OP1 but out of range of your arrows, and ten times `Train(EB, 'unit_spearman_<age>_<suf>')`, with the AI's age, 1 in age I. If EB's `queue` stays empty, try another age. Seven spearmen were enough for an outpost.

## 2. The fixes

While units are inside, an order is for all of them, or for all of one blueprint, so check before each row that the holder is empty, and empty it with `Ungarrison` if not. Wait until all are in before the send after a `Garrison`. The mod sends the orders [one tick after](../../../codemap/gamemod/aoe4ai2/orders.md#orders-for-units-inside) the first tick it sees the units outside. Anything else than the pass is a finding: note the tick and go on.

| # | Send | Pass |
|---|---|---|
| 1 | `Garrison([V1, V2, S1], TC)`, then in one send `Rally(TC, <gold>)`, `Ungarrison([TC])`, `Move([V1, V2], x, z)`, with `x, z` away from the gold | V1 and V2 go to `x, z` and stay. S1 walks to the gold and stands there |
| 2 | The same garrison, then in one send `Rally(TC, (rx, rz))`, `Ungarrison([TC])`, `Move([V1, V2], x, z, queued=True)` | V1 and V2 walk to `rx, rz`, then to `x, z`. S1 stops at `rx, rz` |
| 3 | `Garrison([S1], TC)`, then in one send `Rally(TC, <enemy unit>)`, `Ungarrison([TC])`, with the unit in sight | S1 walks to where the unit stood and stands there. Its `order` is never `attack`. TC's `rally.position` stays at that spot |
| 4 | `Garrison([V1, S1], TC)`, then in one send `Rally(TC, POST)`, `Ungarrison([TC])`, `Move([V1, S1], x, z, queued=True)` | Both walk to the post, then to `x, z`, with no errors |
| 5 | `Attack([C1], <deer>)`, `Move([C1], x, z, queued=True)` in one send | C1 kills the deer, picks up the carcass, delivers it, then goes to `x, z`. Until it starts on the move, `pending_orders` lists it and is never `null` |
| 6 | `Rally(TC, (rx, rz))`, then in one send `Move([V1, V2], x, z)`, `Garrison([V1, V2], TC, queued=True)`, `Move([V1, V2], x2, z2, queued=True)`. Once they are in, `Ungarrison([TC])` | One line, `warning: #3 Move: won't be done, as it is queued behind going inside: <V1>, <V2>`. They walk to `x, z` and go in, and `pending_orders` is empty then. Let out, they stop at `rx, rz` |
| 7 | `Garrison([V1, V2], TC)` from about 30 m away. While they walk, `Move([V1, V2], x2, z2, queued=True)`. Once they are in, `Ungarrison([TC])` | As row 6, with `#1 Move` in the warning |

## 3. An order behind a return to work

Does the order wait until the villagers are back, or replace the way back?

| # | Send | Look for |
|---|---|---|
| 1 | `Move([V1, V2], x, z)`. Once they stand there idle, `Garrison([V1, V2], TC)`, then in one send `ReturnToWork([TC])`, `Move([V1, V2], x2, z2, queued=True)`, with `x2, z2` on the other side of TC | They go back to `x, z`, then to `x2, z2`: it waits. Straight to `x2, z2`: it replaces the way back |
| 2 | The same with `Gather([V1, V2], <gold>)` in place of the first `Move`, sent in once they mine | They mine and stay, as gathering has no end: it waits. Straight to `x2, z2`: it replaces the way back |

## 4. Build behind a garrison

What the game does with a `Build` queued behind a garrison, by hand and then by the agent. Before row 1, `Rally(TC, (rx, rz))`. `x, z` is a free spot for a move and `hx, hz` one for a house, both apart from the rally. Do each row twice, with another `hx, hz`: let the villagers out with ungarrison the first time, and with return to work the second. In rows 1 and 2 use the building's buttons, in rows 3 and 4 `Ungarrison([TC])` and `ReturnToWork([TC])`.

Look for, in each row: whether and on which tick the foundation is placed and paid for; whether the villagers go in, or skip the garrison as a shift-clicked one in the middle of a queue was in `game_0096`; whether they build the house, before going in or once they are out.

| # | Do | Expected |
|---|---|---|
| 1 | **You,** with V1 and V2 selected: right-click the town center, then with shift place a house at `hx, hz` | Open. The mod sends nothing |
| 2 | **You,** with V1 and V2 selected: right-click `x, z`, then with shift right-click the town center, and with shift place a house at `hx, hz` | Open. The mod sends nothing |
| 3 | One send: `Garrison([V1, V2], TC)`, `Build([V1, V2], 'building_house_control_eng', hx, hz, queued=True)` | The house is placed and paid for at once, with one line, `warning: #2 Build: won't be done, as it is queued behind going inside: <V1>, <V2>`. They go in. Open: whether they build it once out |
| 4 | One send: `Move([V1, V2], x, z)`, `Garrison([V1, V2], TC, queued=True)`, `Build([V1, V2], 'building_house_control_eng', hx, hz, queued=True)` | As row 3, with `#3 Build` in the warning, and they walk to `x, z` first |

## 5. Destroyed holders

Last, as units and buildings are lost.

| # | Send | Look for |
|---|---|---|
| 1 | `Garrison([V3, V4], OP2)`, then in one send `Delete([OP2])`, `Move([V3, V4], x, z)` | Open: the tick they come out on, against the one OP2 is gone on and the one the script ran on, and whether they go to `x, z` or the order is lost |
| 2 | `Garrison([S1, S2], OP1)`, then `Move([S1, S2], x, z)`, then with `--seat N` `Attack([G1, ..., G10], OP1)`. `find spearman --seat N` gives G1 to G10 | Pass: both come out alive on the tick OP1 is gone, and go to `x, z` |
| 3 | `Garrison([S3, S4], RAM)`, then `Move([S3, S4], x, z)`, then with `--seat N` `Attack([G1, ..., G10], RAM)`, with those still alive | Pass: the same |

Keep your other units away, and the ram out of range of the town center's arrows, so that the enemy spearmen live long enough.

## 6. Save the recording

Before another game or a Watcher restart, as in [the other run sheet](probe-game.md#6-save-the-recording), into `data/command-game-NNNN`.
