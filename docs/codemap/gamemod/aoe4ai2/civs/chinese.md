# Chinese (`chinese`)

Written by the [civ audit](../../../scripts/civ-audit.md) from [`chinese.scar`](../../../../../gamemod/aoe4ai2/assets/scar/civs/chinese.scar) and base data; rerun it rather than editing this page. Slots: [civ_plugins.md](../civ_plugins.md).

Every blueprint base data gives this race and fewer than half the races, under the code that handles it: Unaccounted 11, Veterancy 13, Core: units 56, Core: buildings 26, Core: abilities 8, Core: stat technologies 9.

## Unaccounted

Nothing in the mod claims these: a plugin slot, a mechanic or a core rule must. Details are base data's effects.

| Blueprint | Category | Name | Base data effects |
|---|---|---|---|
| `building_landmark_age1_academy_control_chi` | buildings | Imperial Academy | none |
| `building_landmark_age1_gatehouse_control_chi` | buildings | Barbican of the Sun | none |
| `building_landmark_age2_clocktower_control_chi` | buildings | Astronomical Clocktower | none |
| `building_landmark_age2_palace_control_chi` | buildings | Imperial Palace | none |
| `building_landmark_age3_great_wall_control_rogue_chi` | buildings | Great Wall Gatehouse | none |
| `building_landmark_age3_spirit_way_control_chi` | buildings | Spirit Way | none |
| `building_wonder_age4_forbidden_control_chi` | buildings | Enclave of the Emperor | none |
| `imperial_spies` | abilities | Imperial Spies | unknown |
| `official_supervise_building_target_chi` | abilities | Supervise | unknown |
| `tower_repair_nearby_walls_chi` | abilities | Extra Materials | unknown |
| `upgrade_outpost_handcannonslits_chi` | technologies | Handcannon Slits | unknown |

## Veterancy

Every `veterancy` entry becomes an `on_upgrade` hook (`load_plugins`) that re-reads every blueprint of the upgrade's owner for a few ticks. Code: [recorder.scar:1244](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1244), [recorder.scar:1263](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1263).

| Blueprint | Category | Name | Entry |
|---|---|---|---|
| `upgrade_unit_archer_3` | upgrades | Upgrade to Veteran | [chinese.scar:36](../../../../../gamemod/aoe4ai2/assets/scar/civs/chinese.scar#L36) |
| `upgrade_unit_archer_4` | upgrades | Upgrade to Elite | [chinese.scar:37](../../../../../gamemod/aoe4ai2/assets/scar/civs/chinese.scar#L37) |
| `upgrade_unit_crossbowman_4` | upgrades | Upgrade to Elite | [chinese.scar:38](../../../../../gamemod/aoe4ai2/assets/scar/civs/chinese.scar#L38) |
| `upgrade_unit_firelancer_4_chi` | upgrades | Upgrade to Elite Fire Lancer | [chinese.scar:39](../../../../../gamemod/aoe4ai2/assets/scar/civs/chinese.scar#L39) |
| `upgrade_unit_horseman_3` | upgrades | Upgrade to Veteran | [chinese.scar:40](../../../../../gamemod/aoe4ai2/assets/scar/civs/chinese.scar#L40) |
| `upgrade_unit_horseman_4` | upgrades | Upgrade to Elite | [chinese.scar:41](../../../../../gamemod/aoe4ai2/assets/scar/civs/chinese.scar#L41) |
| `upgrade_unit_knight_4` | upgrades | Upgrade to Elite | [chinese.scar:42](../../../../../gamemod/aoe4ai2/assets/scar/civs/chinese.scar#L42) |
| `upgrade_unit_manatarms_4_chi` | upgrades | Upgrade to Elite | [chinese.scar:43](../../../../../gamemod/aoe4ai2/assets/scar/civs/chinese.scar#L43) |
| `upgrade_unit_repeater_crossbow_3_chi` | upgrades | Upgrade to Veteran | [chinese.scar:44](../../../../../gamemod/aoe4ai2/assets/scar/civs/chinese.scar#L44) |
| `upgrade_unit_repeater_crossbow_4_chi` | upgrades | Upgrade to Elite | [chinese.scar:45](../../../../../gamemod/aoe4ai2/assets/scar/civs/chinese.scar#L45) |
| `upgrade_unit_spearman_2` | upgrades | Upgrade to Hardened | [chinese.scar:46](../../../../../gamemod/aoe4ai2/assets/scar/civs/chinese.scar#L46) |
| `upgrade_unit_spearman_3` | upgrades | Upgrade to Veteran | [chinese.scar:47](../../../../../gamemod/aoe4ai2/assets/scar/civs/chinese.scar#L47) |
| `upgrade_unit_spearman_4` | upgrades | Upgrade to Elite | [chinese.scar:48](../../../../../gamemod/aoe4ai2/assets/scar/civs/chinese.scar#L48) |

## Core: units

Every player's squads are read in full every tick. Code: [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889).

| Blueprint | Category | Name |
|---|---|---|
| `unit_archer_4_chi` | units | Elite Archer |
| `unit_bombard_4_chi` | units | Bombard |
| `unit_bombard_4_clocktower_chi` | units | Clocktower Bombard |
| `unit_cannon_4_chi` | units | Cannon |
| `unit_crossbowman_3_chi` | units | Crossbowman |
| `unit_crossbowman_4_chi` | units | Elite Crossbowman |
| `unit_culverin_4_chi` | units | Culverin |
| `unit_firelancer_3_chi` | units | Fire Lancer |
| `unit_firelancer_4_chi` | units | Elite Fire Lancer |
| `unit_grenadier_2_chi` | units | Archer |
| `unit_grenadier_3_chi` | units | Archer |
| `unit_grenadier_4_chi` | units | Grenadier |
| `unit_handcannon_4_chi` | units | Handcannoneer |
| `unit_horseman_2_chi` | units | Horseman |
| `unit_horseman_3_chi` | units | Veteran Horseman |
| `unit_horseman_4_chi` | units | Elite Horseman |
| `unit_king_1_chi` | units | King |
| `unit_knight_3_chi` | units | Lancer |
| `unit_knight_4_chi` | units | Elite Lancer |
| `unit_manatarms_3_chi` | units | Palace Guard |
| `unit_manatarms_4_chi` | units | Elite Palace Guard |
| `unit_mangonel_3_chi` | units | Mangonel |
| `unit_mangonel_3_clocktower_chi` | units | Clocktower Mangonel |
| `unit_militia_cmp_chi` | units | Militia |
| `unit_monk_3_chi` | units | Monk |
| `unit_naval_combat_ship_2_chi` | units | War Junk |
| `unit_naval_combat_warship_4_chi` | units | Baochuan |
| `unit_naval_fireship_3_chi` | units | Explosive Junk |
| `unit_naval_fishing_boat_2_chi` | units | Fishing Boat |
| `unit_naval_scout_2_chi` | units | Scout Ship |
| `unit_naval_trade_ship_3_chi` | units | Trade Ship |
| `unit_naval_transport_ship_2_chi` | units | Transport Ship |
| `unit_naval_war_galley_3_chi` | units | Junk |
| `unit_nest_of_bees_4_chi` | units | Nest of Bees |
| `unit_nest_of_bees_4_clocktower_chi` | units | Clocktower Nest of Bees |
| `unit_official_1_chi` | units | Imperial Official |
| `unit_ram_3_clocktower_chi` | units | Clocktower Battering Ram |
| `unit_repeater_crossbowman_2_chi` | units | Zhuge Nu |
| `unit_repeater_crossbowman_3_chi` | units | Veteran Zhuge Nu |
| `unit_repeater_crossbowman_4_chi` | units | Elite Zhuge Nu |
| `unit_scout_1_chi` | units | Scout |
| `unit_siege_tower_3_chi` | units | Siege Tower |
| `unit_spearman_1_chi` | units | Spearman |
| `unit_spearman_2_chi` | units | Hardened Spearman |
| `unit_spearman_3_chi` | units | Veteran Spearman |
| `unit_spearman_4_chi` | units | Elite Spearman |
| `unit_springald_3_chi` | units | Springald |
| `unit_springald_3_clocktower_chi` | units | Clocktower Springald |
| `unit_supply_cart_chi` | units | Trader with Supplies |
| `unit_trade_cart_chi` | units | Trader |
| `unit_trebuchet_4_cw_chi` | units | Counterweight Trebuchet |
| `unit_trebuchet_4_cw_clocktower_chi` | units | Clocktower Counterweight Trebuchet |
| `unit_trebuchet_4_tr_chi` | units | Traction Trebuchet |
| `unit_trebuchet_4_tr_clocktower_chi` | units | Clocktower Traction Trebuchet |
| `unit_villager_1_chi` | units | Villager |
| `unit_workshop_ram_3_chi` | units | Battering Ram |

## Core: buildings

Every player's buildings are read in full every tick, and a finished construction re-reads its owner's blueprints. Landmarks and wonders are left to hooks. Code: [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300).

| Blueprint | Category | Name |
|---|---|---|
| `building_defense_keep_chi` | buildings | Keep |
| `building_defense_outpost_chi` | buildings | Outpost |
| `building_defense_palisade_chi` | buildings | Palisade |
| `building_defense_palisade_gate_chi` | buildings | Palisade Gate |
| `building_defense_tower_chi` | buildings | Stone Wall Tower |
| `building_defense_wall_chi` | buildings | Stone Wall |
| `building_defense_wall_gate_chi` | buildings | Stone Wall Gate |
| `building_dynasty_granary_control_chi` | buildings | Granary |
| `building_dynasty_pagoda_control_chi` | buildings | Pagoda |
| `building_dynasty_village_control_chi` | buildings | Village |
| `building_econ_food_control_chi` | buildings | Mill |
| `building_econ_market_control_chi` | buildings | Market |
| `building_econ_mining_camp_control_chi` | buildings | Mining Camp |
| `building_econ_wood_control_chi` | buildings | Lumber Camp |
| `building_house_control_chi` | buildings | House |
| `building_resource_farm_chi` | buildings | Farm |
| `building_tech_unit_infantry_control_chi` | buildings | Blacksmith |
| `building_tech_university_control_chi` | buildings | University |
| `building_town_center_capital_chi` | buildings | Capital Town Center |
| `building_town_center_chi` | buildings | Town Center |
| `building_unit_cavalry_control_chi` | buildings | Stable |
| `building_unit_infantry_control_chi` | buildings | Barracks |
| `building_unit_naval_chi` | buildings | Dock |
| `building_unit_ranged_control_chi` | buildings | Archery Range |
| `building_unit_religious_control_chi` | buildings | Monastery |
| `building_unit_siege_control_chi` | buildings | Siege Workshop |

## Core: abilities

Every ability event re-reads its executer's blueprint. Abilities with an effect base data can't name are left to plugins. Code: [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313).

| Blueprint | Category | Name |
|---|---|---|
| `elite_deathrattle_chi` | abilities | Deathrattle |
| `great_wall_buff_chi` | abilities | The Long Wall |
| `greatwall_chi` | abilities | greatwall_chi |
| `official_auto_collect_tax_chi` | abilities | official_auto_collect_tax_chi |
| `official_auto_collect_tax_toggle_chi` | abilities | Automatic Tax Collection (Off) |
| `official_collect_tax_target_chi` | abilities | Collect Tax |
| `official_drop_off_tax_target_chi` | abilities | Return Tax |
| `spirit_way` | abilities | Spirit Way Ancestors |

## Core: stat technologies

Base data names every effect, and each is a stat: hp (`hitpoints`) and resources (`goldGeneration`) are read every tick, the rest isn't recorded. Details are the effects. Code: [recorder.scar:629](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L629), [recorder.scar:1038](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1038).

| Blueprint | Category | Name | Details |
|---|---|---|---|
| `upgrade_dynasty_econ_bonus_chi` | technologies | Ancient Techniques | foodGatherRate, goldGatherRate, huntGatherRate, stoneGatherRate, woodGatherRate |
| `upgrade_gunpowder_cost_chi` | technologies | Additional Barrels | burst |
| `upgrade_gunpowder_damage_chi` | technologies | Pyrotechnics | maxRange |
| `upgrade_imperial_examinations_chi` | technologies | Imperial Examinations | carryCapacity |
| `upgrade_manatarms_battle_hardened_chi` | technologies | Battle Hardened | hitpoints |
| `upgrade_naval_explosive_techniques_chi` | technologies | Thunderclap Bombs | siegeAttack |
| `upgrade_reload_drills_chi` | technologies | Reload Drills | attackSpeed |
| `upgrade_scout_los_increase_chi` | technologies | Spyglass | lineOfSight |
| `upgrade_wall_repair_chi` | technologies | Extra Materials | healingRate |
