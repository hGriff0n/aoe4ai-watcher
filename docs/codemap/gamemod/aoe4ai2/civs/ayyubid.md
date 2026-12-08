# Ayyubid (`abbasid_ha_01`)

Written by the [civ audit](../../../scripts/civ-audit.md) from [`ayyubid.scar`](../../../../../gamemod/aoe4ai2/assets/scar/civs/ayyubid.scar) and base data; rerun it rather than editing this page. Slots: [civ_plugins.md](../civ_plugins.md).

## Hooks

| Event | Blueprint | Hook | Why |
|---|---|---|---|
| on_built | `building_econ_food_control_abb_ha_01` | recheck berry | adds 100 food to the berry bushes near it when built |
| on_upgrade | `upgrade_add_economy_wing_castle_a_abb_ha_01` | recheck berry | Economic wings: the wing taken at any age-up offers a choice between options, one of which adds food to orchards, the berry bushes under a mill's influence not yet gathered out. Each wing has one blueprint per age it is taken in (dark: the Feudal age-up, feudal: Castle, castle: Imperial, imperial: the bonus wing) and per option (a, b). Every economic wing re-reads every bush, a superset that can't miss the orchard option, whichever blueprint it is. |
| on_upgrade | `upgrade_add_economy_wing_castle_b_abb_ha_01` | recheck berry | Economic wings: the wing taken at any age-up offers a choice between options, one of which adds food to orchards, the berry bushes under a mill's influence not yet gathered out. Each wing has one blueprint per age it is taken in (dark: the Feudal age-up, feudal: Castle, castle: Imperial, imperial: the bonus wing) and per option (a, b). Every economic wing re-reads every bush, a superset that can't miss the orchard option, whichever blueprint it is. |
| on_upgrade | `upgrade_add_economy_wing_dark_a_abb_ha_01` | recheck berry | Economic wings: the wing taken at any age-up offers a choice between options, one of which adds food to orchards, the berry bushes under a mill's influence not yet gathered out. Each wing has one blueprint per age it is taken in (dark: the Feudal age-up, feudal: Castle, castle: Imperial, imperial: the bonus wing) and per option (a, b). Every economic wing re-reads every bush, a superset that can't miss the orchard option, whichever blueprint it is. |
| on_upgrade | `upgrade_add_economy_wing_dark_b_abb_ha_01` | recheck berry | Economic wings: the wing taken at any age-up offers a choice between options, one of which adds food to orchards, the berry bushes under a mill's influence not yet gathered out. Each wing has one blueprint per age it is taken in (dark: the Feudal age-up, feudal: Castle, castle: Imperial, imperial: the bonus wing) and per option (a, b). Every economic wing re-reads every bush, a superset that can't miss the orchard option, whichever blueprint it is. |
| on_upgrade | `upgrade_add_economy_wing_feudal_a_abb_ha_01` | recheck berry | Economic wings: the wing taken at any age-up offers a choice between options, one of which adds food to orchards, the berry bushes under a mill's influence not yet gathered out. Each wing has one blueprint per age it is taken in (dark: the Feudal age-up, feudal: Castle, castle: Imperial, imperial: the bonus wing) and per option (a, b). Every economic wing re-reads every bush, a superset that can't miss the orchard option, whichever blueprint it is. |
| on_upgrade | `upgrade_add_economy_wing_feudal_b_abb_ha_01` | recheck berry | Economic wings: the wing taken at any age-up offers a choice between options, one of which adds food to orchards, the berry bushes under a mill's influence not yet gathered out. Each wing has one blueprint per age it is taken in (dark: the Feudal age-up, feudal: Castle, castle: Imperial, imperial: the bonus wing) and per option (a, b). Every economic wing re-reads every bush, a superset that can't miss the orchard option, whichever blueprint it is. |
| on_upgrade | `upgrade_add_economy_wing_imperial_a_abb_ha_01` | recheck berry | Economic wings: the wing taken at any age-up offers a choice between options, one of which adds food to orchards, the berry bushes under a mill's influence not yet gathered out. Each wing has one blueprint per age it is taken in (dark: the Feudal age-up, feudal: Castle, castle: Imperial, imperial: the bonus wing) and per option (a, b). Every economic wing re-reads every bush, a superset that can't miss the orchard option, whichever blueprint it is. |
| on_upgrade | `upgrade_add_economy_wing_imperial_b_abb_ha_01` | recheck berry | Economic wings: the wing taken at any age-up offers a choice between options, one of which adds food to orchards, the berry bushes under a mill's influence not yet gathered out. Each wing has one blueprint per age it is taken in (dark: the Feudal age-up, feudal: Castle, castle: Imperial, imperial: the bonus wing) and per option (a, b). Every economic wing re-reads every bush, a superset that can't miss the orchard option, whichever blueprint it is. |

## Covered elsewhere (`audited`)

| Blueprint | How |
|---|---|
| `upgrade_add_economy_wing_castle_a_abb_ha_01` | the orchard option can be taken at any age-up; base data's text puts it only on dark_a and feudal_a |
| `upgrade_add_economy_wing_castle_b_abb_ha_01` | the orchard option can be taken at any age-up; base data's text puts it only on dark_a and feudal_a |
| `upgrade_add_economy_wing_dark_b_abb_ha_01` | the orchard option can be taken at any age-up; base data's text puts it only on dark_a and feudal_a |
| `upgrade_add_economy_wing_feudal_b_abb_ha_01` | the orchard option can be taken at any age-up; base data's text puts it only on dark_a and feudal_a |
| `upgrade_add_economy_wing_imperial_a_abb_ha_01` | the orchard option can be taken at any age-up; base data's text puts it only on dark_a and feudal_a |
| `upgrade_add_economy_wing_imperial_b_abb_ha_01` | the orchard option can be taken at any age-up; base data's text puts it only on dark_a and feudal_a |

## Nothing to record (`none_needed`)

| Blueprint | Why |
|---|---|
| `upgrade_unit_religious_herbal_medicine_4` | Herbal Medicine: a technology, not a unit upgrade |
| `upgrade_unit_religious_piety_4` | Piety: a technology, not a unit upgrade |
| `upgrade_unit_religious_tithe_barn_4_abb` | Tithe Barns: a technology, not a unit upgrade |

## Veterancy

12 upgrades re-read their owner's blueprints: `upgrade_unit_archer_3`, `upgrade_unit_archer_4`, `upgrade_unit_camel_lancer_4_abb_ha_01`, `upgrade_unit_crossbowman_4`, `upgrade_unit_horseman_3`, `upgrade_unit_horseman_4`, `upgrade_unit_mamluk_3_abb_ha_01`, `upgrade_unit_mamluk_4_abb_ha_01`, `upgrade_unit_manatarms_4_abb`, `upgrade_unit_spearman_2`, `upgrade_unit_spearman_3`, `upgrade_unit_spearman_4`.

## Audit

Blueprints base data gives this race and not every race, by verdict: REVIEW 30, auto 204, ok 12. The verdicts are in [civ-audit.md](../../../scripts/civ-audit.md#report); those not ok or auto are listed.

## Flagged

| Verdict | Category | Blueprint | Does |
|---|---|---|---|
| REVIEW | abilities | `camel_knight_charge_damage` | unknown effect |
| REVIEW | abilities | `camel_trader_buff_abb` | unknown effect |
| REVIEW | abilities | `fireship_self_detonate` | unknown effect |
| REVIEW | abilities | `ghulam_attack_abb` | unknown effect |
| REVIEW | abilities | `golden_age_tier_1_ha_01` | unknown effect |
| REVIEW | abilities | `golden_age_tier_2_ha_01` | unknown effect |
| REVIEW | abilities | `golden_age_tier_3_ha_01` | unknown effect |
| REVIEW | abilities | `golden_age_tier_4_ha_01` | unknown effect |
| REVIEW | abilities | `golden_age_tier_5_ha_01` | unknown effect |
| REVIEW | abilities | `mamluk_swap_to_bow_weapon` | unknown effect |
| REVIEW | abilities | `mamluk_swap_to_sword_weapon` | unknown effect |
| REVIEW | abilities | `mamluke_anti_cavalry_aura_abb` | unknown effect |
| REVIEW | abilities | `mangonel_swap_to_incendiary_weapon` | unknown effect |
| REVIEW | abilities | `mangonel_swap_to_kinetic_weapon` | unknown effect |
| REVIEW | abilities | `monk_aoe_heal` | unknown effect |
| REVIEW | abilities | `monk_conversion` | unknown effect |
| REVIEW | abilities | `town_center_town_bell` | unknown effect |
| REVIEW | technologies | `upgrade_add_culture_wing_castle_b_abb_ha_01` | spawns units |
| REVIEW | technologies | `upgrade_add_culture_wing_dark_b_abb_ha_01` | spawns units |
| REVIEW | technologies | `upgrade_add_culture_wing_feudal_b_abb_ha_01` | spawns units |
| REVIEW | technologies | `upgrade_add_culture_wing_imperial_b_abb_ha_01` | spawns units |
| REVIEW | technologies | `upgrade_add_military_wing_castle_a_abb_ha_01` | spawns units |
| REVIEW | technologies | `upgrade_add_military_wing_dark_a_abb_ha_01` | spawns units |
| REVIEW | technologies | `upgrade_add_military_wing_feudal_a_abb_ha_01` | spawns units |
| REVIEW | technologies | `upgrade_add_military_wing_imperial_a_abb_ha_01` | spawns units |
| REVIEW | technologies | `upgrade_econ_resource_wood_fell_rate_1` | unknown effect |
| REVIEW | technologies | `upgrade_keep_cannon` | unknown effect |
| REVIEW | technologies | `upgrade_keep_springald` | unknown effect |
| REVIEW | technologies | `upgrade_outpost_arrowslits` | unknown effect |
| REVIEW | technologies | `upgrade_tech_university_murder_holes_4` | unknown effect |
