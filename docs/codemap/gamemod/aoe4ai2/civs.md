# Civ plugins

`gamemod/aoe4ai2/assets/scar/civs/` holds everything the [recorder](recorder.md) does for one civ, in one plugin file per race, plus `common.scar` for what it does for every race. `civs/civ.scar` imports them all, and `Civ_RegisterAll` registers each through its `<Name>_Register` function, which calls `Civ_Register(name, plugin)`. The slots a plugin can fill are documented at `Civ_Register` in `civ.scar`.

At `AoE4AI_Start` the recorder takes the plugins of the races of every player in the game, not just the local player's (`load_plugins`): an opponent's landmark spawns nodes everyone sees. What each slot reaches:

| Slot | Applies to |
|---|---|
| `player_keys` | Players of the plugin's races ([Player keys](recorder.md#player-keys)) |
| `currencies` | Every player, from every plugin, whatever the races in the game ([Player keys](recorder.md#player-keys)) |
| `traits` | Every polled item whose blueprint matches, whoever owns it ([Blueprint traits](recorder.md#blueprint-traits), [Item keys](recorder.md#item-keys)) |
| `veterancy` | Any player's `GE_UpgradeComplete` of a listed upgrade: re-reads that player's blueprints ([Blueprint re-reads](recorder.md#blueprint-re-reads)) |
| `on_built`, `on_upgrade` | Any player's `GE_ConstructionComplete` or `GE_UpgradeComplete` of the exact blueprint |
| `none_needed` | Keeps a blueprint out of the recorder's [unknown civ content errors](recorder.md#errors); the audit counts it as covered |
| `audited` | Blueprint -> how the recorder covers what it does other than through this plugin's hooks, such as a trait, as a person found it: the answer to an audit `MISSING` or `CHECK` that is wrong. Treated like `none_needed` |

A hook is called as `hook(ctx, api)`. `api` is all a hook can do to the recorder's state; its functions are documented at `local api` in `recorder.scar`. A hook is keyed by its function value, so one function that several plugins in the game list for the same blueprint runs once per event. Use the hook makers below, which return a shared value where that matters, rather than a new closure per plugin.

The plugin files are the unit the [civ audit](../../scripts/civ-audit.md) checks: it loads them outside the game through lupa, running `civ.scar` and `Civ_RegisterAll` as the mod does. A `_Register` function must therefore call no engine function; engine calls belong inside hooks.

## Hook makers

`civ.scar` builds the hooks the plugins share:

| Maker | Hook |
|---|---|
| `Civ_RecheckTrait(trait)` | Re-reads, within a second, every polled node with that [trait](recorder.md#blueprint-traits) |
| `Civ_BerryMill` | `Civ_RecheckTrait("berry")`: every berry bush, a superset of those near the mill |
| `Civ_Spawner{match, every, radius, want}` | At each [pulse](recorder.md#pulses) of the landmark, every `every` s, adds to the polled nodes the world's node entities within `radius` of it whose blueprint contains `match`, until `want` are found, or while it stands when `want` is nil |
| `Civ_Booster{radius, every, count}` | At completion lists the world's non-animal nodes and trees within `radius` with each one's amount; at each of `count` pulses, every `every` s, schedules them to be read over the next 8 ticks. A node still at its amount at completion at the second pulse is out of reach: it is dropped from later pulses and the scarlog shows `[AOE4AI] <bp> <id>: node <id> unchanged by its second pulse; dropped`. The first pulse isn't used for this: if the first boost lands before the amounts are read, a node in reach matches them then too |

The pulse timings were measured on a Meditation Gardens. If a spawner's timer runs differently, `Civ_Spawner` finds a node up to one cadence late, or misses a deer that has wandered out of `radius` by then; a hunted one is still added as a gather target.

The mechanics the plugins hook today:

| Race | Blueprint | Hook | Mechanic |
|---|---|---|---|
| `abbasid`, `abbasid_ha_01`, `sultanate` | Their mill (`building_econ_food_control_*`) | `Civ_BerryMill` | Adds 100 food to the berry bushes near it when built |
| `abbasid_ha_01` | Every economic wing upgrade (`upgrade_add_economy_wing_<age>_<a or b>_abb_ha_01`) | `Civ_RecheckTrait("berry")` | The orchard option, which any wing can offer, adds food to orchards, the berry bushes under a mill's influence not gathered out |
| `ottoman` | Twin Minaret Medrese | `Civ_Spawner{match = "cifte_orchard", every = 10, radius = 20, want = 4}` | Grows 4 orchards one by one, about 40 s apart; they regrow on a 120 s cycle (`refills`) |
| `rus` | High Trade House | `Civ_Spawner{match = "deer", every = 60, radius = 30}` | Spawns a huntable deer every 60 s |
| `chinese_ha_01` | Meditation Gardens | `Civ_Booster{radius = 40, every = 30, count = 12}` | Adds 6% of each gold, stone and berry node's amount at completion, and 2.5% of each tree's, within its 8-tile aura (4 units a tile, plus the landmark's half-width), every 30 s, 12 times |

## Adding a civ mechanic

1. Find the blueprint: an `unknown landmark` or `unknown upgrade` error, or a `MISSING`, `CHECK` or `REVIEW` row in the audit's coverage ledger.
2. In that race's file, add it to a slot: a hook from a maker; a new hook built on `api`, with a maker in `civ.scar` when more than one plugin needs it; or a `none_needed` entry saying why and naming the game that showed it. When the audit's flag is wrong because something else covers the blueprint, such as a trait, add an `audited` entry saying what. A race variant has its own file and shares nothing with its base civ's, so a mechanic both have goes in both.
3. Test it in `modtest-framework/tests/test_example_mod.py` with a player of that race in the World (`world.add_player(..., race=...)`): only the races in the game load their plugins.
4. Rebuild the mod ([building.md](../../../building.md#aoe4ai2)).

A new race needs a new file with its `<Name>_Register`, its `import` and call in `civ.scar`, and its base-data civ code in the audit's `CODES`. The mod tests check that every file in `civs/` is imported.

## Files

| File | Race (`Player_GetRaceName`) |
|---|---|
| `common.scar` | Every race |
| `abbasid.scar` | `abbasid` |
| `ayyubid.scar` | `abbasid_ha_01` |
| `byzantine.scar` | `byzantine` |
| `macedonian.scar` | `byzantine_ha_mac` |
| `chinese.scar` | `chinese` |
| `zhu_xi.scar` | `chinese_ha_01` |
| `english.scar` | `english` |
| `french.scar` | `french` |
| `jeanne_darc.scar` | `french_ha_01` |
| `hre.scar` | `hre` |
| `order_of_the_dragon.scar` | `hre_ha_01` |
| `japanese.scar` | `japanese` |
| `sengoku.scar` | `japanese_ha_sen` |
| `jin_dynasty.scar` | `jin_dynasty` |
| `lancaster.scar` | `lancaster` |
| `malian.scar` | `malian` |
| `mongol.scar` | `mongol` |
| `golden_horde.scar` | `mongol_ha_gol` |
| `ottoman.scar` | `ottoman` |
| `rus.scar` | `rus` |
| `sultanate.scar` | `sultanate` |
| `tughlaq.scar` | `sultanate_ha_tug` |
| `templar.scar` | `templar` |
