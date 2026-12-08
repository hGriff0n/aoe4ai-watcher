# Common (every race)

Written by the [civ audit](../../../scripts/civ-audit.md) from [`common.scar`](../../../../../gamemod/aoe4ai2/assets/scar/civs/common.scar) and base data; rerun it rather than editing this page. Slots: [civ_plugins.md](../civ_plugins.md).

## Player keys

| Key | Kind |
|---|---|
| `total_keep_count` | int |

## Currencies

| Key |
|---|
| `action` |

## Traits

| Blueprint pattern | Traits | Item keys |
|---|---|---|
| `^building_` | - | `Relic_Count`, `UI_Progress`, `entity_state_gather_stone`, `healing_count`, `show_self_repairing_ui` |

## Nothing to record (`none_needed`)

| Blueprint | Why |
|---|---|
| `upgrade_unit_religious_herbal_medicine_4` | Herbal Medicine: a technology, not a unit upgrade |
| `upgrade_unit_religious_piety_4` | Piety: a technology, not a unit upgrade |
| `upgrade_unit_religious_tithe_barn_4` | Tithe Barns: a technology, not a unit upgrade |

## Audit

Blueprints at least half the races share, by verdict: REVIEW 9, auto 83, ok 3. The verdicts are in [civ-audit.md](../../../scripts/civ-audit.md); those not ok or auto are listed.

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
