# Sultanate (`sultanate`)

Written by the [civ audit](../../../scripts/civ-audit.md) from [`sultanate.scar`](../../../../../gamemod/aoe4ai2/assets/scar/civs/sultanate.scar) and base data; rerun it rather than editing this page. Slots: [civ_plugins.md](../civ_plugins.md).

Every blueprint base data gives this race and fewer than half the races, under the code that handles it: Unaccounted 17, Hooks: berry mills 1, Veterancy 10, Nothing to record 5, Core: units 43, Core: buildings 22, Core: abilities 10, Core: stat technologies 60.

## Unaccounted

Nothing in the mod claims these: a plugin slot, a mechanic or a core rule must. Details are base data's effects.

| Blueprint | Category | Name | Base data effects |
|---|---|---|---|
| `building_landmark_age1_qutub_minar_control_sul` | buildings | Tower of Victory | none |
| `building_landmark_age1_quwwat_ul_islam_control_sul` | buildings | Dome of the Faith | none |
| `building_landmark_age2_khiji_mosque_control_sul` | buildings | House of Learning | none |
| `building_landmark_age2_siri_fort_control_sul` | buildings | Compound of the Defender | none |
| `building_landmark_age3_bijay_mandal_palace_control_sul` | buildings | Palace of the Sultan | none |
| `building_landmark_age3_madrasa_e_firoz_sul` | buildings | Hisar Academy | none |
| `building_wonder_age4_agra_fort_control_sul` | buildings | Great Palace of Agra | none |
| `upgrade_age2_keep_town_center_sul` | technologies | Village Fortresses | unknown |
| `upgrade_econ_resource_gold_harvest_rate_3_sul` | technologies | Shaft Mining | none |
| `upgrade_econ_resource_wood_fell_rate_1_sul` | technologies | Forestry | unknown |
| `upgrade_landmark_mahouts_sul` | technologies | Mahouts | none |
| `upgrade_landmark_paiks_sul` | technologies | Paiks | none |
| `upgrade_naval_patchwork_repairs_sul` | technologies | Salvaged Materials | none |
| `upgrade_ranged_archer_silkstring_sul` | technologies | Silk Bowstrings | none |
| `upgrade_ranged_leadshot_sul` | technologies | Serpentine Powder | none |
| `upgrade_siege_engineers_sul` | technologies | Siege Engineering | unknown |
| `upgrade_tech_university_murder_holes_4_sul` | technologies | Boiling Oil | unknown |

## Hooks: berry mills

A mill that adds food to the berry bushes near it when built: every bush is re-read, a superset. Code: [civ.scar:139](../../../../../gamemod/aoe4ai2/assets/scar/civs/civ.scar#L139).

| Blueprint | Category | Name | Details | Entry |
|---|---|---|---|---|
| `building_econ_food_control_sul` | buildings | Mill | on_built: adds 100 food to the berry bushes near it when built | [sultanate.scar:29](../../../../../gamemod/aoe4ai2/assets/scar/civs/sultanate.scar#L29) |

## Veterancy

Every `veterancy` entry becomes an `on_upgrade` hook (`load_plugins`) that re-reads every blueprint of the upgrade's owner for a few ticks. Code: [recorder.scar:1244](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1244), [recorder.scar:1263](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1263).

| Blueprint | Category | Name | Entry |
|---|---|---|---|
| `upgrade_unit_archer_3_sul` | upgrades | Upgrade to Veteran | [sultanate.scar:33](../../../../../gamemod/aoe4ai2/assets/scar/civs/sultanate.scar#L33) |
| `upgrade_unit_archer_4_sul` | upgrades | Upgrade to Elite | [sultanate.scar:34](../../../../../gamemod/aoe4ai2/assets/scar/civs/sultanate.scar#L34) |
| `upgrade_unit_crossbowman_4_sul` | upgrades | Upgrade to Elite | [sultanate.scar:35](../../../../../gamemod/aoe4ai2/assets/scar/civs/sultanate.scar#L35) |
| `upgrade_unit_horseman_3_sul` | upgrades | Upgrade to Veteran | [sultanate.scar:36](../../../../../gamemod/aoe4ai2/assets/scar/civs/sultanate.scar#L36) |
| `upgrade_unit_horseman_4_sul` | upgrades | Upgrade to Elite | [sultanate.scar:37](../../../../../gamemod/aoe4ai2/assets/scar/civs/sultanate.scar#L37) |
| `upgrade_unit_knight_4_sul` | upgrades | Upgrade to Elite | [sultanate.scar:38](../../../../../gamemod/aoe4ai2/assets/scar/civs/sultanate.scar#L38) |
| `upgrade_unit_manatarms_4_sul` | upgrades | Upgrade to Elite | [sultanate.scar:39](../../../../../gamemod/aoe4ai2/assets/scar/civs/sultanate.scar#L39) |
| `upgrade_unit_spearman_2_sul` | upgrades | Upgrade to Hardened | [sultanate.scar:40](../../../../../gamemod/aoe4ai2/assets/scar/civs/sultanate.scar#L40) |
| `upgrade_unit_spearman_3_sul` | upgrades | Upgrade to Veteran | [sultanate.scar:41](../../../../../gamemod/aoe4ai2/assets/scar/civs/sultanate.scar#L41) |
| `upgrade_unit_spearman_4_sul` | upgrades | Upgrade to Elite | [sultanate.scar:42](../../../../../gamemod/aoe4ai2/assets/scar/civs/sultanate.scar#L42) |

## Nothing to record

Listed in `none_needed`, each with why; the recorder doesn't report them as unknown civ content (`check_known`). Code: [recorder.scar:1253](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1253).

| Blueprint | Category | Name | Details | Entry |
|---|---|---|---|---|
| `upgrade_unit_religious_herbal_medicine_4_sul` | technologies | Herbal Medicine | Herbal Medicine: a technology, not a unit upgrade | [sultanate.scar:46](../../../../../gamemod/aoe4ai2/assets/scar/civs/sultanate.scar#L46) |
| `upgrade_unit_religious_piety_4_sul` | technologies | Piety | Piety: a technology, not a unit upgrade | [sultanate.scar:47](../../../../../gamemod/aoe4ai2/assets/scar/civs/sultanate.scar#L47) |
| `upgrade_unit_religious_sanctity_4_sul` | technologies | Sanctity | Sanctity: a technology, not a unit upgrade | [sultanate.scar:48](../../../../../gamemod/aoe4ai2/assets/scar/civs/sultanate.scar#L48) |
| `upgrade_unit_religious_tithe_barn_4_sul` | technologies | Tithe Barns | Tithe Barns: a technology, not a unit upgrade | [sultanate.scar:49](../../../../../gamemod/aoe4ai2/assets/scar/civs/sultanate.scar#L49) |
| `upgrade_unit_religious_zealous_4_sul` | technologies | Zeal | Zeal: a technology, not a unit upgrade | [sultanate.scar:50](../../../../../gamemod/aoe4ai2/assets/scar/civs/sultanate.scar#L50) |

## Core: units

Every player's squads are read in full every tick. Code: [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889).

| Blueprint | Category | Name |
|---|---|---|
| `unit_archer_2_sul` | units | Archer |
| `unit_archer_3_sul` | units | Veteran Archer |
| `unit_archer_4_sul` | units | Elite Archer |
| `unit_bombard_4_sul` | units | Bombard |
| `unit_cannon_4_sul` | units | Cannon |
| `unit_crossbowman_3_sul` | units | Crossbowman |
| `unit_crossbowman_4_sul` | units | Elite Crossbowman |
| `unit_culverin_4_sul` | units | Culverin |
| `unit_handcannon_4_sul` | units | Handcannoneer |
| `unit_horseman_2_sul` | units | Ghazi Raider |
| `unit_horseman_3_sul` | units | Veteran Ghazi Raider |
| `unit_horseman_4_sul` | units | Elite Ghazi Raider |
| `unit_king_1_sul` | units | King |
| `unit_knight_3_sul` | units | Lancer |
| `unit_knight_4_sul` | units | Elite Lancer |
| `unit_manatarms_3_sul` | units | Man-at-Arms |
| `unit_manatarms_4_sul` | units | Elite Man-at-Arms |
| `unit_mangonel_3_sul` | units | Mangonel |
| `unit_monk_2_sul` | units | Scholar |
| `unit_naval_combat_ship_2_sul` | units | Baghlah |
| `unit_naval_combat_warship_4_sul` | units | Xebec |
| `unit_naval_dhow_2_sul` | units | Dhow |
| `unit_naval_fireship_3_sul` | units | Explosive Dhow |
| `unit_naval_fishing_boat_2_sul` | units | Fishing Boat |
| `unit_naval_scout_2_sul` | units | Scout Ship |
| `unit_naval_trade_ship_3_sul` | units | Trade Ship |
| `unit_naval_transport_ship_2_sul` | units | Transport Ship |
| `unit_ribauldequin_4_sul` | units | Ribauldequin |
| `unit_scout_1_sul` | units | Scout |
| `unit_siege_tower_3_sul` | units | Siege Tower |
| `unit_spearman_1_sul` | units | Spearman |
| `unit_spearman_2_sul` | units | Hardened Spearman |
| `unit_spearman_3_sul` | units | Veteran Spearman |
| `unit_spearman_4_sul` | units | Elite Spearman |
| `unit_springald_3_sul` | units | Springald |
| `unit_trade_cart_sul` | units | Trader |
| `unit_trebuchet_4_cw_sul` | units | Counterweight Trebuchet |
| `unit_trebuchet_4_tr_sul` | units | Traction Trebuchet |
| `unit_villager_1_sul` | units | Villager |
| `unit_war_elephant_3_sul` | units | War Elephant |
| `unit_war_elephant_tower2_4_sul` | units | Sultan's Elite Tower Elephant |
| `unit_war_elephant_tower_4_sul` | units | Tower Elephant |
| `unit_workshop_ram_3_sul` | units | Battering Ram |

## Core: buildings

Every player's buildings are read in full every tick, and a finished construction re-reads its owner's blueprints. Landmarks and wonders are left to hooks. Code: [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300).

| Blueprint | Category | Name |
|---|---|---|
| `building_defense_keep_control_sul` | buildings | Keep |
| `building_defense_outpost_control_sul` | buildings | Outpost |
| `building_defense_palisade_gate_sul` | buildings | Palisade Gate |
| `building_defense_palisade_sul` | buildings | Palisade |
| `building_defense_tower_sul` | buildings | Stone Wall Tower |
| `building_defense_wall_gate_sul` | buildings | Stone Wall Gate |
| `building_defense_wall_sul` | buildings | Stone Wall |
| `building_econ_market_control_sul` | buildings | Market |
| `building_econ_mining_camp_control_sul` | buildings | Mining Camp |
| `building_econ_wood_control_sul` | buildings | Lumber Camp |
| `building_house_control_sul` | buildings | House |
| `building_resource_farm_control_sul` | buildings | Farm |
| `building_tech_unit_infantry_control_sul` | buildings | Blacksmith |
| `building_tech_university_control_sul` | buildings | Madrasa |
| `building_town_center_capital_sul` | buildings | Capital Town Center |
| `building_town_center_sul` | buildings | Town Center |
| `building_unit_cavalry_control_sul` | buildings | Stable |
| `building_unit_infantry_control_sul` | buildings | Barracks |
| `building_unit_naval_sul` | buildings | Dock |
| `building_unit_ranged_control_sul` | buildings | Archery Range |
| `building_unit_religious_control_sul` | buildings | Mosque |
| `building_unit_siege_control_sul` | buildings | Siege Workshop |

## Core: abilities

Every ability event re-reads its executer's blueprint. Abilities with an effect base data can't name are left to plugins. Code: [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313).

| Blueprint | Category | Name |
|---|---|---|
| `bijay_mandal_palace_timer_sul` | abilities | bijay_mandal_palace_timer_sul |
| `cant_pickup_relic_sul` | abilities | (translation not found) (undefined) |
| `improved_swords_sul` | abilities | improved_swords_sul |
| `infantry_block_stone_wall_construction_sul` | abilities | infantry_block_stone_wall_construction_sul |
| `infantry_forced_march_sul` | abilities | Forced March |
| `mosque_heal_radius_sul` | abilities | Healing Aura |
| `scholar_mapping_sul` | abilities | Mapping |
| `siri_fort_construction_cost_reduction_sul` | abilities | siri_fort_construction_cost_reduction_sul |
| `tower_of_victory_aura_sul` | abilities | Tower of Victory Aura |
| `war_elephant_speed_aura_sul` | abilities | War Elephant Caravan |

## Core: stat technologies

Base data names every effect, and each is a stat: hp (`hitpoints`) and resources (`goldGeneration`) are read every tick, the rest isn't recorded. Details are the effects. Code: [recorder.scar:629](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L629), [recorder.scar:1038](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1038).

| Blueprint | Category | Name | Details |
|---|---|---|---|
| `upgrade_age2_scholar_military_production_sul` | technologies | Efficient Production | productionSpeed |
| `upgrade_age3_war_elephant_elite_sul` | technologies | Armored Beasts | hitpoints, rangedArmor |
| `upgrade_econ_drift_nets_sul` | technologies | Drift Nets | carryCapacity, foodGatherRate, moveSpeed |
| `upgrade_econ_extended_lines_sul` | technologies | Extended Lines | carryCapacity, foodGatherRate |
| `upgrade_econ_resource_food_harvest_rate_2_sul` | technologies | Horticulture | foodGatherRate |
| `upgrade_econ_resource_food_harvest_rate_3_sul` | technologies | Fertilization | as above |
| `upgrade_econ_resource_food_harvest_rate_4_sul` | technologies | Precision Cross-Breeding | as above |
| `upgrade_econ_resource_gold_harvest_rate_2_sul` | technologies | Specialized Pick | goldGatherRate, stoneGatherRate |
| `upgrade_econ_resource_gold_harvest_rate_4_sul` | technologies | Cupellation | as above |
| `upgrade_econ_resource_wood_harvest_rate_2_sul` | technologies | Double Broadax | woodGatherRate |
| `upgrade_econ_resource_wood_harvest_rate_3_sul` | technologies | Lumber Preservation | as above |
| `upgrade_econ_resource_wood_harvest_rate_4_sul` | technologies | Crosscut Saw | as above |
| `upgrade_econ_villager_hunting_gear_1_sul` | technologies | Survival Techniques | huntGatherRate |
| `upgrade_improved_swords_sul` | technologies | Honed Blades | meleeAttack |
| `upgrade_landmark_force_march_sul` | technologies | Forced March | moveSpeed |
| `upgrade_landmark_hearty_rations_sul` | technologies | Hearty Rations | carryCapacity |
| `upgrade_landmark_house_popcap_sul` | technologies | Reinforced Foundations | hitpoints |
| `upgrade_landmark_keep_defense_compond_sul` | technologies | Slow-Burning Defenses | fireArmor |
| `upgrade_landmark_keep_defense_sul` | technologies | Slow-Burning Defenses | as above |
| `upgrade_landmark_mosque_heal_sul` | technologies | Tranquil Venue | healingRate |
| `upgrade_landmark_scholar_sight_range_sul` | technologies | All-Seeing Eye | lineOfSight |
| `upgrade_landmark_scholar_speed_sul` | technologies | Swiftness | moveSpeed |
| `upgrade_landmark_siege_elephant_sul` | technologies | Howdahs | hitpoints, rangedArmor, rangedAttack |
| `upgrade_manatarms_elite_army_tactics_sul` | technologies | Elite Army Tactics | hitpoints, meleeAttack |
| `upgrade_melee_armor_i_sul` | technologies | Fitted Leatherwork | meleeArmor |
| `upgrade_melee_armor_ii_sul` | technologies | Insulated Helm | as above |
| `upgrade_melee_armor_iii_sul` | technologies | Master Smiths | as above |
| `upgrade_melee_damage_i_sul` | technologies | Bloomery | meleeAttack |
| `upgrade_melee_damage_ii_sul` | technologies | Decarbonization | as above |
| `upgrade_melee_damage_iii_sul` | technologies | Damascus Steel | as above |
| `upgrade_naval_armored_hull_sul` | technologies | Armored Hull | hitpoints, rangedArmor |
| `upgrade_naval_explosives_sul` | technologies | Explosives | fireAttack |
| `upgrade_naval_extra_hammocks_sul` | technologies | Extra Hammocks | rangedAttack |
| `upgrade_naval_heated_shot_sul` | technologies | Heated Shot | as above |
| `upgrade_naval_incendiaries_sul` | technologies | Incendiaries | maxRange |
| `upgrade_naval_shipwrights_sul` | technologies | Shipwrights | hitpoints, rangedArmor |
| `upgrade_naval_springald_ship_upgrade_1_sul` | technologies | Springald Crews | attackSpeed, maxRange |
| `upgrade_naval_swivel_cannon_sul` | technologies | Swivel Cannon | rangedAttack |
| `upgrade_ram_scaling_sul` | technologies | Lightweight Beams | attackSpeed, buildTime |
| `upgrade_ranged_armor_i_sul` | technologies | Iron Undermesh | rangedArmor |
| `upgrade_ranged_armor_ii_sul` | technologies | Wedge Rivets | as above |
| `upgrade_ranged_armor_iii_sul` | technologies | Angled Surfaces | as above |
| `upgrade_ranged_damage_i_sul` | technologies | Steeled Arrow | rangedAttack |
| `upgrade_ranged_damage_ii_sul` | technologies | Balanced Projectiles | as above |
| `upgrade_ranged_damage_iii_sul` | technologies | Platecutter Point | as above |
| `upgrade_ranged_incendiary_sul` | technologies | Incendiary Arrows | as above |
| `upgrade_scout_forester_sul` | technologies | Professional Scouts | huntCarryCapacity, rangedAttack |
| `upgrade_scout_los_increase_sul` | technologies | Spyglass | lineOfSight |
| `upgrade_siege_adjustable_crossbar_sul` | technologies | Adjustable Crossbars | attackSpeed |
| `upgrade_siege_chemistry_sul` | technologies | Chemistry | rangedAttack, siegeAttack |
| `upgrade_siege_mathematics_sul` | technologies | Geometry | siegeAttack |
| `upgrade_siege_roller_trigger_sul` | technologies | Roller Shutter Triggers | attackSpeed, maxRange |
| `upgrade_siege_weapon_speed_sul` | technologies | Greased Axles | moveSpeed |
| `upgrade_siege_works_sul` | technologies | Siege Works | hitpoints, rangedArmor |
| `upgrade_tech_military_academy_sul` | technologies | Military Academy | buildTime |
| `upgrade_tech_university_architecture_4_sul` | technologies | Court Architects | hitpoints |
| `upgrade_tech_university_architecture_compound_sul` | technologies | Court Architects | as above |
| `upgrade_tech_university_biology_sul` | technologies | Biology | as above |
| `upgrade_unit_town_center_wheelbarrow_1_sul` | technologies | Wheelbarrow | carryCapacity, moveSpeed |
| `upgrade_villager_health_sul` | technologies | Textiles | hitpoints |
