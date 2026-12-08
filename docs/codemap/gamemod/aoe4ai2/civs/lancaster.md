# Lancaster (`lancaster`)

Written by the [civ audit](../../../scripts/civ-audit.md) from [`lancaster.scar`](../../../../../gamemod/aoe4ai2/assets/scar/civs/lancaster.scar) and base data; rerun it rather than editing this page. Slots: [civ_plugins.md](../civ_plugins.md).

## Player keys

| Key | Kind |
|---|---|
| `total_manor_count_lan` | int |

## Nothing to record (`none_needed`)

| Blueprint | Why |
|---|---|
| `upgrade_unit_religious_herbal_medicine_4` | Herbal Medicine: a technology, not a unit upgrade |
| `upgrade_unit_religious_piety_4` | Piety: a technology, not a unit upgrade |
| `upgrade_unit_religious_tithe_barn_4` | Tithe Barns: a technology, not a unit upgrade |

## Veterancy

10 upgrades re-read their owner's blueprints: `upgrade_unit_champion_4_lan`, `upgrade_unit_crossbowman_4`, `upgrade_unit_hobelar_3_lan`, `upgrade_unit_hobelar_4_lan`, `upgrade_unit_knight_4`, `upgrade_unit_spearman_2`, `upgrade_unit_spearman_3`, `upgrade_unit_spearman_4`, `upgrade_unit_yeoman_3_lan`, `upgrade_unit_yeoman_4_lan`.

## Audit

Blueprints base data gives this race and not every race, by verdict: REVIEW 14, auto 187, ok 3. The verdicts are in [civ-audit.md](../../../scripts/civ-audit.md#report); those not ok or auto are listed.

## Flagged

| Verdict | Category | Blueprint | Does |
|---|---|---|---|
| REVIEW | buildings | `building_defense_keep_lan` | spawns units |
| REVIEW | buildings | `building_landmark_age2_white_tower_lan` | spawns units |
| REVIEW | buildings | `building_landmark_age3_berkshire_lan` | spawns units |
| REVIEW | buildings | `building_town_center_lan` | spawns units |
| REVIEW | abilities | `fireship_self_detonate` | unknown effect |
| REVIEW | abilities | `general_heal_self` | unknown effect |
| REVIEW | abilities | `monk_conversion` | unknown effect |
| REVIEW | abilities | `town_center_town_bell` | unknown effect |
| REVIEW | technologies | `upgrade_econ_resource_wood_fell_rate_1` | unknown effect |
| REVIEW | technologies | `upgrade_keep_cannon` | unknown effect |
| REVIEW | technologies | `upgrade_keep_springald` | unknown effect |
| REVIEW | technologies | `upgrade_outpost_arrowslits` | unknown effect |
| REVIEW | technologies | `upgrade_siege_engineers` | unknown effect |
| REVIEW | technologies | `upgrade_tech_university_murder_holes_4` | unknown effect |
