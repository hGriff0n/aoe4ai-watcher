# Recorder issues

Issues and inconsistencies found by checking `recorder.scar` recordings against the game. Add to this as more civs are run.

## Runs

Recordings are in `Documents/My Games/Age of Empires IV/Scratch/aoe4ai/`. Most are solo games. `game_0014` has an AI ally and `game_0015` an AI opponent that is never sighted, so nothing here tests seeing or fighting an enemy.

| Folder | Civ (`race`) | Map | Length | Visibility | Notes |
|---|---|---|---|---|---|
| `game_0003` | Abbasid (`abbasid`) | `dry_arabia` | 462 s | Cheat from about 164 s | Land only. One town bell garrison |
| `game_0004` | Abbasid (`abbasid`) | `boulder_bay` | 81 s | Cheat from about 11 s | Water and wonder. Hand cannoneers |
| `game_0005` | Ayyubid (`abbasid_ha_01`) | `dry_arabia` | 208 s | Cheat from about 12 s | First run with the `SGroup_CountSpawned` fix |
| `game_0006` | Byzantine (`byzantine`) | `dry_arabia` | 290 s | Scouted, no cheat | |
| `game_0007` | Macedonian (`byzantine_ha_mac`) | `dry_arabia` | 192 s | Scouted, no cheat | Winery, Galata Tower, Eastern Merc House. 33 squads self-killed at once, 1 wolf killed |
| `game_0008` | Ayyubid (`abbasid_ha_01`) | `dry_arabia` | 109 s | Scouted, no cheat | Wings: economy `dark_b`, military `feudal_b`, culture `castle_b`, trade `imperial_b`. Pings tried in play; chat couldn't be sent. 6 villagers self-killed, 1 camel consumed by a barracks |
| `game_0009` | Byzantine (`byzantine`) | `dry_arabia` | 94 s | Scouted, no cheat | Hippodrome, Galata Tower, Eastern Merc House (`game_0006` took Winery, Cistern, Western Merc House). Mercenary palings. No kills |
| `game_0010` | Macedonian (`byzantine_ha_mac`) | `dry_arabia` | 147 s | Scouted, no cheat | Hippodrome, Cistern, Western Merc House (`game_0007` took Winery, Galata Tower, Eastern Merc House). Normal construction and research until the instant-build cheat at about 60.3 s. Paused twice from the menu. 1 own sheep slaughtered, no kill events. Pings probably tried in play |
| `game_0011` | Chinese (`chinese`) | `dry_arabia` | 272 s | Cheat from about 130 s | All 6 landmarks: Gatehouse, Academy, Palace, Clock Tower, Spirit Way, Great Wall. Instant build at about 10.1 s and resources at 22.4 s. 10 siege squads self-killed, 1 wolf killed by a keep, 1 relic deposited. One short menu pause |
| `game_0012` | Zhu Xi's Legacy (`chinese_ha_01`) | `dry_arabia` | 208 s | Cheat from about 86 s | All 6 landmarks: Prefecture, Meditation Gardens, Shaolin Temple, White Deer Grotto, Temple of the Sun, Library. Resources at 6.6 s and instant build at about 9.4 s. No kills, 1 relic deposited. No pause before the run ended |
| `game_0013` | Zhu Xi's Legacy (`chinese_ha_01`) | `dry_arabia` | 119 s | Scouted, no cheat | The same 6 landmarks as `game_0012`, in the same order. Instant build at about 5.1 s and resources at 7.9 s. 4 constructions cancelled, no squad kills. No pause before the run ended |
| `game_0014` | Delhi Sultanate (`sultanate`) | `dry_arabia` | 221 s | Scouted, no cheat | AI Easy ally (`abbasid`, player 1002). Qutub Minar, Khiji Mosque, Bijay Mandal Palace. Instant build at about 5.5 s and resources at 10 s. 6 own squads killed with no damage between players, 1 ally sheep removed. Pings tried. Chat probably couldn't be sent |
| `game_0015` | Delhi Sultanate (`sultanate`) | `dry_arabia` | 84 s | Scouted, no cheat | AI Easy opponent (`mongol`, player 1004), never sighted. Quwwat-ul-Islam, Siri Fort, Madrasa-e Firoz. Instant build at about 5.4 s and resources at 9.2 s. 1 construction cancelled, no kills. Pings tried. Chat probably couldn't be sent |
| `game_0016` | Tughlaq Dynasty (`sultanate_ha_tug`) | `dry_arabia` | 176 s | Scouted, no cheat | Solo. Qutub Minar, Khiji Mosque, Bijay Mandal Palace. Instant build at about 8 s and resources at 10.3 s. 6 own squads killed with no other player present |
| `game_0017` | Tughlaq Dynasty (`sultanate_ha_tug`) | `dry_arabia` | 30 s | Scouted, no cheat | Solo. Quwwat-ul-Islam, Siri Fort, Madrasa-e Firoz. Instant build at about 4.9 s and resources at 7.2 s. No kills |
| `game_0018` | Jeanne d'Arc (`french_ha_01`) | `dry_arabia` | 240 s | Scouted, no cheat | Casernes Centrales, La Chateau Rouge, Le Grande University. Melee hero path. Resources at 5.6 and 32.3 s and instant build at about 9 s. 14 own squads self-killed in 2 rounds. Pavise, trade route |
| `game_0019` | Jeanne d'Arc (`french_ha_01`) | `dry_arabia` | 146 s | Cheat from about 86 s | Chamber of Commerce, Guild Hall, Ecole de Poudre a Canon. Ranged hero path. Instant build at about 3.8 s and resources at 9.1 and 23.4 s. No kills |
| `game_0020` | House of Lancaster (`lancaster`) | `dry_arabia` | 135 s | Scouted, no cheat | Abbey of Kings, King's College, Berkshire. Resources at 4.6 s and instant build at about 7.4 s. Synchronized Shot at 128.75 s. 1 construction cancelled, no squad kills |
| `game_0021` | House of Lancaster (`lancaster`) | `dry_arabia` | 103 s | Scouted, no cheat | Lancaster Castle, White Tower, Wynguard. Resources at 4.3 s and instant build at about 6.8 s. The only run with a camera zoom, at 21.4 to 26 s. No kills |
| `game_0022` | Malians (`malian`) | `dry_arabia` | 144 s | Scouted, no cheat | `landmarka`, `landmarkc`, `landmarke`. Resources at 4.8 s and instant build at about 8.8 s. Pit mine, cattle, stealth. No kills |
| `game_0023` | Malians (`malian`) | `dry_arabia` | 36 s | Scouted, no cheat | `landmarkb`, `landmarkd`, `landmarkf`. Resources at 5.1 s and instant build at about 8.8 s. Stealth. No kills |
| `game_0024` | Mongols (`mongol`) | `dry_arabia` | 204 s | Scouted, no cheat | Deer Stones, Kurultai, Khanbaliq. Instant build at about 23.6 s and resources at 26.3 s. Packing, falcons. 5 own squads self-killed, 1 wolf killed, 1 pasture scuttled |
| `game_0025` | Mongols (`mongol`) | `dry_arabia` | 36 s | Scouted, no cheat | Karakorum, Khara Khoto, White Stupa. Instant build at about 7.4 s and resources at 9.6 s. Starting buildings never unpacked. No kills |
| `game_0026` | Jeanne d'Arc (`french_ha_01`) | `dry_arabia` | 104 s | Scouted, no cheat | First run with scoped listeners. Casernes Centrales, Guild Hall, Ecole de Poudre a Canon. Resources at about 6.7 and 21.5 s and instant build at about 9.6 s. Paused from the menu at 42.5 s. No kills |

The visibility cheat is `CheatExploredAll`, and its times match the `Executing cheat` lines in `warnings.log`. Every run also used `ChatCheatInstantBuildAndGather` and `ResourcesCheatAllBasic`, so instant construction and research may affect any event timing here. `game_0010` is the exception, running `ResourcesCheatAllBasic` at 40.5 s and `ChatCheatInstantBuildAndGather` at about 60.3 s.

### Unreviewed

None are currently unreviewed.

### Coverage still needed

A civ needs one run per age-up option, since the options in an age exclude each other. Abbasid, Ayyubid, Macedonian, Byzantine, Chinese, Zhu Xi's Legacy, Delhi Sultanate, Tughlaq Dynasty, Jeanne d'Arc, House of Lancaster, Malians and Mongols are done. Byzantine could take one more run for the third mercenary contract and Zhu Xi's Legacy one more to cover everything, but both are being skipped.

That leaves 21 runs across 10 civs. Jeanne d'Arc, House of Lancaster, Malians and Mongols were picked to cover most of the unique mechanics, so these remaining runs may not be needed. Options per age are counted from the blueprint dump in `data/globals/blueprints/`.

| Civ | `race` | Options per age | Runs |
|---|---|---|---|
| English | `english` | 2 | 2 |
| French | `french` | 2 | 2 |
| HRE | `hre` | 2 | 2 |
| Rus | `rus` | 2 | 2 |
| Ottomans | `ottoman` | 2 | 2 |
| Japanese | `japanese` | 2 | 2 |
| Order of the Dragon | `hre_ha_01` | 2 | 2 |
| Sengoku Daimyo | `japanese_ha_sen` | 2 | 2 |
| Golden Horde | `mongol_ha_gol` | 2 Golden Tent upgrades per age (`upgrade_tent_<age>_<1,2>`) | 2 |
| Knights Templar | `templar` | 3 commanderies per age (`upgrade_age_<age>_com_<1,2,3>`) | 3 |

Water is being skipped for most civs, so `game_0004` is the only run with naval units. This misses a few water-specific units and techs, which is acceptable because these runs mostly aren't testing specific unit or tech names.

## Observations

Some are bugs and failures of the mod, some are potential issues in certain conditions, and some are insights into how the game operates internally.

### Blueprint changes in place are not recorded

`bp` is read the first time an ID is seen and never again: `look` passes the known value to `squad_fields`/`entity_fields`/`node_fields`, which only call `BP_GetName` when they have none. The tick state keeps the old name for the life of the item.

Converting a wall to a gate keeps the entity ID and changes the blueprint. `GE_ConstructionComplete` has the right name, and the state doesn't:

| Run | Entity | Recorded `bp` | Event blueprint |
|---|---|---|---|
| `game_0003` | `1000005905` | `building_defense_palisade_abb` | `building_defense_palisade_gate_abb` |
| `game_0003` | `1000005921` | `building_defense_wall_abb` | `building_defense_wall_gate_abb` |
| `game_0005` | `1000005902` | `building_defense_palisade_abb_ha_01` | `building_defense_palisade_gate_abb_ha_01` |

A gate placed directly is recorded correctly (`building_defense_palisade_gate_byz` in `game_0006`).

Units also change blueprint in place when their veterancy tech is researched (observed in play). These are `upgrade_unit_<type>_<tier>`, such as `upgrade_unit_spearman_2`, and are separate from the age-ups. The recordings can't show the new name because of the same caching: no ID has more than one `bp` in any run.

The HP does show the switch. In `game_0003` and `game_0006`, all 15 veterancy techs researched while a matching unit was alive raised that unit's `hp` on the same tick as `GE_UpgradeComplete`. For example, squad `50048` in `game_0003` goes from 80 to 90 HP on `upgrade_unit_spearman_2` at 85.625 s and ends at 185, still named `unit_spearman_1_abb`. `game_0007` agrees on all 4 such techs (`upgrade_unit_crossbowman_4`, `upgrade_unit_spearman_{2,3,4}_byz_ha_mac`). `game_0008` agrees on all 3 (squad `50060`, 100 to 113, 138 and 175). There, `spearman_spearwall` also fires again on the unit's entity the tick after each tech, as it did at spawn, which may be the passive restarting on the new blueprint (inferred).

A squad trained after the tech does carry the new name: `game_0011` researches `upgrade_unit_spearman_{2,3,4}` by 183.25 s, and its first spearman at 187 s is `unit_spearman_4_chi`, matching `GE_BuildItemComplete`. That run has no veterancy tech with a matching unit alive, so it adds no HP example. Chinese dynasties show no such change: every recorded `bp` matches its `GE_Construction*` and `GE_BuildItemComplete` events, no building's `hp` moves at a dynasty change, so they probably don't swap building blueprints (inferred). The dump's `building_dynasty_*` are ordinary placed buildings: `game_0012` places a granary, village and pagoda with their own `GE_Construction*` events, every recorded `bp` matches there too, and no `building_dummy_dynasty_*` appears. All 7 of its unit veterancy lines finish before a matching unit is trained, so it adds no HP example, and all 7 unit types trained after them carry the `_4` name. `game_0013` adds no HP example either: no knight is alive at `upgrade_unit_knight_4` (104.5 s) or trained after it. `game_0022` adds one: `unit_gbeto_2_mal` goes 95, 115, 140 on the ticks of `upgrade_unit_gbeto_3_mal` and `_4_mal` at 73.625 and 74.375 s. `gbeto_ambush_mal` fires 0.125 s after spawning and after each, and `donso_javelin_throw_mal` does the same on the spearman, which supports the passive restarting on the new blueprint (inferred).

Mongol buildings show this in the events. `game_0024` starts with `building_town_center_capital_moving_mon` and `building_house_moving_mon`. Once unpacked, `GE_ConstructionComplete` names `building_town_center_capital_mon` at 18 s and `building_house_mon` at 9.5 s on the same entity IDs, but the state says `_moving_` to the end of the run. `game_0025` never unpacks them, so `bp` looks the same in both cases.

Jeanne d'Arc changes with only command and ability events to mark it. `game_0018` and `game_0019` record her as `unit_jeanne_d_arc_1_fre_ha_01` throughout, while the dump has `_2_womanatarms`, `_3_melee_knight` and `_4_melee_monarch`, and `_2_archer`, `_3_ranged_knight` and `_4_ranged_monarch`. Each level-up is `SCMD_Ability` on her squad, then a `jeanne_d_arc_journey_of_a_hero_*` ability 0.125 s later, with `hp` rising on that tick: 150, 225, 360, 480 on the melee path and 150, 225, 280, 400 on the ranged. That the blueprint changes is inferred from those names and the HP. `GE_UpgradeComplete` fires only at level 3 (`jeanne_unlock_rally_follow_3`, `jeanne_unlock_rally_rider_3`), so only the ability names show her level and path.

An HP rise alone doesn't mean a veterancy switch, though. In `game_0007`, the 6 `upgrade_arsenal_ranged_survivability_*` and 6 `upgrade_arsenal_cavalry_survivability_*` techs each raise the matching units' `hp` 0.25 s after `GE_UpgradeComplete` (crossbowmen 80 to 104, scout 110 to 143), with no blueprint change expected. The later tick separates them here, but that rests on this one run. Buildings do it too: in `game_0008`, each of the 4 wings adds 5,000 HP to the House of Wisdom 0.125 s after `GE_UpgradeComplete` (2,000 to 22,000). `game_0011` shows the delay isn't always 0.25 s, and that the `upgrade_unit_` prefix doesn't mean veterancy: all 6 villagers go 50 to 75 at 179.25 s, 0.125 s after `upgrade_villager_health`, and the monk goes 90 to 130 at 192.75 s, 0.125 s after `upgrade_unit_religious_piety_4`. A dynasty does it too: scout `50034` goes 110 to 127 at 160.375 s, 0.125 s after `player_dynasty3_chi`, the only upgrade between 152.125 and 172.5 s. The villagers, official and monk alive then don't change. Zhu Xi's Legacy doesn't share this: in `game_0012`, no `hp` moves at `player_dynasty3_chi_ha_01` (103.625 s), with scout `50034` at 110 until a later tech. Single techs there are broad, each 0.125 s after `GE_UpgradeComplete`: `upgrade_manatarms_elite_army_tactics` adds 15% to the spearman, man-at-arms and Shaolin monk (monk 170 to 196), `upgrade_tech_university_biology` 25% to the scout, `upgrade_siege_works` 20% to all 4 siege squads, and `upgrade_tech_university_architecture_4` 30% to all 23 buildings (town center 7,000 to 9,100). `game_0013` breaks the tick rule: both officials go 75 to 225 at 47.5 s, on the same tick as `GE_UpgradeComplete` for `upgrade_library_improved_officials`, though the dump has no higher-rank `unit_official_*_chi_ha_01` to switch to. So a same-tick rise doesn't prove a veterancy switch (inferred). No `hp` moves at that run's 3 dynasties or its other 6 researched techs.

TODO: Do we re-read on events rather than every tick? Since the changes follow specific events, a flag set by `GE_UpgradeComplete` and `GE_ConstructionComplete` could trigger one re-read of the visible items, which avoids a `BP_GetName` per item per tick. Before relying on it, check:

- Whether those two events cover every in-place change. They don't: Jeanne's levels 2 and 4 fire neither (`game_0018`, `game_0019`). The gate's `core_convert_to_gate` ability also fires before construction finishes, and when the blueprint actually changes is unknown.
- Whether the name can narrow the veterancy trigger. `upgrade_unit_` also covers techs like `upgrade_unit_town_center_wheelbarrow_1`, so reacting to every `GE_UpgradeComplete` is simpler. Names don't always match either: `upgrade_unit_repeater_crossbow_4_chi_ha_01` leads to `unit_repeater_crossbowman_4_chi_ha_01` (`game_0012`).
- Whether the events fire for opponents' upgrades, since a visible enemy unit would otherwise go stale. `game_0014` and `game_0015` can't say: neither AI has a `GE_Upgrade*` event, and nothing shows whether either researched anything.
- Items that change while hidden, which need a re-read when they come back into sight.

### Pings, chat and taunts have never been recorded

No run through `game_0025` has a `pings` or `broadcasts` entry, and no event type in them is named like a ping, chat or taunt.

- **Pings:** these are a real miss. They appeared on screen in `game_0008` and, as far as remembered, `game_0010`, but `GE_Ping` delivered nothing. They were also tried in `game_0014` and `game_0015`, so having an AI ally or opponent in the game doesn't make them fire.
- **Chat:** this is untested. Chat messages couldn't be sent in solo lobbies and, as far as remembered, with an AI ally (`game_0014`) or opponent (`game_0015`), so nothing was there to record.
- **Taunts:** these are a real miss. A `/11` taunt was sent in one of `game_0014` to `game_0017`. None has a `GE_Taunt` or `CMD_Taunted` (`EntityCommandType(44)`), and that session's logs have no matching line. `GE_Taunt` is subscribed: the log reports 179 events, which is all 181 `GE_*` globals except `GE_Ping` and `GE_BroadcastMessage`, registered separately.

Games with an AI are still local. Each logs `MatchSetup::OnCreateSinglePlayerEvent`, a negative session ID and `not an online game`, and `MessageCounts` stays at 0 for everything but `lb_p`. So there may be no session for chat to go through (inferred).

The listeners are registered: `AoE4AI_Start` calls `Rule_AddGlobalEvent` for both without a `pcall`, just before `Rule_AddInterval`, and ticks ran, so neither call raised. No source in the mod tooling index shows what fires `GE_Ping` or `GE_BroadcastMessage`.

TODO: Do these need a second human? Try chat, a ping and a taunt in a game with one. If they still don't fire, the recorder can't see them through these events, and `recorder.md`'s description of the fields needs changing.

### Non-trees are reported as trees

`naval_trade_post_east` (`game_0004`) arrives in `trees`. `NODE_PREFIXES` has `building_trade_post` but not this name, and `is_tree` accepts anything that isn't a marker.

`silver_deposit_byz_ha_mac` (`game_0007`, entity `1000005896`) does the same, for the same reason. It's a world entity at (64, 128), the centre of the Macedonian capital town center, and is in `trees` from tick 1. `game_0010` has it too (entity `1000005889`, at its town center's centre, (32, -128)). `unit_worker_elephant_2_viz_sul_ha_tug` is a third, in both Tughlaq runs: a world entity in `trees` from tick 1, 15.5 units from the starting worker elephant, as entity `1000005891` in `game_0016` and `1000005912` in `game_0017`. That it's the elephant's visual is inferred. Those are the only non-tree names in the runs reviewed so far, and `game_0018` to `game_0025` add none.

### `res` is always 0

In `game_0007`, all 32 resource nodes report `res: 0` at first sight, including full berry bushes and gold and stone deposits, and `res` never changes. `node_fields` sums `Entity_GetResource` over four resource types, with `try` turning a raised call into `nil` and then 0, so a failing call looks the same as an empty node. The cause is unconfirmed. `game_0008` agrees: all 15 nodes report `res: 0`, including 6 sheep with 12 HP and a deer. So does `game_0009`: all 27 nodes. So does `game_0010`: all 17 nodes. So does `game_0011`: all 47 nodes, including 2 trade posts and the relic. So does `game_0012`: all 44 nodes. So does `game_0013`: all 20 nodes. So do `game_0014` to `game_0017`: 78, 18, 23 and 15 nodes. So do `game_0018` to `game_0025`: 28, 33, 24, 23, 24, 13, 23 and 11 nodes. `game_0022` also places `building_open_pit_mine_small_mal` exactly on gold deposit `1000005141`, at (-62, 178), and the deposit stays a visible node to the end, so the state doesn't show that it's taken. Other runs haven't been checked.

TODO: Could this require calling a specific method to get remaining resources? Or could this be recorded as part of the initial state that we are deliberately dropping

### `view` doesn't show where the mouse is

`cursor` is broken in every run. In all 23 from `game_0003` to `game_0025`, it is sent once, as (0, 0) on tick 1, and never changes, although the player placed buildings and set rally points throughout. A raised read would send nothing, so `Misc_GetMouseOnTerrain` returned that value. The cause is unconfirmed.

`camera` is offset from the middle of the view, along the view direction. In all 11 runs it starts exactly (-32.5, -32.5) from the capital town center. Across those runs, the 572 placements, rally points and move orders with a position land a mean of (+40.8, +36.3) from it, at a median of (+39.8, +33.5). Players act around what they're looking at, so the view centre is roughly 30 to 40 units in the +x, +z direction (inferred). A screen corner would put that offset off the view axis, but it runs along the same diagonal that zooming moves `camera` on, so it looks more like the ground point under or behind the camera (inferred). The offset grows when zoomed out, so a fixed correction only holds at the default zoom.

In `game_0008`, all 26 entries before 94 s stay within 0.5 of the line x - z = 64, swinging out to (-154.5, -218.5) at 60.125 s and back. That z is past the edge if the 416-unit map runs to ±208, and zooming would fit (inferred).

No event covers this. `GE_SelectionChanged`, `GE_CameraZoomChangeTelemetryEvent`, `GE_CameraZoomLevelUpdateEvent` and `GE_EntitySelectionVisualChanged` are subscribed, but none fired in `game_0001` to `game_0025`, so selection and view have to be polled.

`game_0014` to `game_0017` are the first runs with the new view fields, and they settle most of this:

| Field | Result across the 4 runs | Verdict |
|---|---|---|
| `screen_center` | The 51 own buildings at first sight land a mean of (+6.4, -5.0) from it, against (+39.3, +27.9) from `camera` | The view centre |
| `camera_pivot` | Within 0.5 of `screen_center` in 3 runs and within 2 in `game_0016` | Near duplicate |
| `camera_pos` | Equal to `camera` on all 4,051 ticks | Duplicate |
| `camera_goal` | `camera` mirrored through the pivot: (+33, +33) from it and about 66 below, where `camera` is (-33, -33) and 66 above. It's underground | Not a place being looked at |
| `rig` | Sent once and never changes: `zoom` 0, `orbit` -135, `declination` 55. The camera was never zoomed or rotated in these runs, so no change was there to record. `camera` stays about 81 units from the pivot, so `zoom` isn't that distance, and may be relative to the default (unconfirmed). The angles fit that offset | See `game_0021` below |
| `hover` | Both IDs are `null` on every tick, which means `Misc_IsMouseOver*` returned false rather than raising, although the mouse was used throughout | Broken |

So `camera` is (-33, -33) from the view centre, which explains the starting offset of (-32.5, -32.5) above. `cursor` and `hover` both report nothing, in `game_0018` to `game_0025` too, so no SCAR read tried so far follows the mouse. Why is unconfirmed.

`game_0021` is the only run with a zoom, and it settles `rig`:

| Game time | `zoom` | `declination` | `camera` from pivot | `camera` from view centre |
|---|---|---|---|---|
| Before 21.375 s | 0 | 55 | 81 units | (-33, -33) |
| 22.375 s | 1 | 40 | 36.2 units | (-19.5, -19.5) |
| From 26 s | 0.4 | 48.3 | About 61 units | (-29, -28.5) |

So `zoom` is a share of the way in, with 0 at the default, and `declination` changes with it. `screen_center` stays within 0.5 of `camera_pivot` throughout, and `camera_pos` still equals `camera`. `camera`'s offset changes with zoom, so `screen_center` is the field to use. This zoom wasn't a planned test. The default is as far out as the game allows, so `zoom` can't go below 0. `orbit` stays -135 in all 8 of `game_0018` to `game_0025`, so rotation is still untested.

No SCAR function gives the cursor's screen position. `Misc_GetMouseOnTerrain` is the only map position that doesn't depend on an item under the mouse, so if it stays at (0, 0), the cursor's position has to come from outside SCAR. `UI_GetViewportWidth` and `UI_GetViewportHeight` are in the runtime dump, undocumented and unused in the official scripts, and would only give the screen's size.

`game_0009` starts at the same offset, (-96.5, 63.5) with the town center at (-64, 96), on the line x - z = -160, but its line isn't fixed. It moves to -144 at 30.25 to 30.5 s, stays there through 77.375 s while the target swings along it, then moves again as far as -81.5 at 77.875 s and ends on -154. That fits panning moving the line and zooming moving along it (inferred). All 50 entries stay in bounds, with z from 19.5 to 63.5. `game_0010` agrees: it starts at (-0.5, -160.5) with the town center at (32, -128), and across its 42 entries x - z moves between 159.5 and 188.5, with z from -186.5 to -150. `game_0011` agrees: it starts at (-96.5, 95.5) with the town center at (-64, 128), and across its 260 entries x - z moves between -192 and 82, all in bounds. `game_0012` agrees: it starts at (-64.5, -160.5) with the town center at (-32, -128), and across its 206 entries x - z moves between -54 and 146. One entry is past the edge, (-64, -210) at 191.875 s. `game_0013` agrees: it starts at (31.5, -128.5) with the town center at (64, -96), and across its 45 entries x - z moves between 110.5 and 160, all in bounds.

### `sel` and `scr` can be stale or missing

Both work. `sel` was true on every commanded item the state holds: all 66 `GE_SquadCommandIssued` squads and all 209 such `GE_EntityCommandIssued` entities across `game_0014` to `game_0017`, and all 218 and 359 across `game_0018` to `game_0025`.

`scr` tracks `screen_center`. Along the view direction, true items range from 40.7 units behind it to 64.7 ahead, and up to 68.6 to either side. So `SCREEN_SHARE = 1` covers far more than 1% of the screen, which fits the API docs' scale and not `designerlib.scar`'s 100.

`scr` also marks a garrison (inferred). The only items false within 15 units of the view centre are 2 scholars. Each is at its building's exact centre from spawning, goes false 0.125 s later, and goes true 0.125 s before its first move:

| Run | Squad | Building | `scr` false | First move |
|---|---|---|---|---|
| `game_0014` | `50082` | `building_unit_religious_control_sul` at (-96, 48) | 28.125 to 153.375 s | 153.5 s |
| `game_0015` | `50083` | `building_landmark_age1_quwwat_ul_islam_control_sul` at (-128, 48) | 33 to 54.5 s | 54.625 s |

These gaps come from how the fields are read rather than from a recording:

- **Stale:** a hidden item isn't read, so it keeps its last `sel` and `scr` while `vis` is false.
- **Missing on trees:** trees are reported once and not polled, so a selected or on-screen tree has neither field, and a tree under the mouse only shows in `hover`.
- **Missing after a raised read:** the field is left out, and a reader holds its last value if one was sent.

TODO: Do any of these matter once `sel` and `scr` are used? Leaving them until a use needs them.

### First `hp` of a new squad can be too low

A squad spawned after `hp` techs is first recorded at its base HP and gets the real value 0.25 s later. All 17 squads spawned after the survivability techs in `game_0007` rise by about 30% this way, such as `unit_khaganate_great_trebuchet_merc_byz_ha_mac` from 260 to 338 at 124.25 to 124.5 s. That 30% fits 6 techs at 5% each (inferred). The rise isn't damage healing or veterancy.

It isn't only techs. `game_0010` researched no `hp` tech, and its `unit_dummy_champion_scout_byz_ha_mac` goes 200, 240, 280 at 121.75 to 122 s, with `hippodrome_aura_scout_byz_ha_mac` firing at 121.875 s on an entity that's probably its own (inferred). Its 3 cataphracts and 3 archers don't rise. It also leaves the original question open: no squad spawned before that run's instant-build cheat, so whether the delay depends on the cheat is untested.

The delay isn't fixed either. In `game_0011`, 21 of the 22 squads spawned after `player_dynasty3_chi` rise on their second tick, 0.125 s after first read, with instant build on: most by 15% (`unit_spearman_4_chi` 140 to 161, `unit_bombard_4_chi` 210 to 242), which matches the scout's rise at that dynasty (inferred), and `unit_manatarms_4_chi` 180 to 242, which may add `upgrade_manatarms_battle_hardened_chi` (unconfirmed). Only `unit_official_1_chi` doesn't rise. The `*_clocktower_chi` siege variants also start at 1.5 times the workshop ones (`unit_ram_3_clocktower_chi` 615, `unit_workshop_ram_3_chi` 410).

`game_0012` shows the rise needs an `hp` effect in force, and a dynasty alone isn't one there. The spearman (140) and man-at-arms (180), trained at 116 s after `player_dynasty3_chi_ha_01`, don't rise on their second tick. The horseman (180 to 225) and knight (270 to 338), trained after `upgrade_tech_university_biology`, do. The crossbowman, grenadier, repeater crossbowman and second official stay at first read. `game_0013` agrees: with no `hp` tech for them, its 25 military squads trained after all 3 dynasties stay at first read (`unit_yuan_guard_4_chi_ha_01` 200, `unit_spearman_1_chi_ha_01` 80, `unit_horseman_2_chi_ha_01` 125).

`game_0018` to `game_0024` repeat this at larger scale, with most rises on the second tick: 130 squads in `game_0024` (`unit_khaganate_manatarms_china_mon` 180 to 210), 7 in `game_0018` (`unit_knight_4_fre_ha_01` 270 to 365), 2 in `game_0022` and 3 in `game_0020`. One of those 3, `unit_abbey_king_2_lan`, takes 0.375 s (170 to 178).

### A killed animal stays as a 0 HP node

The wolf in `game_0007` (entity `1000005631`) gets `hp: 0` at 130.25 s, on the same tick as its `GE_SquadKilled`, but sends `null` only at 135.25 s. Own squads differ: the 33 killed in the same run send `hp: 0` at 120.75 s and `null` at 120.875 s, on the `GE_SquadKilled` tick. The 5 s wait may be a corpse (unconfirmed). Either way, `null` doesn't mark the time of death for a world item. Nor does `hp: 0` alone: live berry bushes and gold and stone deposits report 0 throughout `game_0008`, while its sheep report 12 and its deer 5.

`game_0011` repeats the 5 s wait: wolf `1000005619` gets `hp: 0` at 149.625 s and `null` at 154.625 s. A depleted node goes further and never sends `null`. Berry bush `1000005135` fires `GE_EntityKilled` at 60.125 s, with no `killer`, and stays in the recording, visible, for the remaining 211.5 s. Its `hp` and `res` read 0 before and after, so the state doesn't change at all. Only that event marks it, and that villagers emptied it is inferred.

An own sheep stays in `squads` the same way, and fires no kill event at all. In `game_0010`, 4 villagers hit squad `50043` from 31.875 to 32.625 s with no order, after their mill completed at 29.75 s. Its `hp` goes from 12 to 0 at 31.875 s and it stays there at the same position until the run ends 115 s later, never sending `null`, with no `GE_SquadKilled` or `GE_EntityKilled`. So a squad at 0 HP isn't necessarily being removed, and the kill events don't cover every death. That it stays as a carcass to gather from is inferred. `game_0014` fits that and shows the kill events can come much later: the AI ally's sheep `50066` takes its killing `GE_DamageReceived` at 3.375 s, and sends `null` with `GE_SquadKilled` and `GE_EntityKilled` only at 78.5 s.

### Non-buildings in `entities`

`poll_all` assumes `Player_GetEntities` holds only buildings, but it can hold other things. In `game_0008`, the camel squad `50053` is ordered onto the barracks (`SCMD_Ability`, target entity `1000005913`) at 93.375 s and walks there. `production_building_enhance_abb` fires at 96.25 s and `camel_trader_buff_abb` at 96.375 s, when the squad sends `null` at (-51.5, -137.5) with no `GE_SquadKilled` or `GE_EntityKilled`. At 96.5 s, entity `1000005914` appears in `entities`: `unit_trade_camel_abb_ha_01_viz`, owner 1007, 0 HP, at (-46, -137.5), beside the barracks at (-46, -134). It stays until the run ends. So this `null` is a camel being consumed, not a death, and the viz entity looks like the visual marking the buff (inferred).

`game_0011` has 2 `viz_nest_of_bees_chi` in `entities`, owner 1005, 0 HP, at (38, 110) and (51.5, 106), either side of the Great Wall at (44.5, 108). They appear at 160.25 s, on the tick of `player_dynasty3_chi` and 0.125 s after that landmark completes, with no event of their own, and stay until the run ends. The link to the landmark is inferred. `game_0012`, with no Great Wall, has `unit_nest_of_bees_4_chi_ha_01` but no such entity, which fits that link.

Both Mongol runs have `building_town_center_dummy_start` in `entities`, with 0 HP, near the starting town center, for the whole run. `game_0024` also has `scout_falcon_mon`, with 0 HP and no event of its own. It appears at the target of the Khan's `scout_falcon_sight_mon` and stays exactly 30 s (11.375 to 41.375 s and 161.25 to 191.25 s). The first brings 2 nodes and 54 trees into sight by 12.5 s, so it looks like a temporary source of vision (inferred).

### A carried relic moves with its carrier

A relic stays on the node list while carried, so its position is the only sign in the state. In `game_0011`, monk entity `1000005919` fires `pickup_relic` on relic `1000005251` at 166.625 s. From 167.125 s the relic's `x`, `z` equal squad `50047`'s on every tick to 199 s. `monk_statetree_deposit_relic` targets the pagoda at 199 s, and the relic sends `null` at 199.625 s with no kill event, so this `null` is a deposit. Bundles of 31.25 food, 31.25 wood, 12.5 stone and 50 gold arrive every 30 s from 199.125 s, which may be the deposited relic's income (unconfirmed). `game_0012` has the same amounts and timing: `monk_statetree_deposit_relic` on the pagoda at 166.25 s, bundles at 166.375 and 196.375 s, and `null` at 166.875 s, again 0.625 s after the deposit.

### `held_item` stays 0 on a monk carrying a relic

A recorder bug. In `game_0090`, `held_item` was 0 on all three monks that carried a relic, after `pickup_relic` had fired. The recorder reads `Squad_GetSlotItemCount`, which doesn't count a relic. Until another read is found, the [relic's position](#a-carried-relic-moves-with-its-carrier) is the sign that a monk carries it.

### `trees` includes dead and other non-standard variants

`trees` includes `*_dead`, `*_stealth` and `*_scatter` blueprints (20, 22 and 25 of 178 in `game_0006`). Whether all of these are harvestable is unchecked.

### Event IDs can't be currently joined to squads

Events usually name a unit by the entity ID of a squad member, but the tick state only has squad IDs, so nothing maps one to the other in runs before `game_0026`, where `via: "squad"` payloads give that join. Some references have no match in the state at all, such as ability executers (310 in `game_0003`), `GE_TradeRouteCompleted.trader`, projectile attackers, the field-built siege in `GE_Construction*`, and wild world animals, whose squad ID isn't in `squads` until captured (`GE_SquadKilled.victim` `50032` is entity `1000005631` in `game_0007`, joined only through `GE_EntityKilled.victimSquad`).

Capture has the same problem. In `game_0008`, the sheep node `1000005163` sends `null` at 76.375 s, and on the same tick squad `50010`, owner 1007, appears at its position (-82.5, -102), with no event or command. Nothing but timing and position joins the two. A capture can also come before recording starts. In `game_0013`, `gaia_herdable_sheep_black` squad `50007` is already owned in `init.json` at 1.125 s, about 31 units from the town center and away from the 5 starting sheep, with no node for it in `world_entities`. That it was a world sheep is inferred from its position and low ID.

The garrison shows the problem: `villager_town_bell` fires on entity `1000005885`, and tying that to squad `50039` relies on timing alone. `GE_DamageReceived.victimSquad` and `GE_BuildItemComplete.spawnedSquad` do carry a squad ID.

A unit can research, which hides the executer. In `game_0016`, entities `1000005884` and `1000005894` are the `executer` of 10 `GE_UpgradeStart`, such as `upgrade_econ_resource_wood_fell_rate_1_sul_ha_tug` at 4.375 s, and the `entity` of 12 `GE_EntityCommandIssued`, but neither is ever in `entities`. They're probably members of the worker elephant squads `50041` and `50047` (inferred).

Research on those two isn't sped up by `inna jiffy`, the instant-build cheat (observed in play), and the recording agrees. After the cheat, all 61 other researched upgrades in `game_0016` take 0.125 s, while the elephants finish one every 5 s, in a queue: `1000005884` completes at 120.375, 125.375, 130.375, 135.375 and 140.375 s, and `1000005894` at 132.375 and 137.375 s. So on these, the gap from `GE_UpgradeStart` to `GE_UpgradeComplete` includes waiting in the queue, reaching 19 s for `upgrade_scout_forester_sul_ha_tug`.

Jeanne d'Arc is the same: `CMD_Ability` names her entity (`1000005881` in `game_0018`), which is never in `entities`.

Packing Mongol buildings shows the reverse, with a squad the state doesn't list. In `game_0024`, `SCMD_Ability` names squads `50036`, `50035`, `50079` and `50080` at 4.625, 6.75, 61.875 and 63.5 s. None is ever in `squads`, and each order's target matches the next `unpack_*` on a building entity (`1000005860`, `1000005859`, `1000005882`, `1000005875`). So a packed building seems to have a squad that the poll doesn't see (inferred).

### Age is only available from events

Ticks have no `age`, resources or population, so those stay at their `init.json` values. The only record of an age-up is `GE_UpgradeComplete` with `feudal_age`, `castle_age` or `imperial_age`.

The Chinese dynasty is recorded the same way. In `game_0011`, the first landmark of each age grants the age and the second moves the dynasty, each on the tick after its `GE_ConstructionComplete`:

| Landmark | Completed | `GE_UpgradeComplete` |
|---|---|---|
| `building_landmark_age1_gatehouse_control_chi` | 75.625 s | `feudal_age` |
| `building_landmark_age1_academy_control_chi` | 101 s | `player_dynasty1_chi` |
| `building_landmark_age2_palace_control_chi` | 111 s | `castle_age` |
| `building_landmark_age2_clocktower_control_chi` | 117.875 s | `player_dynasty2_chi` |
| `building_landmark_age3_spirit_way_control_chi` | 152 s | `imperial_age` |
| `building_landmark_age3_great_wall_control_chi` | 160.125 s | `player_dynasty3_chi` |

The first landmark placed in an age grants the age and the second moves the dynasty: this holds for all 9 ages across `game_0011` to `game_0013`. Placement and completion order can't be told apart here, because the first placed also finished first every time. No run places a civ's other option first, so a swapped order is the one case not observed. The dynasty has no `Age up` log line, and `player_dynasty0_chi` has no event at the start, so it first appears when it's removed.

`game_0012` fits the same pattern with Zhu Xi's own landmarks and `player_dynastyN_chi_ha_01`:

| Landmark | Completed | `GE_UpgradeComplete` |
|---|---|---|
| `building_landmark_age1_prefecture_chi_ha_01` | 23 s | `feudal_age` |
| `building_landmark_age1_meditation_gardens_control_chi_ha_01` | 30.625 s | `player_dynasty1_chi_ha_01` |
| `building_landmark_age2_shaolin_temple_control_chi_ha_01` | 70 s | `castle_age` |
| `building_landmark_age2_white_deer_grotto_control_chi_ha_01` | 75 s | `player_dynasty2_chi_ha_01` |
| `building_landmark_age3_temple_of_the_sun_control_chi_ha_01` | 97.75 s | `imperial_age` |
| `building_landmark_age3_library_chi_ha_01` | 103.5 s | `player_dynasty3_chi_ha_01` |

`game_0013` places and completes the same 6 landmarks in the same order, finishing at 16.5, 17.625, 23.5, 23.75, 30.875 and 32.375 s, with the same 6 upgrades 0.125 s after each.

A landmark's name doesn't give the age it grants. In `game_0018`, `building_landmark_age3_le_grande_university_fre_ha_01` completes second and grants `castle_age`, and `building_landmark_age2_la_chateau_rouge_fre_ha_01` completes third and grants `imperial_age`. `game_0024` gets `castle_age` from `building_wonder_age1_kurultai_mon`, and `game_0025` gets `feudal_age` from `building_wonder_age2_karakorum_mon`.

Nothing in the recording shows a limit on upgrades. All 65 `GE_UpgradeStart` finish, with no repeats, and a refused command wouldn't be recorded. `upgrade_official_limit` is the only upgrade in the dump named that way, and it adds an official. Of the 9 `upgrade_library_*` in the dump, 2 are researched, at 145.75 and 147.125 s. Whether the other 7 were available is unconfirmed. `game_0013` also researches exactly 2 of the 9, but different ones: `upgrade_library_unfailing_grit` at 38.125 s and `upgrade_library_improved_officials` at 47.5 s, against `upgrade_library_flaming_charge` and `upgrade_library_crossbow_upgrade` in `game_0012`. Two different pairs would fit a limit of 2 on the Library (inferred). Neither run has a later `CMD_Upgrade` on it, but a refused one wouldn't be recorded, so this can't tell a limit from the player's choice. Both runs research the same 4 `upgrade_official_*`.

`init.json` `resources` also misses civ currencies. `player_state` reads only food, wood, gold, stone and popcap, but `GE_PlayerAddResource` has a `merc_byz` field, and `ResourcesCheatAllBasic` grants 100,000 of it as a fifth event at 8.25 s in `game_0009`. The payload also has `action`, `command` and `militia_hre`. So the recording never shows the Byzantine stockpile of that resource.

### Misleading events

- **`GE_UpgradeRemoved`** fires only for the old dynasty in `game_0011`: 3 events, on the same tick as the next dynasty's `GE_UpgradeComplete` (`player_dynasty0_chi` at 101.125 s, then 1 and 2 at 118 and 160.25 s). Its `executer` is a `PlayerID`. `game_0012` is the same, at 30.75, 75.125 and 103.625 s, and `game_0013`, at 17.75, 23.875 and 32.5 s. It isn't only dynasties: in `game_0018` and `game_0019`, `jeanne_unlock_rally_follow_3` and `jeanne_unlock_rally_rider_3` are removed when she reaches level 4, at 36.125 and 29.375 s.
- **`GE_UpgradeCancelled`** also fires when an upgrade finishes, on the same tick as `GE_UpgradeComplete`, so only a `GE_UpgradeCancelled` without a `GE_UpgradeComplete` means the upgrade was stopped. This isn't from instant research: in `game_0010`, `upgrade_econ_villager_hunting_gear_1` took 25 s, finishing at 57.375 s before the cheat, and fired both. `game_0016` has the only real cancels so far: `CMD_CancelProduction` on elephant entity `1000005884` at 125.5 and 126.125 s, each with a `GE_UpgradeCancelled` on the same tick. They remove `upgrade_econ_resource_harvest_dropoff_3_sul_ha_tug` and `upgrade_siege_supplies_sul_ha_tug` from its queue, and both are then started on `1000005894` at 127.375 and 127.75 s. That pairing rests on those two being the only starts on `1000005884` with no completion. The event itself looks the same as one from a finished upgrade, naming a `PlayerID`, so only the missing `GE_UpgradeComplete` or the command tells them apart. Its `executer` also varies: 90 of 92 in `game_0007` are a `PlayerID` and 2 an `EntityID`, while `GE_UpgradeStart` uses an `EntityID` in the samples checked. `GE_UpgradeComplete` uses an `EntityID` for researched upgrades, and for the age events it depends on the source: a `PlayerID` for Ayyubid wings (3 of 3 in `game_0008`, where all 7 `GE_UpgradeCancelled` are also a `PlayerID`) and the landmark's `EntityID` for Byzantine and Macedonian (3 of 3 in each of `game_0006`, `game_0007`, `game_0009` and `game_0010`). Chinese is the same, for the ages and the dynasties (6 of 6 in `game_0011`, `game_0012` and `game_0013`). In `game_0012`, the 2 of 65 `GE_UpgradeCancelled` with an `EntityID` are both keep techs, `upgrade_keep_springald` and `upgrade_keep_cannon`.
- **`GE_UpgradeComplete`** fires for `feudal_age`, `castle_age` and `imperial_age` with no `GE_UpgradeStart`, so it has exactly 3 more events on the earlier civs. `game_0011` has 6 more (67 to 61), the extra 3 being `player_dynasty*_chi`. None of the 6 has a `GE_UpgradeCancelled`. These are granted rather than researched. Abbasid and Ayyubid age up through a wing upgrade and most other civs through a building: in `game_0010`, each one fires the tick after its landmark's `GE_ConstructionComplete` (60.375 and 60.5 s for `feudal_age`). In `game_0008`, each fires the tick after a wing's `GE_UpgradeComplete`: `dark_b` to `feudal_age` at 54.25 s, `feudal_b` to `castle_age` at 54.875 s, and `castle_b` to `imperial_age` at 62.125 s. The fourth wing, `imperial_b`, grants no age, so the wing's name gives the age it's taken from, not the one it grants. The event may also come before the age-up finishes. In `game_0010`, all 3 are in tick files written within 1 ms of the game's own `Age up started from <age>` log line (`warnings.log`), and `Age up complete` is logged 5.0 to 5.3 s later, at about 65.5, 76.875 and 86.375 s. Nothing in the recording marks those times. What changes then is unconfirmed, though each next landmark was placed only after it (67.5, 77.375 and 88.125 s; the last is `building_unit_passive_trait_byz_ha_mac`, not a landmark). `game_0011` has `Age up started` within 1 ms of all 3 ticks too, but `Age up complete` comes 5.74 to 5.77 s later, at about 81.5, 116.875 and 157.875 s. Next-age landmarks again come after it (106.375 and 149.5 s), though the Clock Tower, that age's second landmark, is placed at 116.375 s, inside the wait. `game_0012` has the same 6 extra events (71 to 65), and `Age up complete` 5.64, 5.40 and 5.51 s later, at about 28.75, 75.5 and 103.375 s. The White Deer Grotto and Library are placed inside the wait (70.25 and 102.25 s), and the wait doesn't hold back a dynasty: `player_dynasty2_chi_ha_01` fires at 75.125 s, before that age's `Age up complete`. `game_0013` shows the wait doesn't hold back the next age's landmarks either, unlike the order in `game_0010` and `game_0011`. It has the same 6 extra events (13 to 7), and `Age up complete` 5.63, 5.64 and 5.50 s later, at about 22.25, 29.25 and 36.5 s. The Shaolin Temple is placed at 19.375 s, inside the wait for `feudal_age`, and the Temple of the Sun at 25.5 s, inside the wait for `castle_age`. All 3 dynasties also fire inside their waits. Other granted upgrades can share the age's tick: `upgrade_abbey_lord_castle` and `upgrade_abbey_lord_imp` in `game_0020` and `game_0021`, whose `executer` is a `PlayerID` while the age's is an `EntityID`, `upgrade_ortoo_all_units_mon` with `feudal_age` in `game_0024` and `upgrade_free_stupa_unit_stone_discount` with `imperial_age` in `game_0025`.
- **`GE_PlayerBeingAttacked`** has an empty payload, recorded as `[]`, and fired in `game_0003` when the player's own springald shot a wild wolf at about 455 s. `game_0007` does the same: it fires at 129.625 s as an own unit shoots a wolf and at 130.25 s as the shot lands. In `game_0010` it fires 4 times at 31.875 to 32.625 s with no enemy on the map, each with a `GE_DamageReceived` from an own entity on the player's own sheep: `damage` 12 for the kill, then 0 on the three later hits.
- **`*_free_*` squads**, such as `unit_military_3_free_abb`, are first seen at 0 HP and removed on the next tick, sending `null` like a death. They look to be how free units are delivered. The name doesn't always say so: `unit_wynguard_army_lan` in `game_0021` is first seen at 0 HP at 90.75 s and removed on the next tick, with 5 squads arriving on its tick. `unit_wynguard_gunpowder_contingent_lan` does the same with 3 at 92.375 s.
- **`GE_SquadKilled`** doesn't imply an enemy. In `game_0007`, 33 of the 34 are self-kills: `SCMD_Ability` on 33 squads at 120.375 s, `core_unit_death` at 120.5 s, then `GE_DamageReceived` at 120.75 s with `attacker` equal to `victim`. That looks like the player deleting them (inferred). Only the `attacker`/`victim` match tells these apart from combat. All 6 in `game_0008` are the same, on 6 villagers: `SCMD_Ability` at 65.75 s, `core_unit_death` at 65.875 s, `GE_DamageReceived` for their full 50 HP at 66.125 s, then `null` and `GE_SquadKilled` at 66.25 s, with no errors. They're the only kills in that run. 10 of the 11 in `game_0011` are the same, on siege units: `core_unit_death` at 270.625 s, `GE_DamageReceived` at 270.875 s with `hp: 0`, then `null` and `GE_SquadKilled` at 271 s. The other is a wolf shot by a new keep at 149.625 s. All 14 in `game_0018` are the same, in rounds at 198.375 and 223.875 s, as are 5 of the 6 in `game_0024`. Buildings follow the same order: in `game_0024`, `core_building_scuttle` fires on the pasture at 47.625 s, with `GE_DamageReceived` for its 750 HP from itself at 47.875 s and `GE_EntityKilled` and `null` at 48 s.
- **`GE_BuildItemComplete`** doesn't imply a player's order. The Galata Tower fires `galata_spawner_toggle_on_byz_ha_mac` at 53.625 s, the tick after it completes, and spawns 3 crossbowmen per second around itself with no command event: 33 squads from 54.125 to 81 s, with a gap from 60 to 77.875 s, and 3 more at 121 s. Why it pauses is unconfirmed. The Byzantine tower in `game_0009` differs, spawning only 11 squads. `galata_spawner_toggle_on_byz` fires at 24.625 s and again at 24.875 s, with nothing spawned until 0.5 s after `merc_contract_02_tower_alt_byz` completes at 36 s, then 4 `unit_longbowman_4_merc_byz` at 36.5 s, 3 `unit_landsknecht_4_merc_byz` at 37 s and 4 longbowmen at 37.5 s. `CMD_StopAbility` at 37.375 s ends the toggle at 37.5 s, and no more come. The contract starting the spawns is inferred. Ayyubid wings also deliver units this way: in `game_0008`, `upgrade_add_culture_wing_castle_b_abb_ha_01` gives 4 `unit_monk_3_cambulance_abb_ha_01` at 62.125 s and `upgrade_add_trade_wing_imperial_b_abb_ha_01` gives 7 `unit_trade_camel_abb_ha_01` at 63.625 s, each beside a `*_free_*` squad. A `GE_PlayerAddResource` of 400 wood also arrives at 54.25 s, the tick after `upgrade_add_economy_wing_dark_b_abb_ha_01`, which may be that wing's grant (inferred). In `game_0010`, `unit_dummy_champion_scout_byz_ha_mac` arrives at 121.75 s with no command, 61.375 s after the Hippodrome's `champion_spawner_byz_ha_mac` at 60.375 s, and no second one comes by the end at 146.875 s. The link and the interval are unconfirmed. Despite `dummy` in the name, it takes move orders. One `CMD_BuildSquad` at the Western Merc House gives 3 `unit_cataphract_4_byz_mac_ha` 0.125 s later, each with its own event. That blueprint's suffix is reversed, and `unit_cataphract_4_byz_ha_mac` also exists, so a `_byz_ha_mac` suffix check misses it. In `game_0012`, `upgrade_official_limit` delivers a second official at 134 s, on the same tick and beside a `*_free_*` squad, with no `CMD_BuildSquad`. These are the only 2 of its 15 events without one, and the other 13 follow theirs by 0.125 s. `game_0013` has two more cases:
  - **Delayed:** the first 12 of 18 `unit_yuan_guard_4_chi_ha_01` follow `CMD_BuildSquad` by 0.125 s. The last 6, ordered at 96.25 to 97.125 s, arrive only at 104.375 and 104.5 s, just after the first of 5 new houses completes at 104.25 s. That fits the population cap (inferred), which nothing in the recording shows. `upgrade_unit_knight_4` starts at 99.375 s on a stable with one of those squads waiting and completes at 104.5 s, where its 6 other researched techs take 0.125 s, so research may queue behind the squad (inferred).
  - **No order:** `unit_free_dummy_provincial_guard_2_chi_ha_01` arrives at 106.875 s with 4 `unit_spearman_1_chi_ha_01` and 3 `unit_horseman_2_chi_ha_01`, each with its own event, at about (41.5, -73.5), beside the Prefecture. No command or ability fires for them. They walk to about (29.9, -69.5), the rally point set on the Prefecture at 49.875 s, so they probably come from it (inferred). The trigger is unconfirmed. It isn't simply tax dropped there: 116 gold by then here, while `game_0012` drops 120 gold at its Prefecture and gets no delivery.
  - **No order, at scale:** `game_0024` has 220 events and 1 `CMD_BuildSquad`. The pasture gives 31 `herdable_sheep_mon` from 34.875 to 46.875 s, stopping when it's scuttled. Khanbaliq completes at 77.5 s, and 179 squads arrive before 90 s. Another 10 arrive at 170.25 s, just after 5 trebuchets are self-killed at 170.125 s, which fits the population cap (inferred).
  - **No `GE_BuildItemComplete`:** a squad can also arrive without one. In `game_0018`, `CMD_Ability` on Jeanne's entity at 60.375 s and `jeanne_d_arc_rallying_call_manatarms_fre_ha_01` at 60.5 s are followed by 7 `unit_rally_manatarms_4_fre_ha_01` at 62.375 s, and no event fires on that tick. The 1 event for that blueprint is a later trained squad. It isn't only Jeanne: `unit_monk_2_sul` (`game_0014`, `game_0015`), and field-built siege such as `unit_ram_3_abb` and `unit_mangonel_3_buildable_abb` (`game_0003`, `game_0005`) also have none.
- **`GE_PlayerCommandIssued`** fires per builder, not per order. `PCMD_PlaceAndConstructEntities` fires 6 times for each of the 2 buildings placed with 6 villagers alive and once for the building placed with 1 alive (`game_0008`). `game_0010` confirms it isn't per villager alive: it fires 5 times at 20.25 s with 6 alive, exactly 5 start moving at 20.5 to 20.625 s, and the sixth stays until its own `SCMD_BuildStructure` at 24.875 s. `PCMD_FormationSquadGroupCreateBegin` and `End` fire with both `SCMD_Ability` orders there, so they don't imply a formation was wanted.
- **`GE_ConstructionWorkerStart`** fires on the `GE_ConstructionComplete` tick for all 3 buildings in `game_0008`, 1.125 to 2.5 s after `GE_ConstructionStart`. `game_0010` shows that comes from instant build. Before the cheat, the event marks where `hp` starts rising, long before completion: the mill has `GE_ConstructionStart` at 20.25 s with `hp` held at 75, `GE_ConstructionWorkerStart` at 21.5 s with 79, a rise on every tick, and `GE_ConstructionComplete` at 29.75 s with 750. The Hippodrome holds at 500 from 45.375 s, starts at 47.5 s with 503 and reaches 1,282 by 60.25 s. The cheat then finishes it on the next tick (5,000 and `GE_ConstructionComplete` at 60.375 s), with nothing in the events marking the cheat. `game_0009`, also with instant build, shows that tick isn't fixed. Of its 9 buildings, 4 houses and the mercenary house have the event on the complete tick, the 3 landmarks have it one tick earlier with `hp` part way (the Hippodrome is 500, then 3,461 at 12.375 s, then 5,000 at 12.5 s), and house `1000005918` has none at all, so the event can be missing. `game_0010` matches under the cheat: its other 2 landmarks are one tick earlier (3,057 and 2,750), and its 2 houses and `building_unit_passive_trait_byz_ha_mac` are on the complete tick. Every building it places starts at 10% of its final `hp` (75 of 750, 200 of 2,000, 500 of 5,000). `game_0011` shows neither pattern is general. All 6 of its landmarks have the event on the complete tick, with no `hp` in between (500, then 5,000 on the Palace), as do all its other completed buildings after the cheat at about 10.1 s. And the first `hp` isn't always 10%: 30 of 3,000 for a wall, 120 of 1,500 for `building_unit_infantry_control_chi` and 210 of 1,500 for `building_tech_unit_infantry_control_chi`.
- **`GE_ConstructionStart`** doesn't cover every building. In `game_0009`, 5 longbowmen fire `deploy_palings_elite` at 71.875 s, and 5 `building_defense_longbowmen_palings_eng` entities appear in `entities` from 72 to 72.375 s with no `GE_Construction*` event. They stay at 75 HP. The `_eng` suffix on a Byzantine player's building also shows that a blueprint's suffix doesn't give the owner's civ. A start also doesn't imply a completion. In `game_0011`, wall `1000005931` starts at 152.25 s at (44.5, 108) with 30 HP, and the Great Wall starts at the same position at 159.125 s. The wall sends `null` at 160.125 s, the tick the landmark completes, with no `GE_ConstructionComplete` or kill event, which is why that run has 30 starts and 29 completions. A `GE_PlayerAddResource` of 25 stone on the same tick may be its refund (inferred). `deploy_pavise_fre` is like the palings: in `game_0018`, `building_defense_crossbowmen_pavise_fre` appears at 228.875 s with no `GE_Construction*` event, though with 0 HP. A start also doesn't imply a new building. In `game_0024`, unpacking fires a second start and completion on an existing ID (`1000005882` at 75.625 and 80.75 s, `1000005875` at 80.5 and 85.625 s), and `hp` stays at 1,500 through it.
- **`GE_ConstructionCancelled`** comes with events that look like a kill. In `game_0013`, all 4 (a house at 69.125 s and 3 `building_unit_cavalry_control_chi_ha_01` at 100.5 to 101.875 s) fire on the tick of `CMD_CancelConstruction`, with `GE_DamageReceived` for the building's whole `hp` (75 or 150), no `attacker`, and `hp: 0`. A `GE_PlayerAddResource` of 50 or 150 wood on that tick looks like the refund (inferred). `GE_EntityKilled` with `DeathReason(0)` (`DEATHREASON_NORMAL`) and `null` follow 0.125 s later, and `GE_PlayerBeingAttacked` doesn't fire. Its 23 starts are therefore 19 completions and 4 cancels, unlike the `game_0011` wall, which has no event at all. The event isn't proof of a cancel: in `game_0090` it also fired, with `GE_EntityKilled`, for a foundation an enemy destroyed.
- **`GE_SquadCommandIssued`** can name one squad for a group order (inferred). In `game_0009`, the 3 `SCMD_Move` events at 66.5 to 66.875 s all name only `50056`, yet all 8 longbowmen, idle since spawning, start moving at 66.75 s toward that target. The `SCMD_Ability` events at 68.25 s name all 8. `target` varies too: absent, a position or the squad itself, as with `deploy_palings_elite`, whose placement appears only in `entities`. A named target also isn't always where the unit goes next: in `game_0012`, the `SCMD_Move` on monk `50047` at 92.75 s names the pagoda at (-56, -100), but the monk keeps walking north to the relic and returns to the pagoda only with it, at 166.25 s.
- **`GE_PlayerAddResource`** also fires for a Byzantine building refund (inferred). On the tick after all 9 `GE_ConstructionComplete` in `game_0009`, it adds stone: 8 for a house, 18 for the mercenary house and 32 for a landmark. `game_0006` has the same three amounts, and the Macedonian `game_0007` and `game_0010` have no such events. `field_stone_buff_info_byz` fires on all 6 starting villagers at 1.25 s, which may be related (unconfirmed). It's also the only record of Chinese tax income. In `game_0011`, all 15 `official_drop_off_tax_target_chi` executions have a gold event on the same tick: 20 at 72.25 s, then 70 for the 14 after `upgrade_imperial_examinations_chi` at 189.375 s (the link to that tech is inferred). The 27 food events of 10 or 12 at 54.875 to 60.875 s and 105 s look like villager deposits (inferred). The change from 10 to 12 comes at 58.375 s, the tick an official starts supervising the nearby food building, which may be its bonus (unconfirmed). Zhu Xi's tax also pays food. In `game_0012`, all 24 `official_drop_off_tax_target_chi` executions have a gold event on the same tick, and 23 also have a food event at exactly 20% of it: 3.2 gold alone at 46.125 s, 2 gold and 0.4 food at 92.5 s, then 40 gold and 8 food for the other 22 from 115.75 s. The causes of the food and of the step to 40 are unconfirmed. Some of these drop off at the Prefecture rather than the town center. `game_0013` shows 40 isn't a fixed step: its 8 executions, all at the Prefecture, pay 40, 24, 10, 14, 26, 2, 4 and 4 gold, each with food at exactly 20%. 40 is the most in either run, which may be a carry limit (unconfirmed). It's also the only record of income from buildings, each on its own timer: `game_0024` gets 1.167 stone every 1 s from 26.375 s, 0.25 s after its ovoo completes (179 events), `game_0022` gets 6, 12, then 18 gold every 10 s from 25.5 s, just after its pit mine completes, and `game_0018` gets 1 gold every 6.25 s from 153.75 s. `game_0020` gets food and wood every 7.75 s from 43 s, just after its manor completes, with gold added at 89.5 s. Which building pays each is inferred.

- **`GE_EntityCommandIssued`** is the record of commands given to a building. In `game_0012`, its 90 events are 65 `CMD_Upgrade`, on the same ticks as the 65 `GE_UpgradeStart`, 13 `CMD_BuildSquad`, 7 `CMD_RallyPoint`, whose `target` is a position, entity or squad, and 5 `CMD_Ability`. It can name one building for a group order (inferred). In `game_0013`, the only `CMD_RallyPoint` for its stables names `1000005924` at 93.375 s, targeting (21.3, -86.4), yet all 18 yuan guards from 4 stables end up around it, within x 17.5 to 25 and z -82 to -91.5. That run also has no `GE_SquadCommandIssued` at all, with its 5 villagers moving on `PCMD_PlaceAndConstructEntities` alone.
- **`toggle_*` abilities** are the only record of a landmark's mode, since nothing in the state shows it. In `game_0012`, `toggle_jiangnan_spear` fires on the Prefecture on the `feudal_age` tick and `toggle_temple_of_the_sun_speed_chi_ha_01` on the Temple of the Sun on the `imperial_age` tick, neither with a command. The other 5 come 0.125 s after a `CMD_Ability`: range, damage and regen on the Temple at 121.125 to 124.5 s, and `toggle_jiangnan_zhuge` and `toggle_jiangnan_xbow` at 186 and 187.625 s. `game_0013` has the same two without a command at the age events, then `toggle_jiangnan_yuan` at 49.625 s and `toggle_jiangnan_spear` at 68.75 s, each 0.125 s after a `CMD_Ability`. All its yuan guards are trained after the switch back to spear, at the stables. What the modes do is unconfirmed. Other civs have them too: `toggle_guild_hall_resource_food_fre` at 55.375 s and `_gold_fre` at 65.625 s (`game_0019`), `toggle_trade_resource_wood_fre` on a trade cart at 152 s (`game_0018`) and `toggle_pit_mine_resource_gold_mal` at 13.125 s and `_stone_mal` at 31 s (`game_0023`).

### Most subscribed events never fire

Only 22 of the 181 `GE_*` globals have fired in `game_0003` to `game_0025`. The ones that never fired include events the game clearly had cause to send, so a missing event doesn't show that nothing happened:

| Never fired | What happened anyway |
|---|---|
| `GE_SquadSpawn`, `GE_EntitySpawn` | Every squad and building that appeared |
| `GE_EntityBlueprintChanged`, `GE_SquadReplaced` | Mongol buildings' `GE_ConstructionComplete` names a new blueprint on the same ID (`game_0024`) |
| `GE_SquadVeterancyRank`, `GE_ExperienceGranted` | Jeanne's level-ups and `jeanne_d_arc_experience_gain_fre_ha_01` (`game_0018`, `game_0019`) |
| `GE_BuildItemStart` | Every `GE_BuildItemComplete` |

The subscribed count doesn't vary by civ. It's 179 in all 23 runs, so these runs give no sign of a set of events loaded only for Jeanne or another civ, though only the count was compared, not the names. All 179 subscriptions succeed, so a global accepting a listener doesn't mean it delivers. Why these don't arrive is unconfirmed. These runs only used `Rule_AddGlobalEvent`.

`game_0026` is the first run that also registers every event with `Rule_AddPlayerEvent`, `Rule_AddSquadEvent` and `Rule_AddEntityEvent`, tagging each payload with `via`. Most registrations are refused: the log shows `via=player ok=25 of 181`, `via=squad ok=23` and `via=entity ok=18`. That run's log doesn't name the accepted events, so an event missing below may have been refused rather than silent.

| Event | `global` | `player` | `squad` | `entity` |
|---|---|---|---|---|
| `GE_AbilityExecuted` | 19 | | 16 | 19 |
| `GE_AbilityComplete` | 19 | | 17 | 19 |
| `GE_UpgradeComplete` | 4 | | 1 | 4 |
| `GE_SquadCommandIssued` | 6 | | 6 | |
| `GE_EntityCommandIssued` | 2 | | | 2 |
| `GE_PlayerCommandIssued` | 37 | 37 | | |
| `GE_PlayerAddResource` | 9 | 9 | | |
| `GE_Construction*` | 15 | 15 | | |
| `GE_UpgradeRemoved` | 1 | 1 | | |
| `GE_EntitySpawn` | | 12 | | |

- **New event:** `GE_EntitySpawn` is the only one seen in `game_0026`, and it only arrives through `player`. Its payload is just the entity ID. It fires for all 5 buildings placed, on their first tick, and for all 7 entities of the Jeanne rally squads at 68 s, the tick that has no `GE_BuildItemComplete`. The run trained no squads, so whether trained units fire it is untested.
- **New information:** a `squad` payload names the squad as `executer` and the member as `target`, as in `executer` `50035`, `target` `1000005861`. That's a direct join from entity to squad (see [Event IDs can't be currently joined to squads](#event-ids-cant-be-currently-joined-to-squads)).
- **No new instances:** every other scoped payload repeats a `global` one. Which scope gets it follows the event's `executer`, such as `GE_UpgradeRemoved` through `player` and `GE_UpgradeComplete` through `entity`.
- **Still nothing on levels:** Jeanne's 3 level-ups have no `GE_SquadVeterancyRank`, `GE_SquadReplaced` or `GE_ExperienceGranted` at any scope, though these may have been refused.

`game_0026` also has slow ticks unlike the runs before it. Across `game_0014` to `game_0025`, ticks over 0.15 s that don't follow an age event reach only 0.171 s. Here, 15 ticks take 0.484 to 0.602 s between 85.5 and 102.625 s, with no new items or events and no log lines near them. The tick before the 7 rally squads arrive at 68 s takes 0.507 s, which fits registering them, since 14 items times 181 attempts is 2,534 calls, most of which raise (inferred). Registration can't explain the 15, because nothing new appears then. Whether the listeners cause them is unconfirmed.

TODO: Which events does each scope accept? The recorder now logs the accepted names and the first error, which needs one more run. That also tells whether the level-up events were refused or just silent.

### Ability events can still dominate a run

The spam filter only drops an ability event identical to one from the previous tick, so anything repeating more slowly gets through. `wool_industries_lan` fires on each Lancaster villager once per second, staggered across ticks, so no two consecutive ticks match:

| Run | Ability events | All events | Ability share | Events' share of tick bytes |
|---|---|---|---|---|
| `game_0020` | 1,653 | 2,257 | 73% | 67% |
| `game_0021` | 1,237 | 1,380 | 90% | 71% |

`wool_industries_lan` is 803 of the `GE_AbilityExecuted` in `game_0020` and 612 in `game_0021`. `local_knowledge_healing_mal` does the same on 2 units in `game_0022` (96 events, once per second per unit).

### Event payloads need a lookup

Payloads hold raw values: blueprints as `PropertyBagGroupID` and enums as strings like `SquadCommandType(62)`. The names come from `data/globals/blueprints/` and `enums.json`.

### `CheatExploredAll` doesn't reveal everything

In the cheat runs, a burst of far-off items appears at once, up to 402 units from any owned unit. These are only deer, boar and trade posts (including `naval_trade_post_east`). Static resources and trees are never first seen more than 100 units away, so `Player_CanSee*` stays false for them under the cheat.

The 100-unit limit isn't general, though. `game_0011` runs the cheat at 130.125 s, revealing 13 deer, 2 boar and 2 trade posts as far as 314.5 units away, and no static item is first seen past 73.5 units after that. But before the cheat, when the Palace completes at 111 s, a stone deposit is first seen 107.6 units away and trees up to 117.4 (see [Tree discovery follows vision](#tree-discovery-follows-vision)). The revealed deer and boar then stay `vis: true` to the end, while 2 sheep and a wolf still go `vis: false` after the cheat, so it doesn't appear to cover those.

`game_0012` agrees: the cheat at 86.25 s reveals 13 deer, 2 boar and 2 trade posts up to 287.1 units from an owned item, and no later first sighting is past 45.7. It also shows the player can target what the state doesn't report. `CMD_RallyPoint` on the Shaolin Temple names relic `1000005251` at 89.375 s, 3.125 s after the cheat, but the relic isn't sighted until 118.875 s, with the monk 27.5 units away. Static items also lose sight: gold deposit `1000005244` and berry bushes `1000005258` and `1000005260`, all first seen after the cheat, go `vis: false`, the deposit three times.

`game_0006`, `game_0007`, `game_0008`, `game_0009`, `game_0010` and `game_0013` have no such burst: nothing is first seen more than 75 units from an owned unit (71.6 at most in `game_0007`, 58.3 in `game_0008`, 71.1 in `game_0009`, 70.5 in `game_0010`, 68.3 in `game_0013`). `game_0014` to `game_0017` don't use the cheat either. Use scouted runs, not cheat runs, to check fog and tree spotting.

Jeanne d'Arc is an exception to that. In `game_0018` and `game_0019`, both trade posts are first seen on tick 1, up to 384.9 and 344.4 units from an owned item, without the cheat. No other run in `game_0018` to `game_0025` sights a trade post, and the cheat in `game_0019` adds only 7 nodes at 86 s, up to 150.2 units away. Apart from those, nothing in these 8 runs is first seen past 74.7 units. That the trade posts come with the French civ is inferred.

`vis: false` has only been seen on world items. No squad has gone out of sight in any run, including the AI ally's in `game_0014`: its squads and buildings are visible from tick 1 and stay visible, far from the player's base.

### Wall-clock time can't be converted to game time by offset

The game clock can stop while the wall clock runs. In `game_0010`, the cause is the game being paused, and it stops twice, not once, for 55.25 s in all. The tick after 1.25 s took 45.835 s and the tick after 10.25 s took 9.849 s, and these match `GAME -- SimulationController::Pause 1` and `Pause 0` in `warnings.log` (10:38:29.375 to 10:39:15.089 and 10:39:23.875 to 10:39:33.640). `PauseMenuPage.xaml` loads just before each `Pause 1` and the settings pages about 1.2 s after, and a keybinding profile is saved during the first, so the player opened the menu (inferred). After that the offset stays constant. A third `Pause 1` at 10:41:50.180 follows the last tick at 10:41:50.129, as the run ends. So a recording can't show a pause directly, only as a gap in the tick files' modified times. Stops can also come mid-game: `game_0008` took 188.34 s of wall clock for 107.5 s of game time, including 24.95 s on the tick after 15.25 s and 47.95 s on the tick after 39.125 s, plus 2.62 s as late as 106.5 s. Not every run stops: `game_0009` took 93.09 s for 93.125 s, with no tick over 0.139 s. `game_0011` took 271.58 s for 270.375 s, and its one stop, 1.54 s on the tick after 268.375 s, matches `Pause 1` and `Pause 0` at 10:50:22.165 and 10:50:23.347, with `PauseMenuPage.xaml` loading just before. No other tick takes over 0.141 s. `game_0012` took 206.72 s for 206.75 s, with no tick over 0.147 s. Its only `Pause 1` is at 10:59:02.161, after the last tick at 10:59:02.046. `game_0013` took 117.97 s for 118 s, with no tick over 0.141 s, and its only `Pause 1` is at 11:02:19.056, after the last tick at 11:02:19.015. `game_0018` to `game_0025` are the same, with each run's only `Pause 1` just after its last tick, so their long ticks aren't pauses (see [The game clock stalls on some age-ups](#the-game-clock-stalls-on-some-age-ups)). The other runs' stops haven't been checked against the pause lines.

To place a log line in game time, find the tick file with the nearest modified time, or a matching event: `ResourcesCheatAllBasic` is logged at 10:40:03.742 and its `GE_PlayerAddResource` events are in the tick written at 10:40:03.746, at 40.5 s.

### Tree discovery follows vision

`game_0006`, `game_0007`, `game_0008`, `game_0009`, `game_0010` and `game_0013` are the reviewed runs without the cheat. Tree sightings in `game_0006` track what the player could see. It spotted 178 of the 648 trees:

| Game time | Trees | What was happening |
|---|---|---|
| 0–60 s | 117 | Starting vision, then the scout moving out, reaching (73.5, -86.5) by about 60 s and staying there |
| 60–135 s | 0 | Scout parked, no new vision |
| 135–194.875 s | 19 | New buildings going up |
| 194.875–198.875 s | 5 | `upgrade_house_vision_byz` at 194.875 s; sightings at 195.125 s |
| 198.875–202 s | 35 | `upgrade_scout_los_increase` at 198.875 s; sightings from 199 s with the scout still parked |
| 202 s onward | 2 | |

The first sightings came within 0.25 s of each vision tech, so `Player_CanSeeEntity` does respond to line of sight for trees, and sighting distance stayed at 73 units or less.

`game_0007` (68 trees) shows the same for a building: the Galata Tower gives no new sightings from its `GE_ConstructionStart` at 50.75 s, then 15 nodes on its `GE_ConstructionComplete` tick at 53.5 s and 6 trees within 66.9 units by 53.75 s. `game_0008` (33 trees) has its scout parked throughout and shows the other side: all 33 trees are sighted by 1.5 s, and its 3 buildings near the town center add none. `game_0009` (52 trees, scout parked) agrees: `upgrade_scout_los_increase` at 44.5 s gives 2 nodes at 44.625 s and 5 trees at 45.25 s, and `upgrade_house_vision_byz` at 77.125 s gives 3 nodes at 77.25 s, one of them a deer coming back into sight. `game_0010` (scout never moved) has 39 of its 40 `trees` entries by 1.5 s, and the last at 126.875 s, on the tick a new squad stops moving, 53 units from it.

A landmark can see much further. In `game_0011`, nothing new is sighted while the Palace is built from 106.375 s. It completes at 111 s, and that tick gives 10 nodes, then 108 of the run's 180 trees follow by 112 s, spread out by the one-second tree pass. Distances reach 117.4 units, with the Palace the nearest owned item, against 73.5 at most for any other sighting apart from the cheat's burst, which comes only at 130.125 s. That the Palace's own sight causes this is inferred. `game_0012` shows this isn't general to landmarks: none of its 6 gives such a burst, with no first sighting before the cheat past 55.1 units. The most is 13 trees within 50.2 units at 75 to 75.25 s, starting on the tick the White Deer Grotto completes. `game_0013` repeats that: the White Deer Grotto is the only one of its landmarks with sightings after it, 3 nodes on its complete tick at 23.75 s and 9 trees at 24.625 s, up to 68.3 units away. That's the furthest first sighting in the run.

This shows that sightings are real, not that none are missed. The positions of unseen trees aren't recorded, so a tree that should have been spotted and wasn't can't be detected from these files.

### Garrison

A garrisoned squad isn't reported as gone. It stays on the polled list with its HP and `vis` unchanged and never sends `null`. Its position snaps to the building's exact centre and jumps back out on exit, and that is the only sign in the state:

| Game time (`game_0003`) | Squad `50039` |
|---|---|
| 433.0 s | `villager_town_bell` starts; still walking |
| 434.125 s | (103.5, 73) to town center centre (96, 64) |
| 436.125 s | (96, 64) to (103.5, 69.5) |

The commands were `SCMD_Ability` and `CMD_Ability`; `SCMD_Load` and `CMD_Unload` never fired. This was one villager for about 2 s, so garrisoning military units in a keep is still untested.

`game_0011` shows the same with a different building and all 6 villagers: `town_center_town_bell` fires at 37.125 s and `villager_town_bell` on all 6 at 37.375 s, and they snap to the centre of the Village at (-48, 128), not the town center, at 37.75 to 38 s. `villager_return_to_work` fires at 39 s and they jump back out at 39.25 s, with no `null`.

### Events show what the state can't

`GE_*` events include players the local player can't see, which the recorder's fog filter now drops. `game_0015` never has its AI opponent in `squads` or `entities`, yet records it building and gaining resources:

| Event | Opponent events |
|---|---|
| `GE_PlayerAddResource` | 16 |
| `GE_DamageReceived` | 4 |
| `GE_PlayerBeingAttacked` | 4 |
| `GE_ConstructionStart` | 3 |
| `GE_ConstructionComplete` | 3 |
| `GE_BuildItemComplete` | 2 |
| `GE_ConstructionWorkerStart` | 1 |

The damage is all from the opponent's own entities, so none of this comes from contact with the player.

Commands are the exception, for AI players at least. In `game_0014`, the ally's squads send 7,342 position changes over 221 s, but all 140 `GE_PlayerCommandIssued`, 39 `GE_SquadCommandIssued` and 91 `GE_EntityCommandIssued` belong to the local player. `game_0015` is the same. So command events can't show what an AI is ordering. A human opponent is untested.

For the local player, these mechanics change little or nothing in `squads` and `entities`, so only events show them:

| Mechanic | Run | What the state shows | What shows it |
|---|---|---|---|
| Malian stealth | `game_0022`, `game_0023` | Nothing. `unit_gbeto_2_mal` sends no change for `activate_stealth_mal` at 123.5 s, and an own item is always `vis: true` - this would be impactful for playing against mali | `SCMD_Ability`, `GE_AbilityExecuted` |
| Synchronized Shot | `game_0020` | Nothing. No entity appears for the target, and the projectiles aren't polled | The same two with the target (43.4, 55.5), then 8 `GE_ProjectileFired` with targets around it |
| Hero level and path | `game_0018`, `game_0019` | `hp` only | `jeanne_d_arc_journey_of_a_hero_*` |
| Mongol packing | `game_0024` | `x` and `z` moving. `hp` and `bp` don't change | `pack_building_mon`, `unpack_building_*`, second `GE_Construction*` |
| Building income | `game_0018`, `game_0020`, `game_0022`, `game_0024` | Nothing, since ticks have no resources | `GE_PlayerAddResource`, `GE_TradeRouteCompleted` |
| Landmark and building modes | `game_0019`, `game_0023` | Nothing | `toggle_*` |

Whether these fire for an opponent is untested. Stealth against an opponent is untested too: it should appear as `vis: false`, if `Player_CanSeeSquad` respects it (unconfirmed).

### The game clock stalls on some age-ups

A stall here means a long gap between the modified times of two consecutive tick files, whose `gt` values are 0.125 s apart. The usual gap is at most 0.14 s, so the game clock falls behind the wall clock. The tick after an age-up can do this, with no `Pause` line in the log. Across `game_0014` to `game_0017`, the only 4 ticks over 0.15 s all directly follow a `GE_UpgradeComplete` for an age:

| Run | Age event | Next tick took |
|---|---|---|
| `game_0015` | `castle_age`, 37.625 s (Siri Fort) | 1.441 s |
| `game_0016` | `castle_age`, 24.5 s (Khiji Mosque) | 0.247 s |
| `game_0017` | `castle_age`, 17.375 s (Siri Fort) | 1.009 s |
| `game_0017` | `imperial_age`, 21.875 s (Madrasa-e Firoz) | 0.557 s |

The other 8 age events don't stall, including all 3 in `game_0014`.

In `game_0015`, tick 292 is written at 15:28:59.748 with `castle_age`, and the game logs `Age up started` 1 ms later. `Age up complete from dark_age` is logged at 15:29:01.166, and tick 293 is written at 15:29:01.189 with nothing in it. Ticks then return to the usual spacing, with one short gap of 0.045 s, so about 1.3 s is lost. Where that time goes is unconfirmed.

It isn't new, or specific to these civs. Across `game_0003` to `game_0025`, 19 of the 46 `castle_age` and `imperial_age` events are followed by a tick over 0.15 s, and none of the 23 `feudal_age` events are. 5 of them are in `game_0004` (1.24 and 1.395 s), `game_0005` (1.21 and 1.229 s) and `game_0008` (1.439 s), all before `sel`, `scr` and the new `view` fields were added, so those fields aren't the cause. Pause lines for those 3 older runs weren't checked.

What separates them is the time since the previous age event, which a `feudal_age` event doesn't have:

| Time since previous age event | Events | Stalled | Next tick took |
|---|---|---|---|
| 5 s or less | 18 | 18 | 0.376 to 1.456 s |
| 5.875 s or more | 28 | 1 | 0.247 s (`game_0016`) |

In 9 of the 10 stalls in `game_0018` to `game_0025`, the next tick is written 13 to 35 ms after the previous age's `Age up complete` line. So the new age-up seems to hold the game clock until the previous one's wait of about 5 s has finished (inferred). The exceptions don't fit that: in `game_0021`, `Age up complete` comes 0.113 s before the `castle_age` tick, which then takes 1.456 s, and in `game_0016` it comes 0.731 s before `Age up started`. Aging up twice in 5 s takes instant build, so these stalls probably come from the cheats and wouldn't appear in normal play (inferred). 3 smaller ticks in these runs don't follow an age event: 0.162 s after 136.25 s in `game_0018`, 0.171 s after 70.5 s in `game_0021` and 0.151 s after 8.625 s in `game_0022`.

These gaps don't measure frame rate. The frame rate drops noticed in play, which seemed worse with another player, aren't recorded anywhere here, and how they relate to these stalls is unknown. The player's impression is that the recorder causes them, possibly made worse by the cheats (unconfirmed). Testing that needs frame times measured outside the mod, with the mod on and off.

## Fixed

### Poll failed when a squad despawned

`poll_all` looped to `SGroup_Count`, which includes despawned squads, and read with `SGroup_GetSpawnedSquadAt`. It raised `Invalid Spawned SquadGroupObs index` on the tick after a squad went away, skipping that tick's state until the next one (ticks 201 and 1417 in `game_0003`, tick 220 in `game_0004`).

Replaced with `SGroup_CountSpawned`, here and in `init.json` and the SGroup payload helper. Runs since then have no errors, across the 4 `*_free_*` squads removed in `game_0005` and the kills in `game_0007` (34 `GE_SquadKilled`: 33 own squads self-killed on one tick and 1 wolf; the engine implements a self-kill as one unit killing another, so this exercises the same path as combat) and `game_0008` (6 own villagers self-killed, and 1 camel consumed with no kill event) and `game_0011` (10 own siege squads self-killed and 1 wolf). `game_0013` also has none, across 2 `*_free_*` squads and 4 cancelled buildings. `game_0018` to `game_0025` have none, across 20 `GE_SquadKilled` and the 0 HP delivery squads in `game_0020` and `game_0021`.

## Docs to correct

`docs/plans/todo.md` calls `[AOE4AI] recording to` the anchor from wall-clock logs to game time, which only holds until the first gap in the game clock.
