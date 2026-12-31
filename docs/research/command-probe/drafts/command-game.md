# Command game run sheet

This game was played on 2026-12-31 as `game_0095`, and its results are in [live session 11](../data/run_report.md#live-session-11-2026-12-31-english-against-three-idle-ais). The numbers in brackets there, such as 3.1, are the checks of the sheet as it was played. This sheet holds only what is still to try ([why](../../unknown_gameplay.md#uses-of-the-librarys-commands-not-tried-in-a-game)):

| Still to try | Part |
|---|---|
| Units let out toward a rally, and a ram's unload queued behind its move | [2](#2-letting-units-out) |
| Whether a direct order brings one unit out | [3](#3-direct-orders-to-units-inside) |
| Help with siege, queued; a landmark without builders | [4](#4-building) |
| Other civs' age-ups, an ability a player owns, a building's ability with a target | [6](#6-another-game) |

## How to read

- **You** is the person playing. **Claude** sends and reads with `code/inject.py` ([live session](../readme.md#live-session)). **Pass** is what passing looks like. Anything else is a finding: note the tick and go on.
- `send X` is `uv run python docs/research/command-probe/code/inject.py send "X"`, from your seat. Several commands in one send, each quoted, run in order in one tick.
- `V1`, `S1`, `TC`, ... are ids from `status` (the selection) or `find`. `x, z` are free, flat spots, read from the position of a unit you put there.

## 1. Setup

**You:**

1. Build and install the mod. Start the Watcher with `--observer-mode --ring-size 0`.
2. Lobby: English against one Easy AI, starting age Castle (III), highest starting resources. Agent Seats **on** for the AI's row, which switches the AI off, and off for yours. No cheats.
3. Build a barracks and a blacksmith, and research Siege Engineering. Train 6 spearmen.

**Claude:** `status`: advancing, no "ticks missing". Then two rams: `send "Build([S1, S2, S3, S4], 'unit_ram_3_eng', x, z)"`.

## 2. Letting units out

| # | Send | Pass |
|---|---|---|
| 2.1 | `Garrison([V1, V2, S1], TC)`. Once they are in: `Rally(TC, <gold>)`, `Ungarrison([TC])` | all come out toward the gold. V1 and V2 mine it, S1 stands there |
| 2.2 | the same garrison, then `Rally(TC, (x, z))`, `SetUnitOrders(TC, [Move([], x2, z2)])`, `Ungarrison([TC])` | each walks to the rally point, then to the second one |
| 2.3 | `Garrison([S1, S2], RAM)`. Once they are in: `Ungarrison([RAM], x, z)`, 20 m away | the ram drives there, and only then both come out |

## 3. Direct orders to units inside

The library leaves out units that are inside, so send the move through `ReadSquad`, which takes any Lua expression:

```python
ReadSquad(V1, 'LocalCommand_SquadMovePos(P, AoE4AIScript_Units({<V1>}), World_Pos(<x>, 0, <z>), false, false, false, 0)')
```

It shows an `ERROR` line when it was sent, as every read does.

Put V1, V2 and S1 into the town center, and S2 and S3 into the ram. Then send the move to V1, to S1 and to S2, one at a time. **Pass:** either way. Note whether that unit comes out and walks, and whether the others stay.

## 4. Building

| # | Send | Pass |
|---|---|---|
| 4.1 | while a ram is being built: `Move([S5], x, z)`, `Build([S5], target=RAM, queued=True)` | S5 walks to the point, then helps |
| 4.2 | `Build([], 'building_landmark_age3_whitehall_palace_eng', x, z)`, with no other landmark being built | placed and charged once |

## 5. Save the recording

As in [the other run sheet](probe-game.md#6-save-the-recording), before another game or a Watcher restart, into `data/command-game-NNNN`.

## 6. Another game

Each needs its own civ.

- **Abbasid**, age I to II: `AgeUp('upgrade_add_economy_wing', building=<House of Wisdom>)`. Pass: the wing finishes and `age` goes up.
- **Knights Templar**, age I to II: `AgeUp('upgrade_age_dark_com_1_tem', building=<town center>)`. The same.
- **Golden Horde**: `AgeUp('upgrade_tent_dark_2_cart_mon_ha_gol', building=<Golden Tent>)`. If it does nothing, `UseAbility([<Golden Tent>], 'age_up_feudal_mon_ha_gol')`.
- **An ability a player owns, and a building's ability with a target.** We know of none for the English. In a game with a civ that has one: `PlayerAbility(<name>)`, and `UseAbility([<building>], <name>, <target>)`.
