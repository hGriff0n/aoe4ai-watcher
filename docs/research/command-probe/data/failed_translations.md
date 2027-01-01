# Failed translations

Translations of a command to SCAR that didn't work in a [live session](../readme.md#live-session), so that the next attempt builds on them. The translation in use is in the library's [`command_scripts.py`](../../../../src/aoe4ai/gameshim/command_scripts.py) or, for what the library doesn't cover, in [`commands.py`](../code/commands.py). Entries keep the command names of their session. There is none for `QueueRally`, `QueueRallyToEntity` and `QueueTargetFire`: no call for them was found. Calls that failed in the console probe runs are in [localcommand.md](../drafts/localcommand.md).

Each command is an L2 heading, and each attempt an L4 heading under it, in the order tried. Add a new attempt at the end of its command's section. The same call retried with other arguments is an attempt of its own, and its heading shows what differed.

The likely reason is one of the [three reasons](../readme.md#when-a-translation-fails), and only "wrong command" rules the call out. It is a guess made during the game, corrected once a later attempt settles it; the verdict is decided afterwards in [journeys.md](../drafts/journeys.md).

```markdown
## <Command>

#### `<rough SCAR call, the rest as ...>`, <what differed, for a retry>

- **Sent:** the full SCAR call, with the game and tick
- **Seen:** what the user reported
- **Errors:** from the tick or the game log, or none
- **Likely reason:** wrong arguments, wrong command or unclear, and why
```

## DropOff

#### `LocalCommand_SquadAbility(P, villagers, ability("force_dropoff"), false, false)`

- **Sent:** `LocalCommand_SquadAbility(P, sgroup("villagers", {50030, 50041}), ability("force_dropoff"), false, false)`, game_0085, tick 9706. The user had stopped both villagers mid-mining, 10 m from a mining camp
- **Seen:** the villagers didn't drop off. The recording has `GE_AbilityExecuted` for `force_dropoff` on both, each targeting itself, on tick 9707
- **Errors:** none
- **Likely reason:** wrong command: it has no place for the target, as [`ForceDropOff`](#forcedropoff) showed later. The player's own drop-off on tick 12063 fired the same `force_dropoff` (as `SquadCommandType(72)` on each villager itself). An earlier send on tick 8517, while they were mining, also fired `force_dropoff` on tick 8518; with the camp next to the gold, the user couldn't tell whether it worked

## AttackGroundAtCursor

#### `local pos = Misc_GetMouseOnTerrain()`, then `LocalCommand_SquadPositionAttack(P, mangonel, pos, ...)`

- **Sent:** the mouse read, a guard raising an error when `pos` is within 1 m of the origin, then `LocalCommand_SquadPositionAttack(P, sgroup("squads", {50045}), pos, false, false, "", false)`, game_0085, tick 19889
- **Seen:** the mangonel didn't move
- **Errors:** `the mouse read gave the map origin`, the guard's own error
- **Likely reason:** wrong arguments: `Misc_GetMouseOnTerrain` gives the origin from a command script too, as it does in the recording and the console. The attack call was never reached. The command was replaced by `AttackGround`, which takes a position

## AttackGround

#### `LocalCommand_SquadPositionAttack(P, mangonel, pos, false, false, "", false)`

- **Sent:** `LocalCommand_SquadPositionAttack(P, sgroup("squads", {50045}), World_Pos(-32.5, 0.0, -130.6), false, false, "", false)`, game_0085, tick 20492, a mangonel 13 m from the point
- **Seen:** the mangonel walked to the point instead of firing at it
- **Errors:** none
- **Likely reason:** wrong command: the arguments check out, and it acts as a move or attack-move. This fits the archers in run 1, which walked toward the target and stopped short

## Surrender

#### `LocalCommand_Player(P, P, PCMD_Surrender)`

- **Sent:** `LocalCommand_Player(P, P, PCMD_Surrender)`, game_0085, tick 22353, a game with no other player
- **Seen:** the surrender message appeared in the game's chat, but the game didn't end; ticks kept advancing
- **Errors:** none
- **Likely reason:** wrong command. It probably only marks the player as surrendered, as the `PlayerExt` form below did: what ends the game is a [network event](../drafts/other-channels.md#how-a-surrender-runs) the game's own script sends

#### `LocalCommand_PlayerExt(P, P, PCMD_Surrender, 1, false)`

- **Sent:** `LocalCommand_PlayerExt(P, P, PCMD_Surrender, 1, false)`, game_0086 (French), tick 17526, a game with no other player
- **Seen:** `Player_IsSurrendered` went from false (tick 17447) to true (tick 17576), but the game went on
- **Errors:** none
- **Likely reason:** wrong command: it only marks the player. `Surrender_OnSurrenderMatchRequested()` on tick 17686 ended the game about 2 ticks later, and the [game's scripts](../drafts/other-channels.md#how-a-surrender-runs) don't need the mark

## Ungarrison

#### `LocalCommand_Entity(P, building, CMD_Unload)`

- **Sent:** `LocalCommand_Entity(P, egroup("building", {1000005913}), CMD_Unload)`, game_0085, tick 23292, the Aachen Chapel holding one prelate
- **Seen:** the recording still had the prelate garrisoned in the chapel about 6 s later
- **Errors:** none
- **Likely reason:** unclear. The building and its occupant check out. The chapel may not support a plain unload, or `CMD_Unload` is the wrong command: `CMD_UnloadSquads`, which the player's button sends, emptied an outpost with no position (game_0096, tick 6347)

## UseAbility

#### `LocalCommand_SquadAbility(P, prelate, ability("monk_conversion"), false, false)`

- **Sent:** `LocalCommand_SquadAbility(P, sgroup("squads", {50043}), ability("monk_conversion"), false, false)`, game_0085, tick 15268, HRE in age 2, no other player in the game
- **Seen:** no `GE_AbilityExecuted` from the prelate in the recording by tick 15333
- **Errors:** none
- **Likely reason:** wrong command: it has no place for the target, as the next attempt showed. That it didn't even fire is probably because the prelate carried no relic. The same call to prelate 50034, carrying one, fired `monk_conversion` on tick 15742, also in age 2

#### `LocalCommand_SquadAbility(P, monk, ability("monk_conversion"), false, false)`, a relic carried and enemies near

- **Sent:** `LocalCommand_SquadAbility(P, sgroup("squads", {50074}), ability("monk_conversion"), false, false)`, game_0090 (English), tick 5943, with six enemy villagers 16 to 25 m away
- **Seen:** no villager changed owner in the 15 s after it. The recording has `GE_AbilityExecuted` for it on tick 5944, targeting the monk itself. The user said the villagers were in range
- **Errors:** none
- **Likely reason:** wrong command: it needs an explicit target, as `force_dropoff` does. `LocalCommand_SquadSquadAbility` with monk 50075 as its own target, sent on tick 6968 with the nearest villager as far away as before, converted that villager on tick 7019

#### `LocalCommand_SquadAbility(P, longbow, ability("deploy_palings"), false, false)`

- **Sent:** `UseAbility` with `deploy_palings` and no target, game_0095 (English), ticks 3010 and 4445, the second from a fresh longbow
- **Seen:** the ability fired and went on cooldown, and no palings appeared
- **Errors:** none
- **Likely reason:** wrong command: it has no place for the position. With one, on ticks 3252, 3890 and 4449, the palings stood in front of the longbow

#### `LocalCommand_EntityAbility(P, market, ability("core_market_buy_wood"), false, true)`, queued

- **Sent:** the call with `queued` `true`, game_0095 (English), tick 3247
- **Seen:** no trade. The same call with `false`, on tick 3386, bought 100 wood for 130 gold
- **Errors:** none
- **Likely reason:** wrong arguments: a building ignores an ability sent queued

#### `LocalCommand_EntityAbility(P, segment, ability("core_convert_to_palisade_gate"), false, false)`, a finished segment

- **Sent:** the call on finished palisade segments, ticks 2083 and 2566, and the conversion on a finished stone one, tick 2574, game_0095 (English)
- **Seen:** nothing changed. On unfinished segments, on ticks 2845 and 2862, it made a gate
- **Errors:** none
- **Likely reason:** wrong command for a finished piece. `LocalCommand_PlayerSquadConstructSlottedSplineReplacer` puts a gate over one (tick 6945)

## Orders to a unit inside

#### `villager_return_to_work`, `Move` or an unload, with `queued` `true`

- **Sent:** game_0095 (English): returning to work queued for a villager inside, ticks 3247, 3592 and 7272; a queued `Move`, tick 7272; an unload queued right behind the `Garrison`, tick 7167; a `Move` and returning to work queued right behind the unload in the same script, tick 7394
- **Seen:** none was carried out
- **Errors:** none
- **Likely reason:** wrong arguments: the game drops what is queued for a unit that is inside or going in. Returning to work with `false` brought the villager out (tick 3592)

#### `Move` or `Gather`, with `queued` `false`

- **Sent:** game_0096 (English): a `Move` to two units inside, tick 5902; a `Move` and a `Gather` right behind an unload in the same script, tick 6221; a `Move` on the first tick outside, ticks 4528, 5325 and 5648, and from a ram 6360
- **Seen:** none was carried out. The `Move` at 5902 brought nobody out
- **Errors:** none
- **Likely reason:** wrong arguments, the time: the game's own walk out replaces an order given on the first tick outside. One tick later it held, 8 of 8, and a queued one replaced the walk too (tick 6705)

## Build

#### `LocalCommand_PlayerSquadConstructBuilding(P, builder, building("mining_camp"), site, ...)`

- **Sent:** `LocalCommand_PlayerSquadConstructBuilding(P, sgroup("builders", {50028}), building("mining_camp"), World_Pos(31.0, from.y, -156.0), facing, false)`, game_0085 (HRE), tick 2441
- **Seen:** no mining camp. The villager never moved from beside the town center
- **Errors:** none; `building()` found some blueprint
- **Likely reason:** wrong arguments. The HRE camp is `building_econ_mining_camp_control_hre`, which none of the helper's names for "mining_camp" match, so `Cardinal_ConvertTypeToEntityBlueprint` probably returned another blueprint. The site, 9 m from a small gold deposit, may also have been blocked

#### `LocalCommand_PlayerSquadConstructBuilding(P, builder, building("building_econ_mining_camp_control_hre"), site, ...)`, the exact blueprint name

- **Sent:** `LocalCommand_PlayerSquadConstructBuilding(P, sgroup("builders", {50028}), building("building_econ_mining_camp_control_hre"), World_Pos(31.0, from.y, -156.0), facing, false)`, game_0085, tick 3549
- **Seen:** no mining camp in the recording by tick 3924. The villager again never moved
- **Errors:** none
- **Likely reason:** unclear. The blueprint is now exact, so the site is the next suspect: two villagers sent there earlier were standing on it, and the ground near the deposit wasn't checked. The same call placed a house in the probe runs

#### `LocalCommand_PlayerSquadConstructBuilding(P, builder, building(...), site, ...)`, sites beside a gold deposit

- **Sent:** in game_0086 (French), with exact blueprint names and one gold villager each. Blacksmith (`building_tech_unit_infantry_control_fre`) at (166, 112) on tick 6277, then (166, 114), (162, 114) and (170, 114) on ticks 6522 to 6575. Market (`building_econ_market_control_fre`) at (178, 102) on ticks 6277 and 6603. The deposit is at (166, 102)
- **Seen:** no foundation. The blacksmith was accepted at (166, 118), placed at (164, 116), and the market at (180, 102), placed at (180, 100)
- **Errors:** none
- **Likely reason:** wrong arguments: the sites were blocked, probably by the deposit's footprint. The game moves a site onto its own grid, so a few metres decide it

## BuildTogether

#### `LocalCommand_PlayerSquadConstructBuilding(P, 6 builders, building("building_landmark_age2_bamberg_cathedral_hre"), site, ...)`

- **Sent:** `LocalCommand_PlayerSquadConstructBuilding(P, sgroup("builders", {50029, 50033, 50031, 50040, 50032, 50028}), building("building_landmark_age2_bamberg_cathedral_hre"), World_Pos(-18.0, from.y, -104.0), facing, false)`, game_0085, tick 11154
- **Seen:** no foundation in the recording by tick 11210
- **Errors:** none
- **Likely reason:** wrong arguments, the site. The player was in age 2 with 2225 food and 741 gold, enough for the landmark, and the blueprint name is exact. The site, 28 m north-west of the town center, was picked without knowing the terrain. As with `Build`, a bad site is turned down without an error

#### `LocalCommand_PlayerSquadConstructBuilding(P, builders, building(...), site, ...)`, a site that is free: placed, but not charged

- **Sent:** every `Build`, `BuildTogether` and `Wall` of game_0086 (French), such as the School of Cavalry on tick 3161 and 16 palisade pieces, through `LocalCommand_PlayerSquadConstructFence`, on tick 11735
- **Seen:** the foundations appeared and were built, but the recording has no resources taken for any of them. The player's own placements were charged on the same tick: a Guild Hall on 7131, a ram on 8453 and an outpost on 15186
- **Errors:** none
- **Likely reason:** wrong command, for use in a real game. No argument of either function is about cost. Next: `LocalCommand_PlayerPlaceAndConstructEntitiesPlanned` and `...FencePlanned`, which have `payOnApply`, with `true` and `false`, then `SCMD_BuildStructure` to send the builders. The player's own order is `PCMD_PlaceAndConstructEntities` (123)

## CancelProduction

#### `LocalCommand_PlayerEntity(P, P, PCMD_CancelProduction, barracks)`

- **Sent:** `LocalCommand_PlayerEntity(P, P, PCMD_CancelProduction, egroup("building", {1000005885}))` on tick 4690, game_0086 (French), the barracks producing its only queued item, a spearman ordered on tick 4682
- **Seen:** no refund in the recording in the 2 s after it, and the spearman came out by tick 4802
- **Errors:** none
- **Likely reason:** wrong command: it has no place for the item's number, which the order needs (next attempt)

#### `LocalCommand_EntityExt(P, barracks, CMD_CancelProduction, 0, true)`

- **Sent:** `LocalCommand_EntityExt(P, egroup("building", {1000005885}), CMD_CancelProduction, 0, true)` on tick 4708, game_0086 (French), the barracks producing its only queued item, a spearman ordered on tick 4682
- **Seen:** no refund in the recording in the 2 s after it, and the spearman came out by tick 4802
- **Errors:** none
- **Likely reason:** wrong arguments. The parameter is the item's number among the orders that building has accepted, from 1, finished and cancelled ones included, not its place in the queue. With 1 to 8 on tick 6047, four queued spearmen were refunded; with 7 and then 6, on ticks 6907 and 6919, the barracks' seventh and sixth orders were, one each

#### `LocalCommand_Entity(P, barracks, CMD_CancelProduction)`

- **Sent:** `LocalCommand_Entity(P, egroup("building", {1000005885}), CMD_CancelProduction)` on tick 4725, game_0086 (French), the barracks producing its only queued item, a spearman ordered on tick 4682
- **Seen:** no refund in the recording in the 2 s after it, and the spearman came out by tick 4802
- **Errors:** none
- **Likely reason:** wrong command: it has no place for the item's number, as above. It also did nothing at a town center in runs 1 and 3, so the building was not the reason

## HoldPosition

#### `LocalCommand_Squad(P, spearman, SCMD_HoldPosition, false)`

- **Sent:** `LocalCommand_Squad(P, sgroup("squads", {50049}), SCMD_HoldPosition, false)`, game_0086 (French), ticks 6152, 6517 and 6697, an idle spearman
- **Seen:** the user reported it wasn't set to stand ground. `Squad_IsHoldingPosition` was false before and after the send on tick 6697
- **Errors:** none
- **Likely reason:** wrong command: the order needs an on flag, which this call has no place for. `LocalCommand_SquadExt(..., SCMD_HoldPosition, 1, false)` made `Squad_IsHoldingPosition` true by tick 6821

## AttackAnimal

#### `LocalCommand_SquadEntity(P, villagers, SCMD_Attack, boar, false)`

- **Sent:** `LocalCommand_SquadEntity(P, sgroup("squads", {50029, 50030, 50039, 50040, 50044}), SCMD_Attack, egroup("target", {1000005242}), false)`, game_0086, tick 6155
- **Seen:** nothing; the call was never reached
- **Errors:** `EGroup_Add attempted to add a squad entity 'gaia_huntable_boar' to group`
- **Likely reason:** wrong command, for a wild animal: the recording gives its entity ID, but it is a squad, and this call targets entities. `Entity_GetSquad` gives the squad, and `LocalCommand_SquadSquad` with it worked on tick 6520

## ForceDropOff

#### `LocalCommand_SquadAbility(P, villagers, ability("force_dropoff"), false, false)`, villagers that are mining

- **Sent:** `LocalCommand_SquadAbility(P, sgroup("villagers", {50031, 50032, 50033}), ability("force_dropoff"), false, false)`, game_0086 (French), tick 13987, all three mining gold about 5 m from the camp
- **Seen:** the recording has `GE_AbilityExecuted` for `force_dropoff` on 50032 and 50033 on tick 13988, but no early trip: gold came in full loads of 10 at the usual pace
- **Errors:** none
- **Likely reason:** wrong command: it has no place for the target. `LocalCommand_SquadSquadAbility` with the miner as its own target, on tick 14614, sent it to the camp within 4 ticks with a partial load of 4 gold

## SeekShelter

#### `LocalCommand_SquadAbility(P, villagers, ability("villager_town_bell"), false, false)`

- **Sent:** `LocalCommand_SquadAbility(P, sgroup("squads", {50028, 50041, 50042, 50043, 50045, 50046, 50047, 50048}), ability("villager_town_bell"), false, false)`, game_0086 (French), tick 14753, eight villagers farming
- **Seen:** none was garrisoned in the recording 25 s later, though `GE_AbilityExecuted` fired on all eight on tick 14754
- **Errors:** none
- **Likely reason:** wrong command: it has no place for the target, as with `ForceDropOff`. `LocalCommand_SquadSquadAbility` with the villagers as the target put all eight in the town center, sent on tick 15066

## PlaceBuilding

No longer in `commands.py`: `Build` replaced it.

#### `LocalCommand_PlayerPlaceAndConstructEntitiesPlanned(P, building("building_house_ott"), site, ..., payOnApply)`, `true`

- **Sent:** `LocalCommand_PlayerPlaceAndConstructEntitiesPlanned(P, building("building_house_ott"), World_Pos(8.0, 0.0, -150.0), World_Pos(8.0, 0.0, -140.0), false, true)`, game_0088 (Ottoman), tick 1852, then `JoinBuild` with six villagers on tick 1926
- **Seen:** the house was placed, built and charged, but late: 50 wood on tick 1949, with the nearest villager 8.9 m from its middle, 14 ticks before its `hp` rose. The user reported that a player's own placement is charged at once and sends the selected villagers too
- **Errors:** none
- **Likely reason:** wrong command, for use in a real game. It charges, but not when a player's order does, and it takes no builders. `LocalCommand_PlayerPlaceAndConstructFencePlanned` with `true` does the same: 7 wood a segment on ticks 3790 to 3792, after `JoinBuild` on tick 3786

#### `LocalCommand_PlayerPlaceAndConstructEntitiesPlanned(P, building("building_econ_market_ott"), site, ..., payOnApply)`, `false`

- **Sent:** `LocalCommand_PlayerPlaceAndConstructEntitiesPlanned(P, building("building_econ_market_ott"), World_Pos(34.0, 0.0, -110.0), World_Pos(34.0, 0.0, -100.0), false, false)`, game_0088 (Ottoman), tick 7655, then `JoinBuild` with five villagers on tick 7668
- **Seen:** the market was placed and finished on tick 7771. The recording has wood at 99391 throughout, so it was never charged
- **Errors:** none
- **Likely reason:** wrong arguments: with `false`, nothing is charged at any point

#### `LocalCommand_PlayerPosExt(P, P, PCMD_PlaceAndConstructEntities, site, <blueprint's number>, false)`

- **Sent:** `LocalCommand_PlayerPosExt(P, P, PCMD_PlaceAndConstructEntities, World_Pos(36.0, 0.0, -132.0), bp.PropertyBagGroupID, false)`, with `bp` from `building("building_house_ott")`, game_0088 (Ottoman), tick 9386, five villagers selected 13 m from the site
- **Seen:** nothing in the recording by tick 9426: no foundation, no charge, the villagers didn't move, and no `GE_PlayerCommandIssued`, which the player's own placements fire once per builder
- **Errors:** none. The script checked first that the constant and the blueprint's number exist
- **Likely reason:** wrong command: it has no place for the builders or the facing. On a site known to be good, it did nothing either ([last attempt](#pcmd_placeandconstructentities-through-every-generic-player-call))

#### `Cmd_Construct(villager, building("building_house_control_eng"), site, facing, false)`

- **Sent:** `Cmd_Construct(sg, BP_GetEntityBlueprint("building_house_control_eng"), World_Pos(-78, y, -115), World_Pos(-78, y, -105), false)`, with `y` the villager's own height and villager 50029 in `sg`, game_0089 (English), tick 5784
- **Seen:** in the recording, the foundation appeared on tick 5784 and the villager built it from tick 5824, but wood stayed at 50. `CancelFoundation` on tick 5828 gave nothing back
- **Errors:** none
- **Likely reason:** wrong command. The function's bytecode, from `string.dump`, shows that `Cmd_Construct(sgroupid, ebp, targetid, facing, queued)` calls `LocalCommand_PlayerSquadConstructBuilding` for a new site, or `SCMD_BuildStructure` when an unfinished building of that kind is within 5 m of it. `Build` now makes that call and takes the cost, from `Player_GetEntityBPCost`, in the same script

#### `PCMD_PlaceAndConstructEntities` through every generic player call

- **Sent:** on ticks 7547 to 7691, game_0089 (English), one script each: `LocalCommand_Player(P, P, <type>)`, `LocalCommand_PlayerPos(..., site)`, `LocalCommand_PlayerEntity(..., town center)`, and `LocalCommand_PlayerExt(..., n, queued)` and `LocalCommand_PlayerPosExt(..., site, n, queued)` with `n` as the house's `PropertyBagGroupID`, 0, 1 and the villager's squad id, each with `queued` `false` and `true`. Villager 50029 was selected and the player had 50 wood, the cost of the house
- **Seen:** nothing in the recording within 6 ticks of any of the 19: no foundation, no charge, the villager didn't move, and no `GE_PlayerCommandIssued`. The site was good: `LocalCommand_PlayerPlaceAndConstructEntitiesPlanned` placed a house there on ticks 7699, 7710 and 7721, also uncharged, with `queued, payOnApply` as `true, true`, `true, false` and `false, true`
- **Errors:** none
- **Likely reason:** wrong command. None of these calls has a place for the blueprint, the builders and the facing together. Other values of `n` weren't tried

## TargetFire

#### `LocalCommand_EntitySquad(P, outpost, CMD_Attack, target)`

- **Sent:** `LocalCommand_EntitySquad(P, egroup("building", {1000006247}), CMD_Attack, sgroup("target", {50065}))`, game_0090 (English), ticks 8018 and 9424, with one villager in the outpost. The target was an enemy villager 22.9 m away, in range by the user's report
- **Seen:** the outpost kept shooting the nearer villagers, and the target's `hp` stayed at 50. After the second order, two hits landed on another villager by tick 9451
- **Errors:** none
- **Likely reason:** wrong command. The target can't be given as an entity either: `EGroup_Add` refuses a member of a squad

#### `LocalCommand_EntitySquad(P, outpost, CMD_AttackFromHold, target)`

- **Sent:** the same with `CMD_AttackFromHold`, tick 9469
- **Seen:** the outpost shot the nearer villager until it died on tick 9505, and the target's `hp` stayed at 50
- **Errors:** none
- **Likely reason:** wrong command. `CMD_AttackForced` worked: sent on tick 11091, it moved the outpost's fire from the villager it had picked to the farthest one, 50077, hit on ticks 11108, 11126 and 11144

## QueueRally

#### `LocalCommand_EntityPos(P, barracks, CMD_RallyPoint, pos, true)`

- **Sent:** `LocalCommand_EntityPos(P, egroup("building", {1000005958}), CMD_RallyPoint, World_Pos(145, 0, -70), true)`, game_0091 (English), tick 3543, after a plain `Rally` on tick 3526
- **Seen:** `Entity_GetRallyPointPositions` gave the plain rally's point before and after
- **Errors:** `invalid number of arguments. expected: 4 received: 5`
- **Likely reason:** wrong command: it has no place for `queued`. A player's shift-click does queue a rally

#### `LocalCommand_EntityPosSquad(P, barracks, CMD_RallyPoint, pos, <empty sgroup>, true)`

- **Sent:** the call through `ReadEntity`, game_0091, tick 3574
- **Seen:** the rally point stayed as it was
- **Errors:** `invalid number of arguments. expected: 5 received: 6`
- **Likely reason:** wrong command: it has no place for `queued` either

#### `LocalCommand_EntityExt(P, barracks, CMD_RallyPoint, 0, true)`, then `Rally`

- **Sent:** `LocalCommand_EntityExt(P, egroup('b', {1000005958}), CMD_RallyPoint, 0, true)`, then a plain `Rally` in the same script, game_0091, tick 3891. A try on tick 3748 never reached the call: its group was empty
- **Seen:** the building's one point moved to the new spot
- **Errors:** none
- **Likely reason:** wrong command: it has no place for the point, and it doesn't make the next `Rally` a queued one

#### `EGroup_SetRallyPoint(barracks, pos[, true])`

- **Sent:** on barracks 1000005958, game_0091, with `true` on tick 3908 and without it on 3927. Tries on ticks 3765 and 3782 had an empty group and changed nothing
- **Seen:** the building's one point moved each time, to (110.5, -69.5) and then (145.5, -69.5)
- **Errors:** none
- **Likely reason:** wrong command: it replaces the rally, and the extra argument is ignored

## QueueRallyToEntity

#### `LocalCommand_EntityEntity(P, barracks, CMD_RallyPoint, target, true)`

- **Sent:** the call on barracks 1000005958, game_0091 (English), tick 3559, onto gold node 1000005132
- **Seen:** the rally point stayed as it was
- **Errors:** `invalid number of arguments. expected: 4 received: 5`
- **Likely reason:** wrong command: it has no place for `queued`, as with [`QueueRally`](#queuerally)

## QueueTargetFire

#### `LocalCommand_EntitySquad(P, outpost, CMD_AttackForced, target, true)`

- **Sent:** the call from outpost 1000005911 onto deer squad 50002, after a plain `TargetFire` onto squad 50003 in the same script, game_0091 (English), tick 4026
- **Seen:** nothing; the game refused the call
- **Errors:** `invalid number of arguments. expected: 4 received: 5`
- **Likely reason:** wrong command: it has no place for `queued`. A player's shifted attacks from an outpost do queue. Next: send `TargetFire` again once the first target is dead

## Train

#### `LocalCommand_EntityBuildSquad(P, barracks, unit("spearman"))`, in the Dark Age

- **Sent:** `Train` with `spearman` at a barracks, game_0094 (English), tick 950
- **Seen:** nothing was queued
- **Errors:** none
- **Likely reason:** wrong arguments. `unit("spearman")` gave `unit_spearman_2_eng`, the Feudal Age unit, which the barracks can't train yet, and `unit_spearman_1_eng` doesn't exist. The same call with `unit_manatarms_1_eng` queued it on tick 1766

#### `LocalCommand_EntityBuildSquad(P, barracks, unit)`, 20 times in one script

- **Sent:** 20 `Train`s to one building, game_0095 (English), tick 3740
- **Seen:** 15 were queued and charged
- **Errors:** none
- **Likely reason:** wrong arguments: a queue holds 15 items, and the game ignores the rest

#### `LocalCommand_EntityBuildSquad(P, barracks, unit)`, an unfinished barracks

- **Sent:** one `Train`, game_0095, tick 4093, where `Entity_HasProductionQueue` gave true
- **Seen:** nothing was queued or charged
- **Errors:** none
- **Likely reason:** wrong arguments: the building has to be finished
