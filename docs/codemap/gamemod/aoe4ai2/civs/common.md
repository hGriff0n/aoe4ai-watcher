# Common (every race)

Written by the [civ audit](../../../scripts/civ-audit.md) from [`common.scar`](../../../../../gamemod/aoe4ai2/assets/scar/civs/common.scar) and base data; rerun it rather than editing this page. Slots: [civ_plugins.md](../civ_plugins.md).

Every blueprint at least half the races share, and every state-model key of it, mapped to what handles it in the mod: UNACCOUNTED 13, core 79, none_needed 3, player_keys 1, trait 5. `core` is the recorder's own rule for the category; the rules are in [civ-audit.md](../../../scripts/civ-audit.md).

| Blueprint or key | Category | Name | Handled by | How | Code |
|---|---|---|---|---|---|
| `fireship_self_detonate` | abilities | Detonate | UNACCOUNTED | base data effects: unknown | - |
| `monk_conversion` | abilities | Conversion | UNACCOUNTED | base data effects: unknown | - |
| `town_center_town_bell` | abilities | Ring the Town Bell | UNACCOUNTED | base data effects: unknown | - |
| `upgrade_econ_resource_gold_harvest_rate_3` | technologies | Shaft Mining | UNACCOUNTED | base data effects: none | - |
| `upgrade_econ_resource_wood_fell_rate_1` | technologies | Forestry | UNACCOUNTED | base data effects: unknown | - |
| `upgrade_keep_cannon` | technologies | Cannon Emplacement | UNACCOUNTED | base data effects: unknown | - |
| `upgrade_keep_springald` | technologies | Springald Emplacement | UNACCOUNTED | base data effects: unknown | - |
| `upgrade_naval_arrowslits` | technologies | Naval Arrowslits | UNACCOUNTED | base data effects: none | - |
| `upgrade_outpost_arrowslits` | technologies | Arrowslits | UNACCOUNTED | base data effects: unknown | - |
| `upgrade_ranged_archer_silkstring` | technologies | Silk Bowstrings | UNACCOUNTED | base data effects: none | - |
| `upgrade_ranged_leadshot` | technologies | Serpentine Powder | UNACCOUNTED | base data effects: none | - |
| `upgrade_siege_engineers` | technologies | Siege Engineering | UNACCOUNTED | base data effects: unknown | - |
| `upgrade_tech_university_murder_holes_4` | technologies | Boiling Oil | UNACCOUNTED | base data effects: unknown | - |
| `capture_farm` | abilities | (translation not found) (undefined) | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| `core_xbox_siege_deploy` | abilities | Unpack | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| `drop_attached_entity` | abilities | Drop Carcass | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| `force_dropoff` | abilities | Drop Off | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| `melee_vulnerability_ram` | abilities | melee_vulnerability_ram | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| `military_charge` | abilities | Charge | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| `military_spearwall` | abilities | Spearwall | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| `monk_capture_holy_site` | abilities | monk_capture_holy_site | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| `monk_heal_target` | abilities | Heal | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| `monk_remove_relic` | abilities | (translation not found) (undefined) | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| `monk_statetree_deposit_relic` | abilities | Place Relic | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| `monk_statetree_drop_relic` | abilities | Drop Relic | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| `naval_chain_shot` | abilities | Chain Shot | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| `naval_formation_column` | abilities | Column Formation (Off) | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| `naval_formation_line` | abilities | Line Formation (Off) | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| `naval_formation_spread` | abilities | Staggered Formation (Off) | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| `naval_man_the_sails` | abilities | Man The Sails | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| `naval_repair` | abilities | Naval Repair | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| `pickup_carcass` | abilities | pickup_carcass | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| `pickup_carcass_no_boar` | abilities | pickup_carcass_no_boar | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| `pickup_relic` | abilities | pickup_relic | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| `regicide_king_sprint` | abilities | Sprint | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| `regicide_king_treason` | abilities | Treason | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| `scout_drop_off_all_at_entity` | abilities | scout_drop_off_all_at_entity | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| `scout_drop_off_herd_at_entity` | abilities | Herd Sheep to Building | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| `scout_set_dropoff_target` | abilities | Set Automatic Dropoff Target | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| `siege_tower_hold_unload` | abilities | Unload Garrison | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| `siege_tower_unload_on_wall` | abilities | (translation not found) (undefined) | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| `spearman_spearwall` | abilities | spearman_spearwall | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| `villager_repair` | abilities | Repair | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| `villager_town_bell` | abilities | Seek Shelter | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| `Relic_Count` | state-model key | Entity.Float | trait `^building_` | read every tick | [common.scar:26](../../../../../gamemod/aoe4ai2/assets/scar/civs/common.scar#L26) |
| `UI_Progress` | state-model key | Entity.Float | trait `^building_` | read every tick | [common.scar:26](../../../../../gamemod/aoe4ai2/assets/scar/civs/common.scar#L26) |
| `entity_state_gather_stone` | state-model key | Entity.Bool | trait `^building_` | read every tick | [common.scar:26](../../../../../gamemod/aoe4ai2/assets/scar/civs/common.scar#L26) |
| `healing_count` | state-model key | Entity.Int, Leader.Int | trait `^building_` | read every tick | [common.scar:26](../../../../../gamemod/aoe4ai2/assets/scar/civs/common.scar#L26) |
| `show_self_repairing_ui` | state-model key | Entity.Float | trait `^building_` | read every tick | [common.scar:26](../../../../../gamemod/aoe4ai2/assets/scar/civs/common.scar#L26) |
| `total_keep_count` | state-model key | LocalPlayer.Int | player_keys | read every tick | [common.scar:21](../../../../../gamemod/aoe4ai2/assets/scar/civs/common.scar#L21) |
| `upgrade_econ_drift_nets` | technologies | Drift Nets | core | stats only, none recorded | - |
| `upgrade_econ_extended_lines` | technologies | Extended Lines | core | stats only, none recorded | - |
| `upgrade_econ_resource_food_harvest_rate_2` | technologies | Horticulture | core | stats only, none recorded | - |
| `upgrade_econ_resource_food_harvest_rate_3` | technologies | Fertilization | core | stats only, none recorded | - |
| `upgrade_econ_resource_food_harvest_rate_4` | technologies | Precision Cross-Breeding | core | stats only, none recorded | - |
| `upgrade_econ_resource_gold_harvest_rate_2` | technologies | Specialized Pick | core | stats only, none recorded | - |
| `upgrade_econ_resource_gold_harvest_rate_4` | technologies | Cupellation | core | stats only, none recorded | - |
| `upgrade_econ_resource_wood_harvest_rate_2` | technologies | Double Broadax | core | stats only, none recorded | - |
| `upgrade_econ_resource_wood_harvest_rate_3` | technologies | Lumber Preservation | core | stats only, none recorded | - |
| `upgrade_econ_resource_wood_harvest_rate_4` | technologies | Crosscut Saw | core | stats only, none recorded | - |
| `upgrade_econ_villager_hunting_gear_1` | technologies | Survival Techniques | core | stats only, none recorded | - |
| `upgrade_manatarms_elite_army_tactics` | technologies | Elite Army Tactics | core | stats only; hp read every tick | [recorder.scar:629](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L629) |
| `upgrade_melee_armor_i` | technologies | Fitted Leatherwork | core | stats only, none recorded | - |
| `upgrade_melee_armor_ii` | technologies | Insulated Helm | core | stats only, none recorded | - |
| `upgrade_melee_armor_iii` | technologies | Master Smiths | core | stats only, none recorded | - |
| `upgrade_melee_damage_i` | technologies | Bloomery | core | stats only, none recorded | - |
| `upgrade_melee_damage_ii` | technologies | Decarbonization | core | stats only, none recorded | - |
| `upgrade_melee_damage_iii` | technologies | Damascus Steel | core | stats only, none recorded | - |
| `upgrade_naval_armored_hull` | technologies | Armored Hull | core | stats only; hp read every tick | [recorder.scar:629](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L629) |
| `upgrade_naval_explosives` | technologies | Explosives | core | stats only, none recorded | - |
| `upgrade_naval_extra_hammocks` | technologies | Extra Hammocks | core | stats only, none recorded | - |
| `upgrade_naval_heated_shot` | technologies | Heated Shot | core | stats only, none recorded | - |
| `upgrade_naval_incendiaries` | technologies | Incendiaries | core | stats only, none recorded | - |
| `upgrade_naval_shipwrights` | technologies | Shipwrights | core | stats only; hp read every tick | [recorder.scar:629](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L629) |
| `upgrade_naval_springald_ship_upgrade_1` | technologies | Springald Crews | core | stats only, none recorded | - |
| `upgrade_naval_swivel_cannon` | technologies | Swivel Cannon | core | stats only, none recorded | - |
| `upgrade_outpost_stone` | technologies | Fortify Outpost | core | stats only; hp read every tick | [recorder.scar:629](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L629) |
| `upgrade_ram_scaling` | technologies | Lightweight Beams | core | stats only, none recorded | - |
| `upgrade_ranged_armor_i` | technologies | Iron Undermesh | core | stats only, none recorded | - |
| `upgrade_ranged_armor_ii` | technologies | Wedge Rivets | core | stats only, none recorded | - |
| `upgrade_ranged_armor_iii` | technologies | Angled Surfaces | core | stats only, none recorded | - |
| `upgrade_ranged_damage_i` | technologies | Steeled Arrow | core | stats only, none recorded | - |
| `upgrade_ranged_damage_ii` | technologies | Balanced Projectiles | core | stats only, none recorded | - |
| `upgrade_ranged_damage_iii` | technologies | Platecutter Point | core | stats only, none recorded | - |
| `upgrade_ranged_incendiary` | technologies | Incendiary Arrows | core | stats only, none recorded | - |
| `upgrade_scout_forester` | technologies | Professional Scouts | core | stats only, none recorded | - |
| `upgrade_scout_los_increase` | technologies | Spyglass | core | stats only, none recorded | - |
| `upgrade_siege_adjustable_crossbar` | technologies | Adjustable Crossbars | core | stats only, none recorded | - |
| `upgrade_siege_chemistry` | technologies | Chemistry | core | stats only, none recorded | - |
| `upgrade_siege_mathematics` | technologies | Geometry | core | stats only, none recorded | - |
| `upgrade_siege_roller_trigger` | technologies | Roller Shutter Triggers | core | stats only, none recorded | - |
| `upgrade_siege_weapon_speed` | technologies | Greased Axles | core | stats only, none recorded | - |
| `upgrade_siege_works` | technologies | Siege Works | core | stats only; hp read every tick | [recorder.scar:629](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L629) |
| `upgrade_tech_military_academy` | technologies | Military Academy | core | stats only, none recorded | - |
| `upgrade_tech_university_architecture_4` | technologies | Court Architects | core | stats only; hp read every tick | [recorder.scar:629](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L629) |
| `upgrade_tech_university_biology` | technologies | Biology | core | stats only; hp read every tick | [recorder.scar:629](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L629) |
| `upgrade_unit_religious_herbal_medicine_4` | technologies | Herbal Medicine | none_needed | Herbal Medicine: a technology, not a unit upgrade | [common.scar:34](../../../../../gamemod/aoe4ai2/assets/scar/civs/common.scar#L34) |
| `upgrade_unit_religious_piety_4` | technologies | Piety | none_needed | Piety: a technology, not a unit upgrade | [common.scar:35](../../../../../gamemod/aoe4ai2/assets/scar/civs/common.scar#L35) |
| `upgrade_unit_religious_tithe_barn_4` | technologies | Tithe Barns | none_needed | Tithe Barns: a technology, not a unit upgrade | [common.scar:36](../../../../../gamemod/aoe4ai2/assets/scar/civs/common.scar#L36) |
| `upgrade_unit_town_center_wheelbarrow_1` | technologies | Wheelbarrow | core | stats only, none recorded | - |
| `upgrade_villager_health` | technologies | Textiles | core | stats only; hp read every tick | [recorder.scar:629](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L629) |
