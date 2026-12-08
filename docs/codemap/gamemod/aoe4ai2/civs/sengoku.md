# Sengoku (`japanese_ha_sen`)

Written by the [civ audit](../../../scripts/civ-audit.md) from [`sengoku.scar`](../../../../../gamemod/aoe4ai2/assets/scar/civs/sengoku.scar) and base data; rerun it rather than editing this page. Slots: [civ_plugins.md](../civ_plugins.md).

## Traits

| Blueprint pattern | Traits | Item keys |
|---|---|---|
| `^unit_yatai` | - | `yatai_berry_count`, `yatai_boar_count`, `yatai_current_generation_rate`, `yatai_deer_count`, `yatai_farm_count`, `yatai_fish_count`, `yatai_sheep_count` |

## Nothing to record (`none_needed`)

| Blueprint | Why |
|---|---|
| `upgrade_unit_religious_piety_4` | Piety: a technology, not a unit upgrade |
| `upgrade_unit_religious_tithe_barn_4` | Tithe Barns: a technology, not a unit upgrade |
| `upgrade_unit_town_center_wheelbarrow_2_jpn` | Takezaiku: a technology, not a unit upgrade |
| `upgrade_unit_town_center_wheelbarrow_3_jpn` | Fudasashi: a technology, not a unit upgrade |

## Veterancy

14 upgrades re-read their owner's blueprints: `upgrade_unit_archer_3_jpn`, `upgrade_unit_archer_4_jpn`, `upgrade_unit_handcannon_4_jpn_ha_sen`, `upgrade_unit_horseman_3_jpn_ha_sen`, `upgrade_unit_horseman_4_jpn_ha_sen`, `upgrade_unit_kanabo_3_jpn_ha_sen`, `upgrade_unit_kanabo_4_jpn_ha_sen`, `upgrade_unit_knight_4_jpn`, `upgrade_unit_manatarms_2_jpn`, `upgrade_unit_manatarms_3_jpn`, `upgrade_unit_manatarms_4_jpn`, `upgrade_unit_spearman_2`, `upgrade_unit_spearman_3`, `upgrade_unit_spearman_4`.

## Audit

Blueprints base data gives this race and not every race, by verdict: REVIEW 12, auto 231, ok 4. The verdicts are in [civ-audit.md](../../../scripts/civ-audit.md#report); those not ok or auto are listed.

## Flagged

| Verdict | Category | Blueprint | Does |
|---|---|---|---|
| REVIEW | buildings | `building_landmark_age1_shinobi_jpn_ha_sen` | spawns units |
| REVIEW | buildings | `building_landmark_age3_statue_jpn_ha_sen` | spawns units |
| REVIEW | abilities | `fireship_self_detonate` | unknown effect |
| REVIEW | abilities | `monk_conversion` | unknown effect |
| REVIEW | abilities | `samurai_shield_jpn_ha_sen` | unknown effect |
| REVIEW | abilities | `town_center_town_bell` | unknown effect |
| REVIEW | technologies | `upgrade_econ_resource_wood_fell_rate_1_jpn` | unknown effect |
| REVIEW | technologies | `upgrade_keep_cannon` | unknown effect |
| REVIEW | technologies | `upgrade_keep_springald` | unknown effect |
| REVIEW | technologies | `upgrade_outpost_arrowslits` | unknown effect |
| REVIEW | technologies | `upgrade_siege_engineers` | unknown effect |
| REVIEW | technologies | `upgrade_tech_university_murder_holes_4` | unknown effect |
