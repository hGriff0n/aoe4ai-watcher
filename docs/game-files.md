# Game files

The files AoE4 writes under its Documents folder (`~/Documents/My Games/Age of Empires IV` unless Documents is redirected) and what each holds, whether or not this repo's code reads it.

## Session logs

Each time the client starts, the game makes a `LogFiles/AoE4_<session>/` folder and writes that session's log to `warnings.*.txt` in it, appending to it and never rotating it. It also rewrites `<documents root>/warnings.log` with the same lines. The two prefix lines differently:

| File | Line prefix |
|---|---|
| `LogFiles/AoE4_<session>/warnings.*.txt` | `hh:mm:ss.mmm   `, or blanks for some lines |
| `<documents root>/warnings.log` | `(I) [hh:mm:ss.mmm] [thread]: ` |

The log's timestamps are wall-clock time only.

A game with a generated map logs, from loading to its end, in this order:

| Line | When and what |
|---|---|
| `GAME -- Current Steam name is [<name>]` | The Steam name of the account at this machine |
| `GAME -- Win Condition Name: <name>` | The game mode (`aoe4ai2`, `rogue_mode`, ...), before the `MapGen` block. The last one before the block names that game's mode |
| `MapGen -- Generating with biome <biome>`, `... layout <layout>`, `... size <size>`, `... player count <n>` | The `MapGen` block, as the map is generated: its biome (`subtropical_eastern`), layout (the map's name, `dry_arabia`), size (`map_size_416`) and number of players. A game on a scenario map (`GAME -- Scenario: data:scenarios\...`) may log no `MapGen` block: the two `rogue_mode` games on hand logged none |
| `Player <n> (team <t>): <name>, <civ>` | One per player, after the `MapGen` block. `<n>` is the player number, counted from 1 by ascending player ID, as `World_GetPlayerAt` and the `Core_SetPlayer*` lines count. The IDs are random each match, so it isn't the lobby slot; `<t>` is the player's team, the recorder's `team` plus one; `<name>` is the Steam name, or the AI's type for an AI player (`2 A.I. Intermediate`); `<civ>` is the civ (`japanese_ha_sen`) |
| `GAME -- Starting mission:` | Loading is done, and the game's `DataCRCNNN.txt` is written |
| `GAME -- SimulationController::Pause 1` / `Pause 0` | The game paused / resumed. The `aoe4ai2` mod's start-of-game wait logs neither |
| `Core_SetPlayerDefeated() - Player <n> defeated. Reason = <r>`, `Core_SetPlayerVictorious() - Player <n> wins. Reason = <r>` | Player number `<n>` lost or won the match, before `GAME OVER` |
| `World_KillPlayer - Player [<c>] killed on game tick [<tick>] due to [<code>]` | A player is out of the game, logged just before its `Player [<name>] killed` line. `<c>` is only the first character of the player's name (`2` for `2 A.I. Intermediate`), not a number of the player |
| `Player [<name>] killed on game tick [<tick>] due to [<reason>]` | A player is out of the game at game tick `<tick>`, named by its `Player <n>` line's name. `<reason>` is `loss` for a defeat and `network abort` for a quit, which logs only this line. While loading, each empty lobby slot logs one at tick 0 with an empty name and reason `unused player` |
| `GAME OVER` | The match has a result |
| `GameObj::ShutdownGameObj` | The game closed, whether it reached a result or the player quit. In the logs on hand it follows every game but one, whose log ends without it |

Among its other lines are each age-up's start and finish. The recorder's `[AOE4AI] recording to <dir>` line is logged at the recorder's start, in both `warnings.*.txt` and `scarlog.*.txt`, with the same timestamp, so it ties the wall clock to the game's time until the game clock's first gap, such as a pause.

## Session folder

`LogFiles/AoE4_<session>/` also holds:

| File | Contents |
|---|---|
| `DataCRCNNN.txt` | One per game, written at the end of loading, after the log's `MapGen` block. The game speed, win conditions, fog of war and every lobby option; the map's `layout`/`biome`/`size` (PBG IDs) and `mapgen_random_seed`; per lobby slot (`playersetuparray`) `slotindex` (from 0 at the top), `team`, `human`, `race` (PBG ID), `aidiff`, `startingposition` and colour; per player (`playermap`) the player ID (`simid`) and its entry in `playersetuparray` (`setupindex`, from 0); entity counts. Its `*sum` and `crc` values (`fogofwarsightsum` included) are hashes; what they summarize can't be recovered from them |
| `mapgen/map01/log.txt` | The `MapGen` parameters again |
| `scarlog.*.txt` | SCAR `print` output (so every `[AOE4AI]` line, also in `warnings.*.txt`), module registration, victory and defeat |
| `network.*.txt`, `simmessages.*.txt` | Nothing useful |
