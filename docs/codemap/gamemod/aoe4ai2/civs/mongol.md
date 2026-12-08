# Mongol (`mongol`)

Written by the [civ audit](../../../scripts/civ-audit.md) from [`mongol.scar`](../../../../../gamemod/aoe4ai2/assets/scar/civs/mongol.scar) and base data; rerun it rather than editing this page. Slots: [civ_plugins.md](../civ_plugins.md).

## Player keys

| Key | Kind |
|---|---|
| `khan_active_spawner_mon` | entity |
| `khan_mon` | player |
| `silk_road_requirement_tier_1_mon` | int |
| `silk_road_requirement_tier_2_mon` | int |
| `silk_road_requirement_tier_3_mon` | int |
| `silk_road_tier_1_food_bonus_mon` | float |

## Nothing to record (`none_needed`)

| Blueprint | Why |
|---|---|
| `upgrade_unit_religious_herbal_medicine_4` | Herbal Medicine: a technology, not a unit upgrade |
| `upgrade_unit_religious_herbal_medicine_4_improved_mon` | Herbal Medicine (Improved): a technology, not a unit upgrade |
| `upgrade_unit_religious_piety_4_improved_mon` | Piety (Improved): a technology, not a unit upgrade |
| `upgrade_unit_religious_piety_4_mon` | Piety: a technology, not a unit upgrade |
| `upgrade_unit_religious_tithe_barn_4_improved_mon` | Tithe Barns (Improved): a technology, not a unit upgrade |
| `upgrade_unit_religious_tithe_barn_4_mon` | Tithe Barns: a technology, not a unit upgrade |

## Veterancy

14 upgrades re-read their owner's blueprints: `upgrade_unit_archer_3_mon`, `upgrade_unit_archer_4_mon`, `upgrade_unit_crossbowman_4_mon`, `upgrade_unit_horsearcher_3_mon`, `upgrade_unit_horsearcher_4_mon`, `upgrade_unit_horseman_2_mon`, `upgrade_unit_horseman_3_mon`, `upgrade_unit_horseman_4_mon`, `upgrade_unit_knight_3_mon`, `upgrade_unit_knight_4_mon`, `upgrade_unit_manatarms_4_mon`, `upgrade_unit_spearman_2_mon`, `upgrade_unit_spearman_3_mon`, `upgrade_unit_spearman_4_mon`.

## Audit

Blueprints base data gives this race and not every race, by verdict: REVIEW 22, auto 229, ok 6. The verdicts are in [civ-audit.md](../../../scripts/civ-audit.md#report); those not ok or auto are listed.

## Flagged

| Verdict | Category | Blueprint | Does |
|---|---|---|---|
| REVIEW | buildings | `building_wonder_age3_khanbaliq_mon` | spawns units |
| REVIEW | abilities | `fireship_self_detonate` | unknown effect |
| REVIEW | abilities | `monk_conversion` | unknown effect |
| REVIEW | abilities | `town_center_town_bell` | unknown effect |
| REVIEW | technologies | `upgrade_econ_resource_wood_fell_rate_1_improved_mon` | unknown effect |
| REVIEW | technologies | `upgrade_econ_resource_wood_fell_rate_1_mon` | unknown effect |
| REVIEW | technologies | `upgrade_improved_siege_engineers_mon` | unknown effect |
| REVIEW | technologies | `upgrade_khan_signal_arrow_improved_mon` | unknown effect |
| REVIEW | technologies | `upgrade_khan_signal_arrow_mon` | unknown effect |
| REVIEW | technologies | `upgrade_naval_piracy_mon` | unknown effect |
| REVIEW | technologies | `upgrade_ortoo_all_units_mon` | unknown effect |
| REVIEW | technologies | `upgrade_outpost_arrowslits_mon` | unknown effect |
| REVIEW | technologies | `upgrade_outpost_cannon_mon` | unknown effect |
| REVIEW | technologies | `upgrade_outpost_springald_mon` | unknown effect |
| REVIEW | technologies | `upgrade_raid_bounty_improved_mon` | unknown effect |
| REVIEW | technologies | `upgrade_raid_bounty_mon` | unknown effect |
| REVIEW | technologies | `upgrade_raid_stone_bounty_improved_mon` | unknown effect |
| REVIEW | technologies | `upgrade_raid_stone_bounty_mon` | unknown effect |
| REVIEW | technologies | `upgrade_religious_monastery_ovoo_mon` | unknown effect |
| REVIEW | technologies | `upgrade_siege_engineers` | unknown effect |
| REVIEW | technologies | `upgrade_trader_silkroad_stone_improved_mon` | unknown effect |
| REVIEW | technologies | `upgrade_trader_silkroad_stone_mon` | unknown effect |
