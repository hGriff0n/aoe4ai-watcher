# Command game run sheet

This game was played on 2026-12-31 as `game_0095`, and its results are in [live session 11](../data/run_report.md#live-session-11-2026-12-31-english-against-three-idle-ais). The numbers in brackets there, such as 3.1, are the checks of the sheet as it was played. This sheet holds only what is still to try ([why](../../unknown_gameplay.md#uses-of-the-librarys-commands-not-tried-in-a-game)).

## How to read

- **You** is the person playing. **Claude** sends and reads with `code/inject.py` ([live session](../readme.md#live-session)). **Pass** is what passing looks like. Anything else is a finding: note the tick and go on.
- `send X` is `uv run python docs/research/command-probe/code/inject.py send "X"`, from your seat. Several commands in one send, each quoted, run in order in one tick.
- `V1`, `S1`, `TC`, ... are ids from `status` (the selection) or `find`. `x, z` are free, flat spots, read from the position of a unit you put there.

## 1. Setup

**You:**

1. Build and install the mod. Start the Watcher with `--observer-mode --ring-size 0`.
2. Lobby: English against one Easy AI, English too, starting age Castle (III), highest starting resources. Agent Seats **on** for the AI's row, which switches the AI off, and off for yours. No cheats.
3. Build a barracks, a blacksmith, a mill, a monastery, a market, MK, and two outposts, outpost 1 and outpost 2. Research Siege Engineering, and Professional Scouts at the mill. Put the outposts out of range of the town center's arrows. Train 6 spearmen, S1 to S6, a scout, C1, and a monk, M1. Keep two villagers, V5 and V6, that no command orders before [section 5](#5-a-garrison-inside-a-queue).
4. Find deer near the town center, a relic, a neutral trade post, and an enemy unit and building, and keep each in sight. `find trade_post` lists the post as `building_trade_post_east`, `world`; `find market` gives MK, `building_econ_market_control_eng`.

**Claude:** `status`: advancing, no "ticks missing". Then a ram, `send "Build([S1, S2, S3, S4], 'unit_ram_3_eng', x, z)"`, and a palisade, `send "Build([V1, V2], 'building_defense_palisade_eng', x, z, to=(x2, z2))"`, 15 m long. Wait until both are finished.

**Claude, right after `status`:** the opponent's spearmen, for [section 7](#7-destroyed-holders). `N` is the AI's lobby slot; `--seat N` makes a command act for it.

1. `find villager --seat N` and `find town_center --seat N`: E1 to E4 are villagers shown as `mine`, which with `--seat N` means the AI's, and its town center tells where to build.
2. A barracks and two houses on free, flat spots near that town center: `send "Build([E1, E2], 'building_unit_infantry_control_eng', ex, ez)" "Build([E3, E4], 'building_house_control_eng', ex2, ez2)" "Build([E3, E4], 'building_house_control_eng', ex3, ez3, queued=True)" --seat N`.
3. The starting resources should cover 10 spearmen. `status` doesn't show them: read the AI's in the recording. If food or wood is short, `Gather([...], <sheep or berries>)` or `Gather([...], <tree>)`, with `--seat N`.
4. Once the barracks stands, `find infantry_control --seat N` gives its id, EB. Then in one send, with `--seat N`: `"Rally(EB, (x4, z4))"` and ten times `"Train(EB, 'unit_spearman_3_eng')"`. `x4, z4` is a waiting spot near outpost 2, out of range of the arrows of your outposts and town center. If EB's `queue` in the recording stays empty, the game wants another age's variant: `unit_spearman_2_eng`.

## 2. Units let out

Units come out 2 to 3 ticks after the command. The mod sends what is kept for them on the first tick they are outside ([orders for units inside](../../../codemap/gamemod/aoe4ai2/orders.md#orders-for-units-inside)). This section checks that this works, and looks for an earlier moment.

**Prepare:** `send "Watch()"` once, then `send "Rally(TC, <gold>)"`. Fill the holders with `Garrison([V1, V2, S1, S2], TC)` and `Garrison([S3, S4], RAM)`. Before each row, fill whichever is empty again and wait until all are inside. `x, z` is a free spot about 20 m from the holder, on the side away from the gold, and `gx, gz` is the gold's position.

**Send:** what a cell shows is what follows `send`. "Then" starts another send. After each row, `send "Watched()"` and note its lines; as every read does, it shows as an `ERROR` line.

**Read the recording:** `garrison` and `position` are written every tick. `order` is read only once a second for each unit, and these probe orders don't update `pending_orders`, so go by `position` for what a unit does. An event's `tick` is the recording tick that comes right after it.

Rows c to e let the units out with the probe's own `unload`, which the mod isn't told of. So it sends them nothing, and without an order of ours they only walk out toward `gx, gz`.

| # | Send to the town center | Send to the ram | What to look for |
|---|---|---|---|
| a | `"Ungarrison([TC])"` | `"Ungarrison([RAM])"` | Timing and payload. The tick of `GE_SquadUnloaded` for each unit, against the first tick with its `garrison` null. The payload's fields, and whether the unit reads as still inside, where, and idle |
| b | `"ReadSquad(<V1>, 'order(s, SCMD_Move, World_Pos(x, 0, z))')"`, then `"ReadSquad(<V2>, 'order(s, SCMD_Gather, <tree>)')"`, then `"ReadSquad(<S1>, 'order(s, SCMD_Attack, <deer>)')"` | `"ReadSquad(<S3>, 'order(s, SCMD_Move, World_Pos(x, 0, z))')"` | A direct unqueued order, with nobody let out. Whether each comes out alone and does it, how many ticks later, and that S2 and S4 stay. The report ends in `= nil` when the call didn't raise, and has `failed:` when it did |
| c | `"ReadEntity(<TC>, 'unload(e, World_Pos(gx, 0, gz))')" "ReadSquad(<V1>, 'order(s, SCMD_Move, World_Pos(x, 0, z))')" "ReadSquad(<V2>, 'order(s, SCMD_Gather, <tree>)')" "ReadSquad(<S1>, 'order(s, SCMD_Attack, <deer>)')"` | `"ReadSquad(<RAM>, 'unload(s, World_Pos(gx, 0, gz))')" "ReadSquad(<S3>, 'order(s, SCMD_Move, World_Pos(x, 0, z))')"` | The same right behind an unload, whose report ends in `= nil` too. V1, V2, S1 and S3 do their order from the first tick out, or walk toward `gx, gz` as S2 and S4 do |
| d | `"MoveOnUnload(<V1>, x, z)" "ReadEntity(<TC>, 'unload(e, World_Pos(gx, 0, gz))')"` | `"MoveOnUnload(<S3>, x, z)" "ReadSquad(<RAM>, 'unload(s, World_Pos(gx, 0, gz))')"` | An unqueued order from the event. `Watched` has a `MoveOnUnload` line ending in `move: sent`, or in `failed:` and the error; `still waits` means no event named the unit. V1 and S3 go to `x, z` at once and stay: the order replaced the walk out. They go on toward `gx, gz`: the walk out replaced the order |
| e | `"MoveOnUnload(<V1>, x, z, queued=True)" "ReadEntity(<TC>, 'unload(e, World_Pos(gx, 0, gz))')"` | `"MoveOnUnload(<S3>, x, z, queued=True)" "ReadSquad(<RAM>, 'unload(s, World_Pos(gx, 0, gz))')"` | A queued order from the event. V1 and S3 go toward `gx, gz`, then to `x, z`: it joined the walk out. Straight to `x, z`: there was no walk to join yet. They stay near `gx, gz`: the order was lost |
| f | `"Rally(TC, <gold>)" "Ungarrison([TC])" "Move([V1, V2], x, z)"` | | The mod's own order. `pending_orders` of V1 and V2 on the first tick their `garrison` is null, which should hold the move, and whether they turn straight to `x, z` or first walk toward the gold |

## 3. Checks

In this order. Each row's sends are separate unless it says otherwise. An order to units inside has to name every unit of a blueprint in there, so garrison only the units a row names.

| # | Send | Pass |
|---|---|---|
| 1 | `Move([S1, S2], x, z)`; `Attack([S1, S2], <deer or sheep>)`; `Gather([V1, V2], <tree>)` | the units really do each one, and there is no script error. The script destroys its groups right after the order. If this fails, stop: every other check depends on it |
| 2 | `Build([V1], 'building_defense_palisade_gate_eng', target=<finished palisade piece>)`, not an end piece | V1 builds the gate, and 25 wood is taken once |
| 3 | `Garrison([S1, S2], RAM)`. Once they are in: `Ungarrison([RAM], x, z)`, 20 m away | the ram drives there, and only then both come out |
| 4 | `Garrison([V1, V2, S1], TC)`. Once they are in: `Rally(TC, <gold>)`, `Ungarrison([TC])` in one send | all come out toward the gold. V1 and V2 mine it, S1 stands there |
| 5 | the same garrison. Once they are in: `Ungarrison([TC])`, `Move([V1, V2], x, z)` in one send, with `x, z` away from the gold | V1 and V2 go to `x, z` and stay. S1 walks to the gold and stands there |
| 6 | `Gather([V1], <gold>)`, `Gather([V2], <tree>)`. Once both work: `Garrison([V1, V2], TC)`, and once in, `ReturnToWork([TC])` | V1 goes back to the gold, V2 to the tree |
| 7 | `Move([S1, S2, S3], x, z)`, `HoldPosition([S1])` in one send | S2 and S3 walk, S1 stays. One line `warning: #1 Move: left out, for #2 HoldPosition: <S1>` |
| 8 | `Garrison([V1, V2], TC)`. Once they are in: `Move([V1, V2], x, z)` alone. About 20 s later: `Ungarrison([TC])` | nothing comes out and there is no error after the `Move`. After the `Ungarrison` both go to `x, z`, not to the rally |
| 9 | the same garrison. Once they are in: `Move([V1], x, z)` | nobody comes out, and one error: `skipped #1 Move: <V1> is inside <TC>, where an order is for every <blueprint>: add <V2>` |

## 4. Rallies

What a unit does at a rally onto something other than a resource, first for units a building makes, then for units let out, which the mod [orders there itself](../../../codemap/gamemod/aoe4ai2/orders.md#units-let-out). `<spearman>` is the blueprint of S1.

| # | Send | Look for |
|---|---|---|
| 1 | `Rally(TC, <deer>)`, `Train(TC, 'unit_scout_1_eng')` | The scout goes to the deer, kills it, and picks up and carries the carcass. In the recording, the town center's `rally` before and after the deer dies, and the scout's `order`, `pending_orders` and `contents` |
| 2 | `Rally(TC, <another deer>)`, `SetUnitOrders(TC, [Move([], x, z)])`, `Train(TC, 'unit_scout_1_eng')` in one send | Whether the scout still hunts before it goes to `x, z`, and whether it has the carcass with it. The same fields |
| 3 | `Rally(<barracks>, <enemy unit>)`, `Train(<barracks>, <spearman>)`. Then the same with `<enemy building>` | The spearman attacks it, or walks there and stands |
| 4 | `Rally(<monastery>, <relic>)`, `Train(<monastery>, 'unit_monk_3_eng')` | The monk picks the relic up, or stands beside it |
| 5 | `Rally(<barracks>, <TC>)`, `Train(<barracks>, <spearman>)` | The spearman goes inside, or stands beside it. In the recording, its `garrison` |
| 6 | `Garrison([C1], TC)`. Once it is in: `Rally(TC, <deer>)`, `Ungarrison([TC])` in one send | As row 1. The mod sends an attack on the deer: whether the scout then picks up the carcass |
| 7 | as row 6 with S1, onto an enemy unit, an enemy building and a deer in turn | It attacks each |
| 8 | as row 6 with M1, onto a relic | It picks the relic up |
| 9 | as row 6 with S1, onto outpost 1, empty | It goes inside, as the mod orders when `Entity_CanLoadSquad` says there is room. Compare with row 5 |
| 10 | `find trade_post` for POST. `Rally(MK, POST)`, `Train(MK, 'unit_trade_cart_eng')` in one send | The trader goes to the post, comes back and repeats. In the recording: MK's `rally` has `target` POST; the trader's `pending_orders` is empty, and its `order`, which has no type for trading, should read `move`: note its `target` or `position` on each leg |
| 11 | Let S1 out of outpost 1 with the building's button. `Garrison([V1, S1], TC)`. Once they are in, in one send: `Rally(TC, POST)`, `Ungarrison([TC])`, `Move([V1, S1], x, z, queued=True)` | Both walk to the post, then to `x, z`. If instead they stop beside the town center and the errors have `unit_orders of player <id>: units <id>: ...`, the game calls the post finished and the read of its owner raised (`_AtRally` in `orders.scar`): both lost all their orders |

## 5. A garrison inside a queue

What a queue does when one of its orders sends the units inside: sent by the agent (rows 1 to 3), then by your hand (row 4). Row 5 is a trade rally by your hand. [Rows 6 to 9](#without-a-rally) use a building without a rally. Before row 1, `Rally(TC, (rx, rz))`, a free spot; `x, z` and `x2, z2` are two others, all apart. The units are V1 and V2, and for row 4 V5 and V6. "Expected" is what the mod's code should do; anything else is a finding. For each row, note `order`, `pending_orders` and `garrison` against what you see, and the tick's errors.

Rows 1 and 2 are to be handled the same: orders behind a `Garrison`, in its own batch or in a later one sent while the units still walk in. How is decided after this game. Row 3, orders sent once they are inside, is a separate case and stays as it is.

| # | Do | Expected |
|---|---|---|
| 1 | One send: `Move([V1, V2], x, z)`, `Garrison([V1, V2], TC, queued=True)`, `Move([V1, V2], x2, z2, queued=True)`, `Gather([V1, V2], <tree>, queued=True)`. Once they are in: `Ungarrison([TC])` | Four errors, one per unit for the second `Move` and for the `Gather`, such as `skipped #3 Move: <V1> is going inside, and drops what is queued behind that`. They walk to `x, z`, then go in. `pending_orders` starts as move, garrison and shrinks. Let out, they walk to `rx, rz` and stop |
| 2 | `Garrison([V1, V2], TC)` from about 30 m away. In a second send, while they walk: `Move([V1, V2], x2, z2, queued=True)`, `Gather([V1, V2], <tree>, queued=True)`. Once they are in: `Ungarrison([TC])` | No error: the check sees only one batch. Both orders go out, and `pending_orders` lists them, probably also while inside. Open: the game probably drops them as the units go in. Let out, the mod starts `pending_orders` anew with the walk to `rx, rz`, and they stop there. If they walk to `x2, z2` too, the game kept the queue |
| 3 | `Garrison([V1, V2], TC)`. Once they are in, the second send of row 2. Then `Ungarrison([TC])` | No error, and nothing in `pending_orders` while inside. On the first tick out it lists all three: move to `rx, rz`, move to `x2, z2`, gather. They do them in turn |
| 4 | **You**, with V5 and V6 selected: right-click a spot, then with shift right-click the town center so that they go in, another spot, and a tree. Once they are in, let them out with the building's button | The mod sends them nothing, at any point, and there are no errors. `pending_orders` is absent or `null`, since no event tells which clicks were shifted. `order` reads move, then garrison, is `null` while inside, and then names what they really do. Open: whether the game keeps the clicks behind the garrison, and whether it sends them to `rx, rz`. Compare with rows 1 and 2 |
| 5 | **You:** set MK's rally onto the trade post by hand, and train a trader from its panel | As [row 10 of section 4](#4-rallies): `rally` names POST as `target`. A bare `position` instead means its point is over 5 m from the post's middle (`_RALLY_SLACK`). The trader's `pending_orders` is absent or `null`, and the mod sends it nothing |

### Without a rally

The user believes, unconfirmed, that units let out of a building with no rally go on with the orders they had before going in. Rows 1 to 5 can't show it. OP is outpost 1, which this sheet never rallies: don't set a rally by hand. Before row 6, check that OP is empty, and in the recording that its `rally` is absent or `null` and never had a value. Keep `x, z`, `x2, z2` and the tree apart from OP, so that going on is told from standing still.

| # | Do | Look for |
|---|---|---|
| 6 | **You**, with V5 and V6: right-click a spot, then with shift right-click OP so that they go in, another spot, and a tree. Once they are in, let them out with OP's button | Do they go on with the move and the gather? The mod sends nothing at any point, and there are no errors. `pending_orders` is absent or `null`; `order` is `null` inside, then names what they do |
| 7 | **You:** have V5 and V6 gather from a tree. Once they are chopping, right-click OP, without shift. Once they are in, OP's button | Do they go back to gathering, or stand there? The mod as in row 6 |
| 8 | Row 6 sent by the agent, past the library's refusal: the orders below, for V1 and V2 in one send. Once they are in, the unload below, which is the button's own command, `CMD_UnloadSquads` with no target | Do they go on as in row 6? Each line's report ends in `= nil`, which only says that it was sent. The mod adds no order before or after, and `pending_orders` doesn't show these. If they stay inside, the unload without a target did nothing, as `CMD_Unload` did at a landmark in [game_0085](../data/failed_translations.md#ungarrison): note that and use OP's button |
| 9 | The orders of row 8 again, then `Ungarrison([OP])` | The library sends the same unload, but with OP's own position as its target. With no rally the mod sends no walk and no other order when they are out, so nothing it sends afterwards cancels the earlier orders. It does start `pending_orders` anew, as `[]`, which is wrong if they go on. If they go on in row 8 and not here, the position in the unload is what cancels |

The orders of row 8, for V1; add the same four for V2 to the send. `x`, `z`, `x2` and `z2` are numbers to fill in:

```bash
send "ReadSquad(<V1>, 'order(s, SCMD_Move, World_Pos(x, 0, z))')" "ReadSquad(<V1>, 'order(s, SCMD_Load, <OP>, true)')" "ReadSquad(<V1>, 'order(s, SCMD_Move, World_Pos(x2, 0, z2), true)')" "ReadSquad(<V1>, 'order(s, SCMD_Gather, <tree>, true)')"
```

The unload of row 8:

```bash
send "ReadEntity(<OP>, \"(function() local g = EGroup_CreateIfNotFound('raw_unload') EGroup_Clear(g) EGroup_Add(g, e) LocalCommand_Entity(P, g, CMD_UnloadSquads) end)()\")"
```

## 6. Optional

- **Units let out with orders:** garrison V1 and S1 in the town center, then `Rally(TC, (x, z))`, `SetUnitOrders(TC, [Move([], x2, z2)])`, `Ungarrison([TC])`. Each walks to the rally point, then to the second one.
- **Help with siege, queued:** while a ram is being built, `Move([S4], x, z)`, `Build([S4], target=RAM, queued=True)`. S4 walks to the point, then helps.
- **A landmark without builders:** `Build([], 'building_landmark_age3_whitehall_palace_eng', x, z)`, with no other landmark being built. It is placed and charged once.
- **Age-ups of other civs,** each in its own game. `age` goes up when it is done:
    - Abbasid, age I: `AgeUp('upgrade_add_economy_wing', building=<House of Wisdom>)`
    - Knights Templar, age I: `AgeUp('upgrade_age_dark_com_1_tem', building=<town center>)`
    - Golden Horde: `AgeUp('upgrade_tent_dark_2_cart_mon_ha_gol', building=<Golden Tent>)`. If it does nothing, `UseAbility([<Golden Tent>], 'age_up_feudal_mon_ha_gol')`
- **An ability a player owns, and a building's ability with a target,** in a game with a civ that has one; we know of none for the English: `PlayerAbility(<name>)`, and `UseAbility([<building>], <name>, <target>)`.

## 7. Destroyed holders

Last, as it loses units. The opponent's spearmen destroy a building and a ram with units inside. `find spearman --seat N` gives them, G1 to G10, shown as `mine`. Keep your other units away, and the ram out of range of the town center's arrows, so that they live long enough.

| # | Send | Then, with `--seat N` |
|---|---|---|
| 1 | `Garrison([V3, V4], <outpost 2>)`. Once they are in: `Move([V3, V4], x, z)` | `Attack([G1, ..., G10], <outpost 2>)` |
| 2 | `Garrison([S5, S6], RAM)`. Once they are in: `Move([S5, S6], x, z)` | `Attack([G1, ..., G10], RAM)`, with those still alive |

Look for whether the units inside die or come out. If they come out: on which tick, against the one the holder is gone on, where, and whether they do the kept `Move`. The mod forgets it once the holder's ID is gone; if they come out a tick earlier, they get it.

## 8. Save the recording

As in [the other run sheet](probe-game.md#6-save-the-recording), before another game or a Watcher restart, into `data/command-game-NNNN`.
