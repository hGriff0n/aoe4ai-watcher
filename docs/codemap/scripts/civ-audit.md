# Civ audit

`scripts/civ_audit.py` checks how much of each civ the recorder covers: the [civ plugin files](../gamemod/aoe4ai2/civ_plugins.md) against the game's base data, official HUD and SCAR, and recorded games. It writes `data/civ_audit.txt` (gitignored) and prints the same report. It also writes one page per plugin to [`docs/codemap/gamemod/aoe4ai2/civs/`](../gamemod/aoe4ai2/civ_plugins.md#civs) (`write_pages`): the plugin's keys, currencies, traits, hooks with the comment above each in the plugin file, `audited`, `none_needed` and veterancy, then that race's coverage ledger. A page draws only on the plugin and base data, never the game logs, so rerun the audit and commit the pages with any plugin change or base data update. Running it is in [building.md](../../building.md#civ_auditpy).

It reads:

- the plugin files, run through lupa as the mod runs them (`load_plugins`);
- the aoe4 MCP index DB at `~/.aoe4-mcp/index.sanitized.sqlite3` ([setup.md](../../setup.md)), for base data, official XAML and official SCAR;
- the game logs (`gamestate.jsonl`) under the runs dir, one Agent's log per game, the game being its `<date>/<time>` trace folder ([watcher.md](../aoe4ai/watcher.md#agent-processes)).

The report's sections:

- **Official state-model keys no plugin reads:** every key the official XAML binds through `StateModel` (with the owner and kind it binds, such as `Leader.Float`), plus every civ-suffixed key official SCAR reads with `Player_GetStateModel*` (with the first file and line), minus every plugin's `player_keys` and trait `keys`. Candidates for new [civ state](../gamemod/aoe4ai2/recorder.md#civ-state) entries; the owner says where one goes: `Player` in `player_keys`, `Leader` or `Entity` in a `traits` rule on the blueprints that carry it.
- **Plugin keys per race against the newest game log played as that race:** for each race, the newest game whose local player played it. `missing` is expected keys the game never sent (the race's `player_keys` and every currency), which may only mean the game predates the key; `extra` is `resources` and `progress_bars` keys sent beyond those and the base stockpiles; `items` is the `state_model` keys sent on items the local player owns. A race seen only as an opponent names that game; one in no game says so.
- **Coverage ledger:** per race, every blueprint base data gives that race and not every race (units, buildings, technologies, abilities; veterancy upgrades have their own check), plus every blueprint the race's own plugin lists in `on_built`, `on_upgrade`, `none_needed` or `audited`. For each, `does()` reads what it does from base data, one description sentence at a time plus its `effects`: `changes deposits` (a node word such as berry, orchard or gold vein with an amount word such as "additional food" or "resource value"), `spawns nodes` (a spawn word with a world node; sheep, reindeer and other herded animals count as `spawns units`, since the player owns them and they are polled as squads), `changes blueprints` ("upgrades to", "transforms", "becomes a"), `hp` (a `hitpoints` effect: the recorder reads hp every tick), `unknown effect` (an effect base data gives no property) and stats, which the recorder doesn't record. It is a guess from text: it flags, a person decides. Then each blueprint gets a verdict against the hooks that handle it, whose kinds (`recheck <trait>`, `booster`, `spawner`, `veterancy`, `custom`) the script learns by wrapping the hook makers:
    - `MISSING <need>`: it does something the recorder must act on, and no hook of a fitting kind (`MEETS`) handles it. A blueprint change by an ability counts as met, since every ability re-reads its executer.
    - `CHECK hook <kind>`: a hook whose kind fits nothing the blueprint does, so the hook or the text is wrong.
    - `REVIEW`: an unknown effect or spawned units, for a person to look at.
    - `ok`, `ok (<note>)` for a `none_needed` or `audited` entry, and `auto` (only stats, hp or nothing recorded) are counted, not listed.

  A blueprint the plugin names that base data doesn't give the race is listed as `NOT IN BASE DATA FOR THIS RACE`. Under the ledger, base-data veterancy upgrades missing from the plugin's `veterancy`, and listed ones base data doesn't have.
- **Unknown blueprints and currencies the recorder reported in game logs:** each `unknown ...` [error](../gamemod/aoe4ai2/recorder.md#errors), with the newest game that has it and how many do.
- **Civ abilities a player can issue:** per race, the count of distinct abilities a player issues (`manual`) or toggles (`toggle`). The checklist for command probing.

`CODES` maps base data's civ codes to `Player_GetRaceName` names; a race missing from it is left out of every per-race section. `VETERANCY` copies the upgrade shape `check_known` in `recorder.scar` reports, so change both together.
