# Run report

Results of the probe runs, by command and the cell that was sent. "Seen" means the player watched it happen in the game; "check" means the probe's check logged `ok`, which means only that [what it reads](../drafts/localcommand.md#evidence) changed. What each result says about a function is in [localcommand.md](../drafts/localcommand.md).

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
| garrison | building | `SquadEntity/SCMD_Load`, then `SquadEntityLoad/SCMD_Load` | | seen; both were sent, so which one worked is open. The check's 3 s window was too short |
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

| UI action | Event command | Actor → target | What it says for the probe |
|---|---|---|---|
| move | `SCMD_Move` (62) | squad → position | matches `SquadPos/SCMD_Move`; run 1 confirmed `SquadMovePos` |
| attack-move | `SCMD_AttackMove` (71) | squad → position | matches `SquadPos/SCMD_AttackMove`, confirmed in run 1 |
| stop | `SCMD_Stop` (63) | squad, no target | matches `Squad/SCMD_Stop` |
| hold position | `SCMD_HoldPosition` (109) | squad, no target | matches `Squad/SCMD_HoldPosition` |
| patrol | `SCMD_AddPatrolPoint` (116) | squad → position | one click sent only `SCMD_AddPatrolPoint`, no `SCMD_Patrol`; the probe's cell sends both |
| garrison | `SCMD_Load` (73) | squad → own town center | `SquadEntity/SCMD_Load`, the first of run 1's two cells |
| gather sheep | `SCMD_Gather` (105) | villager → **squad** (`gaia_herdable_sheep_brown`) | herdables are squads, so gather needs `SquadSquad/SCMD_Gather`; the probe only has an entity target |
| trade | `SCMD_Trade` (108) | trade cart → `building_trade_post_east` | matches `SquadEntity/SCMD_Trade`. The target is a neutral trade post, outside the slot's `friendly` owner |
| relic pick-up | `SCMD_Ability` (72) → `pickup_relic` | monk → relic entity | matches run 1's `SquadEntityAbility@pickup_relic` |
| relic drop | `SCMD_Ability` → `monk_statetree_drop_relic` | monk → position | a `SquadPosAbility` |
| sacred object deposit (Japanese) | `SCMD_Ability` → `monk_shinto_deposit_sacred_object_jpn` | monk → mining camp | a `SquadEntityAbility`; civ-specific |
| formation line, wedge, spread | `SCMD_Ability` → `core_formation_line`/`_wedge`/`_spread` | squad, no target | formations are abilities: `SquadAbility` |
| delete (probably) | `SCMD_Ability` → `core_unit_death` | squad, no target | the UI may delete through an ability; run 1 confirmed `Squad/SCMD_Destroy` too |
| train unit | `CMD_BuildSquad` (3) | building | matches `EntityBuildSquad` |
| research | `CMD_Upgrade` (16) | building | matches `EntityUpgrade` |
| cancel production | `CMD_CancelProduction` (5) | town center | the same type run 1 sent through `Entity/CMD_CancelProduction` with no effect; the queue index, if any, isn't in the payload |
| rally | `CMD_RallyPoint` (12) | building → position | matches `EntityPos/CMD_RallyPoint`, seen in run 1 |
| buy, sell | `CMD_Ability` (14) → `core_market_buy_food`, `core_market_buy_wood`, `core_market_sell_food` | **market entity**, self | the market owns the ability, so buy/sell are `EntityAbility@core_market_<buy\|sell>_<res>` on the market, not `PlayerAbility` (run 1's error) |
| build | `PCMD_PlaceAndConstructEntities` (123) | player | no squads or blueprint in the payload. There's no `LocalCommand_PlayerPlaceAndConstructEntities`, only the `Planned` variant the probe already tries |

Also found:

- Every squad order from the UI comes between `PCMD_FormationSquadGroupCreateBegin` (146) and `PCMD_FormationSquadGroupCreateEnd` (148), which match `LocalCommand_BeginSendingSquadCommandsAsFormation`/`LocalCommand_EndSendingSquadCommandsAsFormation`. Run 1's squad commands worked without them, so they probably only set how a group moves together.
- No stance events: the player can't set a combat stance in AoE4, so the probe has no `stance` command.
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
- The selection still overrode `queue` twice despite the setup text; `queue` now ignores the selection and searches producers.
- `town_center` matched up to 4 own entities as English in Age III, so instance keys that name a building can pick up more than the building meant.
