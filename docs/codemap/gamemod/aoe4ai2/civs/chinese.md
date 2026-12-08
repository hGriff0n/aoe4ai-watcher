# Chinese (`chinese`)

Written by the [civ audit](../../../scripts/civ-audit.md) from [`chinese.scar`](../../../../../gamemod/aoe4ai2/assets/scar/civs/chinese.scar) and base data; rerun it rather than editing this page. Slots: [civ_plugins.md](../civ_plugins.md).

## Player keys

| Key | Kind |
|---|---|
| `age1_wonders_built_chi` | float |
| `current_dynasty_chi` | float |
| `district_spec_permanent_dynasty_bonuses_chi` | bool |
| `dynasty_1_was_completed_chi` | bool |
| `dynasty_2_was_completed_chi` | bool |
| `dynasty_3_was_completed_chi` | bool |

## Traits

| Blueprint pattern | Traits | Item keys |
|---|---|---|
| `^unit_official` | - | `additional_carry_gold_amount` |
| `^building_.*_chi` | - | `additional_carry_gold_amount` |

## Nothing to record (`none_needed`)

| Blueprint | Why |
|---|---|
| `upgrade_unit_religious_herbal_medicine_4` | Herbal Medicine: a technology, not a unit upgrade |
| `upgrade_unit_religious_piety_4` | Piety: a technology, not a unit upgrade |
| `upgrade_unit_religious_tithe_barn_4` | Tithe Barns: a technology, not a unit upgrade |

## Veterancy

13 upgrades re-read their owner's blueprints: `upgrade_unit_archer_3`, `upgrade_unit_archer_4`, `upgrade_unit_crossbowman_4`, `upgrade_unit_firelancer_4_chi`, `upgrade_unit_horseman_3`, `upgrade_unit_horseman_4`, `upgrade_unit_knight_4`, `upgrade_unit_manatarms_4_chi`, `upgrade_unit_repeater_crossbow_3_chi`, `upgrade_unit_repeater_crossbow_4_chi`, `upgrade_unit_spearman_2`, `upgrade_unit_spearman_3`, `upgrade_unit_spearman_4`.

## Audit

Blueprints base data gives this race and not every race, by verdict: REVIEW 12, auto 187, ok 3. The verdicts are in [civ-audit.md](../../../scripts/civ-audit.md#report); those not ok or auto are listed.

## Flagged

| Verdict | Category | Blueprint | Does |
|---|---|---|---|
| REVIEW | abilities | `fireship_self_detonate` | unknown effect |
| REVIEW | abilities | `imperial_spies` | unknown effect |
| REVIEW | abilities | `monk_conversion` | unknown effect |
| REVIEW | abilities | `official_supervise_building_target_chi` | unknown effect |
| REVIEW | abilities | `tower_repair_nearby_walls_chi` | unknown effect |
| REVIEW | abilities | `town_center_town_bell` | unknown effect |
| REVIEW | technologies | `upgrade_econ_resource_wood_fell_rate_1` | unknown effect |
| REVIEW | technologies | `upgrade_keep_cannon` | unknown effect |
| REVIEW | technologies | `upgrade_keep_springald` | unknown effect |
| REVIEW | technologies | `upgrade_outpost_handcannonslits_chi` | unknown effect |
| REVIEW | technologies | `upgrade_siege_engineers` | unknown effect |
| REVIEW | technologies | `upgrade_tech_university_murder_holes_4` | unknown effect |
