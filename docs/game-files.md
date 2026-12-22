# Game files

The files AoE4 writes under its Documents folder (`~/Documents/My Games/Age of Empires IV` unless Documents is redirected) and what each holds, whether or not this repo's code reads it.

## Session logs

Each time the client starts, the game makes a `LogFiles/AoE4_<session>/` folder and writes that session's log to `warnings.*.txt` in it, appending to it and never rotating it. It also rewrites `<documents root>/warnings.log` with the same lines. The two prefix lines differently:

| File | Line prefix |
|---|---|
| `LogFiles/AoE4_<session>/warnings.*.txt` | `hh:mm:ss.mmm   `, or blanks for some lines |
| `<documents root>/warnings.log` | `(I) [hh:mm:ss.mmm] [thread]: ` |

The log's timestamps are wall-clock time only. Among its lines are each AI player's type and each age-up's start and finish. The recorder's `[AOE4AI] recording to <dir>` line is logged at the recorder's start, in both `warnings.*.txt` and `scarlog.*.txt`, with the same timestamp, so it ties the wall clock to the game's time until the game clock's first gap, such as a pause.

## Session folder

`LogFiles/AoE4_<session>/` also holds:

| File | Contents |
|---|---|
| `DataCRCNNN.txt` | One per game, written at the end of loading, after the log's `MapGen` block. The game speed, win conditions, fog of war and every lobby option; the map's `layout`/`biome`/`size` (PBG IDs) and `mapgen_random_seed`; per lobby slot (`playersetuparray`) `team`, `human`, `race` (PBG ID), `aidiff`, `startingposition` and colour; the player IDs and entity counts. Its `*sum` and `crc` values (`fogofwarsightsum` included) are hashes; what they summarize can't be recovered from them |
| `mapgen/map01/log.txt` | The `MapGen` parameters again |
| `scarlog.*.txt` | SCAR `print` output (so every `[AOE4AI]` line, also in `warnings.*.txt`), module registration, victory and defeat |
| `network.*.txt`, `simmessages.*.txt` | Nothing useful |
