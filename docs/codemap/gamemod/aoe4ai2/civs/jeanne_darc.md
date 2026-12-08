# Jeanne d'Arc (`french_ha_01`)

Written by the [civ audit](../../../scripts/civ-audit.md) from [`jeanne_darc.scar`](../../../../../gamemod/aoe4ai2/assets/scar/civs/jeanne_darc.scar) and base data; rerun it rather than editing this page. Slots: [civ_plugins.md](../civ_plugins.md).

## Player keys

| Key | Kind |
|---|---|
| `jeanne_d_arc_total_experience` | float |

## Traits

| Blueprint pattern | Traits | Item keys |
|---|---|---|
| `guild_hall` | - | `guild_hall_resource_bank_fre`, `guild_hall_resource_type_fre` |

## Nothing to record (`none_needed`)

| Blueprint | Why |
|---|---|
| `upgrade_unit_religious_herbal_medicine_4` | Herbal Medicine: a technology, not a unit upgrade |
| `upgrade_unit_religious_piety_4` | Piety: a technology, not a unit upgrade |
| `upgrade_unit_religious_tithe_barn_4` | Tithe Barns: a technology, not a unit upgrade |

## Veterancy

11 upgrades re-read their owner's blueprints: `upgrade_unit_archer_3`, `upgrade_unit_archer_4`, `upgrade_unit_crossbowman_4_fre`, `upgrade_unit_horseman_3`, `upgrade_unit_horseman_4`, `upgrade_unit_knight_3_fre`, `upgrade_unit_knight_4_fre`, `upgrade_unit_manatarms_4`, `upgrade_unit_spearman_2`, `upgrade_unit_spearman_3`, `upgrade_unit_spearman_4`.

## Audit

Blueprints base data gives this race and not every race, by verdict: MISSING 4, REVIEW 27, auto 197, ok 3. The verdicts are in [civ-audit.md](../../../scripts/civ-audit.md#report); those not ok or auto are listed.

## Flagged

| Verdict | Category | Blueprint | Does |
|---|---|---|---|
| REVIEW | abilities | `fireship_self_detonate` | unknown effect |
| REVIEW | abilities | `jeanne_companion_keep_dummy_keep` | unknown effect |
| REVIEW | abilities | `jeanne_d_arc_aoe_damage_ability_fre_ha_01` | unknown effect |
| REVIEW | abilities | `jeanne_d_arc_buff_follower_aura_fre_ha_01` | unknown effect |
| REVIEW | abilities | `jeanne_d_arc_buyback_1_fre_ha_01` | spawns units, unknown effect |
| REVIEW | abilities | `jeanne_d_arc_buyback_2_fre_ha_01` | spawns units, unknown effect |
| REVIEW | abilities | `jeanne_d_arc_buyback_3_fre_ha_01` | spawns units, unknown effect |
| REVIEW | abilities | `jeanne_d_arc_buyback_4_fre_ha_01` | spawns units, unknown effect |
| REVIEW | abilities | `jeanne_d_arc_construction_aura_fre_ha_01` | unknown effect |
| REVIEW | abilities | `jeanne_d_arc_divine_restoration_fre_ha_01` | unknown effect |
| REVIEW | abilities | `jeanne_d_arc_experience_gain_fre_ha_01` | unknown effect |
| REVIEW | abilities | `jeanne_d_arc_honorable_heart_fre_ha_01` | unknown effect |
| REVIEW | abilities | `jeanne_d_arc_influence_building_fre_ha_01` | unknown effect |
| REVIEW | abilities | `jeanne_d_arc_inspired_ally_fre_ha_01` | unknown effect |
| REVIEW | abilities | `jeanne_d_arc_rallying_call_crossbows_fre_ha_01` | unknown effect |
| REVIEW | abilities | `jeanne_d_arc_rallying_call_manatarms_fre_ha_01` | unknown effect |
| REVIEW | abilities | `jeanne_d_arc_ranged_damage_ability_fre_ha_01` | unknown effect |
| REVIEW | abilities | `jeanne_d_arc_talented_builder_fre_ha_01` | unknown effect |
| REVIEW | abilities | `jeanne_d_arc_valorous_inspiration_fre_ha_01` | unknown effect |
| REVIEW | abilities | `monk_conversion` | unknown effect |
| REVIEW | abilities | `town_center_town_bell` | unknown effect |
| MISSING changes blueprints | units | `unit_rally_horseman_3_fre_ha_01` | changes blueprints |
| MISSING changes blueprints | units | `unit_rally_horseman_4_fre_ha_01` | changes blueprints |
| MISSING changes blueprints | units | `unit_rally_manatarms_3_fre_ha_01` | changes blueprints |
| MISSING changes blueprints | units | `unit_rally_manatarms_4_fre_ha_01` | changes blueprints |
| REVIEW | technologies | `upgrade_econ_resource_wood_fell_rate_1` | unknown effect |
| REVIEW | technologies | `upgrade_keep_cannon` | unknown effect |
| REVIEW | technologies | `upgrade_keep_springald` | unknown effect |
| REVIEW | technologies | `upgrade_outpost_arrowslits` | unknown effect |
| REVIEW | technologies | `upgrade_siege_engineers` | unknown effect |
| REVIEW | technologies | `upgrade_tech_university_murder_holes_4` | unknown effect |
