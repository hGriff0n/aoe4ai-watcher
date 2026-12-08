# Common (every race)

Written by the [civ audit](../../../scripts/civ-audit.md) from [`common.scar`](../../../../../gamemod/aoe4ai2/assets/scar/civs/common.scar) and base data; rerun it rather than editing this page. Slots: [civ_plugins.md](../civ_plugins.md).

Every blueprint at least half the races share, under the code that handles it: Unaccounted 13, Nothing to record 3, Core: abilities 31, Core: stat technologies 48.

## Unaccounted

Nothing in the mod claims these: a plugin slot, a mechanic or a core rule must. Details are base data's effects.

| Blueprint | Category | Name | Base data effects |
|---|---|---|---|
| `fireship_self_detonate` | abilities | Detonate | unknown |
| `monk_conversion` | abilities | Conversion | unknown |
| `town_center_town_bell` | abilities | Ring the Town Bell | unknown |
| `upgrade_econ_resource_gold_harvest_rate_3` | technologies | Shaft Mining | none |
| `upgrade_econ_resource_wood_fell_rate_1` | technologies | Forestry | unknown |
| `upgrade_keep_cannon` | technologies | Cannon Emplacement | unknown |
| `upgrade_keep_springald` | technologies | Springald Emplacement | unknown |
| `upgrade_naval_arrowslits` | technologies | Naval Arrowslits | none |
| `upgrade_outpost_arrowslits` | technologies | Arrowslits | unknown |
| `upgrade_ranged_archer_silkstring` | technologies | Silk Bowstrings | none |
| `upgrade_ranged_leadshot` | technologies | Serpentine Powder | none |
| `upgrade_siege_engineers` | technologies | Siege Engineering | unknown |
| `upgrade_tech_university_murder_holes_4` | technologies | Boiling Oil | unknown |

## Nothing to record

Listed in `none_needed`, each with why; the recorder doesn't report them as unknown civ content (`check_known`). Code: [recorder.scar:1253](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1253).

| Blueprint | Category | Name | Details | Entry |
|---|---|---|---|---|
| `upgrade_unit_religious_herbal_medicine_4` | technologies | Herbal Medicine | Herbal Medicine: a technology, not a unit upgrade | [common.scar:34](../../../../../gamemod/aoe4ai2/assets/scar/civs/common.scar#L34) |
| `upgrade_unit_religious_piety_4` | technologies | Piety | Piety: a technology, not a unit upgrade | [common.scar:35](../../../../../gamemod/aoe4ai2/assets/scar/civs/common.scar#L35) |
| `upgrade_unit_religious_tithe_barn_4` | technologies | Tithe Barns | Tithe Barns: a technology, not a unit upgrade | [common.scar:36](../../../../../gamemod/aoe4ai2/assets/scar/civs/common.scar#L36) |

## Core: abilities

Every ability event re-reads its executer's blueprint. Abilities with an effect base data can't name are left to plugins. Code: [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313).

| Blueprint | Category | Name |
|---|---|---|
| `capture_farm` | abilities | (translation not found) (undefined) |
| `core_xbox_siege_deploy` | abilities | Unpack |
| `drop_attached_entity` | abilities | Drop Carcass |
| `force_dropoff` | abilities | Drop Off |
| `melee_vulnerability_ram` | abilities | melee_vulnerability_ram |
| `military_charge` | abilities | Charge |
| `military_spearwall` | abilities | Spearwall |
| `monk_capture_holy_site` | abilities | monk_capture_holy_site |
| `monk_heal_target` | abilities | Heal |
| `monk_remove_relic` | abilities | (translation not found) (undefined) |
| `monk_statetree_deposit_relic` | abilities | Place Relic |
| `monk_statetree_drop_relic` | abilities | Drop Relic |
| `naval_chain_shot` | abilities | Chain Shot |
| `naval_formation_column` | abilities | Column Formation (Off) |
| `naval_formation_line` | abilities | Line Formation (Off) |
| `naval_formation_spread` | abilities | Staggered Formation (Off) |
| `naval_man_the_sails` | abilities | Man The Sails |
| `naval_repair` | abilities | Naval Repair |
| `pickup_carcass` | abilities | pickup_carcass |
| `pickup_carcass_no_boar` | abilities | pickup_carcass_no_boar |
| `pickup_relic` | abilities | pickup_relic |
| `regicide_king_sprint` | abilities | Sprint |
| `regicide_king_treason` | abilities | Treason |
| `scout_drop_off_all_at_entity` | abilities | scout_drop_off_all_at_entity |
| `scout_drop_off_herd_at_entity` | abilities | Herd Sheep to Building |
| `scout_set_dropoff_target` | abilities | Set Automatic Dropoff Target |
| `siege_tower_hold_unload` | abilities | Unload Garrison |
| `siege_tower_unload_on_wall` | abilities | (translation not found) (undefined) |
| `spearman_spearwall` | abilities | spearman_spearwall |
| `villager_repair` | abilities | Repair |
| `villager_town_bell` | abilities | Seek Shelter |

## Core: stat technologies

Base data names every effect, and each is a stat: hp (`hitpoints`) and resources (`goldGeneration`) are read every tick, the rest isn't recorded. Details are the effects. Code: [recorder.scar:629](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L629), [recorder.scar:1038](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1038).

| Blueprint | Category | Name | Details |
|---|---|---|---|
| `upgrade_econ_drift_nets` | technologies | Drift Nets | carryCapacity, foodGatherRate, moveSpeed |
| `upgrade_econ_extended_lines` | technologies | Extended Lines | carryCapacity, foodGatherRate |
| `upgrade_econ_resource_food_harvest_rate_2` | technologies | Horticulture | foodGatherRate |
| `upgrade_econ_resource_food_harvest_rate_3` | technologies | Fertilization | as above |
| `upgrade_econ_resource_food_harvest_rate_4` | technologies | Precision Cross-Breeding | as above |
| `upgrade_econ_resource_gold_harvest_rate_2` | technologies | Specialized Pick | goldGatherRate, stoneGatherRate |
| `upgrade_econ_resource_gold_harvest_rate_4` | technologies | Cupellation | as above |
| `upgrade_econ_resource_wood_harvest_rate_2` | technologies | Double Broadax | woodGatherRate |
| `upgrade_econ_resource_wood_harvest_rate_3` | technologies | Lumber Preservation | as above |
| `upgrade_econ_resource_wood_harvest_rate_4` | technologies | Crosscut Saw | as above |
| `upgrade_econ_villager_hunting_gear_1` | technologies | Survival Techniques | huntGatherRate |
| `upgrade_manatarms_elite_army_tactics` | technologies | Elite Army Tactics | hitpoints, meleeAttack |
| `upgrade_melee_armor_i` | technologies | Fitted Leatherwork | meleeArmor |
| `upgrade_melee_armor_ii` | technologies | Insulated Helm | as above |
| `upgrade_melee_armor_iii` | technologies | Master Smiths | as above |
| `upgrade_melee_damage_i` | technologies | Bloomery | meleeAttack |
| `upgrade_melee_damage_ii` | technologies | Decarbonization | as above |
| `upgrade_melee_damage_iii` | technologies | Damascus Steel | as above |
| `upgrade_naval_armored_hull` | technologies | Armored Hull | hitpoints, rangedArmor |
| `upgrade_naval_explosives` | technologies | Explosives | fireAttack |
| `upgrade_naval_extra_hammocks` | technologies | Extra Hammocks | rangedAttack |
| `upgrade_naval_heated_shot` | technologies | Heated Shot | as above |
| `upgrade_naval_incendiaries` | technologies | Incendiaries | maxRange |
| `upgrade_naval_shipwrights` | technologies | Shipwrights | hitpoints, rangedArmor |
| `upgrade_naval_springald_ship_upgrade_1` | technologies | Springald Crews | attackSpeed, maxRange |
| `upgrade_naval_swivel_cannon` | technologies | Swivel Cannon | rangedAttack |
| `upgrade_outpost_stone` | technologies | Fortify Outpost | fireArmor, hitpoints |
| `upgrade_ram_scaling` | technologies | Lightweight Beams | attackSpeed, buildTime |
| `upgrade_ranged_armor_i` | technologies | Iron Undermesh | rangedArmor |
| `upgrade_ranged_armor_ii` | technologies | Wedge Rivets | as above |
| `upgrade_ranged_armor_iii` | technologies | Angled Surfaces | as above |
| `upgrade_ranged_damage_i` | technologies | Steeled Arrow | rangedAttack |
| `upgrade_ranged_damage_ii` | technologies | Balanced Projectiles | as above |
| `upgrade_ranged_damage_iii` | technologies | Platecutter Point | as above |
| `upgrade_ranged_incendiary` | technologies | Incendiary Arrows | as above |
| `upgrade_scout_forester` | technologies | Professional Scouts | huntCarryCapacity, rangedAttack |
| `upgrade_scout_los_increase` | technologies | Spyglass | lineOfSight |
| `upgrade_siege_adjustable_crossbar` | technologies | Adjustable Crossbars | attackSpeed |
| `upgrade_siege_chemistry` | technologies | Chemistry | rangedAttack, siegeAttack |
| `upgrade_siege_mathematics` | technologies | Geometry | siegeAttack |
| `upgrade_siege_roller_trigger` | technologies | Roller Shutter Triggers | attackSpeed, maxRange |
| `upgrade_siege_weapon_speed` | technologies | Greased Axles | moveSpeed |
| `upgrade_siege_works` | technologies | Siege Works | hitpoints, rangedArmor |
| `upgrade_tech_military_academy` | technologies | Military Academy | buildTime |
| `upgrade_tech_university_architecture_4` | technologies | Court Architects | hitpoints |
| `upgrade_tech_university_biology` | technologies | Biology | as above |
| `upgrade_unit_town_center_wheelbarrow_1` | technologies | Wheelbarrow | carryCapacity, moveSpeed |
| `upgrade_villager_health` | technologies | Textiles | hitpoints |
