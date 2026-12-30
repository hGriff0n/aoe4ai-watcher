# `LocalCommand_*`

The functions that send an order as the player would. For each function, command type and ability, this file records whether it works in itself, its arguments and quirks, what was sent and observed, and the journeys it serves. Whether a journey or one of its steps works is decided in [journeys.md](journeys.md), which also [defines the labels](journeys.md#status).

The dump ([`globals.zip`](../../globals.zip)) has 63 functions with this prefix. Signatures come from `Essence_ScarFunctions.api`. A few `*Cheat` build functions are in the `.api` but not in the dump, so they don't exist in the game.

## Evidence

| Name | What it is |
|---|---|
| [run 1][r1], [run 2][r2], [run 3][r3] | Probe sessions, reported in [run_report.md](../data/run_report.md). "Log id=N" points at a result line in that run's log that the report doesn't cover |
| [live 1][l1] | A [live session](../readme.md#live-session) in `game_0085`, HRE, no opponent, also in run_report.md |
| [live 2][l2], [live 3][l3] | Live sessions in `game_0086` (French) and `game_0087` (Templar), no opponent, also in run_report.md |
| [live 4][l4] | A live session in `game_0088`, Ottoman, against an Easy AI whose units took orders from us, also in run_report.md |
| [live 5][l5] | A live session in `game_0089`, English, no opponent, about placing and charging, also in run_report.md |
| [live 6][l6] | A live session in `game_0090`, English, against an Intermediate AI whose units and buildings took orders from us, also in run_report.md |
| [live 7][l7] | A live session in `game_0091`, English, no opponent, about reading state, cancelling and queueing a building's orders, also in run_report.md |
| 12-09 | Recorded game `2026-12-09/15-28-01`: Zhu Xi's Legacy, a Chinese variant, no opponent |
| 12-12 Ottoman | `2026-12-12/08-28-16`: against an Intermediate AI |
| 12-12 English | `2026-12-12/13-51-58`: against an Intermediate AI |
| 12-22 Hard | `2026-12-22/09-50-30`: English against a Hard AI |
| 12-22 Hardest | `2026-12-22/11-52-40`: English against a Hardest AI |
| `game_NNNN` | Earlier recordings, known here only through [recorder-issues.md](../../replay-files/recorder-issues.md#runs). All are solo except `game_0014` (an AI ally) and `game_0015` (an AI opponent) |

The dated games are in the aoe4-ai repo's `data/runs/`, which isn't committed. "Not seen" means in none of the dated games and not mentioned in recorder-issues.md. The recorded games and run 2 show orders the player gave through the UI. Script orders fire no command events ([live 1][l1]), so they show only through their effect. A command event names the command type, the actor and sometimes the target. It doesn't name the blueprint, so a `CMD_BuildSquad` doesn't say which unit, nor the `cmdparam`, so a `CMD_CancelProduction` doesn't say which item was cancelled. It doesn't say whether the order was shift-queued either. AI players fire no command events, but their abilities do appear, so an ability counts as seen from the human player only when the human's own unit or building used it. Units also use some abilities by themselves; where that matters, the row says whether an order was seen.

What the probe's `detail` field reads limits what its results show:

- For unit orders it has two parts, `a/b`: `Squad_IsIdle` and `Squad_HasActiveCommand` for each squad. An idle villager sent to gather goes from `true/false` to `false/true`. An order to a unit that is already busy can't change them.
- For garrisoning it counts squads. A garrisoned squad [stays on the list](../../replay-files/recorder-issues.md#garrison), so the count can't show garrisoning or ungarrisoning.
- For rally points and formations it reads nothing useful.

For the run 3 orders whose check saw no change, the only support is the player's [overall impression](../data/run_report.md#run-3-2026-11-24-byzantine-macedonian-and-english-age-iii) that most steps worked. It names no step, so it doesn't count as evidence for one.

## Arguments

Every function takes the player first, except the two `MultiTarget` ones, which take the caster. The tables leave the player out. `sgroup` and `egroup` are the actors; `target` is an SGroup, an EGroup or a position, as the function's name says.

| Argument | What the probe sent |
|---|---|
| `queued` | `false`: replaces the current order. `true`, to follow the current order, was sent only where a row says so. `EntityPos`, `EntityEntity` and `EntitySquad` take exactly 4 arguments, the player included, and `EntityPosSquad` 5. With one more they raise `invalid number of arguments` ([live 7][l7]), so [a building's rally and attacks can't be queued](journeys.md#queued-orders) |
| `cmdparam` | a number whose meaning depends on the command type: an on flag for `SCMD_HoldPosition`, an order's number for `CMD_CancelProduction` |
| `skipCostAndPrereq` | `false`: costs and requirements apply |
| `instant` | `false` |
| `payOnApply` | `true`: charged once a villager gets near the foundation, [roughly 5 to 7 m from its edge](../data/run_report.md#live-session-5-2026-12-26-english-age-i-no-opponent) (inferred). `false`: never charged ([live 4][l4]) |
| `reverseMove`, `split` | `false` |
| `acceptableProximity` | `0` |
| `bCheckFOW`, `bStationary`, `bOverLoad` | `false` |
| `planName` | `""` |
| `dest` | the player itself |
| `facingPos` | a point from the builder toward the site |

## Functions

"Per command" means the status depends on the command type or ability.

### Squad functions

| Function | Arguments | Status | Evidence | Journeys |
|---|---|---|---|---|
| `LocalCommand_Squad` | `sgroup, squadCommand, queued` | per command | see [Command types](#command-types) | [hold or stop](journeys.md#hold-or-stop), [move sheep](journeys.md#move-or-stop-sheep-by-hand), [delete](journeys.md#delete-my-own-unit-or-building) |
| `LocalCommand_SquadExt` | `sgroup, squadCommand, cmdparam, queued` | per command | see [Command types](#command-types) | [hold or stop](journeys.md#hold-or-stop) |
| `LocalCommand_SquadPos` | `sgroup, squadCommand, target, queued` | per command | see [Command types](#command-types) | [attack-move](journeys.md#attack-move), [attack ground](journeys.md#attack-the-ground), [patrol](journeys.md#patrol), [ungarrison ram](journeys.md#ungarrison-units-from-a-ram) |
| `LocalCommand_SquadPosExt` | `sgroup, squadCommand, target, cmdparam, queued` | Untested | never sent | none |
| `LocalCommand_SquadEntity` | `sgroup, squadCommand, target, queued` | per command | see [Command types](#command-types) | [reassign](journeys.md#reassign-villagers-to-a-resource), [garrison](journeys.md#garrison-villagers-in-the-nearest-building), [trade](journeys.md#run-a-trade-route), [add builders](journeys.md#add-builders-to-a-foundation) |
| `LocalCommand_SquadEntityExt` | `sgroup, squadCommand, target, cmdparam, queued` | Untested | never sent | none |
| `LocalCommand_SquadEntityBool` | `sgroup, squadCommand, target, cmdparam, queued` | Untested | never sent | none |
| `LocalCommand_SquadSquad` | `sgroup, squadCommand, target, queued` | per command | see [Command types](#command-types) | [hunt and eat](journeys.md#hunt-deer-or-eat-sheep-and-carcasses), [reposition](journeys.md#reposition-or-retreat-units), [garrison ram](journeys.md#garrison-units-inside-a-ram) |
| `LocalCommand_SquadSquadExt` | `sgroup, squadCommand, target, cmdparam, queued` | Untested | never sent | none |
| `LocalCommand_SquadEntityLoad` | `sgroup, squadCommand, target, bOverLoad, queued` | Inconclusive | `SCMD_Load`, `bOverLoad` and `queued` `false`, only ever sent 3 s or more after `SquadEntity/SCMD_Load` ([run 1][r1], [run 3][r3]). That call garrisons alone ([live 1][l1]), so the pair's success shows nothing about this one | [garrison](journeys.md#garrison-villagers-in-the-nearest-building) |
| `LocalCommand_SquadSquadLoad` | `sgroup, squadCommand, target, bOverLoad, queued` | Untested | never sent | [garrison ram](journeys.md#garrison-units-inside-a-ram) |
| `LocalCommand_SquadMovePos` | `sgroup, target, queued, reverseMove, split, acceptableProximity` | Works | All flags `false`, proximity `0`. The unit moved toward the point ([run 1][r1], [run 3][r3]). In run 1 it was a scout sent to the map centre, and whether that was in the fog wasn't noted. In run 3 a cheat had removed the fog. The gameshim library sends this one. In [live 2][l2] it moved a scout to ground out of sight, and sheep. In [live 4][l4] it moved an AI seat's scout, sent for that seat. With `queued` `true` a soldier walked to two points in turn, and a monk moved onto a holy site captured it ([live 7][l7]) | [scout](journeys.md#move-a-scout-into-fog-of-war), [reposition](journeys.md#reposition-or-retreat-units), [move sheep](journeys.md#move-or-stop-sheep-by-hand), [holy site](journeys.md#capture-a-holy-site-convert-or-heal), [house then camp](journeys.md#build-a-house-then-a-mining-camp-with-one-villager) |
| `LocalCommand_SquadMovePosFacing` | `sgroup, target, facing, queued, reverseMove, split, acceptableProximity` | Untested | never sent | [reposition](journeys.md#reposition-or-retreat-units) |
| `LocalCommand_SquadRetreatPos` | `sgroup, target, queued, allowNonInteractiveStages` | Untested | AoE4 has no retreat button; a plain move does the job | [reposition](journeys.md#reposition-or-retreat-units) |
| `LocalCommand_SquadPath` | `pSGroup, pathName, pathIndex, bFromClosest, loopType, bAttackMove, pauseTime, bMoveForward, queued` | Untested | Follows a named path, which a map script has to define | [patrol](journeys.md#patrol) |
| `LocalCommand_SquadAttackMovePos` | `sgroup, squadCommand, target, planName, queued, split` | Failed | `SCMD_AttackMove`, `planName` `""`, flags `false`: the squad didn't move in 3 s ([run 1][r1]). Use `SquadPos/SCMD_AttackMove` | [attack-move](journeys.md#attack-move) |
| `LocalCommand_SquadPositionAttack` | `sgroup, target, bCheckFOW, bStationary, planName, queued` | Failed | A mangonel walked to the point instead of firing at it ([live 1][l1]). See [Attacking the ground](#attacking-the-ground). Use `SquadPos/SCMD_Attack` | [attack ground](journeys.md#attack-the-ground) |
| `LocalCommand_SquadEntityAttack` | `sgroup, target, bCheckFOW, bStationary, planName, queued` | Untested | never sent. `SquadEntity/SCMD_Attack` does the job | [attack](journeys.md#attack-a-chosen-unit-or-building) |
| `LocalCommand_SquadSquadAttack` | `sgroup, target, bCheckFOW, bStationary, planName, queued` | Untested | never sent. `SquadSquad/SCMD_Attack` does the job | [attack](journeys.md#attack-a-chosen-unit-or-building) |
| `LocalCommand_SquadAbility` | `sgroup, abilityPBG, skipCostAndPrereq, queued` | per command | see [Abilities](#abilities) | [formation](journeys.md#change-formation), [ability](journeys.md#use-a-unit-or-building-ability) |
| `LocalCommand_SquadPosAbility` | `sgroup, pos, abilityPBG, skipCostAndPrereq, queued` | per command | see [Abilities](#abilities) | [relic](journeys.md#pick-up-and-deposit-a-relic), [ability](journeys.md#use-a-unit-or-building-ability) |
| `LocalCommand_SquadEntityAbility` | `sgroup, target, abilityPBG, skipCostAndPrereq, queued` | per command | see [Abilities](#abilities) | [relic](journeys.md#pick-up-and-deposit-a-relic), [repair building](journeys.md#repair-a-building), [scout's sheep](journeys.md#drop-off-the-scouts-sheep-at-a-town-center), [ability](journeys.md#use-a-unit-or-building-ability) |
| `LocalCommand_SquadSquadAbility` | `sgroup, target, abilityPBG, skipCostAndPrereq, queued` | per command | see [Abilities](#abilities) | [drop off](journeys.md#force-villagers-to-drop-off), [garrison](journeys.md#garrison-villagers-in-the-nearest-building), [return to work](journeys.md#ungarrison-and-return-to-previous-work), [repair siege](journeys.md#repair-a-ram-or-siege-with-villagers), [holy site, convert, heal](journeys.md#capture-a-holy-site-convert-or-heal), [ability](journeys.md#use-a-unit-or-building-ability) |
| `LocalCommand_SquadMultiTargetAbility` | `SquadID caster, vector<ConstTargetHandle> targets, abilityPBG, skipCostAndPrereq, queued` | Untested | Takes a squad, not an SGroup, and a list of target handles | none |
| `LocalCommand_SquadUpgrade` | `sgroup, upgrade, instant, queued` | Untested | No journey found that upgrades a squad | none |
| `LocalCommand_SquadSetCombatStance` | `sgroup, stanceType, queued` | Inconclusive | Sent with three stances to an idle squad: no change (run 1 log, id=20 to 22), but the check can't see a stance. AoE4 has no stance button ([run 2][r2]), so no journey needs it | none |
| `LocalCommand_SquadSetWeaponPreference` | `sgroup, weaponPreference, queued` | Untested | Weapon swaps are abilities | none |
| `LocalCommand_BeginSendingSquadCommandsAsFormation` | not in the `.api`, so unknown | Untested | The game wraps every player squad order in the matching `PCMD_FormationSquadGroupCreateBegin` (146) and `…End` (148) ([run 2][r2]). Script orders work without them, so they probably only set how a group moves together | [reposition](journeys.md#reposition-or-retreat-units), [formation](journeys.md#change-formation) |
| `LocalCommand_EndSendingSquadCommandsAsFormation` | not in the `.api`, so unknown | Untested | As above | [reposition](journeys.md#reposition-or-retreat-units), [formation](journeys.md#change-formation) |

### Entity functions

| Function | Arguments | Status | Evidence | Journeys |
|---|---|---|---|---|
| `LocalCommand_Entity` | `egroup, entityCommand` | per command | see [Command types](#command-types) | [cancel production](journeys.md#cancel-a-queued-unit-or-research), [cancel foundation](journeys.md#cancel-a-foundation), [ungarrison](journeys.md#ungarrison-and-return-to-previous-work), [delete](journeys.md#delete-my-own-unit-or-building) |
| `LocalCommand_EntityExt` | `egroup, entityCommand, cmdparam, queued` | per command | see [Command types](#command-types) | [cancel production](journeys.md#cancel-a-queued-unit-or-research) |
| `LocalCommand_EntityPos` | `egroup, entityCommand, target` | per command | see [Command types](#command-types) | [queue military](journeys.md#queue-military-units-and-rally-them-to-a-point), [rally](journeys.md#change-a-rally-or-rally-onto-a-friendly-unit), [ungarrison](journeys.md#ungarrison-and-return-to-previous-work) |
| `LocalCommand_EntityPosSquad` | `egroup, entityCommand, target, sgroup` | Untested | sent only with one argument too many, which it refused ([live 7][l7]) | none |
| `LocalCommand_EntityEntity` | `egroup, entityCommand, target` | per command | see [Command types](#command-types) | [queue villagers](journeys.md#queue-villagers-and-rally-them-to-a-resource), [rally](journeys.md#change-a-rally-or-rally-onto-a-friendly-unit), [cancel foundation](journeys.md#cancel-a-foundation) |
| `LocalCommand_EntitySquad` | `egroup, entityCommand, target` | per command | see [Command types](#command-types) | [rally](journeys.md#change-a-rally-or-rally-onto-a-friendly-unit), [aim a tower](journeys.md#attack-a-chosen-unit-or-building) |
| `LocalCommand_EntityBuildSquad` | `egroup, squadPbg` | Works | Villager at a town center: queue `0->1` ([run 3][r3]), food spent ([run 1][r1]). Spearman at a barracks, trade cart at a market, mangonel at a siege workshop and prelate at a landmark, and several buildings in one script ([live 1][l1]). The spearmen of runs 1 and 3 went to town centers, or to producers that may not have included a barracks, and none took them. Players send `CMD_BuildSquad` (3) ([run 2][r2]). Sent as food allowed, it kept a town center making villagers with no gap ([live 2][l2]). It also trained villagers for an AI seat ([live 6][l6]) | [queue villagers](journeys.md#queue-villagers-and-rally-them-to-a-resource), [queue military](journeys.md#queue-military-units-and-rally-them-to-a-point), [keep producing](journeys.md#keep-buildings-producing-without-a-break) |
| `LocalCommand_EntityUpgrade` | `egroup, upgrade, instant, queued` | Works | `upgrade_unit_spearman_2` at a barracks, `false, false`: `GE_UpgradeStart` on the same tick ([live 1][l1]). [Run 3][r3]'s mill technology, sent to a building that may not have been a mill, queued nothing. Players send `CMD_Upgrade` (16) ([run 2][r2]). `upgrade_siege_engineers` at a blacksmith completed ([live 2][l2]). `upgrade_age_dark_com_1_tem` at a town center started and was charged; the game ended before it finished ([live 3][l3]) | [research](journeys.md#research-a-technology), [age up](journeys.md#age-up) |
| `LocalCommand_EntityAbility` | `egroup, abilityPBG, skipCostAndPrereq, queued` | per command | see [Abilities](#abilities) | [market](journeys.md#buy-or-sell-at-the-market), [switch production](journeys.md#switch-what-a-building-produces), [ability](journeys.md#use-a-unit-or-building-ability) |
| `LocalCommand_EntityPosAbility` | `egroup, pos, abilityPBG, skipCostAndPrereq, queued` | Untested | never sent | [ability](journeys.md#use-a-unit-or-building-ability) |
| `LocalCommand_EntityPosDirAbility` | `egroup, pos, dir, abilityPBG, skipCostAndPrereq, queued` | Untested | never sent | [ability](journeys.md#use-a-unit-or-building-ability) |
| `LocalCommand_EntityTargetEntityAbility` | `egroup, EntityID entityTarget, abilityPBG, skipCostAndPrereq, queued` | Untested | The target is one `EntityID`, not an EGroup | [ability](journeys.md#use-a-unit-or-building-ability) |
| `LocalCommand_EntityTargetSquadAbility` | `egroup, SquadID squadTarget, abilityPBG, skipCostAndPrereq, queued` | Untested | The target is one `SquadID`, not an SGroup | [ability](journeys.md#use-a-unit-or-building-ability) |

### Player functions

| Function | Arguments | Status | Evidence | Journeys |
|---|---|---|---|---|
| `LocalCommand_Player` | `dest, playerCommand` | per command | see [Command types](#command-types) | [cancel production](journeys.md#cancel-a-queued-unit-or-research), [surrender](journeys.md#surrender) |
| `LocalCommand_PlayerExt` | `dest, playerCommand, cmdparam, queued` | per command | see [Command types](#command-types) | [surrender](journeys.md#surrender) |
| `LocalCommand_PlayerPos` | `dest, playerCommand, pos` | per command | see [Command types](#command-types) | none |
| `LocalCommand_PlayerPosExt` | `dest, playerCommand, pos, cmdparam, queued` | per command | see [Command types](#command-types) | [place](journeys.md#place-a-building) |
| `LocalCommand_PlayerEntity` | `dest, playerCommand, target` | per command | see [Command types](#command-types) | [cancel production](journeys.md#cancel-a-queued-unit-or-research) |
| `LocalCommand_PlayerUpgrade` | `upgrade, instant, queued` | Works | For a civ special that the game adds to the player UI: `upgrade_timariots_ott`, an Ottoman vizier point, with `false, false` completed on the same tick, spent the point and gave its free unit ([live 4][l4]). Players send `PCMD_Upgrade` (130) for the vizier points. [Run 3][r3] sent it for a mill technology, right after `EntityUpgrade`, and nothing was queued on the selected building. An upgrade that a building offers goes through `EntityUpgrade` | [civ-specific](journeys.md#use-civ-specific-buttons-and-abilities), [research](journeys.md#research-a-technology) |
| `LocalCommand_PlayerAbility` | `dest, abilityPBG, skipCostAndPrereq` | Inconclusive | Sent only with market abilities, and raised "Player doesn't own ability" (run 1 log, id=31 and 32). The market owns those, so they can't be sent this way. No player-owned ability has been tried | [market](journeys.md#buy-or-sell-at-the-market), [ability](journeys.md#use-a-unit-or-building-ability) |
| `LocalCommand_PlayerPosAbility` | `dest, pos, abilityPBG, skipCostAndPrereq` | Untested | never sent | [ability](journeys.md#use-a-unit-or-building-ability) |
| `LocalCommand_PlayerPosDirAbility` | `dest, pos, dir, abilityPBG, skipCostAndPrereq` | Untested | never sent | [ability](journeys.md#use-a-unit-or-building-ability) |
| `LocalCommand_PlayerMultiTargetAbility` | `caster, vector<ConstTargetHandle> targets, abilityPBG, skipCostAndPrereq` | Untested | Takes a list of target handles | none |
| `LocalCommand_PlayerSquadConstructBuilding` | `sgroup, ebp, position, facingPos, queued` | Works | One villager, one house, `queued` `false`: a new foundation ([run 3][r3]). A mining camp with one villager, and a barracks and two landmarks with 3 villagers ([live 1][l1]). A bad site or a wrong blueprint is turned down without an error: run 1's map centre (log id=5), and in live 1 two mining-camp sites and a landmark site. A builder standing exactly on the site makes `facingPos` degenerate. With `queued` `true`, one villager built a barracks and then a house, and placed 8 farms; a spearman placed a ram from the entity blueprint `unit_ram_3_fre` ([live 2][l2]). A blocked site near a gold deposit is turned down too. **It places and builds, but doesn't charge**: no foundation took any resources (live 1, live 2), while the player's own were charged. `Build` therefore takes the cost in the same script with [`Player_GiftResource`](other-channels.md#direct-state-functions). The game then adds no charge of its own when the builder arrives, and refunds nothing on a cancel ([live 5][l5], [live 6][l6]) | [place](journeys.md#place-a-building), [house then camp](journeys.md#build-a-house-then-a-mining-camp-with-one-villager), [farms](journeys.md#place-several-farms-with-many-villagers), [build a ram](journeys.md#build-a-ram-with-military-units), [age up](journeys.md#age-up) |
| `LocalCommand_PlayerPlaceAndConstructEntitiesPlanned` | `ebp, position, facingPos, queued, payOnApply` | Works | It places a foundation on the same tick and takes no builders: send them with `SquadEntity/SCMD_BuildStructure`. **With `payOnApply` `true` it charges late**: a house's 50 wood went only when the first villager was 8.9 m from its middle, 97 ticks after the placement. With `false` a market was built and never charged ([live 4][l4]). The distance differs with the building and the side the villager comes from, so it is probably counted from the footprint's edge, roughly 5 to 7 m (inferred). Cancelled before the charge, it costs and refunds nothing; after it, the whole cost comes back on the same tick. `queued` `true` doesn't charge on placement either ([live 5][l5]). Landmarks, farms and rams weren't tried. At the map centre it placed nothing (run 1 log, id=5), where the ground may have been unbuildable or out of sight | [place](journeys.md#place-a-building) |
| `LocalCommand_PlayerSquadConstructFence` | `sgroup, ebp, posStart, posEnd, queued` | Works | With `building_defense_palisade_hre`: 5 segments and 2 bastions, with no gap ([live 1][l1]). With the generic `building_defense_palisade` it built nothing ([run 3][r3]). `building_defense_palisade_fre` built 80 m with no gap, from 4 m inside the map edge; from 1 m inside it placed nothing ([live 2][l2]). It doesn't charge either (live 1, live 2), so the library's [`Build`](../../../interface.md#building) takes the cost | [wall and gate](journeys.md#build-a-wall-with-a-gate) |
| `LocalCommand_PlayerSquadConstructSlottedSpline` | `sgroup, ebp, posStart, posEnd, queued` | Inconclusive | Sent once, with the generic `building_defense_palisade` ([run 3][r3]), which `PlayerSquadConstructFence` can't build either | [wall and gate](journeys.md#build-a-wall-with-a-gate) |
| `LocalCommand_PlayerSquadConstructSlottedSplineDependent` | `sgroup, ebp, position, facingPos, queued` | Untested | "Dependent entity" may mean a gate or tower on a wall (inferred from the name) | [wall and gate](journeys.md#build-a-wall-with-a-gate) |
| `LocalCommand_PlayerSquadConstructSlottedSplineReplacer` | `sgroup, ebp, position, facingPos, queued` | Untested | "Replacer entity" may mean a gate that replaces a wall piece (inferred from the name) | [wall and gate](journeys.md#build-a-wall-with-a-gate) |
| `LocalCommand_PlayerSquadConstructField` | `sgroup, ebp, posStart, posEnd, queued` | Untested | Whether AoE4 farms are "fields" is unknown | [farms](journeys.md#place-several-farms-with-many-villagers) |
| `LocalCommand_PlayerPlaceAndConstructFencePlanned` | `ebp, posStart, posEnd, queued, payOnApply` | Works | With `building_defense_palisade_ott` and `payOnApply` `true`: 3 segments and 2 bastions on the same tick. It takes no builders and charges late, as the call for buildings does: 7 wood three times, 4 to 6 ticks after the villagers were sent from nearby ([live 4][l4]). `false` wasn't tried | [wall and gate](journeys.md#build-a-wall-with-a-gate) |
| `LocalCommand_PlayerPlaceAndConstructSlottedSplinePlanned` | `ebp, posStart, posEnd, queued, payOnApply` | Untested | never sent | [wall and gate](journeys.md#build-a-wall-with-a-gate) |
| `LocalCommand_PlayerPlaceAndConstructSlottedSplineConstructed` | `ebp, posStart, posEnd, queued, payOnApply` | Untested | "Constructed" may mean it appears finished, which no player order does | [wall and gate](journeys.md#build-a-wall-with-a-gate) |
| `LocalCommand_Init` | not in the `.api`, so unknown | not a command | Out of scope | none |

## Command types

Numbers are the enum values. `P` is the player.

The dump has 56 `SCMD_*` values for squads, 61 `CMD_*` for entities and 22 `PCMD_*` for players. The `.api` names only `DefaultAction`, `Stop`, `Destroy`, `BuildSquad`, `CancelProduction`, `RallyPoint` and `AttackForced` as valid for `LocalCommand_Entity`. Many other `CMD_*` values (`Death`, `Stun`, `Projectile`, `KnockedBack`) look like engine-internal states, and some `PCMD_*` ones are cheats or AI controls (`Cheat*`, `AIPlayer*`). A value that no player action maps to isn't worth sending.

| Call | Order | Status | Evidence | Journeys |
|---|---|---|---|---|
| `SquadPos(P, sg, SCMD_Move, pos, false)` | move | Player only | Players send type 62 ([run 2][r2]). A player moved sheep with 20 of them in 12-09. `SquadMovePos` does the same from script | [reposition](journeys.md#reposition-or-retreat-units), [move sheep](journeys.md#move-or-stop-sheep-by-hand) |
| `SquadPos(P, sg, SCMD_AttackMove, pos, false)` | attack-move | Works | The squad moved, with no enemy there to fight ([run 1][r1]). A spearman sent to a point behind the enemy town center fought an enemy scout on the way, which was killed. The spearman was killed too, before it reached the point ([live 4][l4], from the recording). Players send type 71, one for up to 60 squads | [attack-move](journeys.md#attack-move) |
| `SquadPos(P, sg, SCMD_Attack, pos, false)` | attack the ground | Works | A mangonel fired at the point ([live 1][l1]). Players send type 67 with a position target (live 1) | [attack ground](journeys.md#attack-the-ground) |
| `SquadPos(P, sg, SCMD_AddPatrolPoint, pos, false)` | patrol | Works | One call patrols between the squad and the point ([run 3][r3]). Players send type 116 and no `SCMD_Patrol` | [patrol](journeys.md#patrol) |
| `SquadPos(P, sg, SCMD_Patrol, pos, false)`, then `SCMD_AddPatrolPoint` | patrol | Probably | The squad moved toward the point, but both points were the map centre (run 1 log, id=26). The first call isn't needed | [patrol](journeys.md#patrol) |
| `SquadPos(P, sg, SCMD_UnloadSquads, pos, false)` | unload a ram or transport | Works | Type 75. A ram let both spearmen out toward the point ([live 2][l2]) | [ungarrison ram](journeys.md#ungarrison-units-from-a-ram) |
| `SquadEntity(P, sg, SCMD_Gather, eg, false)` | gather | Works | Three idle villagers started on wood ([run 1][r1]) and one on berries ([run 3][r3]); idle villagers on a tree and on gold ([live 1][l1]); 8 villagers each onto its own farm, one call per villager in one script, and queued after a building ([live 2][l2]). Busy villagers were sent to food (run 1) and gold (run 3), where the check can't see a change. Players send type 105 | [reassign](journeys.md#reassign-villagers-to-a-resource) |
| same, onto an own drop-off building | drop off | Works | Villagers walked to a mining camp and dropped off, then stood idle ([live 1][l1]). Players sent it onto their own town center: 4 times in 12-12 English, 9 in 12-12 Ottoman, once in 12-22 Hard and 5 in 12-22 Hardest, probably to drop off (inferred: those recordings don't show what a villager carries) | [drop off](journeys.md#force-villagers-to-drop-off) |
| `SquadEntity(P, sg, SCMD_Load, eg, false)` | garrison in a building | Works | Alone, with `queued` `true` after a relic deposit: a prelate went into the Aachen Chapel ([live 1][l1]). Villagers garrisoned after this and `SquadEntityLoad` ([run 1][r1]). Players send type 73 | [garrison](journeys.md#garrison-villagers-in-the-nearest-building) |
| `SquadEntity(P, sg, SCMD_BuildStructure, eg, false)` | build or join a foundation | Works | Villagers joined a foundation being built, and finished one that was nearly done ([live 2][l2]). Sent onto a mill with farms placed around it, 8 villagers went on to build and work the farms by themselves. It also sends the builders to foundations placed without any, one villager per piece for a wall ([live 4][l4]). Players send type 65, in all five dated games. In 12-12 English extra units joined a ram's construction with it | [add builders](journeys.md#add-builders-to-a-foundation), [farms](journeys.md#place-several-farms-with-many-villagers), [build a ram](journeys.md#build-a-ram-with-military-units) |
| `SquadEntity(P, sg, SCMD_Trade, eg, false)` | trade | Player only | Type 108, onto a neutral trade post ([run 2][r2]). A trade cart rallied onto the post traded without it ([live 1][l1]) | [trade](journeys.md#run-a-trade-route) |
| `SquadEntity(P, sg, SCMD_Attack, eg, false)` | attack a building | Works | A scout hurt a house ([live 4][l4]). Players send type 67, in all four dated games with an opponent | [attack](journeys.md#attack-a-chosen-unit-or-building) |
| `SquadEntity(P, sg, SCMD_DefaultAction, eg, false)` | right-click | Inconclusive | Sent for repair, 3 s after `villager_repair`, to a villager that was already busy ([run 3][r3]; the log shows both calls). `villager_repair` does the job | [repair building](journeys.md#repair-a-building), [repair siege](journeys.md#repair-a-ram-or-siege-with-villagers) |
| `SquadEntity(P, sg, SCMD_PickUpSimItem, eg, false)` | pick up a relic | Failed | The monk stayed idle ([run 1][r1]). Use `pickup_relic` | [relic](journeys.md#pick-up-and-deposit-a-relic) |
| `SquadSquad(P, sg, SCMD_Move, sg2, false)` | follow a unit | Works | The scout moved ([run 1][r1]) | [reposition](journeys.md#reposition-or-retreat-units) |
| `SquadSquad(P, sg, SCMD_Gather, sg2, false)` | gather a sheep, deer or carcass | Works | Villagers busy on wood went to a herded sheep and gathered it ([live 1][l1]). A villager was sent onto a sheep's carcass ([live 2][l2]). Run 3's villager was already busy, where the check can't see a change. Players send type 105 onto the squad of a sheep ([run 2][r2]), of a live deer (12-09, 12-12 Ottoman, 12-22 Hard) and of a sheep's or deer's carcass (all five dated games). Boar not seen. The recording lists wild animals and their carcasses under [entity IDs](../../../codemap/gamemod/aoe4ai2/recorder.md#entity-fields), and only herded sheep and theirs under squad IDs, so a script aiming at a recorded deer has to get its squad first, with `Entity_GetSquad`, as the attack on a boar below did | [hunt and eat](journeys.md#hunt-deer-or-eat-sheep-and-carcasses) |
| `SquadSquad(P, sg, SCMD_Attack, sg2, false)` | attack a unit | Works | A scout hurt a ram of another player's ([live 4][l4]). On a wild animal: villagers sent onto a boar's squad hurt it, and killed it with some steering by the player ([live 2][l2]). Players send type 67, in all four dated games with an opponent | [hunt](journeys.md#hunt-deer-or-eat-sheep-and-carcasses), [attack](journeys.md#attack-a-chosen-unit-or-building) |
| `SquadSquad(P, sg, SCMD_Load, sg2, false)` | load into a ram or siege | Works | Two spearmen got into a field-built French ram ([live 2][l2]). Players send type 73, archers and handcannoneers onto mangonels (12-12 Ottoman) | [garrison ram](journeys.md#garrison-units-inside-a-ram) |
| `Squad(P, sg, SCMD_Stop, false)` | stop | Works | A scout stopped partway, sent about 1 s after a move ([live 1][l1]). Runs 1 and 3 sent it only to idle squads. Players send type 63, in all five dated games, 22 times to sheep in 12-09. From script it also stopped a walking sheep ([live 2][l2]) | [hold or stop](journeys.md#hold-or-stop), [move sheep](journeys.md#move-or-stop-sheep-by-hand) |
| `Squad(P, sg, SCMD_HoldPosition, false)` | hold position | Failed | Sent three times to an idle spearman: `Squad_IsHoldingPosition` stayed false ([live 2][l2]). Runs 1 and 3 sent it only to idle squads, where their check shows nothing. Use the row below | [hold or stop](journeys.md#hold-or-stop) |
| `SquadExt(P, sg, SCMD_HoldPosition, 1, false)` | hold position | Works | The same spearman held, and `Squad_IsHoldingPosition` was true ([live 2][l2]). `0` may turn it off (untried). Players send type 109, in four dated games | [hold or stop](journeys.md#hold-or-stop) |
| `Squad(P, sg, SCMD_Destroy, false)` | delete a unit | Works | The scout was gone ([run 1][r1]). Players' deletes appear to go through `core_unit_death` | [delete](journeys.md#delete-my-own-unit-or-building) |
| `Squad(P, sg, SCMD_CancelQueuedCommand, false)` | drop a queued order | Untested | Type 112 | none |
| `Entity(P, eg, CMD_CancelProduction)` | cancel production | Failed | No change, no refund (runs [1][r1] and [3][r3], [live 2][l2]). It names no item. Players send type 5, and did so for research in `game_0016`, where a [real `GE_UpgradeCancelled`](../../replay-files/recorder-issues.md#misleading-events) followed | [cancel production](journeys.md#cancel-a-queued-unit-or-research) |
| `EntityExt(P, eg, CMD_CancelProduction, n, false)` | cancel one item | Works | `n` is the item's running number among the orders that building has accepted, from 1, not its place in the queue. Finished and cancelled orders count, refused ones don't ([live 7][l7]). 1 to 8 refunded four queued spearmen, then 7 and 6 one each, and 2 an upgrade that was a blacksmith's second order ([live 2][l2]). `0` did nothing (live 2). [Run 3][r3]'s `0` and `1` did nothing either: `0` names no item, and `1` fails once the building's first order is finished, which it may have been by then (inferred) | [cancel production](journeys.md#cancel-a-queued-unit-or-research) |
| `Player(P, P, PCMD_CancelProduction)` | cancel production | Failed | No change (runs 1 and 3). It names no item | [cancel production](journeys.md#cancel-a-queued-unit-or-research) |
| `PlayerEntity(P, P, PCMD_CancelProduction, eg)` | cancel production | Failed | No refund ([live 2][l2]). It names no item | [cancel production](journeys.md#cancel-a-queued-unit-or-research) |
| `Entity(P, eg, CMD_CancelConstruction)` | cancel a foundation | Works | A landmark's foundation was gone about 1 s after building began ([live 2][l2]). It refunds exactly what the game charged: the whole cost of a `Planned` placement after its late charge, and nothing for one the game never charged, `PlayerSquadConstructBuilding`'s included ([live 5][l5]). Players send type 56, in all five dated games and `game_0013`; in [live 4][l4] the player's own cancel gave back the whole cost | [cancel foundation](journeys.md#cancel-a-foundation) |
| `EntityEntity(P, eg, CMD_CancelConstruction, eg2)` | cancel a foundation | Untested | The probe's `cancel` sends it before the form above, which has fewer unknowns | [cancel foundation](journeys.md#cancel-a-foundation) |
| `Entity(P, eg, CMD_Unload)` | empty a building | Inconclusive | Sent alone to a landmark holding a prelate: it was still inside about 6 s later ([live 1][l1]). It may need the position the call below takes, or the building may not allow it. Runs 1 and 3 sent it paired with the call below. Not seen from a player | [ungarrison](journeys.md#ungarrison-and-return-to-previous-work) |
| `EntityPos(P, eg, CMD_UnloadSquads, pos)` | empty a building toward a point | Works | The prelate came out to the point ([live 1][l1]). Players send type 20 (12-12 Ottoman, [live 6][l6]) | [ungarrison](journeys.md#ungarrison-and-return-to-previous-work) |
| `Entity(P, eg, CMD_Destroy)` | delete a building | Works | A finished barracks was gone within 1 s ([live 2][l2]). Type 2 | [delete](journeys.md#delete-my-own-unit-or-building) |
| `Entity(P, eg, CMD_Stop)` | stop a building | Untested | Type 1 | none |
| `EntityPos(P, eg, CMD_RallyPoint, pos)` | rally to a point | Works | Seen ([run 1][r1]). Players send type 12 | [queue military](journeys.md#queue-military-units-and-rally-them-to-a-point), [rally](journeys.md#change-a-rally-or-rally-onto-a-friendly-unit) |
| `EntityEntity(P, eg, CMD_RallyPoint, eg2)` | rally to a resource, relic or building | Works | A town center onto gold, a landmark onto a holy site and a market onto a trade post: the new villagers gathered, the prelate captured the site and the trade cart traded ([live 1][l1]). Villagers also gathered from trees set this way ([live 2][l2]). Players send type 12 with an entity target: a resource, a relic, an own building and the building itself (12-09), and once an enemy building (12-22 Hardest) | [queue villagers](journeys.md#queue-villagers-and-rally-them-to-a-resource), [rally](journeys.md#change-a-rally-or-rally-onto-a-friendly-unit) |
| `EntitySquad(P, eg, CMD_RallyPoint, sg)` | rally to a unit | Works | New villagers gathered the sheep's carcass they were rallied onto, and a new monk walked to a hurt villager. Onto a ram, the new unit walks there but doesn't get in ([live 2][l2]). It also set the rally of an AI seat's town center ([live 6][l6]). Players send type 12 with a squad target (12-09) | [rally](journeys.md#change-a-rally-or-rally-onto-a-friendly-unit) |
| `EntitySquad(P, eg, CMD_AttackForced, sg)` | aim a tower, keep or town center | Works | Type 22. A player can shift-queue it; this call can't ([live 7][l7]). An outpost's fire moved from the villager it had picked to the farthest one, 24 m away ([live 6][l6]) | [attack](journeys.md#attack-a-chosen-unit-or-building) |
| `EntitySquad(P, eg, CMD_Attack, sg)`, `EntitySquad(P, eg, CMD_AttackFromHold, sg)` | aim a tower, keep or town center | Failed | Types 10 and 34. The outpost kept shooting nearer villagers ([live 6][l6]). The target can't be given through `EntityEntity`: `EGroup_Add` refuses a squad's member | [attack](journeys.md#attack-a-chosen-unit-or-building) |
| `Player(P, P, PCMD_Surrender)` | surrender | Inconclusive | The surrender showed in the game's chat, but the game went on ([live 1][l1]). It had no other player, and the command probably only [marks the player](other-channels.md#how-a-surrender-runs). Type 141 | [surrender](journeys.md#surrender) |
| `PlayerExt(P, P, PCMD_Surrender, 1, false)` | surrender | Inconclusive | `Player_IsSurrendered` became true, but the game went on, again with no opponent ([live 2][l2]). The game's own [`Surrender_OnSurrenderMatchRequested()`](other-channels.md#network-events-and-game-scripts), sent after it, ended the game | [surrender](journeys.md#surrender) |
| `PCMD_PlaceAndConstructEntities` through `Player`, `PlayerPos`, `PlayerEntity`, `PlayerExt` and `PlayerPosExt` | place a building | Failed | Type 123. 19 forms did nothing on a site where the `Planned` call then placed a house, with the house blueprint's `PropertyBagGroupID`, 0, 1 and the builder's squad ID as `cmdparam` ([live 5][l5]). None has a place for the blueprint, the builders and the facing together | [place](journeys.md#place-a-building) |
| `PlayerExt(P, dest, PCMD_ResourceDonation, amount, false)` | tribute | Untested | Type 124. Nothing says how the resource type is passed | none: only for team games |

A player's build order is `PCMD_PlaceAndConstructEntities` (123), one event per builder ([run 2][r2], [recorder-issues](../../replay-files/recorder-issues.md#misleading-events)). It is charged on the tick it fires, and it sends the selected villagers ([live 4][l4]). No `LocalCommand_*` function carries that name except the `Planned` ones, and no single call does both, so `Build` [takes the cost itself](journeys.md#place-a-building).

## Abilities

Squad abilities are sent as `SCMD_Ability` (72) and entity abilities as `CMD_Ability` (14). The command event doesn't name the ability; the `GE_AbilityExecuted` that follows does. Civ variants differ only in blueprint name.

| Call | Ability | Status | Evidence | Journeys |
|---|---|---|---|---|
| `SquadEntityAbility(P, sg, eg, bp, false, false)` | `pickup_relic` | Works | The monk went from idle to busy ([run 1][r1]) | [relic](journeys.md#pick-up-and-deposit-a-relic) |
| same | `villager_repair` | Works | A villager repaired a damaged house from 730 to 750 `hp` ([live 4][l4]). In [run 3][r3] the villager was already busy, and the house may not have been damaged | [repair building](journeys.md#repair-a-building) |
| same | `monk_statetree_deposit_relic` | Works | Into a landmark ([live 1][l1]). Sent with `queued` `true` after the pickup, it didn't deposit. Players use it in 12-12 Ottoman, and it fired at a pagoda in the solo games `game_0011` and `game_0012` | [relic](journeys.md#pick-up-and-deposit-a-relic) |
| same | `monk_shinto_deposit_sacred_object_jpn` | Player only | [Run 2][r2] | [relic](journeys.md#pick-up-and-deposit-a-relic) |
| same | `scout_drop_off_herd_at_entity` | Works | A scout led 4 sheep, and later 5, to the town center, where they stayed. The ability fires near the building, not when it is ordered. With one sheep it never fired in seven tries ([live 2][l2]). AI opponents' scouts use it, in the four dated games with an opponent. In 12-09 the human's scout got one `SCMD_Ability` order onto a village, but no ability followed it | [scout's sheep](journeys.md#drop-off-the-scouts-sheep-at-a-town-center) |
| same | `monk_capture_holy_site` | Player only | 12-12 Ottoman, onto the `holy_site` entity: ordered at least once. The ability fired four times, on two monks. A prelate rallied onto a holy site captured it without this order ([live 1][l1]), and so did a monk that was only moved there ([live 7][l7]) | [holy site, convert, heal](journeys.md#capture-a-holy-site-convert-or-heal) |
| `SquadSquadAbility(P, sg, sg2, bp, false, false)` | `pickup_carcass` | Works | A scout picked up a deer's carcass, whose squad was the target. It needs Professional Scouts ([live 7][l7]) | [hunt and eat](journeys.md#hunt-deer-or-eat-sheep-and-carcasses) |
| same | `monk_heal_target` | Player only | Fired once on the human player's own monk, onto one of their own units, with no order for it (12-12 Ottoman), so the monk probably healed by itself. In [live 2][l2] a monk did: near hurt units it healed two villagers and a spearman, one at a time, with no order | [holy site, convert, heal](journeys.md#capture-a-holy-site-convert-or-heal) |
| same, the villagers as their own target | `force_dropoff` | Works | One miner made an early trip with a partial load, then went back to mining ([live 2][l2]). Players use it in four dated games, 59 times in 12-12 English, as `SCMD_Ability` on each villager targeting itself ([live 1][l1]) | [drop off](journeys.md#force-villagers-to-drop-off) |
| same, the villagers as their own target | `villager_town_bell` ("Seek Shelter") | Works | 8 villagers went into the town center; with an outpost nearby, one order put 5 in the outpost and 3 in the town center ([live 2][l2]) | [garrison](journeys.md#garrison-villagers-in-the-nearest-building) |
| same, the villagers as their own target | `villager_return_to_work` | Works | All 8 came out and went back to their own farms ([live 2][l2]). An AI's villagers went back to their earlier target 73 times and to another one 50 times (12-22 Hard) | [ungarrison](journeys.md#ungarrison-and-return-to-previous-work) |
| same, the monk as its own target | `monk_conversion` | Works | A monk carrying a relic converted a villager about 16.4 m away, 51 ticks after the order. Five others, 22 to 25 m away, weren't converted; the range wasn't measured ([live 6][l6]) | [holy site, convert, heal](journeys.md#capture-a-holy-site-convert-or-heal) |
| same | `villager_repair` | Works | A villager repaired a ram from 384 to 410 `hp` ([live 4][l4]) | [repair siege](journeys.md#repair-a-ram-or-siege-with-villagers) |
| `SquadPosAbility(P, sg, pos, bp, false, false)` | `monk_statetree_drop_relic` | Works | At the monk's own position, the relic was on the ground a tick later ([live 6][l6]). Players use it ([run 2][r2]) | [relic](journeys.md#pick-up-and-deposit-a-relic) |
| `SquadAbility(P, sg, bp, false, false)` | `core_formation_wedge`, `core_formation_line` | Works | Three spearmen changed positions after each, in the recording ([live 2][l2]). [Run 3][r3]'s check doesn't read formation. Players use them too. One switched line off again with `SCMD_StopAbility` (12-22 Hard), so a formation may be a toggle | [formation](journeys.md#change-formation) |
| same | `core_formation_spread` | Works | The user saw three spearmen spread out ([live 2][l2]). Players use it: [run 2][r2], 12-12 English, 12-22 Hardest | [formation](journeys.md#change-formation) |
| same | `force_dropoff` | Failed | It fires `GE_AbilityExecuted` and does nothing: this call has no place for the target it needs. Sent on stopped and mining villagers ([live 1][l1], [live 2][l2]). Use `SquadSquadAbility` | [drop off](journeys.md#force-villagers-to-drop-off) |
| same | `core_unit_death` | Player only | The unit dies about half a second later ([recorder-issues](../../replay-files/recorder-issues.md#misleading-events)) | [delete](journeys.md#delete-my-own-unit-or-building) |
| same | `monk_conversion` | Failed | From a monk carrying a relic it fires `GE_AbilityExecuted` and goes on cooldown, but converts nobody, with an enemy villager 16.3 m away ([live 1][l1], [live 6][l6]). It needs a target too: use `SquadSquadAbility`. From a prelate without a relic it didn't fire (live 1). Players used it once in 12-12 Ottoman, where the event's target is the monk itself | [holy site, convert, heal](journeys.md#capture-a-holy-site-convert-or-heal) |
| same | `villager_town_bell`, `villager_return_to_work` | Failed, for the bell | The bell fired on all 8 villagers and nobody went in: it needs a target too ([live 2][l2]). Returning to work has no result this way. Use `SquadSquadAbility` for both. In `game_0003` and `game_0011` the game may have sent them itself after `town_center_town_bell` | [garrison](journeys.md#garrison-villagers-in-the-nearest-building), [ungarrison](journeys.md#ungarrison-and-return-to-previous-work) |
| `EntityAbility(P, eg, bp, false, false)` | `core_market_sell_wood` | Failed | Sent once to a market. Resources were unchanged after 1 s and still unchanged 6 s later ([run 3][r3] and its log). One failed try is thin evidence, since players use the same ability (rows below) | [market](journeys.md#buy-or-sell-at-the-market) |
| same | `core_market_buy_wood`, `core_market_buy_stone`, `core_market_sell_food` | Works | Of three identical purchases in one script one went through, and one call per script worked twice ([live 1][l1]). A sale and a purchase in one script both went through ([live 2][l2]) | [market](journeys.md#buy-or-sell-at-the-market) |
| same | other `core_market_buy_<res>`, `core_market_sell_<res>`, and `_bulk` forms | Player only | [Run 2][r2], 12-09 | [market](journeys.md#buy-or-sell-at-the-market) |
| same | `military_school_<unit>_production_ott` | Player only | 12-12 Ottoman, for horsemen, archers and handcannoneers. A new school starts on spearmen without an order | [switch production](journeys.md#switch-what-a-building-produces) |
| same | `toggle_guild_hall_resource_stone_fre`, `guild_hall_collect_resources_fre` | Works | The first switched the Guild Hall to stone and paid out the food it had banked; the second paid out the stone ([live 2][l2]) | [switch production](journeys.md#switch-what-a-building-produces), [civ abilities](journeys.md#use-civ-specific-buttons-and-abilities) |
| same | `core_building_scuttle` | Player only | It fired once, with no order noted, on the player's own pasture in the solo game `game_0024`, which then died the way a [deleted unit](../../replay-files/recorder-issues.md#misleading-events) does | [delete](journeys.md#delete-my-own-unit-or-building) |
| same | `core_convert_to_palisade_gate` | Works | An unfinished palisade segment became `building_defense_palisade_gate_hre` ([live 1][l1]) | [wall and gate](journeys.md#build-a-wall-with-a-gate) |
| same | `core_convert_to_gate` | Player only | Players converted walls in the solo games `game_0003` and `game_0005`; no order is noted. The ability [fires before the gate's construction finishes](../../replay-files/recorder-issues.md#blueprint-changes-in-place-are-not-recorded) | [wall and gate](journeys.md#build-a-wall-with-a-gate) |
| same | `town_center_town_bell` | Player only | `game_0003`, `game_0011`. In `game_0003` the commands [around the bell](../../replay-files/recorder-issues.md#garrison) were `SCMD_Ability` and `CMD_Ability` | [garrison](journeys.md#garrison-villagers-in-the-nearest-building) |

An ability's own folder in the base data (`timed`, `modal`, `toggle`) doesn't settle its target: `force_dropoff` and `town_center_town_bell` are both `modal`, and only the first needs one.

### Civ abilities seen in players' games

These have no row above because the function for each is only inferred. All are from the human's side: the `game_NNNN` ones are solo games, described in recorder-issues.md under [packing](../../replay-files/recorder-issues.md#event-ids-cant-be-currently-joined-to-squads), [level-ups](../../replay-files/recorder-issues.md#blueprint-changes-in-place-are-not-recorded), [misleading events](../../replay-files/recorder-issues.md#misleading-events) and [mechanics only events show](../../replay-files/recorder-issues.md#events-show-what-the-state-cant). Where no order is noted, the player may have ordered it or it may have fired by itself.

| Ability | Seen in | Order noted |
|---|---|---|
| Supervise, Collect Tax | 12-09 | ability order |
| Setup Camp | both 12-22 games | ability order |
| Place Palings | 12-22 Hardest; `deploy_palings_elite` in `game_0009` | ability order; `SCMD_Ability` in `game_0009` |
| `unpack_building_*` (Mongol) | `game_0024` | `SCMD_Ability` on the packed building's squad, with the building as target |
| `pack_building_mon` | `game_0024` | none |
| `scout_falcon_sight_mon` | `game_0024` | none |
| `activate_stealth_mal` | `game_0022`, `game_0023` | `SCMD_Ability` |
| Synchronized Shot (Lancaster) | `game_0020` | `SCMD_Ability`, onto a point |
| `jeanne_d_arc_journey_of_a_hero_*` | `game_0018`, `game_0019` | `SCMD_Ability` on her squad |
| `jeanne_d_arc_rallying_call_manatarms_fre_ha_01` | `game_0018` | `CMD_Ability` on her entity |
| `deploy_pavise_fre` | `game_0018` | none |
| `production_building_enhance_abb` (a camel used up by a barracks) | `game_0008` | `SCMD_Ability` on the camel, onto the barracks |
| `toggle_jiangnan_*` (Zhu Xi's Prefecture) | `game_0012`, `game_0013` | `CMD_Ability`, except the first `_spear`, which fires at the age-up |
| `toggle_temple_of_the_sun_*` | `game_0012` | `CMD_Ability`, except the first `_speed`, which fires at the age-up |
| `galata_spawner_toggle_on_byz` | `game_0009` | `CMD_StopAbility` turned it off. It turned on by itself |
| `toggle_guild_hall_resource_*_fre`, `toggle_trade_resource_wood_fre`, `toggle_pit_mine_resource_*_mal` | `game_0019`, `game_0018`, `game_0023` | none |

## Attacking the ground

Run 1 sent `SquadPositionAttack(P, sg, pos, false, false, "", false)` twice. There was no opponent and nothing at the target, so there was nothing to check damage on. The console had broken the mouse read, so both targets were the map centre, (0, 0).

| Log | Actor | `detail` | What it shows |
|---|---|---|---|
| id=16 | one spearman squad | `false/true->true/false` | It went from busy to idle, the opposite of starting an attack. Its earlier attack-move to the same point was about to end, which explains the change |
| id=17 | one archer squad | `true/false->false/true` | An idle squad started an order within 3 s of the call |

The check reads only whether the squad is idle and has an active command. So id=17 shows the call was accepted and gave the archers something to do. It doesn't show that the order was an attack, that they fired, or that anything was damaged. 80 s later, with no other probe order between, the archers stood 20 units from the target (id=26), as if they had walked toward it and stopped short; their starting position wasn't logged.

`ok` for id=16 is a false positive, so the spearmen's try shows nothing about attacking the ground. Spearmen may not be able to attack the ground at all.

In [live 1][l1] the same call walked a mangonel to the point, and it didn't fire. `SquadPos(P, sg, SCMD_Attack, pos, false)`, the order the player's own ground attack fires, made it fire. So `SquadPositionAttack` moves, and run 1's archers were walking, not attacking.

## Orders for another player

In a local single-player game, all three families work for an AI seat from the local player's client: squad orders ([live 4][l4]), and rallying, training and placing a building ([live 6][l6]). Upgrades and abilities weren't sent that way.

[r1]: ../data/run_report.md#run-1-2026-11-23-hre-age-ii-no-opponent
[r2]: ../data/run_report.md#run-2-2026-11-24-japanese-monitor-only
[r3]: ../data/run_report.md#run-3-2026-11-24-byzantine-macedonian-and-english-age-iii
[l1]: ../data/run_report.md#live-session-1-2026-12-24-hre-age-i-to-ii-no-opponent
[l2]: ../data/run_report.md#live-session-2-2026-12-24-french-age-i-to-iii-no-opponent
[l3]: ../data/run_report.md#live-session-3-2026-12-24-templar-age-i-no-opponent
[l4]: ../data/run_report.md#live-session-4-2026-12-25-ottoman-age-i-to-ii-against-an-easy-ai
[l5]: ../data/run_report.md#live-session-5-2026-12-26-english-age-i-no-opponent
[l6]: ../data/run_report.md#live-session-6-2026-12-26-english-against-an-intermediate-ai
[l7]: ../data/run_report.md#live-session-7-2026-12-28-english-no-opponent
