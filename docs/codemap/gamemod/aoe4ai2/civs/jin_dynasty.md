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

## Audit

Blueprints base data gives this race and fewer than half the races, by verdict: REVIEW 10, auto 115. The verdicts are in [civ-audit.md](../../../scripts/civ-audit.md); those not ok or auto are listed.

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
| REVIEW | technologies | `upgrade_collective_hunting_jin` | spawns units |
| REVIEW | technologies | `upgrade_keep_menganmouke_jin` | spawns units |
| REVIEW | technologies | `upgrade_outpost_handcannonslits_chi` | unknown effect |
