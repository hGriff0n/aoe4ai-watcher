# Run report

Results of the probe runs, by command and the cell that was sent, and of the live sessions, by command and the call that was sent. "Seen" means the player watched it happen in the game; "check" means the probe's check logged `ok`, which means only that [what it reads](../drafts/localcommand.md#evidence) changed. What each result says about a function is in [localcommand.md](../drafts/localcommand.md). `order` in the live sessions up to 14 is the field that is now [`activity`](../../../codemap/gamemod/aoe4ai2/orders.md#activity).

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

- Script orders fire no `GE_*CommandIssued`; only the player's own orders appear. The player's rally onto a resource (3343) is `GE_EntityCommandIssued` type 12 with an entity target. The script's rallies show in `rally` as a position only (14167, 18073), and the one on 4900 not at all. From reading the recorder's `_Rally`, a rally the player set earlier by hand keeps being reported over a later script one, which may be why (inferred).
- The player's own ground attack (21377) is `GE_SquadCommandIssued` with `SquadCommandType(67)`, `SCMD_Attack`, and a position target. The player's own drop-off (12063) is `SquadCommandType(72)` on each villager, targeting itself, followed by `force_dropoff`.
- A bad build site, and a blueprint name that resolves to the wrong building, are turned down without an error. Straggler trees don't block a site; forest trees do. A builder standing exactly on the site gives `Build` a degenerate facing, so sites were offset a few metres from the marking villager.
- HRE villagers inspired by a prelate carry 14, so a drop-off next to the camp is hard to see.
- `Misc_GetMouseOnTerrain` gives the map origin from a command script too, as it does in the recording and the console.
- The game's log didn't name the local player, so every command needed `--seat 1`, and `status` warned that seat 1 isn't the local player's (None). Commands still worked for the seat.

## Live session 2: 2026-12-24, French, Age I to III, no opponent

Game `game_0086`, recording `2026-12-24/14-47-57`, seat 1 (player 1001). Sent and dated as in [live session 1](#live-session-1-2026-12-24-hre-age-i-to-ii-no-opponent). "Seen" means the user confirmed it on screen; "recording" means only the recording shows it. The calls that failed are in [failed_translations.md](failed_translations.md) with their full text.

**Economy**

| Command | Call and target | Tick | Result | Evidence |
|---|---|---|---|---|
| `Move`, then `Stop` | `SquadMovePos`, then `Squad/SCMD_Stop`, on own sheep walking past the town center, not following a scout | 310, 335 | four sheep moved closer; the fifth stopped by the town center | seen |
| `GatherSquad` | `SquadSquad/SCMD_Gather`, a villager onto a sheep's carcass | 3812 | its `gather_target` was the carcass on the next tick | recording |
| `DropOffHerd` | `SquadEntityAbility@scout_drop_off_herd_at_entity`, a scout with 4 sheep, later 5, onto the town center | 3184, 6410 | the scout led them there and they stayed | seen. `GE_AbilityExecuted` fired near the town center (3218, 6473), not when it was ordered |
| | same, a scout with one sheep | seven sends, 3287 to 3639 | the ability never fired. The sheep stood about 20 m short of the town center until it came in with the later five | recording |
| `AttackAnimal` | `SquadEntity/SCMD_Attack`, onto a boar's entity | 6155 | not sent: `EGroup_Add` raised an error, since the boar is a squad | the error |
| | `SquadSquad/SCMD_Attack`, 5 villagers onto the squad from `Entity_GetSquad(boar)` | 6520, 6585 | the boar was hurt by 6634 and dead by 6780; one villager died | seen. The user also moved two of the villagers during the fight, and sent one to gather the boar on 6679. The four left were gathering the carcass by 6781 |
| `BuildingAbility` | `EntityAbility@core_market_sell_food` and `@core_market_buy_stone`, in one script | 7979 | both went through: -100 food, +100 stone, -100 gold net | recording |
| `Gather` | `SquadEntity/SCMD_Gather`, 8 villagers each onto its own farm, one call per villager in one script | 12072 | each farmed its own | recording |
| `ForceDropOff` | `SquadAbility@force_dropoff`, miners | 13987 | `GE_AbilityExecuted`, no early trip | recording |
| | `SquadSquadAbility@force_dropoff`, one miner with itself as the target | 14614 | an early trip with 4 gold, then back to mining | recording |

**Production**

| Command | Call and target | Tick | Result | Evidence |
|---|---|---|---|---|
| `RallyToSquad` | `EntitySquad/CMD_RallyPoint`, town center onto a sheep's carcass, then onto the next sheep's | 1307 and later | new villagers gathered it | seen |
| | same, a monastery onto a hurt villager | 8254 | the new monk walked to it | recording |
| | same, a barracks onto a ram | 9367 | the new spearman walked to the ram and didn't get in. The user had set the same rally by hand on 8473 and 8487, so the walk may come from either | recording |
| `RallyToEntity` | `EntityEntity/CMD_RallyPoint`, town center onto straggler trees, one per new villager | 1421 to 2684 | they gathered | recording |
| `Train` | `EntityBuildSquad`, villagers at one town center, sent as food allowed | 1421 to 2684 | 10 came out, one every 140 ticks from 1561 to 2821, with no gap | recording |
| `CancelProduction` | `PlayerEntity/PCMD_CancelProduction`; `EntityExt/CMD_CancelProduction` with 0, `queued` `true`; `Entity/CMD_CancelProduction` | 4690 to 4725 | no refund; the spearman came out | recording |
| | `EntityExt/CMD_CancelProduction` with 1 to 8, a barracks with 4 spearmen queued | 6047 | all 4 refunded | seen |
| | same with 7, then 6: the barracks' seventh and sixth orders ever | 6907, 6919 | one refunded each time | seen |
| | same with 2, a blacksmith's second order ever, `upgrade_melee_armor_i` | 14406, 14419 | `GE_UpgradeCancelled` with no `GE_UpgradeComplete`; the cost came back | recording |
| `Research` | `EntityUpgrade`, `upgrade_siege_engineers` at a blacksmith | 8013 | complete on 8253 | recording |
| `BuildingAbility` | `EntityAbility@toggle_guild_hall_resource_stone_fre` | 11627 | `guild_hall_resource_type_fre` went from 0 to 3, and the 2160 food in the bank was paid out | recording |
| | `EntityAbility@guild_hall_collect_resources_fre` | 12633 | the bank went from 90 to 0; +90 stone | recording |

**Building**

| Command | Call and target | Tick | Result | Evidence |
|---|---|---|---|---|
| `Build`, then `Gather` | `PlayerSquadConstructBuilding`, then `SquadEntity/SCMD_Gather` with `queued` `true`: 2 villagers on a mining camp, 1 on a house | 543 | both built, and the villagers went back to gold | seen |
| `Build` twice | a barracks, then a house with `queued` `true`, one villager | 3362 | both foundations at once, built in order | seen |
| `Build` | the landmark `building_landmark_age1_casernes_centrales_fre` | 3161 | built; age 2 on 4403 | seen |
| | a blacksmith and a market by a gold deposit, one villager each, `Gather` queued after | 6277 to 6630 | several sites were turned down; both were built at others, and the villagers went back to gold | recording |
| `JoinBuild` | `SquadEntity/SCMD_BuildStructure`, onto a foundation | 3380, 4344 | 3 more builders joined; later it finished a landmark that was 99% done | seen |
| `CancelFoundation` | `Entity/CMD_CancelConstruction`, a landmark about 1 s after building began | 6296 | the foundation was gone, and no resources were lost | seen. None had been charged: see below |
| `BuildTogether`, `Build`, `JoinBuild` | a mill, then 8 farms around it, 8 m apart, `queued` `true`, one villager; then 8 villagers onto the mill | 9366 to 9395 | all 9 placed. When the mill was done the villagers spread over the farms by themselves and farmed | seen. The user expects this, and thinks one villager per farm would be better still |
| `Wall` | `PlayerSquadConstructFence`, `building_defense_palisade_fre`, (207, 0) to (124, 0), with the map edge at 208 | 11709 | nothing | recording |
| | same, from (204, 0) | 11735 | 16 pieces over 80 m, with no gap | seen |
| `Build` a ram | `PlayerSquadConstructBuilding`, a spearman, the entity blueprint `unit_ram_3_fre` | 8331 | a ram foundation, squad 50050. The spearman was building it when the user cancelled it (8378) to place another nearer the barracks | seen |
| `DeleteBuilding` | `Entity/CMD_Destroy`, a finished barracks | 11617 | gone within 1 s | seen |

**Units**

| Command | Call and target | Tick | Result | Evidence |
|---|---|---|---|---|
| `Move` | `SquadMovePos`, 87 moves of a scout, nearly all to ground out of sight | 2830 to 6384 | it covered the map. Most moves were replaced by the next one once the point was in sight, about 30 m short | recording, which doesn't mark fog |
| `HoldPosition` | `Squad/SCMD_HoldPosition`, an idle spearman | 6152, 6517, 6697 | not holding | seen; `Squad_IsHoldingPosition` false |
| | `SquadExt/SCMD_HoldPosition` with 1, the same spearman | 6821 | holding | seen; `Squad_IsHoldingPosition` true |
| `UseAbility` | `SquadAbility@core_formation_spread`, 3 spearmen | 11615 | they spread out | seen |
| | same, `_line`, `_wedge` and `_spread` | 13972 to 14040 | their positions changed each time | recording |
| heal | none: the monk rallied to a hurt villager | arrived about 8860 | it healed two villagers (35 to 50 and 5 to 50 hp) and a spearman (50 to 80), one at a time, with no order | recording: `monk_heal_target` from 8899 |
| `GarrisonSquad` | `SquadSquad/SCMD_Load`, 2 spearmen into a ram | 9369 | both got in | seen. The recording shows no `garrison` for a unit inside a ram |
| `UngarrisonSquad` | `SquadPos/SCMD_UnloadSquads`, the ram, toward a point | 9561 | both came out | seen |
| `Garrison`, `Ungarrison`, `Gather` | 8 villagers into the town center, out, and each back to its farm | 13970 to 14095 | worked | recording |
| `SeekShelter` | `SquadAbility@villager_town_bell`, 8 farmers | 14753 | `GE_AbilityExecuted` on all 8; nobody went in | recording |
| | `SquadSquadAbility@villager_town_bell`, the 8 as their own target | 15066 | all 8 went into the town center | recording |
| | same, after the user built an outpost nearby | 16154 | 5 went into the outpost and 3 into the town center, from one order | recording, as the user predicted |
| `ReturnToWork` | `SquadSquadAbility@villager_return_to_work`, the 8 as their own target | 15173 | all 8 came out and went back to their own farms | recording |
| `Surrender` | `PlayerExt/PCMD_Surrender` with 1 | 17526 | `Player_IsSurrendered` went from false to true; the game went on | recording |
| | `Surrender_OnSurrenderMatchRequested()` | 17686 | the game was over 2 ticks later, as a loss | recording. The game's log has `Core_WinnerlessGameOver() - Human players have quit the game without a clear resolution` and `Core_DelayedGameOver` reason 12 |

Also found:

- **Buildings placed by script cost nothing.** The recording shows no resources taken for any foundation the script placed: buildings, landmarks, farms, the ram and the wall. The player's own were charged on the tick they were placed: 1200 food and 600 gold for the Guild Hall (7131), 200 wood for the ram (8453), 100 wood for the outpost (15186). The recording of live session 1 shows the same split. Units and research sent by script are charged. [Live session 4](#live-session-4-2026-12-25-ottoman-age-i-to-ii-against-an-easy-ai) tried two placement calls that do charge.
- The game moves a site onto its own grid: a blacksmith ordered at (166, 118) was placed at (164, 116).

## Live session 3: 2026-12-24, Templar, Age I, no opponent

Game `game_0087`, recording `2026-12-24/15-27-12`, seat 1 (player 1004), with 100000 of each resource. A short game to check that a tech age-up starts.

| Command | Call and target | Tick | Result | Evidence |
|---|---|---|---|---|
| `Research` | `EntityUpgrade`, `upgrade_age_dark_com_1_tem` (Knights Hospitaller) at the town center, `false, false` | 223 | started; -400 food, -200 gold | recording: `GE_UpgradeStart` on the same tick |

The user ended the game at about tick 532, before the age-up finished, so nobody saw the player reach age 2.

## Live session 4: 2026-12-25, Ottoman, Age I to II, against an Easy AI

Game `game_0088`, recording `2026-12-25/11-56-10`, seat 1 (player 1000), with 100000 of each resource. The opponent was "2 A.I. Easy", Byzantine, seat 2 (player 1003). Sent and dated as in [live session 1](#live-session-1-2026-12-24-hre-age-i-to-ii-no-opponent), and "seen" and "recording" mean what they do in [live session 2](#live-session-2-2026-12-24-french-age-i-to-iii-no-opponent). Commands marked "as seat 2" gave orders to the Byzantine units from seat 1's client.

The Watcher ran without `--observer-mode`, so an agent that could send was on each seat. Neither sent anything: their `commands.jsonl` files are empty. An agent seat's [built-in AI is switched off](../../../interface.md#launch), and in the recording the Byzantine scout walks on its own until tick 31, while the villagers never move and no resources come in. The scout was probably on an order from before `Start` (inferred). The AI gave no orders for the rest of the game, and commands sent as that player still worked (the "as seat 2" rows below).

**Building**

| Command | Call and target | Tick | Result | Evidence |
|---|---|---|---|---|
| `PlaceBuilding` | `PlayerPlaceAndConstructEntitiesPlanned`, `building_house_ott`, (8, -150), `payOnApply` `true` | 1852 | a foundation at (8, -152) on the same tick, not charged yet | seen; `GE_ConstructionStart` |
| `JoinBuild` | `SquadEntity/SCMD_BuildStructure`, 6 villagers onto it, the nearest 21.3 m from its middle | 1926 | -50 wood on 1949, with the nearest villager 8.9 m away. `hp` first rose on 1963, and the house was done on 2012 | seen, the late charge too; ticks from the recording |
| `PlaceWall` | `PlayerPlaceAndConstructFencePlanned`, `building_defense_palisade_ott`, (50, -160) to (50, -144), `payOnApply` `true` | 3711 | 3 segments and 2 bastions, not charged yet. The 5 selected villagers didn't move | seen |
| `JoinBuild` | same as above, one villager per piece | 3786 | -7 wood on each of 3790, 3791 and 3792, with the nearest villagers about 7 to 9 m away. `hp` first rose on 3804, and all 5 pieces were done by 3883 | seen; ticks from the recording. Three charges fit one per segment, with the bastions free (inferred) |
| `PlaceBuilding` | as the house, `building_econ_market_ott`, (34, -110), `payOnApply` `false` | 7655 | a foundation at (32, -112) | recording |
| `JoinBuild` | same as above, 5 villagers | 7668 | done on 7771. Never charged: wood stayed at 99391 | recording |
| none, since removed | `PlayerPosExt/PCMD_PlaceAndConstructEntities`, (36, -132), the house blueprint's `PropertyBagGroupID` as `cmdparam`, 5 villagers selected | 9386 | nothing by 9426: no foundation, charge, movement, error or `GE_PlayerCommandIssued` | recording |
| `RepairSquad` | `SquadSquadAbility@villager_repair`, a villager onto the player's ram | 5493 | `hp` from 384 to 410, rising from 5513 and full on 5553. 6 wood went meanwhile, one every 9 ticks, probably the cost (inferred) | seen; numbers from the recording |
| `RepairBuilding` | `SquadEntityAbility@villager_repair`, the same villager onto the player's house | 5555 | `hp` from 730 to 750, rising from 5585 and full on 5591. 2 wood went, probably the cost (inferred) | seen; numbers from the recording |

**Units**

| Command | Call and target | Tick | Result | Evidence |
|---|---|---|---|---|
| `Move`, as seat 2 | `SquadMovePos`, the Byzantine scout to the holy site at (-14, 6) | 3085 | it got there | seen |
| `AttackSquad`, as seat 2 | `SquadSquad/SCMD_Attack`, the same scout onto the player's ram | 5035 | the ram's `hp` fell from 410 to 397 by 5072 | seen; numbers from the recording |
| `AttackBuilding`, as seat 2 | `SquadEntity/SCMD_Attack`, the same scout onto the player's house | 5090 | the house's `hp` fell from 750 to 740 by 5121. A `Move` home followed on 5139 | seen; numbers from the recording |
| `AttackMove` | `SquadPos/SCMD_AttackMove`, a spearman to the gold at (78, 174), behind the enemy town center | 6421 | worked as the user expected. On the way it fought the Byzantine scout: the spearman's `hp` was falling by 6500 and the scout's from 6522, and the scout was killed on 6585. The spearman was killed on 6660, short of the gold; what killed it wasn't checked | seen; the fight from the recording |

**Player**

| Command | Call and target | Tick | Result | Evidence |
|---|---|---|---|---|
| `ChooseCivUpgrade` | `PlayerUpgrade`, `upgrade_timariots_ott`, the vizier point "Akinji System", `false, false` | 11007 | `GE_UpgradeStart`, `GE_UpgradeComplete` and `GE_UpgradeCancelled` on that tick, and the `command` resource went from 1 to 0. The free Akinji came out on 11009 | seen; ticks from the recording |

Also found:

- **A player's own placement is charged at once and sends the selected villagers**, the user says. The recording agrees on the charge: on 2315, 2427 and 2522 resources fell on the tick `PCMD_PlaceAndConstructEntities` (123) fired, 6 events each.
- The player cancelled the foundation of 2315 on 2410 (`EntityCommandType(56)`), and its 105 wood came back on that tick.
- A vizier point's blueprint name can differ from its name in the game. `Loc_ToAnsi` on `BP_GetUpgradeUIInfo(bp).screenName` (10931) gave:

| Blueprint | Name in the game |
|---|---|
| `upgrade_timariots_ott` | Akinji System |
| `upgrade_imperial_garrison_bolts_ott` | Extensive Fortifications |
| `upgrade_imperial_great_bombard_ott` | Great Bombard |
| `upgrade_imperial_pax_ottomana_ott` | Pax Ottomana |
| `upgrade_anatolian_hills_ott` | Anatolian Hills |

The recording ends on tick 11583, when the user ended the game.

## Live session 5: 2026-12-26, English, Age I, no opponent

Game `game_0089`, recording `2026-12-26/10-33-19`, seat 1 (player 1001), starting with 200 food, 200 wood and 100 gold. A session to find a placement that charges. The house is `building_house_control_eng` (50 wood) and the barracks `building_unit_infantry_control_eng` (150 wood). Sent and dated as in [live session 1](#live-session-1-2026-12-24-hre-age-i-to-ii-no-opponent), and "seen" and "recording" mean what they do in [live session 2](#live-session-2-2026-12-24-french-age-i-to-iii-no-opponent).

The numbers here and in session 6 were read from the Watcher's recordings during the games. Those recordings no longer exist, so they can't be rechecked. "Error text" is what a script reported through the mod's errors files, still in the game folder.

**The late charge of `PlayerPlaceAndConstructEntitiesPlanned`**, with `payOnApply` `true`

| Test | Tick | Result | Evidence |
|---|---|---|---|
| A house, `JoinBuild` by 3 villagers, then `CancelFoundation` | 618, 623, 643 | -50 wood on 637. The cancel gave +50 on its own tick, and the foundation was gone on 644. Its `hp` had not risen | seen |
| A house with no builder, cancelled 2 ticks later | 1209, 1211 | no charge and no refund | seen |
| A house with 1 builder sent, cancelled with the builder still about 28 m away | 1839, 1849 | no charge and no refund; the villager stopped | seen |
| With `queued` `true` | 7699, 7710 | placed, not charged on placement | recording |

Where the nearest villager was when the charge came, measured to the building's middle:

| Building | Approach | Tick before | Tick of the charge | Tick |
|---|---|---|---|---|
| house | the first test above | 9.15 m | 8.57 m | 637 |
| house | straight on | 8.96 m | 8.48 m | 2849 |
| house | from a corner | 9.84 m | 9.27 m | 2895 |
| barracks | straight on | 10.7 m | 10.1 m | 2983 |
| house in `game_0088` | not noted | 9.63 m | 8.93 m | 1949 |

So the charge doesn't come at a fixed distance from the middle. It fits a distance from the footprint's edge, roughly 5 to 7 m (inferred: the footprint sizes aren't known). Every one of session 5's was refunded in full on cancel.

**Other ways to place and charge**

| Command | Call and target | Tick | Result | Evidence |
|---|---|---|---|---|
| the player's own click | a house | 2335 | -50 wood on that tick, with `PlayerCommandType(123)` | recording |
| none, since removed | `Cmd_Construct`, a house, one villager | 5784 | a foundation, building from 5824. Wood stayed at 50, and `CancelFoundation` on 5828 gave nothing back | recording |
| none, since removed | `PCMD_PlaceAndConstructEntities` through 19 forms of the generic `Player*` calls | 7547 to 7691 | nothing. The site was good: the `Planned` call placed a house there on 7699 | recording |
| none, now `Build` | `PlayerSquadConstructBuilding`, then `Player_GiftResource(P, RT_Wood, -cost)` in the same script | 9061 | wood from 50 to 0 on that tick, building from 9090. Cancelling and gifting the cost back on 9100 took it from 0 to 50; the game added nothing of its own | seen |
| `Build` | a barracks, with 50 wood | 10438 | nothing placed | error text: "not enough resources" |
| `Build` | a house on two blocked sites | 10446, 10454 | nothing placed | error text: "the site is blocked" |
| `Build` | a house on a free site | 10462 | placed, wood from 50 to 0 | recording |
| `CancelFoundation`, `refund` `True` | that house | 10480 | wood from 0 to 50 | recording |

Also found, from script reads:

- `Player_GetEntityBPCost(P, bp)` returns `.food`, `.wood`, `.gold` and `.stone`, with the player's modifiers. It gave 50 wood for the house, 50 wood for a mill, 150 wood for the barracks, and 400 food and 200 gold for Westminster Hall (4374). `BP_GetEntityBPCost` gives the unmodified cost.
- `Player_CanPlaceStructureOnPosition(P, sgroup, ebp, pos, facing)` was true for two free sites, and false on the town center, at its edge, on a foundation and off the map (10267). `Player_CanConstruct` was false for the barracks with 50 wood, and true for the house.
- `string.dump` works in the game and `debug` doesn't exist (5463), so a game function's bytecode can be read. `Cmd_Construct(sgroupid, ebp, targetid, facing, queued)` calls `LocalCommand_PlayerSquadConstructBuilding` for a new site, or `SCMD_BuildStructure` when an unfinished building of that kind is within 5 m.
- Of the game's global Lua functions, only `Cmd_DetonateDemolitions` mentions any `PCMD_*` value (7011), so there is no example of `PCMD_PlaceAndConstructEntities` to copy.

## Live session 6: 2026-12-26, English, against an Intermediate AI

Game `game_0090`, seat 1 (player 1001). The opponent was "2 A.I. Intermediate", Sultanate, seat 2 (player 1003), with its built-in AI switched off by the Agent Seats option. Sent, dated and read as in [live session 5](#live-session-5-2026-12-26-english-age-i-no-opponent). Commands marked "as seat 2" gave orders to the Sultanate player's units and buildings from seat 1's client.

**Building**

| Command | Call and target | Tick | Result | Evidence |
|---|---|---|---|---|
| `Build`, then `Stop` | `PlayerSquadConstructBuilding` and the charge, a house left unbuilt | 585 | wood from 200 to 150 | recording |
| attack as seat 2 | its scout, moved there on 584 and ordered onto that house | 893 | it walked onto the site and did no damage in over 400 ticks. The foundation was visible only to its owner | recording |
| `Build`, as seat 2 | the same, two houses, with the user's scout standing on the site | 1391, 2067 | placed, and not visible to the user either | recording |
| `JoinBuild`, as seat 2 | `SquadEntity/SCMD_BuildStructure`, its villager onto house `1000006231` | 2967 | the house became visible to the user on 3398, with the builder about 8.6 m from its middle, and `hp` first rose on 3411. The user's scout attacked it from 3403, the builder was stopped on 3417, and it was destroyed on 3606. The player's wood stayed at 100 throughout | seen |

That house shows that the game doesn't add its own charge when the builder arrives, and that destroying a building we charged for gives nothing back. The user says a player's own building isn't refunded when destroyed either. `GE_ConstructionCancelled` fired for the destruction too, with `GE_EntityKilled`.

The foundation became visible at about the distance where the `Planned` call charges, before any building was done. That both follow from the same moment is inferred.

**Units**

| Command | Call and target | Tick | Result | Evidence |
|---|---|---|---|---|
| `UseAbility` | `SquadAbility@monk_conversion`, monk 50074, carrying a relic, the nearest enemy villager 16.3 m away | 5943 | no villager changed owner in 15 s | seen. The recording has `GE_AbilityExecuted` on 5944 |
| `Convert` | `SquadSquadAbility@monk_conversion`, monk 50075 as its own target | 6968 | villager 50063, about 16.4 m away, changed owner on 7019, and its blueprint from `unit_villager_1_sul` to `unit_villager_1_eng`. Five others, 22 to 25 m away, weren't converted | seen; numbers from the recording |
| `DropRelic` | `SquadPosAbility@monk_statetree_drop_relic`, at the monk's own position | 7967 | the relic was on the ground; `GE_AbilityExecuted` on 7968 | seen |
| `Garrison` | `SquadEntity/SCMD_Load`, a villager into an outpost | 7969 | it went in, and the outpost began to fire | recording |

**Production and towers**

| Command | Call and target | Tick | Result | Evidence |
|---|---|---|---|---|
| `TargetFire` | `EntitySquad/CMD_Attack`, the outpost onto the farthest enemy villager | 8018, 9424 | it kept shooting nearer villagers | recording |
| | `EntityEntity`, the villager as an entity | 8962 | not sent: `EGroup_Add` refuses a squad's member | error text |
| | `EntitySquad/CMD_AttackFromHold` | 9469 | it kept shooting a nearer villager | recording |
| | `EntitySquad/CMD_AttackForced`, onto villager 50077, 24 m away | 11091 | its fire moved from the villager it had picked to 50077, hit on 11108, 11126 and 11144 | seen; ticks from the recording |
| `RallyToSquad`, then `Train` 4 times, as seat 2 | `EntitySquad/CMD_RallyPoint` and `EntityBuildSquad`, its town center | 10133 | 4 villagers came out and reached the unit they were rallied onto by 11054 | recording |

Also found:

- `held_item` stayed 0 on three monks that carried a relic, after `pickup_relic` had fired. The recorder reads `Squad_GetSlotItemCount`, so that call doesn't count a carried relic. Meanwhile the relic's `position`, which moves with the monk, is the sign.
- The player's own unload of the outpost was `EntityCommandType(20)`, `CMD_UnloadSquads`.

## Live session 7: 2026-12-28, English, no opponent

Game `game_0091`, on Mongolian Heights, seat 1 (player 1006). A probe game for the recorder's open questions: what a script can read that the recording didn't have, how production is cancelled, and whether a building's orders queue. The recording is in the aoe4-ai repo's `data/probe-game-0091/`, which isn't committed: `run/agent_null/gamestate.jsonl` is the whole game, and every read below is an `errors` line of the tick given. "Seen", "recording" and "error text" are as in the sessions above; "user" marks what the user said about the game from their own knowledge. An instant-build cheat was on until about tick 2580, so no build time comes from before that. Barracks A, B and C are `1000005903`, `1000005957` and `1000005958`. A time in seconds is `World_GetGameTime`, which runs 9 ticks (1.125 s) ahead of the tick number.

**Cancelling production**

M is a man-at-arms and S a spearman. Each step was its own tick unless it says otherwise.

| Command | Call and target | Tick | Result | Evidence |
|---|---|---|---|---|
| `CancelProduction` | `EntityExt/CMD_CancelProduction`, B, orders 1 to 3 queued as M S M | 3272 | 1 removed the first M and refunded it | recording |
| | same | 3288 | 2 removed S | recording |
| | same, after S and M were added as orders 4 and 5 | 3321 | 1 did nothing | recording |
| | same | 3338 | 4 removed that S, second in the queue | recording |
| | A, three `Train`s, then 1 and 7 in one script | 2578 | 1 did nothing; 7 removed the building's 7th accepted order. `Train`s refused earlier, for the blueprint of another age, hadn't counted | recording |
| `CancelQueueItem` | `Entity_CancelProductionQueueItem(e, 1)`, C, M S M queued | 3420 | S, which was waiting, went, and its 60 food and 20 wood came back on that tick. The M in production kept its progress | recording |
| | `(e, 0)`, C, M M queued | 4263 | the M in production went, and its 90 food and 20 gold came back on that tick. The next finished 117 ticks (14.6 s) later, its full time | recording |

After the item in production is cancelled, by either call, the next one starts from nothing. The user says it is the same for a player.

**Queueing a building's orders**

| Command | Call and target | Tick | Result | Evidence |
|---|---|---|---|---|
| the user's shifted rally | town center, three points | 5055, 5060, 5069 | a villager trained there walked to all three in order, 5280 to 5433 | recording |
| the user's shifted rally | C | 12010 to 12027 | `Entity_GetRallyPointPositions` gave only the first point | error text |
| the user's shifted attacks | an outpost, onto 4 of 7 deer | 731 to 775 | the 4 clicked died and the other 3 lived | seen; recording |
| `QueueRally`, `QueueRallyToEntity`, `QueueTargetFire` | `EntityPos`, `EntityEntity` and `EntitySquad` with a fifth argument, `true` | 3543, 3559, 4026 | refused: `invalid number of arguments. expected: 4 received: 5` | error text |
| other ways to queue a rally | `EntityPosSquad` with a sixth argument, `EntityExt/CMD_RallyPoint`, `EGroup_SetRallyPoint` | 3574 to 3927 | refused, or moved the one point ([each try](failed_translations.md#queuerally)) | error text |

No event marks a shifted click: each is one `GE_EntityCommandIssued`, type 12 for a rally and 22 for an attack. The user thinks a queued rally is no part of the rally itself but extra commands given to each new unit. The user also says that queued orders come after the new unit's walk to the rally point, and that only an unqueued order, given after the unit is produced and before it arrives, replaces that walk.

**Units**

| Command | Call and target | Tick | Result | Evidence |
|---|---|---|---|---|
| `Move`, queued | `SquadMovePos` with `queued` `true`, two points, soldier 50087 | 6909 | it walked to one, then the other | recording |
| `GarrisonSquad` | `SquadSquad/SCMD_Load`, man-at-arms 50087 into ram 50049 | 7174 to 7214 | inside. The recording's `garrison` named the ram, and the ram's `contents` the soldier | recording |
| pick up a carcass | `SquadSquadAbility@pickup_carcass`, scout 50037 onto a deer carcass's squad, with Professional Scouts researched | 8316 | picked up on 8342 | recording |
| `PickUpRelic` | `SquadEntityAbility@pickup_relic`, monk 50090 | before 8348 | picked up on 8348, and still carried after a `Move` on 8567 | recording |
| `DropRelic` | `SquadPosAbility@monk_statetree_drop_relic` | 8661 | on the ground | recording |
| `Move` | a monk onto a holy site | about 8470 | it captured the site, in 30 s | recording |

The user says a scout drops a carcass only on the drop command or at a mill or the town center, not on a move.

**What a script can read**

`e` is the unit's member entity, `s` its squad. Slots are read with `Entity_GetStateTreeTargeting_EntityTarget`, `_SquadTarget` or `_Vector3f`.

| What | Read | Answer |
|---|---|---|
| Resources carried | `Entity_GetResource(e, RT_...)` | 0, 3, 5.2, 8.4, 10, then 0 after the drop-off. `Squad_GetResource` stays 0 |
| Move | slot `COMMITTED_ENTITY_MOVE_TARGET` | the position. On the way to a node or drop-off it holds that entity instead. `Squad_IsAttackMoving` tells an attack-move; `Squad_GetDestination` works while `Squad_HasDestination` |
| Gather, drop off, build | slots `RESOURCE_DEPOSIT` and `COMMITTED_RESOURCE_DEPOSIT`; `COMMITTED_RESOURCE_DROPOFF`; `COMMITTED_CONSTRUCT` | the target |
| Attack | slot `ATTACK_COMMAND_TARGET` | the target, as entity and squad. `CACHED_ATTACK_TARGET` keeps its value after the attack |
| Idle | all slots | only `LEASH_TARGET` is filled |
| A shift-queued move | slots, `Squad_HasAcceptedCommands` | nothing until the unit gets to it |
| Inside a ram | `Squad_IsInHoldSquad`, `Squad_GetHoldSquad` | right |
| Carrying something | `Entity_GetStateModelBool(e, "is_carrying_entity")` | true for a monk with a relic and a scout with a deer, false after |
| Which relic | `Entity_GetStateModelEntityTarget(e, "held_ability_target")` | the relic, also after a move; the monk itself after a drop. `Relic_Count` (a float) is 1 |
| Which carcass | slot `COMMITTED_ABILITY` | the carcass, read only while the scout walked to the drop-off by itself. `pickup_attachments_count` is 1 |
| A building's rally | `Entity_GetRallyPointPositions` | the first point, for a barracks, a siege workshop and two landmarks. Always `{}` for the town center, whose rally works, set by hand or by script |
| Holy site | `Player_GetStrategicPointCaptureProgress` | 0 to 1 over the 30 s. Before, `World_OwnsEntity` is true; after, the player owns the site and `Entity_IsStrategicPointCapturedBy` is true |
| Ground | `World_GetTerrainCellType(x, z)` | 1 land, 2 water |
| Where a unit can stand | `World_GetSpawnablePosition(pos, e)` | moves the point more than 1 m on a cliff, deep water, a tree, a building or the map's edge. A move of up to 0.71 m is only snapping. Water that doesn't move it can be crossed |

Also found:

- "Clearing" a rally is rallying onto the building itself (user). The event's target is then the building and the getter gives `{}`; a scripted `Rally` afterwards reads normally (13368).
- `GE_BuildItemStart` and `GE_BuildItemCancelled` do fire, with only `pbg` and `player`. Start comes when an item goes into production, not when it is queued: three `Train`s in one script gave one, at 408.125 s, and after the front item was cancelled at 410.125 s the next one's came at 410.250 s.
- `GE_StrategicPointChanged` came with `changeType` 5 as the capture started (1086.875 s) and 0, with `strategicPointOwner`, as it ended (1117.000 s).
- `GE_AbilityExecuted` for `pickup_carcass` and `pickup_relic` names the target.
- The recording's `queue` matched the game for units and for an upgrade (`upgrade_scout_forester`, 7317), up to about 1 s late.
- **Where new units appear.** The first recorded position was 4.5 to 6.5 m from the middle of the barracks that made the unit, once 7.9 m in an instant-build burst. The other barracks, about 12 m away, was 8.7 m away at the nearest (3405, 3522) and otherwise 15 to 17 m. So the nearest building was the right one each time, by the two `queue` fields. But no two barracks finished on the same tick, and the side a unit comes out on varies. A villager appeared 8.5 m from the town center, and monks 6.5 m from the monastery.
- **Terrain.** The map is 416 x 416 m, or 104 x 104 cells of 4 m. Reading cell type, height and spawnable position for 18 rows a tick caused no measurable stall. A script error's text is cut at roughly 3 rows. Away from entities, blocked land slopes 0.7 to 2.0 or more to a neighbouring cell, and free land almost always less than 0.7, at most 1.1. A cliff at x 140 to 152, z 84 to 95 rises 12 to 18 m, which the user confirmed.

Not tried: a rally whose target is gone. What an opponent sees of a garrison, and a scout's carcass slot after another order, are in [live session 8](#live-session-8-2026-12-29-english-against-an-idle-ai).

## Live session 8: 2026-12-29, English, against an idle AI

Game `game_0092`, a check game for the recorder's newest fields, on Mongolian Heights with the map concealed, seat 1 (player 1003) against an AI switched off on seat 2 (player 1006). The mod was built from e6cce24, the Watcher ran 243a696, with ring size 256 instead of the planned 0. The recording is in the aoe4-ai repo's `data/probe-game-0092/`, which isn't committed: `run/agent_null/gamestate.jsonl` is the whole game. "Seen", "recording" and "user" are as in the sessions above.

**What was recorded as expected**

| What | Tick | Result | Evidence |
|---|---|---|---|
| Stutter | | none at the start, a slight one while the Berkshire landmark was being built. The ring dropped the first ticks' files, so their write times are missing | seen |
| Terrain | | `agent_null/terrain.json` equals the game folder's. The river's edge at (8.5, -40.4) is `.` with water in the next cell. The cliff's foot (-138, -162) has height 17, its top (-151, -165) 29, with `#` between | recording |
| Explored ground | | it grew along the scout's path, and rows were sent again with the ring on: 142 rows in 800 ticks at the start | recording |
| Villager 50065's orders | 1292 to 1793 | gather, carried gold 1 to 10, `drop_off`, `build`, `garrison` | recording |
| Spearman 50088's orders | 3395 to 3632 | `move`, `attack_move`, `attack`, `idle` | recording |
| Queued `Move`s | 4387 to 4506 | `pending_orders` 3, 2, 1, then `[]` | recording |
| Rallies, by hand and by script | | right, the town center's included. Its getter still gives `{}` | recording |
| `unit_orders` | 4685 | set | recording |
| `CancelQueueItem(mill, 1)`, two upgrades queued at 5970 | 5999 | the waiting one went. Its 100 gold and 50 wood came back, and `GE_UpgradeCancelled` and the new `queue` came, all on that tick | recording |
| Relic | 6023, 6231 | picked up and carried, then dropped | recording |
| Holy site, squad 50087 | 6322 to 6562 | captured in 30 s | recording |
| Deer's carcass, moved by hand | 7857 to 7877 on | `contents` kept it. The slot `COMMITTED_ABILITY` names the carcass after the pickup and is empty after the move, while `is_carrying_entity` stays true | recording |

`GE_UpgradeStart` fires when an upgrade is queued, not when its research begins.

**Which building made a unit**

Six spearmen from barracks A `1000006230` and B `1000006231`, 12 m apart (4842, 4962, 5225, 5345). Two pairs finished on one tick, the second with the rallies crossed. The nearest building was right every time: 6.36 m from its own and 17.1 m from the other, 8.75 m in the crossed case. The building's queue is already shorter when `GE_BuildItemComplete` arrives.

**Orders queued behind a rally**

Spearmen 50092 and 50093 were sent two `Move(queued=True)` at 5241, while they walked to the script's rally point. They reached it first, then followed both. 50094 was sent nothing and stopped at the rally point.

**What an opponent sees**

| What the user had in sight and selected | Tick | The game showed | Evidence |
|---|---|---|---|
| the enemy town center, with villagers inside | 8490 to 8506, 8570 to 8576 | how many units, and which | seen |
| the enemy mill `1000006269`, researching wheelbarrow | 12382 on | no research | seen |
| the enemy town center, training three villagers | 12636 on | no production, only each new villager outside | seen |

These show that a player can't see what a building is researching or training now. What it has finished researching wasn't checked: the user says civs that age up by research generally show the upgrade they picked on the building ([open question](../../unknown_gameplay.md)).

The user says rams and ships show what they hold as buildings do, which wasn't tested here. The user also says an age-up is announced to every player, while what was chosen, usually a landmark, takes sight of it.

**Recorder and filter bugs found**

All are fixed in 1651560. The garrison order, a new unit's list and the group order were checked in [live session 9](#live-session-9-2026-12-30-english-against-an-intermediate-ai).

- `pending_orders` kept `garrison` after the unit was inside (50076, 6916 on).
- A new unit's `pending_orders` stayed missing when a script queued orders onto it (50092 and 50093, 5241 on).
- A group order names only one squad in `GE_SquadCommandIssued`: at 7757 the user clicked with 50063, 50064, 50066, 50067 and 50068 selected, and only 50063 was named. The others' orders changed at 7758 to 7762, but they kept their old lists until idle (7794 to 7800).
- Walking into a building showed as `move` with the building's position (50065, 1769 to 1785). A hand's click is `SCMD_Load` (73) and names the building, but the unit's slots show only the move.
- The visibility filter hid an opponent building's garrison, which the user sees.
- `unknown landmark` was reported for `building_landmark_age1_westminster_abbey_eng` (91) and `building_landmark_age3_windsor_castle_eng` (190).

Not tried: what an opponent sees of a ram or ship, and a rally whose target is gone.

## Live session 9: 2026-12-30, English, against an Intermediate AI

Game `game_0093`, on Mongolian Heights, seat 2 (player 1006) against "2 A.I. Intermediate", Rus, seat 1 (player 1000), playing. The mod was built from 784a0e3, the first with `orders.scar`, and loaded and recorded with ring size 256. A short check of the fixes made after [live session 8](#live-session-8-2026-12-29-english-against-an-idle-ai). The recording is in the aoe4-ai repo's `data/probe-game-0093/`, which isn't committed: `run/agent_null/gamestate.jsonl` is the whole game. Everything below is from the recording.

| What | Tick | Result |
|---|---|---|
| A villager sent into a building by hand, 50077 | 368 to 377 | `order` type `garrison` with the building as `target`, then `garrison` |
| `Garrison`, villager 50080 | 900 to 908 | `pending_orders` held the `garrison` at 900 and was `[]` at 901, once `order` was `garrison`. It stayed `[]` once the villager was inside, at 908 |
| A new unit, spearman 50089, after a script's `Rally` at 888 | 1020 to 1169 | `pending_orders` `[]` when it came out. Two queued `Move`s joined it at 1036, and it went to one entry at 1081 and `[]` at 1169 |
| A group order by hand on units with queued `Move`s | 3892 | the event named 50075, whose list became `null` on that tick. 50079, also selected, wasn't named: its list became `null` at 3895, with its new `order` |
| The same, second click | 3916 | 50078 was named and `null` at once; 50076 wasn't, and was `null` at 3924 |

`unknown landmark building_landmark_age1_golden_gate_vladimir_control_rus` was reported at 2053, for the AI's Golden Gate. It is now in the `none_needed` list of `rus.scar`.

Not tried: a new unit after a rally by hand. A `Garrison` queued behind another order is in [live session 10](#live-session-10-2026-12-30-english-against-an-idle-ai).

## Live session 10: 2026-12-30, English, against an idle AI

Game `game_0094`, in the Dark Age on Mongolian Heights, seat 1 (player 1001) against "2 A.I. Intermediate", Ottoman, on seat 2 (player 1004), an agent seat, so its AI was off. The mod was built from 5e91b1e, the first with `unit_orders`. The recording is in the aoe4-ai repo's `data/probe-game-0094/`, which isn't committed: `run/agent_null/gamestate.jsonl` is the whole game. Everything below is from the recording.

`Rally` and `SetUnitOrders` were sent once to each of two barracks, at tick 524, and no script touched them again. The player may have selected them. The units are men-at-arms, the first made 170 s later.

| What | Tick | Result |
|---|---|---|
| Barracks `1000006200`, two moves: 50086 | 1883 to 2046 | walked to the rally point, then both moves, then idle |
| The same barracks: 50087 | 2002 to 2167 | the same |
| Barracks `1000006201`, a move and a garrison in the town center: 50088, out on the same tick as 50087 | 2002 to 2152 | its own building's list: the rally point, the move, then into the town center |
| `pending_orders` of all three | from 1883 and 2002 | the whole list on the unit's first tick, then one entry fewer as each order began. The walk to the rally point showed in `order` 3 ticks after the unit |
| A `garrison` queued behind a move, 50088 | 2080 to 2152 | `order` `idle` at 2080, then `garrison` at 2088, with `pending_orders` `[]`; inside at 2152 |
| `Player_GetSlotIndex(World_GetPlayerAt(n))` | 536 | 1 for player 1001, in the lobby's top row, and 2 for player 1004. The IDs ran in lobby order here, so this doesn't show the mixed case |
| `Train` with `spearman` | 950 | nothing queued: `unit("spearman")` gave `unit_spearman_2_eng`, which a barracks refuses in the Dark Age ([failed translation](failed_translations.md#train)). `unit_manatarms_1_eng` was accepted at 1766 |

Not tried: a `gather` in the list, a target that goes away, and the three ways to clear the list. Two more units stayed in the queues at the population cap.

## Live session 11: 2026-12-31, English, against three idle AIs

Game `game_0095`, the [command game](../drafts/command-game.md): seat 1 (player 1003) from the Castle Age, against a Mongol on seat 2 (player 1006), a Byzantine variant on seat 3 (player 1004) and a Chinese on seat 4 (player 1001), all Easy and all agent seats, so their AIs were off. The library and mod were at 03741ac. Instant build was on for the first minute only, and off before the first command. The recording is in the aoe4-ai repo's `data/runs/2026-12-31/11-21-51/`, and `data/command-game-0095/` has the scratch folder and the logs; neither is committed. The numbers in brackets are the sheet's checks. Everything below is from the recording unless it says otherwise.

**Building and paying**

| What | Tick | Result |
|---|---|---|
| `Build`, a house (2.1) | 955 | placed on the same tick, 50 wood taken once |
| `Build` with no builders: a house (2.2), a farm (2.3) | 1175, 1634 | placed, 50 and 37 wood taken once |
| `Build` with `target=` on that farm (2.3) | 1732 | built, no charge |
| `Build` on the town center (2.4) | 1194 | `the site is blocked`, stock unchanged |
| `Cancel` (2.5) and `Delete` (2.6) of an unfinished house | 1680, 1723 | 50 wood back, once each |
| `Build`, a palisade, with builders (3.1) and without (3.2) | 1890, 2091 | 2 segments and 2 bastions each, 14 wood: 7 a segment, the bastions free. `Entity_GetFenceEntityCount` gave 2, the segments only |
| `Build`, a stone wall (3.3) | 1904 | 1 segment and 2 bastions, 75 stone |
| `Build`, a ram, with builders (3.5) and without (3.6) | 1912, 1919 | 200 wood each. The first took a `Move` on 3731. `Player_GetEntityBPCost` gave 200 wood (3.7, 2075) |
| `AgeUp`, Whitehall Palace (4) | 1927 | 2400 food and 1200 gold taken; age 3 to 4 on 2832. The game placed no second landmark while it was being built (2049) |
| `core_convert_to_palisade_gate` on an unfinished segment (3.4) | 2845, 2862 | a gate, for 18 wood: the gate's 25 less the segment's 7. The game charged it |
| the same on a finished palisade segment, and on a finished stone one | 2083, 2566, 2574 | nothing, and no error |
| `PlayerSquadConstructSlottedSplineReplacer`, `building_defense_palisade_gate_eng` and `building_defense_wall_gate_eng` on finished segments | 6945 | a foundation on the same tick. The villager built it, and the old segment went when it was done (7067, 7270). Nothing was charged; `Player_GetEntityBPCost` gives 25 wood and 50 stone. The position it faced was 5.5 m along z from an east-west wall |
| the user's right-click on an unfinished ram | 6197 | `SCMD_BuildStructure` (65) with the ram's squad as target |
| `SquadSquad(P, sg, SCMD_BuildStructure, ram, false)` | 8000 | worked. The library's `Build` with `target=` had refused the ram (7702) |

**Who gets an order**

| What | Tick | Result |
|---|---|---|
| Groups with gone and foreign units (5.1 to 5.3, 5.5, 5.6) | 2334 to 2368 | the rest carried out the order, and the errors named the others. An all-gone or all-foreign command was skipped. 5.5 was run with berries and 5.6 on seat 3's town center |
| `Gather` on a relic, a monk alone (5.4) | 2854 | picked up on 2861 |

**Queued orders,** each behind a `Move` (6)

| What | Tick | Result |
|---|---|---|
| `AttackMove`, `Patrol`, `Attack`, `HoldPosition`, `Repair`, `DropOff` with and without a target, `Garrison` without a target, a relic's `DropOff` at a point, `core_formation_line` | 2854 to 3317 | each ran only after the `Move`. A patrolling unit's `order` reads `move` |
| `Stop`, then another `Move` | 2854 | the `Move` behind the stop still ran |
| `Gather` on a relic, then a `Move` | 4266 | picked up on 4325, then walked on. A `DropOff` behind it in the same script was refused: `has nothing to drop off` |
| `core_market_buy_wood` from a market, queued | 3247 | no trade, no error. Unqueued on 3386: 130 gold for 100 wood |
| `villager_return_to_work` queued for a villager inside a building | 3247, 3592, 7272 | lost |
| `villager_return_to_work` unqueued for one of two villagers inside | 3592 | that one was out on 3594, the other stayed |
| a `Move` queued for a unit inside | 7272 | lost |
| an `Ungarrison` queued right behind the `Garrison` | 7167 | lost |
| a `Move`, or returning to work, queued right behind an unload to a point in the same script | 7394 | lost |

**Buildings and production**

| What | Tick | Result |
|---|---|---|
| `Move` onto the town center (6.1) | 3247 | stopped outside. The `order` reads `garrison` |
| Two holders unloaded to a point (6.3) | 3386 | all three units came out |
| `Delete` of two houses (6.4) | 3731 | both gone |
| `Train`, 20 in one script (7.1) | 3740 | 15 queued and charged on that tick. The other 5 vanished with no error |
| `Cancel`, then a read in the same script (7.2) | 3757 | the read has the refund |
| `Train` without the food (7.3) | 3899 | the error, and nothing in the queue |
| `Research` (7.4) | 3731 | its cost, 125 gold, taken on the same tick |
| `Train` at an unfinished barracks (7.5) | 4093 | `Entity_HasProductionQueue` gave true; the `Train` vanished, uncharged, with no error |
| `Entity_IsBuilding` on unfinished palisade pieces (7.6) | 3899 | true |
| `Rally`, `SetUnitOrders` with a `Gather`, `Train` (7.7) | 3731 | the villager reached the point, then mined |
| `Rally` onto a unit, then its `Delete` (7.8) | 3757 | the new unit walked to where it had been. `rally.target` went `null`, the position stayed |
| `Train` with `unit_manatarms_4_eng`, `_3_` and `_2_` | | vanished with no error; `_1_` was made |

**Abilities**

| What | Tick | Result |
|---|---|---|
| `deploy_palings` with no target | 3010, 4445 | it fired and used its cooldown, and placed nothing |
| `deploy_palings` at a position | 3252, 3890, 4449 | the palings stood in front of the longbow |
| `deploy_campfire_eng`, a scout and a man-at-arms | 3001, 7394 | at their feet, for 25 wood. Aimed at a position (3019), still at the feet. The user: as intended |

**Surrender** (8)

| What | Tick | Result |
|---|---|---|
| `Surrender_Notify(P)`, seat 4 | 6433 | `Core_SetPlayerDefeated() - Player 1 defeated. Reason = 12`, then `killed ... due to [loss]`. Everything of theirs was gone, and the game went on |
| `World_KillPlayer(P, KPR_Lost)`, seat 3 | 6616 | only the `killed` line. `Surrender_Notify(P)` after it added the `defeated` line |

**The recorder** kept an ability aimed at a position in `pending_orders` after it had fired (longbow 50166 from 3027, 50173 from 4445). The mod's `AoE4AIOrders_AbilityUsed` was added for this afterwards.

Not tried: `defeated`, `broadcast` and `lose` of `SurrenderBy`. The user ended the game.

## Live session 12: 2027-01-01, English, against an idle AI

Game `game_0096`, the command game again, now about garrisons and rallies. Seat 1 is the user (player 1006), English, in the Castle Age for the checks; seat 2 (player 1001) an Order of the Dragon, Intermediate, its AI switched off. The mod was at a079ac3 and the library at 0288abf. The recording is in the aoe4-ai repo's `data/runs/2027-01-01/09-33-52/`, which isn't committed. Everything below is from the recording unless it says otherwise.

**From tick 7016 on the mod was patched in the running game**: it handed units let out their orders one step later than the shipped mod did, because of the first table below. What is said of units let out after that tick is with the patch. The mod now ships this.

**When a unit that comes out takes an order**

| What | Tick | Result |
|---|---|---|
| An order on the first tick outside, from a building | 4528, 5325, 5648 | lost: the game's own walk out replaced it |
| the same, from a ram | 6360 | lost |
| An order one tick later | | held, 8 of 8. Two and three ticks later too |
| A queued order one tick later | 6705 | replaced the walk out |
| An unqueued `Move` to two units inside, with nobody let out | 5902 | nobody came out, and it was lost |
| A `Move` and a `Gather` right behind the unload, in the same script | 6221 | lost |
| `GE_SquadUnloaded`, `GE_Garrison`, `GE_GarrisonSquad` | | never fired |

**Checks passed**

| What | Tick | Result |
|---|---|---|
| Groups destroyed right after the order | 3890, 3962 | the move, gather, wall and attack were all carried out |
| `Build` of a gate over a finished palisade piece | 4314 to 4408 | built. The charge wasn't read |
| `Ungarrison` of a ram to a position | 5298 to 5359 | it drove there, and everyone came out on arrival |
| `Ungarrison` of the town center, toward the rally and with an order of the units' own | 7121 | both right, with the patch. Without it both tries failed |
| `ReturnToWork` of two villagers that had mined gold | 7510 | both back at the gold |
| `HoldPosition` overlapping a `Move` | 7318 | one left out of the `Move`, with the warning |
| An order to part of a blueprint inside | 7706 | refused, and nobody came out |
| A `Move` kept inside, then `Ungarrison` | 7718 to 7790 | they did the move, not the rally. With the patch |

**Rallies**

| Rally onto | Trained unit | Unit let out |
|---|---|---|
| Deer | a scout kills it, and carries and delivers the carcass by itself. A move queued behind comes after the delivery (8193, 9477) | a scout and a spearman attacked it, and the scout picked the carcass up with no order for it (8960 to 9081) |
| Enemy building | a spearman attacks it (8557) | attacks it (11170) |
| Enemy unit | a spearman walks to the flag and stands (8971, 10518), also with the enemy standing still, in sight and 0.7 m from the flag (15223, 15380). By the user's own right-click on the enemy too (15562, 15588) | the mod sent an attack (9462), unlike the game |
| Relic | a monk picks it up (8678) | a monk goes for it (8739) |
| Own building | goes inside (8129) | goes inside (10036) |
| Neutral trade post | a market's trader goes back and forth. Its `order` is a `move` with the post and the market as `target` in turn (8249) | `Entity_GetPlayerOwner` raised in `_AtRally`, and all their orders were lost (9703) |

The flag stays where the rally was placed: with the enemy unit gone from 30.5, -40.5 to 40.0, -50.0, `Entity_GetRallyPointPositions` still gave 30.5, -40.5 (15213). The recorder's `rally.position` followed the unit.

**A garrison in a queue**

| What | Tick | Result |
|---|---|---|
| `Move`, `Garrison`, `Move`, `Gather`, by script, past the library's refusal | 6654 | they went in, and the rest was dropped |
| the same into the White Tower and the town center | 14023 to 14055 | the same, 4 of 4 |
| A garrison in the middle of a queue, by the user's shift-clicks | 3550 | skipped. The user: one that is the first of a chain isn't |
| The rest sent in a second batch, while they walk in | 10863 | sent with no error and listed in `pending_orders` while inside, and never done |
| The rest sent once they are inside | 11068 | kept, and done in turn after the walk to the rally |
| Let out of a building without a rally, by the button's raw command and by `Ungarrison` | 6347, 6725 | they stand outside. What was queued behind going in isn't done |
| `ReturnToWork`, and `hold_return_to_work` on the building, with orders queued behind going in | 17984, 18482 | villagers went back to where they were when they were sent in, and stood idle. The queued move and gather weren't done, 4 of 4, nor the rally |
| the same by the user's hand | after 18600 | the same, the user says |

The user's return-to-work button fires the building's `hold_return_to_work`, then `villager_return_to_work` on each villager with the building as target (3806).

**Destroyed holders**

| What | Tick | Result |
|---|---|---|
| An outpost with two spearmen inside, destroyed by the opponent | 14245 | they came out alive on the tick it was gone, and did the `Move` kept for them |
| A ram with three units inside | 14560 | they came out alive on that tick. Their kept order was lost |
| Units going into an unfinished ram | 4336 | they went in. It let nobody out until it was finished (4525, 4772) |

**Abilities**

| What | Tick | Result |
|---|---|---|
| `monk_conversion` by a monk that walks with a relic | 13746 | the walk stopped for good. It kept the relic |
| `deploy_campfire_eng` by a scout that walks: by hand with a carcass, and by script without a target | 16285, 18408 | it walked on |
| the same aimed at a position | 13999 | it stood idle afterwards, with its carcass. One sample |

**The recorder** gave a scout's `pending_orders` as `null` once it carried the carcass, though it still did the queued move (9630, 9902).

**The user's notes**

- A unit takes only one unqueued action a tick.
- Some of a scout's abilities let it walk on, and some of a longbow's stop it. Formations don't stop spearmen, stand ground does.
- The ungarrison button always ends the earlier orders and sends the units to the rally.
- Villagers can't be rallied to a trade post, only a market's traders.

Not played: the market's rally set by hand, and villagers sent into the outpost by hand from their work.

## Live session 13: 2027-01-01, English, against an idle French AI

Game `game_0097`, the third command game, to confirm the fixes from session 12. Seat 1 is the user (player 1006), English, age II; seat 2 (player 1007) French, Intermediate, its AI switched off. Mod and library were at af81e8f, unpatched. The recording is in the aoe4-ai repo's `data/runs/2027-01-01/17-54-41/`, which isn't committed.

**The fixes, all passed**

| What | Tick | Result |
|---|---|---|
| `Ungarrison` with a `Move` for the villagers only | 5125 | the villagers went to the spot, the spearman to the gold |
| Rally, then a queued `Move` for the villagers | 5489 | both in turn. The spearman stopped at the rally |
| Let out with the rally on an enemy unit | 5689 | a plain move to the flag, no attack order |
| Let out with the rally on a neutral trade post, a `Move` queued | 5701, 5883 | walked there, then did the move. No error |
| A scout that carries the deer it killed, a `Move` queued | 3828 to 4162 | `pending_orders` kept the move through the delivery |
| The "won't be done" warning, same and later batch | 5711, 5735 | given once each. The first was wrong: that garrison was skipped (below) |
| `Delete` of an outpost with units inside and their `Move`, in one batch | 7535 | outpost gone and units out on 7536, ordered on 7537, done |
| An outpost destroyed by the enemy, with an order kept | 8633 | both units alive, the move done |
| A ram the same, after driving | 8963 | both alive, the move done |

**A garrison with orders before and behind it**

| What | Tick | Result |
|---|---|---|
| Villagers ordered together | 5741, 6293, 6526, 6539 | skipped, and the order behind it done. Town center and outpost |
| Two villagers, a garrison or a first move each, the rest shared | 6734, 6958 | skipped |
| One unit per order, also two villagers side by side | 6035, 6076, 6541, 7717, 9190 | went in |
| Shared garrison and move behind, but arriving apart | 6755, 7227, 9197 | went in |
| Nothing behind it, two villagers together | 6739 | went in |

The user's rule, from session 12 and again here: a garrison is taken only as the first or the last order of a chain, and skipped in the middle. The exceptions were seen by script only.

**An order behind a return to work**

| What | Tick | Result |
|---|---|---|
| Start of the walk back | 1005, 1109, 1306, 7337, 8069 | 5 to 12 ticks after the villagers came out, with up to five let out together. They mostly start one after another, a tick apart: let out on 1005, started on 1011, 1013, 1014, 1015 and 1016; those of 1109 after 6 to 11 ticks, of 1306 after 5 to 12. `order` is `ability` until then |
| A `Move` queued in the same batch | 6947 | ordered on 6949, it replaced the way back |
| A `Move` queued while the villager walks back | 7353, by hand 1328 | waited |

**Also found**

| What | Tick | Result |
|---|---|---|
| A house queued behind a first garrison | by hand 1061 to 1155, by script 7877, 8069 | placed and paid for at once, not built, after return to work or (script only) ungarrison |
| A villager that doesn't fit in a full building, by hand | 956 | went on to the next order, and built the house |
| An outpost deleted by hand | 2448 | `core_building_scuttle`, gone on 2452. The units came out idle and didn't do the orders queued behind going in |
| `Move` onto an own landmark | 7399 | recorded as a `garrison` order on it |

Not played: a house queued behind a garrison by hand, with the villagers let out by ungarrison.

## Live session 14: 2027-01-02, English, against an AI

Game `game_0098`, the fourth command game, about the warnings for a garrison in a queue and orders behind a return to work. The user played English against one AI. Mod and library were at 8205191. The recording is in the aoe4-ai repo's `data/runs/2027-01-02/09-10-13/`, which isn't committed.

**Passed**

| What | Tick | Result |
|---|---|---|
| A garrison between two moves, in one batch and completed by a later one | 469, 480, 503 | skipped, with the warning on the send that completes it |
| A garrison last | 492, 592 | both villagers went in, no warning |
| `Move` to a house's exact position, then a queued `Move` | 957, 968 | `order` stays `move`, no warning, and they went on. `Entity_CanLoadSquad`, as if empty, says no for a house and yes for a town center |
| `ReturnToWork` and a queued `Move` in one batch, 15 villagers | 4712 | out on 4714, moving from 4719 to 4720. Every one walked back first, then did the move |
| The same, the `Move` sent later | 5001, 5007 | walked back first |
| `ReturnToWork`, then an unqueued `Move` | 5186, 5193 | straight to the new spot |

**A garrison that comes first, with an order behind it**

It is skipped when that order follows too soon, so "won't be done" was the wrong warning. Whether the garrison is sent queued makes no difference.

| Order behind it, ticks after the garrison | Tick | Result |
|---|---|---|
| Same tick, by command, the garrison queued | 945, 1268 | skipped, 3 of 3 |
| Same tick, by command, unqueued | 1256, 2922, 2944, 2966 | skipped, 5 of 6 |
| 0, by raw order | 3309, 3629 | skipped, 6 of 6 |
| 1, by raw order | 3309, 3629 | skipped, 7 of 8 |
| 2 and 3 | | from 20 m or more they went in, unless the town center was full. Beside it, some were skipped |
| 4 to 12 | | went in every time, unless the town center was full |

**Also found**

| What | Tick | Result |
|---|---|---|
| A script's garrison | | shows as the unit's `order` on the next tick |
| Three units sent into a town center with 15 inside, an order behind | 4056 | turned away. `order` went from `garrison` straight to the next `move` (4118 to 4122) |
| `Move` to the town center's exact position | 980, 992, 1328 | never goes in, alone or with an order behind it, which is done. Recorded as `garrison`, with the "won't be done" warning |
| A raw `SCMD_Move` at the town center itself | 5389, 5401 | doesn't go in either. Recorded as `move` with the town center as `target` |

## Orders in the recordings of 2026-12-30 to 2027-01-02

Read from the recordings of these live sessions, to see how soon an order shows in what the unit does (`activity`).

| What | Seen |
|---|---|
| An order to an idle unit, by a player | showed one recorded tick after the event, 54 of 54 |
| The same by a script | mostly 1 tick after the script's, a few 2 to 6, when the unit's own read came |
| A villager sent to a resource | reads `gather` with its target from that first read on, also while it still walks. 266 first reads were 10 m or more from the target, some up to about 60 m, walks back after a drop-off included |
| A gatherer | changes between `gather` and `drop_off`, about 900 times each way |
| A new unit, the rally on a target | `attack`, `build`, `garrison`, `ability` or `move` with that target within 1 to 9 ticks |
| A new unit, the rally on a unit | a `move` to where the rally was placed |

Not shown: whether a unit that fights back by itself fills the attack slot. The damage events don't tell.
