# French (`french`)

Written by the [civ audit](../../../scripts/civ-audit.md) from [`french.scar`](../../../../../gamemod/aoe4ai2/assets/scar/civs/french.scar) and base data; rerun it rather than editing this page. Slots: [civ_plugins.md](../civ_plugins.md).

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

Blueprints base data gives this race and fewer than half the races, by verdict: REVIEW 3, auto 118, ok 3. The verdicts are in [civ-audit.md](../../../scripts/civ-audit.md); those not ok or auto are listed.

## Flagged

| Verdict | Category | Blueprint | Does |
|---|---|---|---|
| REVIEW | abilities | `general_heal_self` | unknown effect |
| REVIEW | technologies | `upgrade_enlistment_incentives_fre` | unknown effect |
| REVIEW | technologies | `upgrade_landmark_enlistment_incentives_fre` | unknown effect |
