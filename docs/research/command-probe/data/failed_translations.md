# Failed translations

Translations of a command to SCAR that didn't work in a [live session](../readme.md#live-session), so that the next attempt builds on them. The translation in use is in [`commands.py`](../code/commands.py). Calls that failed in the console probe runs are in [localcommand.md](../drafts/localcommand.md).

Each command is an L2 heading, and each attempt an L4 heading under it, in the order tried. Add a new attempt at the end of its command's section. The same call retried with other arguments is an attempt of its own, and its heading shows what differed.

The likely reason is one of the [three reasons](../readme.md#when-a-translation-fails), and only "wrong command" rules the call out. It is a guess made during the game; the verdict is decided afterwards in [journeys.md](../drafts/journeys.md).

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
- **Likely reason:** unclear, probably the villagers' state. The player's own drop-off on tick 12063 fired the same `force_dropoff` (as `SquadCommandType(72)` on each villager itself), and it worked on villagers that were mining. The script's call was sent to villagers the user had stopped. An earlier send on tick 8517, while they were mining, also fired `force_dropoff` on tick 8518; with the camp next to the gold, the user couldn't tell whether it worked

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
- **Likely reason:** unclear. The command reached the game, so the call isn't wrong, but it may be only part of what a surrender needs. A game with only one player may also have no one to surrender to

## Ungarrison

#### `LocalCommand_Entity(P, building, CMD_Unload)`

- **Sent:** `LocalCommand_Entity(P, egroup("building", {1000005913}), CMD_Unload)`, game_0085, tick 23292, the Aachen Chapel holding one prelate
- **Seen:** the recording still had the prelate garrisoned in the chapel about 6 s later
- **Errors:** none
- **Likely reason:** unclear. The building and its occupant check out. The call may need the unload position the other form takes, or the chapel may not support a plain unload

## UseAbility

#### `LocalCommand_SquadAbility(P, prelate, ability("monk_conversion"), false, false)`

- **Sent:** `LocalCommand_SquadAbility(P, sgroup("squads", {50043}), ability("monk_conversion"), false, false)`, game_0085, tick 15268, HRE in age 2, no other player in the game
- **Seen:** no `GE_AbilityExecuted` from the prelate in the recording by tick 15333
- **Errors:** none
- **Likely reason:** unclear, but not the age or the call. The same call to the other prelate (50034, carrying a relic) on tick 15741 fired `monk_conversion` on tick 15742, also in age 2. Prelate 50043 was freshly trained and standing on a sacred site it had been rallied to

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

## BuildTogether

#### `LocalCommand_PlayerSquadConstructBuilding(P, 6 builders, building("building_landmark_age2_bamberg_cathedral_hre"), site, ...)`

- **Sent:** `LocalCommand_PlayerSquadConstructBuilding(P, sgroup("builders", {50029, 50033, 50031, 50040, 50032, 50028}), building("building_landmark_age2_bamberg_cathedral_hre"), World_Pos(-18.0, from.y, -104.0), facing, false)`, game_0085, tick 11154
- **Seen:** no foundation in the recording by tick 11210
- **Errors:** none
- **Likely reason:** wrong arguments, the site. The player was in age 2 with 2225 food and 741 gold, enough for the landmark, and the blueprint name is exact. The site, 28 m north-west of the town center, was picked without knowing the terrain. As with `Build`, a bad site is turned down without an error
