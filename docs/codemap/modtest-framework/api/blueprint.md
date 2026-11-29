# `BP_*` and `Cardinal_ConvertTypeToSquadBlueprint`

`fakes/blueprint.py`, over the World's blueprint catalogue ([world.md](../world.md#blueprint-catalogue)). Types are in [readme.md](readme.md#argument-types).

| Function | Returns | Behavior |
|---|---|---|
| `BP_GetName(blueprint)` | string | The blueprint's name. A pbgid the catalogue lacks raises as a `blueprint` argument |
| `BP_GetSquadBlueprint(name: string)`, `BP_GetEntityBlueprint(name: string)`, `BP_GetUpgradeBlueprint(name: string)`, `BP_GetAbilityBlueprint(name: string)` | blueprint | The blueprint of that kind and name. A name the catalogue lacks gets a synthetic blueprint (pbgid from 9000000), which `BP_GetName` then round-trips, so these never fail on the name |
| `Cardinal_ConvertTypeToSquadBlueprint(type: string or table, player, asTable?: any)` | blueprint or nil | The first of `unit_<type>_<age>_<suffix>` for age 1 to 4 that the catalogue holds as a squad blueprint, where the suffix is the first three letters of `Player.race` (`japanese` is `jpn`) plus any `_ha_` tail (`french_ha_01` is `fre_ha_01`). A table uses its first value. Nil when none exists; `asTable` is ignored |
