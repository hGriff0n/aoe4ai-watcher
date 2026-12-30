# Civ plugins

`gamemod/aoe4ai2/assets/scar/civs/` holds everything the [recorder](recorder.md) does for one civ, in one plugin file per race, plus `common.scar` for what it does for every race. `civs/civ.scar` imports them all, and `Civ_RegisterAll` registers each through its `<Name>_Register` function, which calls `Civ_Register(name, plugin)`. The slots a plugin can fill are documented at `Civ_Register` in `civ.scar`.

At `AoE4AI_Start` the recorder takes the plugins of the races of every player in the game, not just the local player's (`_LoadPlugins`): an opponent's landmark spawns nodes everyone sees. What each slot reaches:

| Slot | Applies to |
|---|---|
| `player_keys` | Players of the plugin's races ([Player keys](recorder.md#player-keys)) |
| `currencies` | Every player, from every plugin, whatever the races in the game ([Player keys](recorder.md#player-keys)) |
| `traits` | Every polled item whose blueprint matches, whoever owns it ([Blueprint traits](recorder.md#blueprint-traits), [Item keys](recorder.md#item-keys)) |
| `veterancy` | Any player's `GE_UpgradeComplete` of a listed upgrade: re-reads that player's blueprints ([Blueprint re-reads](recorder.md#blueprint-re-reads)) |
| `on_built`, `on_upgrade` | Any player's `GE_ConstructionComplete` or `GE_UpgradeComplete` of the exact blueprint |
| `none_needed` | Keeps a blueprint out of the recorder's [unknown civ content errors](recorder.md#errors); the audit counts it as claimed |
| `parts` | Blueprint -> `{phrase, handler}` entries saying which code covers each sentence of its base-data description, for a blueprint no core rule covers whole. Only the audit reads them; keeps the blueprint out of the unknown civ content errors |
| `mechanics` | A civ mechanic the other slots and the recorder's own rules don't show handled: its blueprints (exact, or Lua patterns starting with `^`), the code that handles it (`by`) and the state-model keys that record it (`keys`). Keeps its blueprints out of the unknown civ content errors; the audit claims them with that code |

A hook is called as `hook(ctx, api)` ([Civ plugin hooks](recorder.md#civ-plugin-hooks)).

The plugin files are the unit the [civ audit](../../scripts/civ-audit.md) checks: it loads them outside the game through lupa, running `civ.scar` and `Civ_RegisterAll` as the mod does. A `_Register` function must therefore call no engine function; engine calls belong inside hooks.

## Adding a civ mechanic

1. Find the blueprint: an `unknown landmark` or `unknown upgrade` error, or an `UNACCOUNTED` row in the audit's coverage ledger.
2. In that race's file, add it to a slot: a hook from a [maker](recorder.md#civ-plugin-hooks) (a maker taking a table also takes `covers`: other blueprints the hook handles, such as a landmark's aura ability, which only the audit reads); a new hook built on `api`, with a maker in `civ.scar` when more than one plugin needs it; or a `none_needed` entry saying why and naming the game that showed it. When code elsewhere handles it, such as a trait or another blueprint's hook, add a `mechanics` entry naming that code in `by`; one entry can claim a family of blueprints by pattern. A race variant has its own file and shares nothing with its base civ's, so a mechanic both have goes in both.
3. Test it in `gamemod/aoe4ai2/tests/test_example_mod.py` with a player of that race in the World (`world.add_player(..., race=...)`): only the races in the game load their plugins.
4. Rerun the civ audit ([building.md](../../../building.md#civ_auditpy)) and commit the [civ pages](#civs) it rewrites.
5. Rebuild the mod ([building.md](../../../building.md#aoe4ai2)).

A new race needs a new file with its `<Name>_Register`, its `import` and call in `civ.scar`, and its base-data civ code in the audit's `CODES`. The mod tests check that every file in `civs/` is imported.

## Civs

Each plugin's page, written by the civ audit, lists every blueprint of that race under the code that handles it.

| Page | Race (`Player_GetRaceName`) |
|---|---|
| [common](civs/common.md) | Every race |
| [abbasid](civs/abbasid.md) | `abbasid` |
| [ayyubid](civs/ayyubid.md) | `abbasid_ha_01` |
| [byzantine](civs/byzantine.md) | `byzantine` |
| [macedonian](civs/macedonian.md) | `byzantine_ha_mac` |
| [chinese](civs/chinese.md) | `chinese` |
| [zhu_xi](civs/zhu_xi.md) | `chinese_ha_01` |
| [english](civs/english.md) | `english` |
| [french](civs/french.md) | `french` |
| [jeanne_darc](civs/jeanne_darc.md) | `french_ha_01` |
| [hre](civs/hre.md) | `hre` |
| [order_of_the_dragon](civs/order_of_the_dragon.md) | `hre_ha_01` |
| [japanese](civs/japanese.md) | `japanese` |
| [sengoku](civs/sengoku.md) | `japanese_ha_sen` |
| [jin_dynasty](civs/jin_dynasty.md) | `jin_dynasty` |
| [lancaster](civs/lancaster.md) | `lancaster` |
| [malian](civs/malian.md) | `malian` |
| [mongol](civs/mongol.md) | `mongol` |
| [golden_horde](civs/golden_horde.md) | `mongol_ha_gol` |
| [ottoman](civs/ottoman.md) | `ottoman` |
| [rus](civs/rus.md) | `rus` |
| [sultanate](civs/sultanate.md) | `sultanate` |
| [tughlaq](civs/tughlaq.md) | `sultanate_ha_tug` |
| [templar](civs/templar.md) | `templar` |
