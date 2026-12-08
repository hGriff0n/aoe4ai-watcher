# Malian (`malian`)

Written by the [civ audit](../../../scripts/civ-audit.md) from [`malian.scar`](../../../../../gamemod/aoe4ai2/assets/scar/civs/malian.scar) and base data; rerun it rather than editing this page. Slots: [civ_plugins.md](../civ_plugins.md).

## Traits

| Blueprint pattern | Traits | Item keys |
|---|---|---|
| `outpost_mal` | - | `tolls_max` |
| `landmarka_mal` | - | `tolls_max` |

## Nothing to record (`none_needed`)

| Blueprint | Why |
|---|---|
| `upgrade_unit_religious_herbal_medicine_4` | Herbal Medicine: a technology, not a unit upgrade |
| `upgrade_unit_religious_piety_4` | Piety: a technology, not a unit upgrade |
| `upgrade_unit_religious_tithe_barn_4_mal` | Tithe Barns: a technology, not a unit upgrade |

## Veterancy

15 upgrades re-read their owner's blueprints: `upgrade_unit_archer_3_mal`, `upgrade_unit_archer_4_mal`, `upgrade_unit_freebornwarrior_4_mal`, `upgrade_unit_horseman_3_mal`, `upgrade_unit_horseman_4_mal`, `upgrade_unit_javelin_3_mal`, `upgrade_unit_javelin_4_mal`, `upgrade_unit_mansa_musofadi_3_mal`, `upgrade_unit_mansa_musofadi_4_mal`, `upgrade_unit_scout_mal_2`, `upgrade_unit_scout_mal_3`, `upgrade_unit_scout_mal_4`, `upgrade_unit_spearman_2_mal`, `upgrade_unit_spearman_3_mal`, `upgrade_unit_spearman_4_mal`.

## Audit

Blueprints base data gives this race and not every race, by verdict: REVIEW 11, auto 181, ok 3. The verdicts are in [civ-audit.md](../../../scripts/civ-audit.md#report); those not ok or auto are listed.

## Flagged

| Verdict | Category | Blueprint | Does |
|---|---|---|---|
| REVIEW | abilities | `activate_stealth_mal` | unknown effect |
| REVIEW | abilities | `fireship_self_detonate` | unknown effect |
| REVIEW | abilities | `monk_conversion` | unknown effect |
| REVIEW | abilities | `stealth_landmark_aura_mal` | unknown effect |
| REVIEW | abilities | `town_center_town_bell` | unknown effect |
| REVIEW | technologies | `upgrade_econ_resource_wood_fell_rate_1` | unknown effect |
| REVIEW | technologies | `upgrade_keep_cannon` | unknown effect |
| REVIEW | technologies | `upgrade_keep_springald` | unknown effect |
| REVIEW | technologies | `upgrade_outpost_arrowslits` | unknown effect |
| REVIEW | technologies | `upgrade_siege_engineers` | unknown effect |
| REVIEW | technologies | `upgrade_tech_university_murder_holes_4` | unknown effect |
