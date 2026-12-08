# Ottoman (`ottoman`)

Written by the [civ audit](../../../scripts/civ-audit.md) from [`ottoman.scar`](../../../../../gamemod/aoe4ai2/assets/scar/civs/ottoman.scar) and base data; rerun it rather than editing this page. Slots: [civ_plugins.md](../civ_plugins.md).

## Player keys

| Key | Kind |
|---|---|
| `imperial_council_exp_ott` | float |
| `imperial_council_level_ott` | float |

## Currencies

| Key |
|---|
| `command` |

## Traits

| Blueprint pattern | Traits | Item keys |
|---|---|---|
| `cifte_orchard` | refills | - |

## Hooks

| Event | Blueprint | Hook | Why |
|---|---|---|---|
| on_built | `building_landmark_age1_cifte_minareli_medrese_ott` | spawner | grows 4 orchards (berry bushes) one by one, about 40 s apart |

## Covered elsewhere (`audited`)

| Blueprint | How |
|---|---|
| `building_landmark_age1_cifte_minareli_medrese_ott` | its orchards regrow: they carry the refills trait |

## Nothing to record (`none_needed`)

| Blueprint | Why |
|---|---|
| `upgrade_unit_religious_herbal_medicine_4` | Herbal Medicine: a technology, not a unit upgrade |
| `upgrade_unit_religious_piety_4` | Piety: a technology, not a unit upgrade |
| `upgrade_unit_religious_tithe_barn_4_ott` | Tithe Barns: a technology, not a unit upgrade |

## Veterancy

13 upgrades re-read their owner's blueprints: `upgrade_unit_archer_3`, `upgrade_unit_archer_4`, `upgrade_unit_crossbowman_4`, `upgrade_unit_handcannon_4_ott`, `upgrade_unit_horsearcher_3_ott`, `upgrade_unit_horsearcher_4_ott`, `upgrade_unit_horseman_3_ott`, `upgrade_unit_horseman_4_ott`, `upgrade_unit_knight_4`, `upgrade_unit_manatarms_4`, `upgrade_unit_spearman_2`, `upgrade_unit_spearman_3`, `upgrade_unit_spearman_4`.

## Audit

Blueprints base data gives this race and not every race, by verdict: REVIEW 13, auto 191, ok 4. The verdicts are in [civ-audit.md](../../../scripts/civ-audit.md#report); those not ok or auto are listed.

## Flagged

| Verdict | Category | Blueprint | Does |
|---|---|---|---|
| REVIEW | abilities | `fireship_self_detonate` | unknown effect |
| REVIEW | abilities | `monk_conversion` | unknown effect |
| REVIEW | abilities | `sipahi_stamina_ott` | unknown effect |
| REVIEW | abilities | `town_center_town_bell` | unknown effect |
| REVIEW | technologies | `upgrade_anatolian_hills_ott` | spawns units |
| REVIEW | technologies | `upgrade_econ_resource_wood_fell_rate_1` | unknown effect |
| REVIEW | technologies | `upgrade_imperial_janissary_company_ott` | spawns units |
| REVIEW | technologies | `upgrade_imperial_mehter_drums_ott` | spawns units |
| REVIEW | technologies | `upgrade_imperial_monk_formation_ott` | spawns units |
| REVIEW | technologies | `upgrade_keep_springald` | unknown effect |
| REVIEW | technologies | `upgrade_outpost_arrowslits` | unknown effect |
| REVIEW | technologies | `upgrade_siege_engineers` | unknown effect |
| REVIEW | technologies | `upgrade_tech_university_murder_holes_4` | unknown effect |
