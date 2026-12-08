# Lancaster (`lancaster`)

Written by the [civ audit](../../../scripts/civ-audit.md) from [`lancaster.scar`](../../../../../gamemod/aoe4ai2/assets/scar/civs/lancaster.scar) and base data; rerun it rather than editing this page. Slots: [civ_plugins.md](../civ_plugins.md).

## Player keys

| Key | Kind |
|---|---|
| `total_manor_count_lan` | int |

## Veterancy

10 upgrades re-read their owner's blueprints: `upgrade_unit_champion_4_lan`, `upgrade_unit_crossbowman_4`, `upgrade_unit_hobelar_3_lan`, `upgrade_unit_hobelar_4_lan`, `upgrade_unit_knight_4`, `upgrade_unit_spearman_2`, `upgrade_unit_spearman_3`, `upgrade_unit_spearman_4`, `upgrade_unit_yeoman_3_lan`, `upgrade_unit_yeoman_4_lan`.

## Audit

Blueprints base data gives this race and fewer than half the races, by verdict: REVIEW 5, auto 104. The verdicts are in [civ-audit.md](../../../scripts/civ-audit.md); those not ok or auto are listed.

## Flagged

| Verdict | Category | Blueprint | Does |
|---|---|---|---|
| REVIEW | buildings | `building_defense_keep_lan` | spawns units |
| REVIEW | buildings | `building_landmark_age2_white_tower_lan` | spawns units |
| REVIEW | buildings | `building_landmark_age3_berkshire_lan` | spawns units |
| REVIEW | buildings | `building_town_center_lan` | spawns units |
| REVIEW | abilities | `general_heal_self` | unknown effect |
