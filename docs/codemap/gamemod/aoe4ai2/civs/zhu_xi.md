# Zhu Xi (`chinese_ha_01`)

Written by the [civ audit](../../../scripts/civ-audit.md) from [`zhu_xi.scar`](../../../../../gamemod/aoe4ai2/assets/scar/civs/zhu_xi.scar) and base data; rerun it rather than editing this page. Slots: [civ_plugins.md](../civ_plugins.md).

## Traits

| Blueprint pattern | Traits | Item keys |
|---|---|---|
| `prefecture_chi_ha_01` | - | `jiangnan_tower_unit_index` |
| `^unit_official` | - | `additional_carry_gold_amount` |
| `^building_.*_chi` | - | `additional_carry_gold_amount` |

## Hooks

| Event | Blueprint | Hook | Why |
|---|---|---|---|
| on_built | `building_landmark_age1_meditation_gardens_control_chi_ha_01` | booster | adds to the gold, stone, berries and trees within 8 tiles on a 30 s cadence, 12 times. radius: 8 tiles of 4 units plus the landmark's half-width; too wide is pruned |

## Covered elsewhere (`audited`)

| Blueprint | How |
|---|---|
| `meditation_gardens_resource_generation` | the Meditation Gardens' own aura: its on_built booster reads what it changes |

## Nothing to record (`none_needed`)

| Blueprint | Why |
|---|---|
| `upgrade_unit_religious_herbal_medicine_4` | Herbal Medicine: a technology, not a unit upgrade |
| `upgrade_unit_religious_piety_4` | Piety: a technology, not a unit upgrade |
| `upgrade_unit_religious_tithe_barn_4` | Tithe Barns: a technology, not a unit upgrade |

## Veterancy

12 upgrades re-read their owner's blueprints: `upgrade_unit_crossbowman_4`, `upgrade_unit_grenadier_4_chi_ha_01`, `upgrade_unit_horseman_3`, `upgrade_unit_horseman_4`, `upgrade_unit_knight_4`, `upgrade_unit_manatarms_3_chi_ha_01`, `upgrade_unit_manatarms_4_chi_ha_01`, `upgrade_unit_repeater_crossbow_3_chi_ha_01`, `upgrade_unit_repeater_crossbow_4_chi_ha_01`, `upgrade_unit_spearman_2`, `upgrade_unit_spearman_3`, `upgrade_unit_spearman_4`.

## Audit

Blueprints base data gives this race and not every race, by verdict: REVIEW 21, auto 188, ok 5. The verdicts are in [civ-audit.md](../../../scripts/civ-audit.md#report); those not ok or auto are listed.

## Flagged

| Verdict | Category | Blueprint | Does |
|---|---|---|---|
| REVIEW | abilities | `fireship_self_detonate` | unknown effect |
| REVIEW | abilities | `monk_conversion` | unknown effect |
| REVIEW | abilities | `official_supervise_building_target_chi` | unknown effect |
| REVIEW | abilities | `shaolin_monk_passive_heal_self` | unknown effect |
| REVIEW | abilities | `shaolin_monk_ranged_damage_reduction` | unknown effect |
| REVIEW | abilities | `toggle_jiangnan_spear` | spawns units |
| REVIEW | abilities | `toggle_jiangnan_xbow` | spawns units |
| REVIEW | abilities | `toggle_jiangnan_yuan` | spawns units |
| REVIEW | abilities | `toggle_jiangnan_zhuge` | spawns units |
| REVIEW | abilities | `toggle_temple_of_the_sun_range_chi_ha_01` | unknown effect |
| REVIEW | abilities | `toggle_temple_of_the_sun_regen_chi_ha_01` | unknown effect |
| REVIEW | abilities | `toggle_temple_of_the_sun_speed_chi_ha_01` | unknown effect |
| REVIEW | abilities | `town_center_town_bell` | unknown effect |
| REVIEW | technologies | `upgrade_econ_resource_wood_fell_rate_1` | unknown effect |
| REVIEW | technologies | `upgrade_keep_cannon` | unknown effect |
| REVIEW | technologies | `upgrade_keep_springald` | unknown effect |
| REVIEW | technologies | `upgrade_library_flaming_charge` | unknown effect |
| REVIEW | technologies | `upgrade_library_unfailing_grit` | unknown effect |
| REVIEW | technologies | `upgrade_outpost_handcannonslits_chi` | unknown effect |
| REVIEW | technologies | `upgrade_siege_engineers` | unknown effect |
| REVIEW | technologies | `upgrade_tech_university_murder_holes_4` | unknown effect |
