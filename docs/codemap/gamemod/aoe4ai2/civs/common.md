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

## Ledger

Every blueprint at least half the races share, and what handles it: UNACCOUNTED 13, core 79, key ok 6, none_needed 3. `core` is the recorder's own rule for the category; the rules and verdicts are in [civ-audit.md](../../../scripts/civ-audit.md).

## Blueprints

| Verdict | Category | Blueprint | Name | Handled by | How | Code |
|---|---|---|---|---|---|---|
| UNACCOUNTED | abilities | `fireship_self_detonate` | Detonate | - | base data effects: unknown | - |
| UNACCOUNTED | abilities | `monk_conversion` | Conversion | - | base data effects: unknown | - |
| UNACCOUNTED | abilities | `town_center_town_bell` | Ring the Town Bell | - | base data effects: unknown | - |
| UNACCOUNTED | technologies | `upgrade_econ_resource_gold_harvest_rate_3` | Shaft Mining | - | base data effects: none | - |
| UNACCOUNTED | technologies | `upgrade_econ_resource_wood_fell_rate_1` | Forestry | - | base data effects: unknown | - |
| UNACCOUNTED | technologies | `upgrade_keep_cannon` | Cannon Emplacement | - | base data effects: unknown | - |
| UNACCOUNTED | technologies | `upgrade_keep_springald` | Springald Emplacement | - | base data effects: unknown | - |
| UNACCOUNTED | technologies | `upgrade_naval_arrowslits` | Naval Arrowslits | - | base data effects: none | - |
| UNACCOUNTED | technologies | `upgrade_outpost_arrowslits` | Arrowslits | - | base data effects: unknown | - |
| UNACCOUNTED | technologies | `upgrade_ranged_archer_silkstring` | Silk Bowstrings | - | base data effects: none | - |
| UNACCOUNTED | technologies | `upgrade_ranged_leadshot` | Serpentine Powder | - | base data effects: none | - |
| UNACCOUNTED | technologies | `upgrade_siege_engineers` | Siege Engineering | - | base data effects: unknown | - |
| UNACCOUNTED | technologies | `upgrade_tech_university_murder_holes_4` | Boiling Oil | - | base data effects: unknown | - |
| ok | abilities | `capture_farm` | (translation not found) (undefined) | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `core_xbox_siege_deploy` | Unpack | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `drop_attached_entity` | Drop Carcass | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `force_dropoff` | Drop Off | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `melee_vulnerability_ram` | melee_vulnerability_ram | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `military_charge` | Charge | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `military_spearwall` | Spearwall | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `monk_capture_holy_site` | monk_capture_holy_site | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `monk_heal_target` | Heal | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `monk_remove_relic` | (translation not found) (undefined) | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `monk_statetree_deposit_relic` | Place Relic | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `monk_statetree_drop_relic` | Drop Relic | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `naval_chain_shot` | Chain Shot | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `naval_formation_column` | Column Formation (Off) | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `naval_formation_line` | Line Formation (Off) | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `naval_formation_spread` | Staggered Formation (Off) | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `naval_man_the_sails` | Man The Sails | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `naval_repair` | Naval Repair | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `pickup_carcass` | pickup_carcass | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `pickup_carcass_no_boar` | pickup_carcass_no_boar | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `pickup_relic` | pickup_relic | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `regicide_king_sprint` | Sprint | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `regicide_king_treason` | Treason | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `scout_drop_off_all_at_entity` | scout_drop_off_all_at_entity | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `scout_drop_off_herd_at_entity` | Herd Sheep to Building | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `scout_set_dropoff_target` | Set Automatic Dropoff Target | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `siege_tower_hold_unload` | Unload Garrison | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `siege_tower_unload_on_wall` | (translation not found) (undefined) | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `spearman_spearwall` | spearman_spearwall | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `villager_repair` | Repair | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `villager_town_bell` | Seek Shelter | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | technologies | `upgrade_econ_drift_nets` | Drift Nets | core | stats only, none recorded | - |
| ok | technologies | `upgrade_econ_extended_lines` | Extended Lines | core | stats only, none recorded | - |
| ok | technologies | `upgrade_econ_resource_food_harvest_rate_2` | Horticulture | core | stats only, none recorded | - |
| ok | technologies | `upgrade_econ_resource_food_harvest_rate_3` | Fertilization | core | stats only, none recorded | - |
| ok | technologies | `upgrade_econ_resource_food_harvest_rate_4` | Precision Cross-Breeding | core | stats only, none recorded | - |
| ok | technologies | `upgrade_econ_resource_gold_harvest_rate_2` | Specialized Pick | core | stats only, none recorded | - |
| ok | technologies | `upgrade_econ_resource_gold_harvest_rate_4` | Cupellation | core | stats only, none recorded | - |
| ok | technologies | `upgrade_econ_resource_wood_harvest_rate_2` | Double Broadax | core | stats only, none recorded | - |
| ok | technologies | `upgrade_econ_resource_wood_harvest_rate_3` | Lumber Preservation | core | stats only, none recorded | - |
| ok | technologies | `upgrade_econ_resource_wood_harvest_rate_4` | Crosscut Saw | core | stats only, none recorded | - |
| ok | technologies | `upgrade_econ_villager_hunting_gear_1` | Survival Techniques | core | stats only, none recorded | - |
| ok | technologies | `upgrade_manatarms_elite_army_tactics` | Elite Army Tactics | core | stats only; hp read every tick | [recorder.scar:629](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L629) |
| ok | technologies | `upgrade_melee_armor_i` | Fitted Leatherwork | core | stats only, none recorded | - |
| ok | technologies | `upgrade_melee_armor_ii` | Insulated Helm | core | stats only, none recorded | - |
| ok | technologies | `upgrade_melee_armor_iii` | Master Smiths | core | stats only, none recorded | - |
| ok | technologies | `upgrade_melee_damage_i` | Bloomery | core | stats only, none recorded | - |
| ok | technologies | `upgrade_melee_damage_ii` | Decarbonization | core | stats only, none recorded | - |
| ok | technologies | `upgrade_melee_damage_iii` | Damascus Steel | core | stats only, none recorded | - |
| ok | technologies | `upgrade_naval_armored_hull` | Armored Hull | core | stats only; hp read every tick | [recorder.scar:629](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L629) |
| ok | technologies | `upgrade_naval_explosives` | Explosives | core | stats only, none recorded | - |
| ok | technologies | `upgrade_naval_extra_hammocks` | Extra Hammocks | core | stats only, none recorded | - |
| ok | technologies | `upgrade_naval_heated_shot` | Heated Shot | core | stats only, none recorded | - |
| ok | technologies | `upgrade_naval_incendiaries` | Incendiaries | core | stats only, none recorded | - |
| ok | technologies | `upgrade_naval_shipwrights` | Shipwrights | core | stats only; hp read every tick | [recorder.scar:629](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L629) |
| ok | technologies | `upgrade_naval_springald_ship_upgrade_1` | Springald Crews | core | stats only, none recorded | - |
| ok | technologies | `upgrade_naval_swivel_cannon` | Swivel Cannon | core | stats only, none recorded | - |
| ok | technologies | `upgrade_outpost_stone` | Fortify Outpost | core | stats only; hp read every tick | [recorder.scar:629](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L629) |
| ok | technologies | `upgrade_ram_scaling` | Lightweight Beams | core | stats only, none recorded | - |
| ok | technologies | `upgrade_ranged_armor_i` | Iron Undermesh | core | stats only, none recorded | - |
| ok | technologies | `upgrade_ranged_armor_ii` | Wedge Rivets | core | stats only, none recorded | - |
| ok | technologies | `upgrade_ranged_armor_iii` | Angled Surfaces | core | stats only, none recorded | - |
| ok | technologies | `upgrade_ranged_damage_i` | Steeled Arrow | core | stats only, none recorded | - |
| ok | technologies | `upgrade_ranged_damage_ii` | Balanced Projectiles | core | stats only, none recorded | - |
| ok | technologies | `upgrade_ranged_damage_iii` | Platecutter Point | core | stats only, none recorded | - |
| ok | technologies | `upgrade_ranged_incendiary` | Incendiary Arrows | core | stats only, none recorded | - |
| ok | technologies | `upgrade_scout_forester` | Professional Scouts | core | stats only, none recorded | - |
| ok | technologies | `upgrade_scout_los_increase` | Spyglass | core | stats only, none recorded | - |
| ok | technologies | `upgrade_siege_adjustable_crossbar` | Adjustable Crossbars | core | stats only, none recorded | - |
| ok | technologies | `upgrade_siege_chemistry` | Chemistry | core | stats only, none recorded | - |
| ok | technologies | `upgrade_siege_mathematics` | Geometry | core | stats only, none recorded | - |
| ok | technologies | `upgrade_siege_roller_trigger` | Roller Shutter Triggers | core | stats only, none recorded | - |
| ok | technologies | `upgrade_siege_weapon_speed` | Greased Axles | core | stats only, none recorded | - |
| ok | technologies | `upgrade_siege_works` | Siege Works | core | stats only; hp read every tick | [recorder.scar:629](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L629) |
| ok | technologies | `upgrade_tech_military_academy` | Military Academy | core | stats only, none recorded | - |
| ok | technologies | `upgrade_tech_university_architecture_4` | Court Architects | core | stats only; hp read every tick | [recorder.scar:629](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L629) |
| ok | technologies | `upgrade_tech_university_biology` | Biology | core | stats only; hp read every tick | [recorder.scar:629](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L629) |
| ok | technologies | `upgrade_unit_religious_herbal_medicine_4` | Herbal Medicine | none_needed | Herbal Medicine: a technology, not a unit upgrade | [common.scar:34](../../../../../gamemod/aoe4ai2/assets/scar/civs/common.scar#L34) |
| ok | technologies | `upgrade_unit_religious_piety_4` | Piety | none_needed | Piety: a technology, not a unit upgrade | [common.scar:35](../../../../../gamemod/aoe4ai2/assets/scar/civs/common.scar#L35) |
| ok | technologies | `upgrade_unit_religious_tithe_barn_4` | Tithe Barns | none_needed | Tithe Barns: a technology, not a unit upgrade | [common.scar:36](../../../../../gamemod/aoe4ai2/assets/scar/civs/common.scar#L36) |
| ok | technologies | `upgrade_unit_town_center_wheelbarrow_1` | Wheelbarrow | core | stats only, none recorded | - |
| ok | technologies | `upgrade_villager_health` | Textiles | core | stats only; hp read every tick | [recorder.scar:629](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L629) |

## State-model keys

| Verdict | Key | Bound by | Read by | Code |
|---|---|---|---|---|
| ok | `Relic_Count` | Entity.Float | trait `^building_` | [common.scar:27](../../../../../gamemod/aoe4ai2/assets/scar/civs/common.scar#L27) |
| ok | `UI_Progress` | Entity.Float | trait `^building_` | [common.scar:27](../../../../../gamemod/aoe4ai2/assets/scar/civs/common.scar#L27) |
| ok | `entity_state_gather_stone` | Entity.Bool | trait `^building_` | [common.scar:28](../../../../../gamemod/aoe4ai2/assets/scar/civs/common.scar#L28) |
| ok | `healing_count` | Entity.Int, Leader.Int | trait `^building_` | [common.scar:28](../../../../../gamemod/aoe4ai2/assets/scar/civs/common.scar#L28) |
| ok | `show_self_repairing_ui` | Entity.Float | trait `^building_` | [common.scar:27](../../../../../gamemod/aoe4ai2/assets/scar/civs/common.scar#L27) |
| ok | `total_keep_count` | LocalPlayer.Int | player_keys | [common.scar:21](../../../../../gamemod/aoe4ai2/assets/scar/civs/common.scar#L21) |
