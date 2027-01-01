# Command game run sheet

This game was played twice, as `game_0095` and `game_0096`. The results are in [live session 11](../data/run_report.md#live-session-11-2026-12-31-english-against-three-idle-ais) and [live session 12](../data/run_report.md#live-session-12-2027-01-01-english-against-an-idle-ai); the numbers in brackets in the first, such as 3.1, are the checks of the sheet as it was then. This sheet holds only what is still to try ([why](../../unknown_gameplay.md#uses-of-the-librarys-commands-not-tried-in-a-game)). Sections 2 and 4 repeat checks that were seen only with a patched mod, or failed, to confirm the mod [as it ships](../../../codemap/gamemod/aoe4ai2/orders.md#orders-for-units-inside).

## How to read

- **You** is the person playing. **Claude** sends and reads with `code/inject.py` ([live session](../readme.md#live-session)). **Pass** is what passing looks like. Anything else is a finding: note the tick and go on.
- `send X` is `uv run python docs/research/command-probe/code/inject.py send "X"`, from your seat. Several commands in one send, each quoted, run in order in one tick.
- `V1`, `S1`, `TC`, ... are ids from `status` (the selection) or `find`. `x, z` are free, flat spots, read from the position of a unit you put there.

## 1. Setup

**You:**

1. Build and install the mod. Start the Watcher with `--observer-mode --ring-size 0`.
2. Lobby: English against one Easy AI, English too, starting age Castle (III), highest starting resources. Agent Seats **on** for the AI's row, which switches the AI off, and off for yours. No cheats.
3. Build a barracks, a blacksmith, a market, MK, and two outposts, outpost 1 and outpost 2. Research Siege Engineering. Put the outposts out of range of the town center's arrows. Train 6 spearmen, S1 to S6, and a scout, C1.
4. Find deer near the town center, a neutral trade post, and an enemy unit and building, and keep each in sight. `find trade_post` lists the post as `building_trade_post_east`, `world`; `find market` gives MK, `building_econ_market_control_eng`.

**Claude:** `status`: advancing, no "ticks missing". Then a ram, `send "Build([S1, S2, S3, S4], 'unit_ram_3_eng', x, z)"`. Wait until it is finished: units can go into an unfinished one, but not out.

**Claude, right after `status`:** the opponent's spearmen, for [section 4](#4-destroyed-holders). `N` is the AI's lobby slot; `--seat N` makes a command act for it.

1. `find villager --seat N` and `find town_center --seat N`: E1 to E4 are villagers shown as `mine`, which with `--seat N` means the AI's, and its town center tells where to build.
2. A barracks and two houses on free, flat spots near that town center: `send "Build([E1, E2], 'building_unit_infantry_control_eng', ex, ez)" "Build([E3, E4], 'building_house_control_eng', ex2, ez2)" "Build([E3, E4], 'building_house_control_eng', ex3, ez3, queued=True)" --seat N`.
3. The starting resources should cover 10 spearmen. `status` doesn't show them: read the AI's in the recording. If food or wood is short, `Gather([...], <sheep or berries>)` or `Gather([...], <tree>)`, with `--seat N`.
4. Once the barracks stands, `find infantry_control --seat N` gives its id, EB. Then in one send, with `--seat N`: `"Rally(EB, (x4, z4))"` and ten times `"Train(EB, 'unit_spearman_3_eng')"`. `x4, z4` is a waiting spot near outpost 2, out of range of the arrows of your outposts and town center. If EB's `queue` in the recording stays empty, the game wants another age's variant: `unit_spearman_2_eng`.

## 2. Units let out

The mod hands units their orders one tick after the first one they are seen outside. In the recording, `pending_orders` lists them from then on. An order to units inside has to name every unit of a blueprint in there, so garrison only the units a row names, and wait until they are in. Each row's sends are separate unless it says otherwise.

| # | Send | Pass |
|---|---|---|
| 1 | `Garrison([V1, V2, S1], TC)`. Once they are in: `Rally(TC, <gold>)`, `Ungarrison([TC])` in one send | all come out toward the gold. V1 and V2 mine it, S1 stands there |
| 2 | the same garrison. Once they are in: `Ungarrison([TC])`, `Move([V1, V2], x, z)` in one send, with `x, z` away from the gold | V1 and V2 go to `x, z` and stay. S1 walks to the gold and stands there |
| 3 | `Garrison([V1, V2], TC)`. Once they are in: `Move([V1, V2], x, z)` alone. About 20 s later: `Ungarrison([TC])` | nothing comes out and there is no error after the `Move`. After the `Ungarrison` both go to `x, z`, not to the rally |
| 4 | `Garrison([C1], TC)`. Once it is in: `Rally(TC, <deer>)`, `Ungarrison([TC])` in one send | C1 kills the deer, and picks up and delivers the carcass |
| 5 | as row 4 with S1, onto an enemy building, then onto a deer | it attacks each |
| 6 | as row 4 with S1, onto an enemy unit, which then walks off | it walks to where the unit stood at the `Rally`, and stands there. TC's `rally.position` stays at that spot |
| 7 | as row 4 with S1, onto outpost 1, empty | it goes inside |
| 8 | `Garrison([V1, S1], TC)`. Once they are in, in one send: `Rally(TC, POST)`, `Ungarrison([TC])`, `Move([V1, S1], x, z, queued=True)`, with POST from `find trade_post` | both walk to the post, then to `x, z`, and there are no errors |
| 9 | `Rally(TC, (rx, rz))`, then in one send: `Move([V1, V2], x, z)`, `Garrison([V1, V2], TC, queued=True)`, `Move([V1, V2], x2, z2, queued=True)`. Once they are in: `Ungarrison([TC])` | one line, `warning: #3 Move: won't be done, as it is queued behind going inside: <V1>, <V2>`. They walk to `x, z` and go in, and `pending_orders` is empty once they are inside. Let out, they walk to `rx, rz` and stop |

## 3. Still unknown

| # | Do | Look for |
|---|---|---|
| 1 | `Gather([V1, V2], <gold>)`. Once both work: `Garrison([V1, V2], TC)`, with the town center some way from the gold. Once they are in, in one send: `ReturnToWork([TC])`, `Move([V1, V2], x, z, queued=True)`, with `x, z` on the other side | Whether they go to the gold first, or straight to `x, z`. Since mining has no end, also send it with two villagers that were sent in while idle: they go back to where they stood, then to `x, z`, or straight there |
| 2 | **You:** set MK's rally onto the trade post by hand, and train a trader from its panel | MK's `rally` names POST as `target`. A bare `position` instead means its point is over 5 m from the post's middle (`_RALLY_SLACK`). The trader goes back and forth, its `pending_orders` is absent or `null`, and the mod sends it nothing |

### Build behind a garrison

What the game does with a `Build` queued behind a garrison, by hand and then by the agent. Before row 1, `Rally(TC, (rx, rz))`. `x, z` is a free spot for a move and `hx, hz` one for a house, both apart from the rally. Do each row twice, with another `hx, hz`: let the villagers out with ungarrison the first time, and with return to work the second. In rows 1 and 2 use the building's buttons, in rows 3 and 4 `Ungarrison([TC])` and `ReturnToWork([TC])`.

Look for, in each row: whether and on which tick the foundation is placed and paid for; whether the villagers go in, or skip the garrison as a shift-clicked one in the middle of a queue was in `game_0096`; whether they build the house, before going in or once they are out.

| # | Do | Expected |
|---|---|---|
| 1 | **You,** with V1 and V2 selected: right-click the town center, then with shift place a house at `hx, hz` | Open. The mod sends nothing |
| 2 | **You,** with V1 and V2 selected: right-click `x, z`, then with shift right-click the town center, and with shift place a house at `hx, hz` | Open. The mod sends nothing |
| 3 | One send: `Garrison([V1, V2], TC)`, `Build([V1, V2], 'building_house_control_eng', hx, hz, queued=True)` | The house is placed and paid for at once, with one line, `warning: #2 Build: won't be done, as it is queued behind going inside: <V1>, <V2>`. They go in. Open: whether they build it once out |
| 4 | One send: `Move([V1, V2], x, z)`, `Garrison([V1, V2], TC, queued=True)`, `Build([V1, V2], 'building_house_control_eng', hx, hz, queued=True)` | As row 3, with `#3 Build` in the warning, and they walk to `x, z` first |

## 4. Destroyed holders

After the checks above, as it loses units. The opponent's spearmen destroy a building and a ram with units inside. `find spearman --seat N` gives them, G1 to G10, shown as `mine`. Keep your other units away, and the ram out of range of the town center's arrows, so that they live long enough.

| # | Send | Then, with `--seat N` | Pass |
|---|---|---|---|
| 1 | `Garrison([V3, V4], <outpost 2>)`. Once they are in: `Move([V3, V4], x, z)` | `Attack([G1, ..., G10], <outpost 2>)` | both come out alive on the tick the outpost is gone, and go to `x, z` |
| 2 | `Garrison([S5, S6], RAM)`. Once they are in: `Move([S5, S6], x, z)` | `Attack([G1, ..., G10], RAM)`, with those still alive | the same |

## 5. Optional

- **Units let out with orders:** garrison V1 and S1 in the town center, then `Rally(TC, (x, z))`, `SetUnitOrders(TC, [Move([], x2, z2)])`, `Ungarrison([TC])`. Each walks to the rally point, then to the second one.
- **Help with siege, queued:** while a ram is being built, `Move([S4], x, z)`, `Build([S4], target=RAM, queued=True)`. S4 walks to the point, then helps.
- **A landmark without builders:** `Build([], 'building_landmark_age3_whitehall_palace_eng', x, z)`, with no other landmark being built. It is placed and charged once.
- **Age-ups of other civs,** each in its own game. `age` goes up when it is done:
    - Abbasid, age I: `AgeUp('upgrade_add_economy_wing', building=<House of Wisdom>)`
    - Knights Templar, age I: `AgeUp('upgrade_age_dark_com_1_tem', building=<town center>)`
    - Golden Horde: `AgeUp('upgrade_tent_dark_2_cart_mon_ha_gol', building=<Golden Tent>)`. If it does nothing, `UseAbility([<Golden Tent>], 'age_up_feudal_mon_ha_gol')`
- **An ability a player owns, and a building's ability with a target,** in a game with a civ that has one; we know of none for the English: `PlayerAbility(<name>)`, and `UseAbility([<building>], <name>, <target>)`.

## 6. Save the recording

As in [the other run sheet](probe-game.md#6-save-the-recording), before another game or a Watcher restart, into `data/command-game-NNNN`.
