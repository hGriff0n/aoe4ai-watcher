# Macedonian (`byzantine_ha_mac`)

Written by the [civ audit](../../../scripts/civ-audit.md) from [`macedonian.scar`](../../../../../gamemod/aoe4ai2/assets/scar/civs/macedonian.scar) and base data; rerun it rather than editing this page. Slots: [civ_plugins.md](../civ_plugins.md).

## Currencies

| Key |
|---|
| `merc_byz` |

## Traits

| Blueprint pattern | Traits | Item keys |
|---|---|---|
| `cistern` | - | `cistern_network_level_byz` |
| `varangian_warcamp` | - | `varangian_warcamp_spawning`, `varangian_warcamp_spawning_timer`, `varangian_warcamp_unit_index` |

## Nothing to record (`none_needed`)

| Blueprint | Why |
|---|---|
| `upgrade_unit_religious_herbal_medicine_4` | Herbal Medicine: a technology, not a unit upgrade |
| `upgrade_unit_religious_piety_4` | Piety: a technology, not a unit upgrade |
| `upgrade_unit_religious_tithe_barn_4` | Tithe Barns: a technology, not a unit upgrade |

## Veterancy

11 upgrades re-read their owner's blueprints: `upgrade_unit_archer_3_byz_ha_mac`, `upgrade_unit_archer_4_byz_ha_mac`, `upgrade_unit_crossbowman_4`, `upgrade_unit_horseman_3`, `upgrade_unit_horseman_4`, `upgrade_unit_knight_4_byz_ha_mac`, `upgrade_unit_manatarms_3_byz_ha_mac`, `upgrade_unit_manatarms_4_byz_ha_mac`, `upgrade_unit_spearman_2_byz_ha_mac`, `upgrade_unit_spearman_3_byz_ha_mac`, `upgrade_unit_spearman_4_byz_ha_mac`.

## Audit

Blueprints base data gives this race and not every race, by verdict: REVIEW 11, auto 189, ok 3. The verdicts are in [civ-audit.md](../../../scripts/civ-audit.md#report); those not ok or auto are listed.

## Flagged

| Verdict | Category | Blueprint | Does |
|---|---|---|---|
| REVIEW | abilities | `fireship_self_detonate` | unknown effect |
| REVIEW | abilities | `monk_conversion` | unknown effect |
| REVIEW | abilities | `town_center_town_bell` | unknown effect |
| REVIEW | technologies | `upgrade_econ_resource_wood_fell_rate_1` | unknown effect |
| REVIEW | technologies | `upgrade_fireship_liquid_explosives_byz` | unknown effect |
| REVIEW | technologies | `upgrade_heavy_dromon_byz` | unknown effect |
| REVIEW | technologies | `upgrade_keep_cannon` | unknown effect |
| REVIEW | technologies | `upgrade_keep_mangonel_byz` | unknown effect |
| REVIEW | technologies | `upgrade_outpost_arrowslits` | unknown effect |
| REVIEW | technologies | `upgrade_siege_engineers_byz_ha_mac` | unknown effect |
| REVIEW | technologies | `upgrade_tech_university_murder_holes_4` | unknown effect |
