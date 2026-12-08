# Jin Dynasty (`jin_dynasty`)

Written by the [civ audit](../../../scripts/civ-audit.md) from [`jin_dynasty.scar`](../../../../../gamemod/aoe4ai2/assets/scar/civs/jin_dynasty.scar) and base data; rerun it rather than editing this page. Slots: [civ_plugins.md](../civ_plugins.md).

## Player keys

| Key | Kind |
|---|---|
| `emissary_count_jin` | int |
| `mengan_mouke_active_count_jin` | int |
| `mountain_gate_constructed_jin` | bool |
| `mountain_gate_karma_activation` | bool |
| `mountain_gate_karma_cap` | float |
| `mountain_gate_karma_count` | float |
| `total_horse_count_jin` | int |
| `total_mengan_mouke_emplacement_count_jin` | int |

## Nothing to record (`none_needed`)

| Blueprint | Why |
|---|---|
| `upgrade_unit_religious_herbal_medicine_4` | Herbal Medicine: a technology, not a unit upgrade |
| `upgrade_unit_religious_piety_4` | Piety: a technology, not a unit upgrade |
| `upgrade_unit_religious_tithe_barn_4` | Tithe Barns: a technology, not a unit upgrade |

## Audit

Blueprints base data gives this race and not every race, by verdict: REVIEW 16, auto 186, ok 3. The verdicts are in [civ-audit.md](../../../scripts/civ-audit.md#report); those not ok or auto are listed.

## Flagged

| Verdict | Category | Blueprint | Does |
|---|---|---|---|
| REVIEW | buildings | `building_grassland_2_jin` | spawns units |
| REVIEW | buildings | `building_landmark_age1_flower_pagoda_jin` | spawns units |
| REVIEW | buildings | `building_landmark_age1_great_pasture_jin` | spawns units |
| REVIEW | buildings | `building_landmark_age2_dragon_pavilion_jin` | spawns units |
| REVIEW | buildings | `building_landmark_age2_mountain_hall_jin` | spawns units |
| REVIEW | buildings | `building_landmark_age3_greatwall_bastion_jin` | spawns units |
| REVIEW | buildings | `building_landmark_age3_pagoda_forest_jin` | spawns units |
| REVIEW | abilities | `fireship_self_detonate` | unknown effect |
| REVIEW | abilities | `monk_conversion` | unknown effect |
| REVIEW | abilities | `town_center_town_bell` | unknown effect |
| REVIEW | technologies | `upgrade_collective_hunting_jin` | spawns units |
| REVIEW | technologies | `upgrade_econ_resource_wood_fell_rate_1` | unknown effect |
| REVIEW | technologies | `upgrade_keep_cannon` | unknown effect |
| REVIEW | technologies | `upgrade_keep_menganmouke_jin` | spawns units |
| REVIEW | technologies | `upgrade_outpost_handcannonslits_chi` | unknown effect |
| REVIEW | technologies | `upgrade_siege_engineers` | unknown effect |
