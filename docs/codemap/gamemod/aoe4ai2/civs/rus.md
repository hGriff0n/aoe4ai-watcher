# Rus (`rus`)

Written by the [civ audit](../../../scripts/civ-audit.md) from [`rus.scar`](../../../../../gamemod/aoe4ai2/assets/scar/civs/rus.scar) and base data; rerun it rather than editing this page. Slots: [civ_plugins.md](../civ_plugins.md).

## Player keys

| Key | Kind |
|---|---|
| `master_hunter_bounty_level_1_rus` | float |
| `master_hunter_bounty_level_2_rus` | float |
| `master_hunter_bounty_level_3_rus` | float |
| `master_hunter_bounty_total_rus` | float |

## Hooks

| Event | Blueprint | Hook | Why |
|---|---|---|---|
| on_built | `building_landmark_age2_muscovy_trade_company_control_rus` | spawner | High Trade House: a huntable deer every 60 s |

## Nothing to record (`none_needed`)

| Blueprint | Why |
|---|---|
| `upgrade_unit_religious_herbal_medicine_4` | Herbal Medicine: a technology, not a unit upgrade |
| `upgrade_unit_religious_piety_4` | Piety: a technology, not a unit upgrade |
| `upgrade_unit_religious_tithe_barn_4` | Tithe Barns: a technology, not a unit upgrade |

## Veterancy

12 upgrades re-read their owner's blueprints: `upgrade_unit_archer_3`, `upgrade_unit_archer_4`, `upgrade_unit_crossbowman_4`, `upgrade_unit_horsearcher_4_rus`, `upgrade_unit_horseman_3`, `upgrade_unit_horseman_4`, `upgrade_unit_knight_3_rus`, `upgrade_unit_knight_4_rus`, `upgrade_unit_manatarms_4`, `upgrade_unit_spearman_2`, `upgrade_unit_spearman_3`, `upgrade_unit_spearman_4`.

## Audit

Blueprints base data gives this race and not every race, by verdict: REVIEW 13, auto 186, ok 4. The verdicts are in [civ-audit.md](../../../scripts/civ-audit.md#report); those not ok or auto are listed.

## Flagged

| Verdict | Category | Blueprint | Does |
|---|---|---|---|
| REVIEW | abilities | `fireship_self_detonate` | unknown effect |
| REVIEW | abilities | `general_heal_self` | unknown effect |
| REVIEW | abilities | `monk_conversion` | unknown effect |
| REVIEW | abilities | `town_center_town_bell` | unknown effect |
| REVIEW | technologies | `upgrade_econ_resource_wood_fell_rate_1` | unknown effect |
| REVIEW | technologies | `upgrade_keep_cannon` | unknown effect |
| REVIEW | technologies | `upgrade_keep_springald` | unknown effect |
| REVIEW | technologies | `upgrade_naval_adaptable_hulls_rus` | unknown effect |
| REVIEW | technologies | `upgrade_saints_blessing_buff_effect_rus` | unknown effect |
| REVIEW | technologies | `upgrade_saints_blessing_duration_rus` | unknown effect |
| REVIEW | technologies | `upgrade_siege_engineers` | unknown effect |
| REVIEW | technologies | `upgrade_tech_university_murder_holes_4` | unknown effect |
| REVIEW | technologies | `upgrade_wooden_castle_arrowslits_rus` | unknown effect |
