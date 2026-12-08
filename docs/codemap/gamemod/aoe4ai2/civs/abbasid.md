# Abbasid (`abbasid`)

Written by the [civ audit](../../../scripts/civ-audit.md) from [`abbasid.scar`](../../../../../gamemod/aoe4ai2/assets/scar/civs/abbasid.scar) and base data; rerun it rather than editing this page. Slots: [civ_plugins.md](../civ_plugins.md).

## Player keys

| Key | Kind |
|---|---|
| `golden_age_level_abb` | float |

## Hooks

| Event | Blueprint | Hook | Why |
|---|---|---|---|
| on_built | `building_econ_food_control_abb` | recheck berry | adds 100 food to the berry bushes near it when built |

## Nothing to record (`none_needed`)

| Blueprint | Why |
|---|---|
| `upgrade_unit_religious_herbal_medicine_4` | Herbal Medicine: a technology, not a unit upgrade |
| `upgrade_unit_religious_piety_4` | Piety: a technology, not a unit upgrade |
| `upgrade_unit_religious_tithe_barn_4_abb` | Tithe Barns: a technology, not a unit upgrade |

## Veterancy

13 upgrades re-read their owner's blueprints: `upgrade_unit_archer_3`, `upgrade_unit_archer_4`, `upgrade_unit_camel_archer_3_abb`, `upgrade_unit_camel_archer_4_abb`, `upgrade_unit_camel_rider_4_abb`, `upgrade_unit_crossbowman_4`, `upgrade_unit_horseman_3`, `upgrade_unit_horseman_4`, `upgrade_unit_knight_4`, `upgrade_unit_manatarms_4_abb`, `upgrade_unit_spearman_2`, `upgrade_unit_spearman_3`, `upgrade_unit_spearman_4`.

## Audit

Blueprints base data gives this race and not every race, by verdict: REVIEW 19, auto 174, ok 4. The verdicts are in [civ-audit.md](../../../scripts/civ-audit.md#report); those not ok or auto are listed.

## Flagged

| Verdict | Category | Blueprint | Does |
|---|---|---|---|
| REVIEW | abilities | `fireship_self_detonate` | unknown effect |
| REVIEW | abilities | `ghulam_attack_abb` | unknown effect |
| REVIEW | abilities | `golden_age_tier_1` | unknown effect |
| REVIEW | abilities | `golden_age_tier_2` | unknown effect |
| REVIEW | abilities | `golden_age_tier_3` | unknown effect |
| REVIEW | abilities | `mamluke_anti_cavalry_aura_abb` | unknown effect |
| REVIEW | abilities | `medical_centers_abb` | unknown effect |
| REVIEW | abilities | `monk_conversion` | unknown effect |
| REVIEW | abilities | `monk_conversion_faith_abb` | unknown effect |
| REVIEW | abilities | `town_center_town_bell` | unknown effect |
| REVIEW | technologies | `upgrade_add_military_wing` | hp, spawns units |
| REVIEW | technologies | `upgrade_add_trade_wing` | hp, spawns units |
| REVIEW | technologies | `upgrade_econ_improved_processing_abb` | unknown effect |
| REVIEW | technologies | `upgrade_econ_resource_wood_fell_rate_1` | unknown effect |
| REVIEW | technologies | `upgrade_keep_cannon` | unknown effect |
| REVIEW | technologies | `upgrade_keep_springald` | unknown effect |
| REVIEW | technologies | `upgrade_outpost_arrowslits` | unknown effect |
| REVIEW | technologies | `upgrade_tech_university_murder_holes_4` | unknown effect |
| REVIEW | technologies | `upgrade_trade_commodity_trade_abb` | unknown effect |
