# Civ audit

`scripts/civ_audit.py` accounts for every blueprint of each civ: what in the mod handles it and where. Its purpose is to find what needs a civ-specific rule. What needs coverage comes from game data only (base data and the official HUD), what covers it from the code only (the [civ plugin files](../gamemod/aoe4ai2/civ_plugins.md) and `recorder.scar`); game logs are verification only, saying when each blueprint was last seen in a game. It writes `data/civ_audit.txt` (gitignored) and prints the same report. Running it is in [building.md](../../building.md#civ_auditpy).

It also writes one page per plugin to [`docs/codemap/gamemod/aoe4ai2/civs/`](../gamemod/aoe4ai2/civ_plugins.md#civs) (`write_pages`): that race's coverage ledger, one subsection per handler (`SECTIONS`): Unaccounted and Broken first, then each hook maker, custom hooks, each trait, each mechanic, veterancy, `none_needed` and the core rules. A subsection opens with what its code does and links to it (a hook maker's text is the comment above it in `civ.scar`), then lists its blueprints:

```
- `<blueprint>`: <base-data name>
  - Description: <base-data description, or "none in base data">
  - Evidence: <landmarks and wonders only: influences, effects, and HUD keys sharing a word with its name>
  - Coverage: not covered | <how, naming the function or plugin entry>
  - Source: <links to the plugin entry and the code>
  - Last covered in game: <the newest game log with the blueprint> | not seen
```

A game covers a blueprint when it appears in its `gamestate.jsonl`: an item's `blueprint`, or an event's, such as an ability or upgrade. The pages depend on the plugins, `recorder.scar` (their links carry line numbers), base data and the game logs read, so rerun the audit with every runs dir that has games and commit the pages with any change to those.

It reads:

- the plugin files, run through lupa as the mod runs them (`load_plugins`);
- the aoe4 MCP index DB at `~/.aoe4-mcp/index.sanitized.sqlite3` ([setup.md](../../setup.md)), for base data and the keys official XAML binds on an `Entity` or `Leader` state model;
- the game logs (`gamestate.jsonl`) under each runs dir given (this checkout's `data/runs` by default), one Agent's log per game, the game being its `<date>/<time>` trace folder ([watcher.md](../aoe4ai/watcher.md#agent-processes)).

The report's sections:

- **Plugin keys per race against the newest game log played as that race:** for each race, the newest game whose local player played it. `missing` is expected keys the game never sent (the race's `player_keys` and every currency), which may only mean the game predates the key; `extra` is `resources` and `progress_bars` keys sent beyond those and the base stockpiles; `items` is the `state_model` keys sent on items the local player owns. A race seen only as an opponent names that game; one in no game says so.
- **Coverage ledger:** per race, every blueprint base data gives that race and fewer than half the races (units, buildings, technologies, abilities, upgrades), every veterancy upgrade base data gives it, and every exact blueprint the race's own plugin names. A blueprint at least half the races share, such as `town_center_town_bell`, is shared content: it goes under `*` in the report and on the `common` page, against the common plugin. A blueprint's races are those of every base-data entry for it, since base data can list one blueprint in several; race counts split cleanly (a civ and its variants share at most 5 races, shared content 13 or more). A blueprint a civ and its variant share is listed on both their pages.

  Each blueprint needs a claim: what handles it, with the code (`claims`). The first that applies, in this order:
    - **A plugin slot** of a plugin for the race, its own or `common`: an `on_built` or `on_upgrade` hook, grouped by the maker that made it (the audit wraps `Civ_Spawner`, `Civ_Booster` and `Civ_RecheckTrait`, and knows `Civ_BerryMill`; any other hook is custom), a `veterancy` entry, or a `none_needed` entry (its note says why). A hook also claims the blueprints in its maker's `covers`, such as a landmark's aura ability. The code is the entry's line in the plugin file.
    - **A mechanic** of such a plugin whose `blueprints` match it: exact names, or Lua patterns when they start with `^`, matched by Lua as the recorder does. The code is the mechanic's line, each `by` reference, `<file under scar/>:<symbol>`, resolved to the line defining the symbol (`function <symbol>` or `<symbol> =`, so a hook's table key works too), and the line reading each of its `keys` in a plugin for the race (`player_keys` or a trait's `keys`). A mechanic the recorder records through a state-model key claims its blueprints with that key, and a key no plugin for the race reads makes the claim `BROKEN`.
    - **A trait** of a civ plugin for the race (not `common`'s, which reads the HUD's keys on every building) with `keys`, whose pattern matches it: the keys are read every tick on matching items (`add_item_keys`). A landmark or wonder counts only a pattern with no wildcard (`WILDCARD`), one that names it: a rule over every building of a civ, such as the Chinese tax, says nothing about what a landmark does. The recorder's `check_known` takes the same patterns as known landmarks.
    - **A core rule** of the recorder (`core`), citing its functions in `recorder.scar`: a unit is polled as its owner's squad (`poll_all`); a building other than a landmark or wonder is polled, and its construction re-reads its owner (`construction_complete`); an ability re-reads its executer (`ability_executed`) unless base data gives it an `unknown` effect, or a civ trait with keys matches one of its carriers (the units listing it in base data's `abilities`, and the entries its `producedBy` names): it may be how that carrier's keys change, so a plugin must claim it, with a mechanic naming the keys or `none_needed`; a technology whose base-data `effects` are all `STATS` changes only values the recorder doesn't record, or reads every tick (`hitpoints`: hp, `goldGeneration`: resources). A landmark or wonder, a technology with no effects or an `unknown` one, and an upgrade get no core rule: what they do is only in their text, and a landmark's Evidence is what game data says about it.

  `UNACCOUNTED`: nothing claims it. `BROKEN`: a claim whose code reference doesn't resolve, a blueprint the plugin names that base data doesn't give the race, or a mechanic that matches no blueprint of the race. The report lists these and counts every subsection; the civ page lists every row. A claim is a pointer for a person to check, not a proof the code is right: the audit only checks that every blueprint has one and that its code exists. `STATS` is the effect properties base data uses that the recorder doesn't record; a new property is left out of it, so a technology that has one is `UNACCOUNTED` until a person adds it. A veterancy upgrade missing from the plugin's `veterancy` is `UNACCOUNTED`, and a listed one base data doesn't give the race is `BROKEN`.
- **Unknown blueprints and currencies the recorder reported in game logs:** each `unknown ...` [error](../gamemod/aoe4ai2/recorder.md#errors), with the newest game that has it and how many do.
- **Civ abilities a player can issue:** per race, the count of distinct abilities a player issues (`manual`) or toggles (`toggle`). The checklist for command probing.

`CODES` maps base data's civ codes to `Player_GetRaceName` names; a race missing from it is left out of every per-race section. `VETERANCY` copies the upgrade shape `check_known` in `recorder.scar` reports, so change both together.
