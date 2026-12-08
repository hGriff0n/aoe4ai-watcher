# Byzantine (`byzantine`)

Written by the [civ audit](../../../scripts/civ-audit.md) from [`byzantine.scar`](../../../../../gamemod/aoe4ai2/assets/scar/civs/byzantine.scar) and base data; rerun it rather than editing this page. Slots: [civ_plugins.md](../civ_plugins.md).

## Currencies

| Key |
|---|
| `merc_byz` |

## Traits

| Blueprint pattern | Traits | Item keys |
|---|---|---|
| `cistern` | - | `cistern_network_level_byz` |

## Nothing to record (`none_needed`)

| Blueprint | Why |
|---|---|
| `upgrade_unit_religious_herbal_medicine_4` | Herbal Medicine: a technology, not a unit upgrade |
| `upgrade_unit_religious_piety_4` | Piety: a technology, not a unit upgrade |
| `upgrade_unit_religious_tithe_barn_4` | Tithe Barns: a technology, not a unit upgrade |

## Veterancy

12 upgrades re-read their owner's blueprints: `upgrade_unit_archer_3`, `upgrade_unit_archer_4`, `upgrade_unit_crossbowman_4`, `upgrade_unit_horseman_3`, `upgrade_unit_horseman_4`, `upgrade_unit_knight_4_byz`, `upgrade_unit_manatarms_4_byz`, `upgrade_unit_mercenary_3_tower_alt_byz`, `upgrade_unit_mercenary_4_tower_alt_byz`, `upgrade_unit_spearman_2_byz`, `upgrade_unit_spearman_3_byz`, `upgrade_unit_spearman_4_byz`.

## Audit

Blueprints base data gives this race and not every race, by verdict: REVIEW 27, auto 230, ok 3. The verdicts are in [civ-audit.md](../../../scripts/civ-audit.md#report); those not ok or auto are listed.

## Flagged

| Verdict | Category | Blueprint | Does |
|---|---|---|---|
| REVIEW | abilities | `activate_stealth_mal` | unknown effect |
| REVIEW | buildings | `building_landmark_age3_western_merc_house_byz` | spawns units |
| REVIEW | abilities | `cistern_influence_gathering_bonus_1_byz` | unknown effect |
| REVIEW | abilities | `field_stone_buff_info_byz` | unknown effect |
| REVIEW | abilities | `fireship_self_detonate` | unknown effect |
| REVIEW | abilities | `mamluk_swap_to_bow_weapon` | unknown effect |
| REVIEW | abilities | `mamluk_swap_to_sword_weapon` | unknown effect |
| REVIEW | abilities | `monk_conversion` | unknown effect |
| REVIEW | abilities | `naval_transport_movespeed_unload_byz` | unknown effect |
| REVIEW | abilities | `oil_villager_fish_dropoff_byz` | unknown effect |
| REVIEW | abilities | `pilgrim_flask_byz` | unknown effect |
| REVIEW | abilities | `sipahi_stamina_ott` | unknown effect |
| REVIEW | abilities | `toggle_automatic_flask_byz` | unknown effect |
| REVIEW | abilities | `toggle_landmark_cistern_influence_2_byz` | unknown effect |
| REVIEW | abilities | `toggle_landmark_cistern_influence_3_byz` | unknown effect |
| REVIEW | abilities | `toggle_landmark_cistern_influence_4_byz` | unknown effect |
| REVIEW | abilities | `town_center_town_bell` | unknown effect |
| REVIEW | technologies | `upgrade_econ_resource_wood_fell_rate_1` | unknown effect |
| REVIEW | technologies | `upgrade_fireship_liquid_explosives_byz` | unknown effect |
| REVIEW | technologies | `upgrade_heavy_dromon_byz` | unknown effect |
| REVIEW | technologies | `upgrade_hippodrome_cataphract_byz` | unknown effect |
| REVIEW | technologies | `upgrade_keep_cannon` | unknown effect |
| REVIEW | technologies | `upgrade_keep_mangonel_byz` | unknown effect |
| REVIEW | technologies | `upgrade_outpost_arrowslits` | unknown effect |
| REVIEW | technologies | `upgrade_siege_engineers` | unknown effect |
| REVIEW | technologies | `upgrade_tech_university_murder_holes_4` | unknown effect |
| REVIEW | abilities | `winery_food_dropoff_imp_byz` | unknown effect |
