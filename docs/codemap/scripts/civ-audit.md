# Civ audit

`scripts/civ_audit.py` checks how much of each civ the recorder covers: the [civ plugin files](../gamemod/aoe4ai2/civs.md) against the game's base data, official HUD and SCAR, and recorded games. It writes `data/civ_audit.txt` (gitignored) and prints the same report. Running it is in [building.md](../../building.md#civ_auditpy).

It reads:

- the plugin files, run through lupa as the mod runs them (`load_plugins`);
- the aoe4 MCP index DB at `~/.aoe4-mcp/index.sanitized.sqlite3` ([setup.md](../../setup.md)), for base data, official XAML and official SCAR;
- the game logs (`gamestate.jsonl`) under the runs dir, one Agent's log per game, the game being its `<date>/<time>` trace folder ([watcher.md](../aoe4ai/watcher.md#agent-processes)).

The report's sections:

- **Official state-model keys no plugin reads:** every key the official XAML binds through `StateModel` (with the owner and kind it binds, such as `Leader.Float`), plus every civ-suffixed key official SCAR reads with `Player_GetStateModel*` (with the first file and line), minus every plugin's `player_keys` and trait `keys`. Candidates for new [civ state](../gamemod/aoe4ai2/recorder.md#civ-state) entries; the owner says where one goes: `Player` in `player_keys`, `Leader` or `Entity` in a `traits` rule on the blueprints that carry it.
- **Plugin keys per race against the newest game log played as that race:** for each race, the newest game whose local player played it. `missing` is expected keys the game never sent (the race's `player_keys` and every currency), which may only mean the game predates the key; `extra` is `resources` and `progress_bars` keys sent beyond those and the base stockpiles; `items` is the `state_model` keys sent on items the local player owns. A race seen only as an opponent names that game; one in no game says so.
- **Coverage ledger:** per race, the civ-specific blueprints in base data (landmarks, wonders, and the units, buildings and technologies it marks unique), each with its status: the plugin slot that handles it, `none-needed` with the plugin's note, `traits (item keys)` when a race plugin's keys rule matches it, or `unknown`, which is unaudited or new in a patch ([Adding a civ mechanic](../gamemod/aoe4ai2/civs.md#adding-a-civ-mechanic)). Under it, base-data veterancy upgrades missing from the plugin's `veterancy`, and listed ones base data doesn't have.
- **Unknown blueprints and currencies the recorder reported in game logs:** each `unknown ...` [error](../gamemod/aoe4ai2/recorder.md#errors), with the newest game that has it and how many do.
- **Civ abilities a player can issue:** per race, the count of distinct abilities a player issues (`manual`) or toggles (`toggle`). The checklist for command probing.

`CODES` maps base data's civ codes to `Player_GetRaceName` names; a race missing from it is left out of every per-race section. `VETERANCY` copies the upgrade shape `check_known` in `recorder.scar` reports, so change both together.
