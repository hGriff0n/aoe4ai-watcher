# Golden Horde (`mongol_ha_gol`)

Written by the [civ audit](../../../scripts/civ-audit.md) from [`golden_horde.scar`](../../../../../gamemod/aoe4ai2/assets/scar/civs/golden_horde.scar) and base data; rerun it rather than editing this page. Slots: [civ_plugins.md](../civ_plugins.md).

## Nothing to record (`none_needed`)

| Blueprint | Why |
|---|---|
| `upgrade_unit_religious_herbal_medicine_4` | Herbal Medicine: a technology, not a unit upgrade |
| `upgrade_unit_religious_piety_4` | Piety: a technology, not a unit upgrade |

## Veterancy

13 upgrades re-read their owner's blueprints: `upgrade_unit_archer_3_mon`, `upgrade_unit_archer_4_mon`, `upgrade_unit_crossbowman_4_mon`, `upgrade_unit_horseman_2_mon`, `upgrade_unit_horseman_3_mon`, `upgrade_unit_horseman_4_mon`, `upgrade_unit_kipchak_4_mon_ha_gol`, `upgrade_unit_knight_3_mon`, `upgrade_unit_knight_4_mon`, `upgrade_unit_manatarms_4_mon`, `upgrade_unit_spearman_2_mon`, `upgrade_unit_spearman_3_mon`, `upgrade_unit_spearman_4_mon`.

## Audit

Blueprints base data gives this race and not every race, by verdict: REVIEW 13, auto 211, ok 2. The verdicts are in [civ-audit.md](../../../scripts/civ-audit.md#report); those not ok or auto are listed.

## Flagged

| Verdict | Category | Blueprint | Does |
|---|---|---|---|
| REVIEW | abilities | `call_rus_tributes_mon_ha_gol` | spawns units |
| REVIEW | abilities | `fireship_self_detonate` | unknown effect |
| REVIEW | abilities | `monk_conversion` | unknown effect |
| REVIEW | abilities | `town_center_town_bell` | unknown effect |
| REVIEW | technologies | `upgrade_econ_resource_wood_fell_rate_1_mon` | unknown effect |
| REVIEW | technologies | `upgrade_naval_piracy_mon` | unknown effect |
| REVIEW | technologies | `upgrade_outpost_arrowslits_mon` | unknown effect |
| REVIEW | technologies | `upgrade_outpost_cannon_mon` | unknown effect |
| REVIEW | technologies | `upgrade_outpost_springald_mon` | unknown effect |
| REVIEW | technologies | `upgrade_siege_engineers` | unknown effect |
| REVIEW | technologies | `upgrade_tent_castle_1_tribute_mon_ha_gol` | spawns units |
| REVIEW | technologies | `upgrade_tent_dark_2_cart_mon_ha_gol` | spawns units |
| REVIEW | technologies | `upgrade_trader_silkroad_stone_mon` | unknown effect |
