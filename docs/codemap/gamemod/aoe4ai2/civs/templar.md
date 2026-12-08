# Templar (`templar`)

Written by the [civ audit](../../../scripts/civ-audit.md) from [`templar.scar`](../../../../../gamemod/aoe4ai2/assets/scar/civs/templar.scar) and base data; rerun it rather than editing this page. Slots: [civ_plugins.md](../civ_plugins.md).

## Nothing to record (`none_needed`)

| Blueprint | Why |
|---|---|
| `upgrade_unit_religious_herbal_medicine_4` | Herbal Medicine: a technology, not a unit upgrade |
| `upgrade_unit_religious_piety_4` | Piety: a technology, not a unit upgrade |
| `upgrade_unit_religious_tithe_barn_4` | Tithe Barns: a technology, not a unit upgrade |

## Veterancy

19 upgrades re-read their owner's blueprints: `upgrade_unit_archer_3`, `upgrade_unit_archer_4`, `upgrade_unit_confrere_3_tem`, `upgrade_unit_confrere_4_tem`, `upgrade_unit_crossbowman_4`, `upgrade_unit_genitour_4_tem`, `upgrade_unit_genoese_crossbow_4_tem`, `upgrade_unit_heavy_spearman_4_tem`, `upgrade_unit_horseman_3`, `upgrade_unit_horseman_4`, `upgrade_unit_hospitaller_3_tem`, `upgrade_unit_hospitaller_4_tem`, `upgrade_unit_knight_templar_4_tem`, `upgrade_unit_manatarms_4`, `upgrade_unit_serjeant_3_tem`, `upgrade_unit_serjeant_4_tem`, `upgrade_unit_spearman_2`, `upgrade_unit_spearman_3`, `upgrade_unit_spearman_4`.

## Audit

Blueprints base data gives this race and not every race, by verdict: REVIEW 9, auto 200, ok 3. The verdicts are in [civ-audit.md](../../../scripts/civ-audit.md#report); those not ok or auto are listed.

## Flagged

| Verdict | Category | Blueprint | Does |
|---|---|---|---|
| REVIEW | abilities | `fireship_self_detonate` | unknown effect |
| REVIEW | abilities | `general_heal_self` | unknown effect |
| REVIEW | abilities | `monk_conversion` | unknown effect |
| REVIEW | abilities | `town_center_town_bell` | unknown effect |
| REVIEW | technologies | `upgrade_keep_springald` | unknown effect |
| REVIEW | technologies | `upgrade_outpost_arrowslits` | unknown effect |
| REVIEW | technologies | `upgrade_safe_passage_tem` | spawns units |
| REVIEW | technologies | `upgrade_siege_engineers` | unknown effect |
| REVIEW | technologies | `upgrade_tech_university_murder_holes_4` | unknown effect |
