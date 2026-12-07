# Player commands from script

Which `LocalCommand_*` call sends each player order, grouped by function. Evidence is in the [run report](../data/run_report.md): [run 1][r1] (HRE, Age II) sent each call from the probe; [run 2][r2] (Japanese) logged the orders the UI sent, through `CmdProbe_Monitor`. Run 2's event payload names the command type, actor and target but not the blueprint or `cmdparam`, so it confirms command types and target kinds, not full arguments. The argument lists the probe sends are `_ARGS` in `gamemod/aoe4ai2/assets/scar/cmdprobe.scar`; the cells it tries are `_COMMANDS`.

| Status | Meaning |
|---|---|
| works | run 1 sent it from script and it had the effect (the probe's check logged `ok`, or the player saw it) |
| UI | run 2 saw the UI send this command type; not yet confirmed from script |
| open | run 1 sent it alongside another cell and the order took effect; which cell did it is unknown |
| did nothing | run 1 sent it and nothing changed |
| error | run 1's call raised an error |
| untested | the probe has the cell; no run has reached it |

AoE4 has no player-controllable combat stance, so there is no stance command.

## Raw commands

Arguments use the official parameter names from `Essence_ScarFunctions.api`; every function takes `PlayerID player` first.

| Flag | Probe passes |
|---|---|
| `queued` | `false`: the order replaces the current one |
| `skipCostAndPrereq` | `false`: costs and prerequisites apply |
| `instant` | `false` |
| `payOnApply` | `false` |
| `reverseMove`, `split` | `false` |
| `acceptableProximity` | `0` |
| `bCheckFOW`, `bStationary` | `false` |
| `planName` | `""` |
| `bOverLoad` | `false` |

### Squad (actor: `SGroupID sgroup`)

| Function | Arguments after `player` | Status |
|---|---|---|
| `SquadMovePos` | `sgroup, Position target, queued, reverseMove, split, acceptableProximity` | works ([run 1][r1], move) |
| `SquadPos` | `sgroup, SquadCommandType squadCommand, Position target, queued`. The probe's `mark` cell is this function with the `mark` position as `target` | per command type, see below |
| `SquadEntity` | `sgroup, squadCommand, EGroupID target, queued` | per command type |
| `SquadSquad` | `sgroup, squadCommand, SGroupID target, queued` | per command type |
| `Squad` | `sgroup, squadCommand, queued` | per command type |
| `SquadEntityLoad` | `sgroup, squadCommand, EGroupID target, bOverLoad, queued` | open: run 1 sent `SCMD_Load` here after `SquadEntity/SCMD_Load` |
| `SquadSquadLoad` | `sgroup, squadCommand, SGroupID target, bOverLoad, queued` | untested |
| `SquadAttackMovePos` | `sgroup, squadCommand, Position target, planName, queued, split` | did nothing with `SCMD_AttackMove`; use `SquadPos/SCMD_AttackMove` |
| `SquadPositionAttack` | `sgroup, Position target, bCheckFOW, bStationary, planName, queued` | works ([run 1][r1], attack position) |
| `SquadEntityAttack` | `sgroup, EGroupID target, bCheckFOW, bStationary, planName, queued` | untested (needs an opponent) |
| `SquadSquadAttack` | `sgroup, SGroupID target, bCheckFOW, bStationary, planName, queued` | untested (needs an opponent) |
| `SquadAbility` | `sgroup, ScarAbilityPBG abilityPBG, skipCostAndPrereq, queued` | UI, see [Abilities](#abilities) |
| `SquadPosAbility` | `sgroup, Position pos, abilityPBG, skipCostAndPrereq, queued` | UI |
| `SquadEntityAbility` | `sgroup, EGroupID target, abilityPBG, skipCostAndPrereq, queued` | works (`pickup_relic`) |
| `SquadSquadAbility` | `sgroup, SGroupID target, abilityPBG, skipCostAndPrereq, queued` | untested |

The UI wraps every squad order in `PCMD_FormationSquadGroupCreateBegin` (146) and `PCMD_FormationSquadGroupCreateEnd` (148), which match `LocalCommand_BeginSendingSquadCommandsAsFormation` / `LocalCommand_EndSendingSquadCommandsAsFormation`. Neither is in the `.api`; their signatures come from the dump. The probe doesn't send them, and run 1's squad orders worked without them.

### Entity (actor: `EGroupID egroup`)

| Function | Arguments after `player` | Status |
|---|---|---|
| `Entity` | `egroup, EntityCommandType entityCommand` | per command type |
| `EntityExt` | `egroup, entityCommand, Integer cmdparam, queued` | per command type |
| `EntityPos` | `egroup, entityCommand, Position target` | per command type |
| `EntityEntity` | `egroup, entityCommand, EGroupID target` | per command type |
| `EntitySquad` | `egroup, entityCommand, SGroupID target` | per command type |
| `EntityBuildSquad` | `egroup, ScarSquadPBG squadPbg` | works ([run 1][r1], seen: food spent); the UI sends `CMD_BuildSquad` (3) |
| `EntityUpgrade` | `egroup, ScarUpgradePBG upgrade, instant, queued` | UI: `CMD_Upgrade` (16) |
| `EntityAbility` | `egroup, abilityPBG, skipCostAndPrereq, queued` | UI, see [Abilities](#abilities) |
| `EntityPosAbility` | `egroup, Position pos, abilityPBG, skipCostAndPrereq, queued` | untested |
| `EntityTargetEntityAbility` | `egroup, EntityID entityTarget, abilityPBG, skipCostAndPrereq, queued`. The target is one entity; the probe passes the first of the target group | untested |
| `EntityTargetSquadAbility` | `egroup, SquadID squadTarget, abilityPBG, skipCostAndPrereq, queued`. One squad, as above | untested |

### Player (actor: the player)

| Function | Arguments after `player` | Status |
|---|---|---|
| `Player` | `PlayerID dest, PlayerCommandType playerCommand`. The probe passes its own player as `dest` | per command type |
| `PlayerUpgrade` | `ScarUpgradePBG upgrade, instant, queued` | untested |
| `PlayerAbility` | `PlayerID dest, abilityPBG, skipCostAndPrereq` | error: "player doesn't own ability" for the market abilities, which the market entity owns |
| `PlayerPosAbility` | `PlayerID dest, Position pos, abilityPBG, skipCostAndPrereq` | untested |
| `PlayerSquadConstructBuilding` | `SGroupID sgroup, ScarEntityPBG ebp, Position position, Position facingPos, queued` | untested |
| `PlayerPlaceAndConstructEntitiesPlanned` | `ScarEntityPBG ebp, Position position, Position facingPos, queued, payOnApply` | untested. The UI's build order is `PCMD_PlaceAndConstructEntities` (123); this is the only `PlaceAndConstructEntities` function |
| `PlayerSquadConstructFence` | `SGroupID sgroup, ScarEntityPBG ebp, Position posStart, Position posEnd, queued` | untested. The probe passes the `mark` position as `posStart` |
| `PlayerSquadConstructSlottedSpline` | `SGroupID sgroup, ScarEntityPBG ebp, Position posStart, Position posEnd, queued` | untested; same positions as `PlayerSquadConstructFence` |

## Command types per function

Numbers are the enum values run 2 logged.

| Function | Command type | Target | Player action | Status |
|---|---|---|---|---|
| `SquadPos` | `SCMD_Move` (62) | position | move | UI. From script, `SquadMovePos` works |
| `SquadPos` | `SCMD_AttackMove` (71) | position | attack-move | works |
| `SquadPos` | `SCMD_AddPatrolPoint` (116) | position | patrol: one point per click, no `SCMD_Patrol` | UI |
| `SquadPos` | `SCMD_AddPatrolPoint` | the `mark` position, then the target | patrol between two points | untested |
| `SquadPos` | `SCMD_UnloadSquads` | position | ungarrison a squad transport | untested |
| `SquadEntity` | `SCMD_Gather` (105) | resource entity | gather | works |
| `SquadEntity` | `SCMD_Load` (73) | own building | garrison | UI; the plain `SquadEntity` form is the UI match. Run 1 sent this and `SquadEntityLoad/SCMD_Load`, so which works from script is open |
| `SquadEntity` | `SCMD_Trade` (108) | trade post (neutral) | trade | UI |
| `SquadEntity` | `SCMD_PickUpSimItem` | relic | pick up relic | did nothing; the UI uses the `pickup_relic` ability |
| `SquadEntity` | `SCMD_Attack` | enemy entity | attack | untested |
| `SquadEntity` | `SCMD_DefaultAction` | own building | repair (right-click) | untested |
| `SquadSquad` | `SCMD_Move` | own squad | move to a squad | works |
| `SquadSquad` | `SCMD_Gather` (105) | herdable (sheep are squads) | gather from a herdable | UI |
| `SquadSquad` | `SCMD_Attack` | enemy squad | attack | untested |
| `SquadSquad` | `SCMD_Load` | own squad transport | garrison | untested |
| `Squad` | `SCMD_Destroy` | none | delete | works |
| `Squad` | `SCMD_Stop` (63) | none | stop | UI |
| `Squad` | `SCMD_HoldPosition` (109) | none | hold position | UI |
| `Entity` | `CMD_CancelProduction` (5) | none | cancel production | did nothing, no refund (runs 1 and 3, sent to the one producing building in run 3). The UI sends this type; its queue index isn't in the payload |
| `Entity` | `CMD_Stop` | none | stop | untested |
| `Entity` | `CMD_Unload` | none | ungarrison a building | untested |
| `Entity` | `CMD_Destroy` | none | delete a building | untested |
| `Entity` | `CMD_CancelConstruction` | none | cancel a foundation | untested |
| `EntityExt` | `CMD_CancelProduction`, `cmdparam` 0 or 1 | queue index | cancel one queued item | did nothing ([run 3][r3]) |
| `EntityPos` | `CMD_RallyPoint` (12) | position | rally | works (seen) |
| `EntityPos` | `CMD_UnloadSquads` | position | ungarrison to a point | untested |
| `EntityEntity` | `CMD_RallyPoint` | entity | rally onto an entity | untested |
| `EntityEntity` | `CMD_Attack` | enemy entity | building attacks | untested |
| `EntityEntity` | `CMD_CancelConstruction` | the foundation | cancel a foundation | untested |
| `EntitySquad` | `CMD_RallyPoint` | squad | rally onto a squad | untested |
| `EntitySquad` | `CMD_Attack` | enemy squad | building attacks | untested |
| `Player` | `PCMD_CancelProduction` | none | cancel production | did nothing (runs 1 and 3) |

## Abilities

Every ability goes through the general ability command: `SCMD_Ability` (72) for squads, `CMD_Ability` (14) for entities. The command event doesn't carry the ability blueprint; it appears in the `GE_AbilityExecuted` event that follows.

Civ variants of an ability differ only in the blueprint name, so one test per function and target kind covers every civ. Find a civ's names in the dump or with `CmdProbe_Find`.

| Function | Ability | Target | Player action | Status |
|---|---|---|---|---|
| `SquadEntityAbility` | `pickup_relic` | relic entity | pick up relic | works |
| `SquadEntityAbility` | `monk_shinto_deposit_sacred_object_jpn` | own mining camp | deposit sacred object (Japanese) | UI |
| `SquadEntityAbility` | `monk_statetree_deposit_relic` | own religious building | deposit relic | untested |
| `SquadEntityAbility` | `villager_repair` | own building | repair | untested |
| `SquadSquadAbility` | `villager_repair` | own squad | repair | untested |
| `SquadPosAbility` | `monk_statetree_drop_relic` | position | drop relic | UI |
| `SquadAbility` | `core_formation_line`, `core_formation_wedge`, `core_formation_spread` | none | set formation | UI |
| `SquadAbility` | `core_unit_death` | none | probably delete; `Squad/SCMD_Destroy` also works | UI |
| `EntityAbility` | `core_market_buy_<res>`, `core_market_sell_<res>` | none; the actor is the market | buy or sell at the market | UI. `PlayerAbility` errors with these |

[r1]: ../data/run_report.md#run-1-2026-11-23-hre-age-ii-no-opponent
[r3]: ../data/run_report.md#run-3-2026-11-24-byzantine-macedonian-and-english-age-iii
[r2]: ../data/run_report.md#run-2-2026-11-24-japanese-monitor-only

No command form of cancel production has worked from script. `Entity_CancelProductionQueueItem(EntityID entity, Integer index)` (index 0 is the item in production) is a script call on the simulation, not a player command; the probe tries it last.
