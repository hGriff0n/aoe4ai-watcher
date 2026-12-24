# Run report

Results of the probe runs, by command and the cell that was sent, and of the live sessions, by command and the call that was sent. "Seen" means the player watched it happen in the game; "check" means the probe's check logged `ok`, which means only that [what it reads](../drafts/localcommand.md#evidence) changed. What each result says about a function is in [localcommand.md](../drafts/localcommand.md).

## Run 1: 2026-11-23, HRE, Age II, no opponent

Log: `LogFiles/AoE4_11_23_10h-04m-18s/scarlog.2026-11-23.10-04-18.txt`.

| Command | Target | Changed something | Changed nothing | Evidence |
|---|---|---|---|---|
| queue | unit at a named building | `EntityBuildSquad` | | seen; food was spent. The check's 0.5 s window was too short |
| cancel | production | | `Entity/CMD_CancelProduction`, `Player/PCMD_CancelProduction` | seen; no refund |
| move | position | `SquadMovePos` | | check |
| move | squad | `SquadSquad/SCMD_Move` | | check |
| attackmove | position | `SquadPos/SCMD_AttackMove` | `SquadAttackMovePos/SCMD_AttackMove` | check |
| attack | position | `SquadPositionAttack` | | check, for one archer squad that went from idle to busy and one spearman squad that went from busy to idle. Whether either attacked is in [Attacking the ground](../drafts/localcommand.md#attacking-the-ground) |
| gather | resource entity | `SquadEntity/SCMD_Gather` | | check |
| garrison | building | `SquadEntity/SCMD_Load`, then `SquadEntityLoad/SCMD_Load` | | seen; both were sent. The check's 3 s window was too short |
| rally | position | `EntityPos/CMD_RallyPoint` | | seen. The rally check reads nothing |
| relic | pick up | `SquadEntityAbility@pickup_relic` | `SquadEntity/SCMD_PickUpSimItem` | check |
| delete | squad | `Squad/SCMD_Destroy` | | check |

Also found:

- The dev console blocks game input while open: `Misc_GetMouseOnTerrain` returned the origin and `Misc_GetMouseOverSquad`/`Misc_GetMouseOverEntity` returned nothing on every call. Every `mouse` key sent units to the map centre.
- The selection reads from the console (`Misc_GetSelectedSquads`/`Misc_GetSelectedEntities`).
- Control group keys `cg1`-`cg6` matched hotkeys 1-6.
- `buy`/`sell` were sent as `PlayerAbility` and raised an error; [run 2](#run-2-2026-11-24-japanese-monitor-only) shows why.
- Not run, for lack of setup: `trade` (no trade cart), attacks on enemy targets (no opponent), relic deposit (needs Castle Age buildings).
- Blueprint keys that didn't resolve for HRE: `wheelbarrow`, `palisade` (the name is `building_defense_palisade_hre`), `trader` (`unit_trade_cart_hre`).

## Run 2: 2026-11-24, Japanese, monitor only

Log: `LogFiles/AoE4_11_24_10h-27m-21s/scarlog.2026-11-24.10-27-21.txt`. `CmdProbe_Monitor()` on, every order given through the UI. Enum numbers are named from the dump's `enums`. The event payload names the command, its actor and its target, but not the blueprint or any `cmdparam`, so this run confirms command types and target kinds, not full arguments.

| UI action | Event command | Actor → target | Matching call |
|---|---|---|---|
| move | `SCMD_Move` (62) | squad → position | `SquadPos/SCMD_Move` |
| attack-move | `SCMD_AttackMove` (71) | squad → position | `SquadPos/SCMD_AttackMove` |
| stop | `SCMD_Stop` (63) | squad, no target | `Squad/SCMD_Stop` |
| hold position | `SCMD_HoldPosition` (109) | squad, no target | `Squad/SCMD_HoldPosition` |
| patrol | `SCMD_AddPatrolPoint` (116), one per click, with no `SCMD_Patrol` | squad → position | `SquadPos/SCMD_AddPatrolPoint` |
| garrison | `SCMD_Load` (73) | squad → own town center | `SquadEntity/SCMD_Load` |
| gather sheep | `SCMD_Gather` (105) | villager → **squad** (`gaia_herdable_sheep_brown`) | `SquadSquad/SCMD_Gather` |
| trade | `SCMD_Trade` (108) | trade cart → `building_trade_post_east`, which is neutral | `SquadEntity/SCMD_Trade` |
| relic pick-up | `SCMD_Ability` (72) → `pickup_relic` | monk → relic entity | `SquadEntityAbility@pickup_relic` |
| relic drop | `SCMD_Ability` → `monk_statetree_drop_relic` | monk → position | `SquadPosAbility` |
| sacred object deposit (Japanese) | `SCMD_Ability` → `monk_shinto_deposit_sacred_object_jpn` | monk → mining camp | `SquadEntityAbility` |
| formation line, wedge, spread | `SCMD_Ability` → `core_formation_line`/`_wedge`/`_spread` | squad, no target | `SquadAbility` |
| delete (probably) | `SCMD_Ability` → `core_unit_death` | squad, no target | `SquadAbility` |
| train unit | `CMD_BuildSquad` (3) | building | `EntityBuildSquad` |
| research | `CMD_Upgrade` (16) | building | `EntityUpgrade` |
| cancel production | `CMD_CancelProduction` (5). The queue index, if any, isn't in the payload | town center | `Entity/CMD_CancelProduction` |
| rally | `CMD_RallyPoint` (12) | building → position | `EntityPos/CMD_RallyPoint` |
| buy, sell | `CMD_Ability` (14) → `core_market_buy_food`, `core_market_buy_wood`, `core_market_sell_food` | **market entity**, self | `EntityAbility@core_market_<buy\|sell>_<res>`, sent from the market |
| build | `PCMD_PlaceAndConstructEntities` (123), with no squads or blueprint in the payload | player | none: no `LocalCommand_*` has this name except the `Planned` variant |

Also found:

- Every squad order from the UI comes between `PCMD_FormationSquadGroupCreateBegin` (146) and `PCMD_FormationSquadGroupCreateEnd` (148), which match `LocalCommand_BeginSendingSquadCommandsAsFormation`/`LocalCommand_EndSendingSquadCommandsAsFormation`.
- No stance events: the player can't set a combat stance in AoE4.
- Some events come from the game, not the player: landmark spawner abilities, `samurai_shield_jpn`, the ram's `melee_vulnerability_ram`, and sheep following a scout (`SCMD_Ability` from a `gaia_herdable_sheep`).

## Run 3: 2026-11-24, Byzantine (Macedonian) and English, Age III

Log: `LogFiles/AoE4_11_24_11h-55m-58s/scarlog.2026-11-24.11-55-58.txt`. The sequence, steps 1-3 as Byzantine, then steps 1-25 as English. Result lines carry `args=`, the calls exactly as sent.

| Step | Command | Cell | Result | Evidence |
|---|---|---|---|---|
| 1 | queue villager | `EntityBuildSquad` | changed | check (`0->1`, 2 s window) |
| 2 | cancel | `Entity/CMD_CancelProduction`, `EntityExt/CMD_CancelProduction` with 0 and 1, `Player/PCMD_CancelProduction` | no change | check (`1->1`) and seen: the villager came out. All four went to the one producing town center |
| 3 | queue spearman | `EntityBuildSquad` | no change | Byzantine: tried 15 producers, none queued it and no food was spent; whether a barracks was among them is unknown. English: went to the selected town center |
| 4 | queue tech | `EntityUpgrade`, `PlayerUpgrade` | no change | went to the selected building, which already had something queued |
| 5 | build house | `PlayerSquadConstructBuilding` | changed | check (`30->31`) |
| 7 | build palisade | `PlayerSquadConstructFence`, `PlayerSquadConstructSlottedSpline` | no change | check. The key resolved to the generic `building_defense_palisade`, not the civ's variant |
| 8 | gather food | `SquadEntity/SCMD_Gather` | changed | check |
| 9, 10 | gather gold, gather sheep | `SquadEntity/SCMD_Gather`, `SquadSquad/SCMD_Gather` | no change | the villager was already busy before each order |
| 11 | repair | `SquadEntityAbility@villager_repair` | no change | as above. `SquadEntity/SCMD_DefaultAction` was also sent, 3 s later |
| 12, 13 | formation wedge, line | `SquadAbility@core_formation_*` | no change | the check doesn't read formation |
| 14, 16 | move | `SquadMovePos` | changed | check |
| 15, 17 | hold, stop | `Squad/SCMD_HoldPosition`, `Squad/SCMD_Stop` | no change | the squad was idle before and after each order |
| 19 | patrol | `SquadPos/SCMD_AddPatrolPoint` | changed | check: one call patrols between the squad and the point |
| 20 | garrison | `SquadEntity/SCMD_Load` | no change | `SquadEntityLoad/SCMD_Load` was also sent; the spawned count didn't change within 10 s |
| 21 | ungarrison | `Entity/CMD_Unload` | no change | `EntityPos/CMD_UnloadSquads` was also sent, to the origin |
| 22 | rally to a squad | `EntitySquad/CMD_RallyPoint` | no change | the rally check reads nothing |
| 23 | buy | | not sent | no market yet (`bad_arg who=market`) |
| 24 | sell wood | `EntityAbility@core_market_sell_wood` | no change | the resources were the same before the call and 1 s after it |
| 25 | trade | | not sent | no trade cart (`bad_arg who=trade_cart`) |

Also found:

- The player reported that apart from cancel and the spearman most steps eventually worked, without going step by step.
- The selection still overrode `queue` twice despite the setup text.
- `town_center` matched up to 4 own entities as English in Age III, so instance keys that name a building can pick up more than the building meant.

## Live session 1: 2026-12-24, HRE, Age I to II, no opponent

Game `game_0085`, recording `2026-12-24/00-52-44`. Commands were sent with [`inject.py`](../code/inject.py) for seat 1 (player 1003), and the user watched each one and gave the verdict. Ticks are the tick each script was sent on. "Recording" means the evidence is in the recording rather than seen.

These already had a confirmed translation and worked again: `Move` (a prelate to gold, 594; the scout), `Gather` (idle villagers to a tree, 2441; gold), `Train` (a villager at the town center, `unit_spearman_1_hre` at a barracks, `unit_trade_cart_hre` at a market, `unit_mangonel_3_hre` at a siege workshop on 18073, `unit_monk_1_hre` at the Regnitz Cathedral on 14167, and several buildings in one script), `Rally` to a point (2441) and `PickUpRelic` (14167).

| Command | Call and target | Tick | Result | Evidence |
|---|---|---|---|---|
| `Build` | `PlayerSquadConstructBuilding`, `building("mining_camp")`, one villager, (31, -156) | 2441 | nothing; the builder never moved | seen. The short name resolved to another blueprint |
| | same, `building_econ_mining_camp_control_hre`, same site | 3549 | nothing; the builder never moved | seen |
| | same, at a site the user marked by standing a villager on it | 4900 | built | seen |
| `GatherSquad` | `SquadSquad/SCMD_Gather`, villagers busy on wood, onto a herded sheep | 3549 | they went to the sheep and gathered it | seen |
| `RallyToEntity` | `EntityEntity/CMD_RallyPoint`, town center onto a gold node | 4900 | the flag went on the gold, and villagers queued afterwards went to gather it | seen |
| | same, Regnitz Cathedral onto a holy site | 14167 | the prelate trained there went to the site and captured it | seen. The recording shows no change on the site and no event for the capture |
| | same, market onto a trade post | 18073 | the trader trained there went to the post and traded | seen |
| `BuildTogether` | `PlayerSquadConstructBuilding`, 3 villagers, `building_unit_infantry_control_hre` | 6134 | built | seen |
| | same, 3 villagers, `building_landmark_age1_palantine_chapel_hre` | 7380 | built; the player reached age 2 | seen |
| | same, 6 villagers, `building_landmark_age2_bamberg_cathedral_hre`, a guessed site (-18, -104) | 11154 | nothing | recording: no foundation by 11210 |
| | same, at a site the user marked | 12589 | built | seen |
| `Stop` | `Squad/SCMD_Stop`, the scout about 1 s into a `Move` sent on 6692 | 6707 | it stopped partway | seen |
| `ForceDropOff` | `SquadAbility@force_dropoff`, villagers mining next to a camp, with a queued `Gather` after it | 8517 | no visible effect, and the queued gather didn't visibly happen | recording: `GE_AbilityExecuted` on 8518 |
| | same, villagers the user had stopped 10 m from the camp | 9706 | no drop-off | recording: `GE_AbilityExecuted` on 9707, on each villager, targeting itself |
| | same, villagers mining | about 12640 | the user couldn't tell | recording: `GE_AbilityExecuted` on 12640 |
| `Research` | `EntityUpgrade`, `upgrade_unit_spearman_2` at a barracks | 9706 | queued | recording: `GE_UpgradeStart` on the same tick |
| `DropOff` | `SquadEntity/SCMD_Gather` onto a mining camp | 10268, 11144 | the villagers walked to the camp and dropped off, then stood idle | seen |
| `DepositRelic` | `SquadEntityAbility@monk_statetree_deposit_relic`, queued after the pickup | 14167 | no deposit | seen; resent below |
| | same, not queued, into the Regnitz Cathedral | 16478 | deposited | recording: the deposit on 16514 |
| `Garrison` | `SquadEntity/SCMD_Load` alone, queued after that deposit in the same script, into the Aachen Chapel | 16478 | the prelate went in | seen |
| `UseAbility` | `SquadAbility@monk_conversion`, a prelate not carrying a relic | 15268 | nothing | recording: no `GE_AbilityExecuted` by 15333 |
| | same, a prelate carrying a relic | 15741 | it fired and went on cooldown, with no conversion visual or sound. No enemy was near | recording: `GE_AbilityExecuted` on 15742 |
| `BuildingAbility` | `EntityAbility@core_market_buy_wood`, three calls in one script | 17089 | one trade | recording: +100 wood for 130 gold |
| | same, one call per script | 17178, 17206 | one trade each | recording: +100 wood for 134, then 138 gold |
| | `EntityAbility@core_convert_to_palisade_gate`, an unfinished palisade segment | 19278 | it became `building_defense_palisade_gate_hre` | seen |
| `Wall` | `PlayerSquadConstructFence`, `building("building_defense_palisade")`, which resolved to `building_defense_palisade_hre` | 19199 | 5 segments and 2 bastions, with no gap; the gate opens | seen |
| `AttackGroundAtCursor` | `Misc_GetMouseOnTerrain()`, then `SquadPositionAttack` | 19889 | not sent: the mouse read gave the map origin | the script's own guard error |
| `AttackGround` | `SquadPositionAttack`, a mangonel 13 m from the point | 20492 | the mangonel walked to the point and didn't fire | seen |
| | `SquadPos/SCMD_Attack` | 21610 | the mangonel fired at the point | seen |
| `Surrender` | `Player/PCMD_Surrender` | 22353 | the surrender showed in the game's chat; the game went on | seen |
| `Ungarrison` | `Entity/CMD_Unload`, the Aachen Chapel holding the prelate | 23292 | nothing | recording: still garrisoned about 6 s later |
| | `EntityPos/CMD_UnloadSquads`, toward a point | 23455 | the prelate came out to the point | seen |

Also found:

- Script orders fire no `GE_*CommandIssued`; only the player's own orders appear. The player's rally onto a resource (3343) is `GE_EntityCommandIssued` type 12 with an entity target. The script's rallies show in `rally` as a position only (14167, 18073), and the one on 4900 not at all.
- The player's own ground attack (21377) is `GE_SquadCommandIssued` with `SquadCommandType(67)`, `SCMD_Attack`, and a position target. The player's own drop-off (12063) is `SquadCommandType(72)` on each villager, targeting itself, followed by `force_dropoff`.
- A bad build site, and a blueprint name that resolves to the wrong building, are turned down without an error. Straggler trees don't block a site; forest trees do. A builder standing exactly on the site gives `Build` a degenerate facing, so sites were offset a few metres from the marking villager.
- HRE villagers inspired by a prelate carry 14, so a drop-off next to the camp is hard to see.
- `Misc_GetMouseOnTerrain` gives the map origin from a command script too, as it does in the recording and the console.
- The game's log didn't name the local player, so every command needed `--seat 1`, and `status` warned that seat 1 isn't the local player's (None). Commands still worked for the seat.
