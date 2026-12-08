# Sultanate (`sultanate`)

Written by the [civ audit](../../../scripts/civ-audit.md) from [`sultanate.scar`](../../../../../gamemod/aoe4ai2/assets/scar/civs/sultanate.scar) and base data; rerun it rather than editing this page. Slots: [civ_plugins.md](../civ_plugins.md).

## Player keys

| Key | Kind |
|---|---|
| `buildings_researching_sul` | int |
| `khilji_mosque_tier_2_sul` | bool |
| `scholar_availability_level_sul` | int |
| `scholar_count_sul` | int |

## Hooks

| Event | Blueprint | Hook | Why |
|---|---|---|---|
| on_built | `building_econ_food_control_sul` | recheck berry | adds 100 food to the berry bushes near it when built |

## Nothing to record (`none_needed`)

| Blueprint | Why |
|---|---|
| `upgrade_unit_religious_herbal_medicine_4_sul` | Herbal Medicine: a technology, not a unit upgrade |
| `upgrade_unit_religious_piety_4_sul` | Piety: a technology, not a unit upgrade |
| `upgrade_unit_religious_sanctity_4_sul` | Sanctity: a technology, not a unit upgrade |
| `upgrade_unit_religious_tithe_barn_4_sul` | Tithe Barns: a technology, not a unit upgrade |
| `upgrade_unit_religious_zealous_4_sul` | Zeal: a technology, not a unit upgrade |

## Veterancy

10 upgrades re-read their owner's blueprints: `upgrade_unit_archer_3_sul`, `upgrade_unit_archer_4_sul`, `upgrade_unit_crossbowman_4_sul`, `upgrade_unit_horseman_3_sul`, `upgrade_unit_horseman_4_sul`, `upgrade_unit_knight_4_sul`, `upgrade_unit_manatarms_4_sul`, `upgrade_unit_spearman_2_sul`, `upgrade_unit_spearman_3_sul`, `upgrade_unit_spearman_4_sul`.

## Audit

Blueprints base data gives this race and fewer than half the races, by verdict: REVIEW 4, auto 148, ok 6. The verdicts are in [civ-audit.md](../../../scripts/civ-audit.md); those not ok or auto are listed.

## Flagged

| Verdict | Category | Blueprint | Does |
|---|---|---|---|
| REVIEW | technologies | `upgrade_age2_keep_town_center_sul` | unknown effect |
| REVIEW | technologies | `upgrade_econ_resource_wood_fell_rate_1_sul` | unknown effect |
| REVIEW | technologies | `upgrade_siege_engineers_sul` | unknown effect |
| REVIEW | technologies | `upgrade_tech_university_murder_holes_4_sul` | unknown effect |
