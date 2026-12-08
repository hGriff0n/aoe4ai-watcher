# HRE (`hre`)

Written by the [civ audit](../../../scripts/civ-audit.md) from [`hre.scar`](../../../../../gamemod/aoe4ai2/assets/scar/civs/hre.scar) and base data; rerun it rather than editing this page. Slots: [civ_plugins.md](../civ_plugins.md).

## Player keys

| Key | Kind |
|---|---|
| `black_rider_count` | int |

## Currencies

| Key |
|---|
| `militia_hre` |

## Nothing to record (`none_needed`)

| Blueprint | Why |
|---|---|
| `upgrade_unit_religious_herbal_medicine_4_hre` | Herbal Medicine: a technology, not a unit upgrade |
| `upgrade_unit_religious_piety_4_hre` | Piety: a technology, not a unit upgrade |
| `upgrade_unit_religious_tithe_barn_4_hre` | Tithe Barns: a technology, not a unit upgrade |

## Veterancy

12 upgrades re-read their owner's blueprints: `upgrade_unit_archer_3`, `upgrade_unit_archer_4`, `upgrade_unit_crossbowman_4`, `upgrade_unit_horseman_3`, `upgrade_unit_horseman_4`, `upgrade_unit_knight_4`, `upgrade_unit_landsknecht_4_hre`, `upgrade_unit_manatarms_3_hre`, `upgrade_unit_manatarms_4_hre`, `upgrade_unit_spearman_2`, `upgrade_unit_spearman_3`, `upgrade_unit_spearman_4`.

## Audit

Blueprints base data gives this race and not every race, by verdict: REVIEW 9, auto 183, ok 3. The verdicts are in [civ-audit.md](../../../scripts/civ-audit.md#report); those not ok or auto are listed.

## Flagged

| Verdict | Category | Blueprint | Does |
|---|---|---|---|
| REVIEW | abilities | `fireship_self_detonate` | unknown effect |
| REVIEW | abilities | `monk_conversion` | unknown effect |
| REVIEW | abilities | `town_center_town_bell` | unknown effect |
| REVIEW | technologies | `upgrade_econ_resource_wood_fell_rate_1` | unknown effect |
| REVIEW | technologies | `upgrade_keep_cannon` | unknown effect |
| REVIEW | technologies | `upgrade_keep_springald` | unknown effect |
| REVIEW | technologies | `upgrade_outpost_arrowslits` | unknown effect |
| REVIEW | technologies | `upgrade_siege_engineers` | unknown effect |
| REVIEW | technologies | `upgrade_tech_university_murder_holes_4` | unknown effect |
