# Jin Dynasty (`jin_dynasty`)

Written by the [civ audit](../../../scripts/civ-audit.md) from [`jin_dynasty.scar`](../../../../../gamemod/aoe4ai2/assets/scar/civs/jin_dynasty.scar) and base data; rerun it rather than editing this page. Slots: [civ_plugins.md](../civ_plugins.md).

Every blueprint base data gives this race and fewer than half the races, under the code that handles it: Unaccounted 23, Core: units 47, Core: buildings 23, Core: abilities 25, Core: stat technologies 7.

## Unaccounted

Nothing in the mod claims these: a plugin slot, a mechanic or a core rule must. Details are base data's effects.

| Blueprint | Category | Name | Base data effects |
|---|---|---|---|
| `building_landmark_age1_flower_pagoda_jin` | buildings | Flower Pagoda | none |
| `building_landmark_age1_great_pasture_jin` | buildings | Great Pasture | none |
| `building_landmark_age2_dragon_pavilion_jin` | buildings | Dragon Pavilion | none |
| `building_landmark_age2_mountain_hall_jin` | buildings | Mountain Hall | none |
| `building_landmark_age3_greatwall_bastion_jin` | buildings | Great Wall Bastion | none |
| `building_landmark_age3_pagoda_forest_jin` | buildings | Pagoda Forest | none |
| `building_wonder_4_jin` | buildings | Enclave of the Emperor | none |
| `upgrade_alliance_conducted_sea_jin` | technologies | Alliance Conducted at Sea | none |
| `upgrade_collective_hunting_jin` | technologies | Collective Hunting | none |
| `upgrade_draft_horses_jin` | technologies | Draft Horses | none |
| `upgrade_heaven_shaking_thunder_jin` | technologies | Heaven Shaking Thunder | none |
| `upgrade_improved_menganmouke_jin` | technologies | Flying Fire Battalions | none |
| `upgrade_keep_bedcrossbow_jin` | technologies | Bed Crossbow Emplacement | none |
| `upgrade_keep_menganmouke_jin` | technologies | Meng'an Mouke Emplacement | none |
| `upgrade_mohe_ancestry_1_jin` | technologies | Mohe Ancestry | none |
| `upgrade_mohe_ancestry_2_jin` | technologies | Hunting Tradition | none |
| `upgrade_naval_bed_crossbow_ship_jin` | technologies | Naval Crossbows | none |
| `upgrade_outpost_handcannonslits_chi` | technologies | Handcannon Slits | unknown |
| `upgrade_quilted_armor_jin` | technologies | Quilted Armor | none |
| `upgrade_siege_weapon_speed_1_jin` | technologies | Lightweight Frames | none |
| `upgrade_siege_weapon_speed_2_jin` | technologies | Reinforced Axles | none |
| `upgrade_storm_lances_jin` | technologies | Storm Lances | none |
| `upgrade_tech_rain_of_fire_jin` | technologies | Rain of Fire | none |

## Core: units

Every player's squads are read in full every tick. Code: [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889).

| Blueprint | Category | Name |
|---|---|---|
| `unit_bedcrossbow_2_jin` | units | Bed Crossbow |
| `unit_bedcrossbow_3_jin` | units | Veteran Bed Crossbow |
| `unit_bedcrossbow_4_jin` | units | Elite Bed Crossbow |
| `unit_bombard_4_jin` | units | Bombard |
| `unit_crossbowman_3_jin` | units | Crossbowman |
| `unit_crossbowman_4_jin` | units | Elite Crossbowman |
| `unit_emissary_2_jin` | units | Emissary |
| `unit_eruptor_3_jin` | units | Eruptor |
| `unit_eruptor_4_jin` | units | Eruptor |
| `unit_horseman_2_jin_grassland` | units | Horseman |
| `unit_horseman_3_jin_grassland` | units | Veteran Horseman |
| `unit_horseman_4_jin_grassland` | units | Elite Horseman |
| `unit_iron_pagoda_2_jin_grassland` | units | Iron Pagoda |
| `unit_iron_pagoda_3_jin_grassland` | units | Veteran Iron Pagoda |
| `unit_iron_pagoda_4_jin_grassland` | units | Elite Iron Pagoda |
| `unit_king_1_jin` | units | King |
| `unit_manatarms_3_jin` | units | Man-at-Arms |
| `unit_manatarms_4_jin` | units | Elite Man-at-Arms |
| `unit_mengan_mouke_2_jin` | units | Meng'an Mouke Defender |
| `unit_mohe_tribesman_2_jin_grassland` | units | Mohe Tribesman |
| `unit_mohe_tribesman_3_jin_grassland` | units | Veteran Mohe Tribesman |
| `unit_mohe_tribesman_4_jin_grassland` | units | Elite Mohe Tribesman |
| `unit_monk_3_jin` | units | Monk |
| `unit_mounted_grenadier_4_jin` | units | Mounted Grenadier |
| `unit_mounted_villager_1_jin` | units | Mounted Villager |
| `unit_naval_baochuan_4_jin` | units | Baochuan |
| `unit_naval_fireship_2_jin` | units | Explosive Junk |
| `unit_naval_fishing_boat_1_jin` | units | Fishing Boat |
| `unit_naval_junk_2_jin` | units | Junk |
| `unit_naval_trade_ship_2_jin` | units | Trade Ship |
| `unit_naval_transport_ship_2_jin` | units | Transport Ship |
| `unit_naval_war_junk_2_jin` | units | War Junk |
| `unit_nest_of_bees_4_jin` | units | Nest of Bees |
| `unit_scout_1_jin_grassland` | units | Scout |
| `unit_siege_tower_3_jin` | units | Siege Tower |
| `unit_spearman_1_jin` | units | Spearman |
| `unit_spearman_2_jin` | units | Hardened Spearman |
| `unit_spearman_3_jin` | units | Veteran Spearman |
| `unit_spearman_4_jin` | units | Elite Spearman |
| `unit_trade_cart_jin_1` | units | Reindeer Trader |
| `unit_trade_cart_jin_1_grassland` | units | Trader |
| `unit_trebuchet_4_tr_jin` | units | Traction Trebuchet |
| `unit_tributary_fishing_boat_jin` | units | Tributary Fisherman |
| `unit_tributary_peasant_1_jin` | units | Tributary Peasant |
| `unit_villager_1_jin` | units | Villager |
| `unit_workshop_ram_2_jin` | units | Battering Ram |
| `unit_zhanma_swordsman_4_jin` | units | Zhanma Swordsman |

## Core: buildings

Every player's buildings are read in full every tick, and a finished construction re-reads its owner's blueprints. Landmarks and wonders are left to hooks. Code: [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300).

| Blueprint | Category | Name |
|---|---|---|
| `building_barracks_1_jin` | buildings | Barracks |
| `building_blacksmith_2_jin` | buildings | Blacksmith |
| `building_dock_1_jin` | buildings | Dock |
| `building_farm_1_jin` | buildings | Farm |
| `building_grassland_2_jin` | buildings | Grassland |
| `building_house_1_jin` | buildings | House |
| `building_keep_3_jin` | buildings | Keep |
| `building_lumbercamp_1_jin` | buildings | Lumber Camp |
| `building_machine_workshop_2_jin` | buildings | Machine Workshop |
| `building_market_2_jin` | buildings | Market |
| `building_mill_1_jin` | buildings | Mill |
| `building_mining_camp_1_jin` | buildings | Mining Camp |
| `building_monastery_3_jin` | buildings | Monastery |
| `building_outpost_1_jin` | buildings | Outpost |
| `building_palisade_gate_jin` | buildings | Palisade Gate |
| `building_palisade_wall_jin` | buildings | Palisade |
| `building_stable_2_jin` | buildings | War Stable |
| `building_stone_tower_jin` | buildings | Stone Wall Tower |
| `building_stone_wall_gate_jin` | buildings | Stone Wall Gate |
| `building_stone_wall_jin` | buildings | Stone Wall |
| `building_town_center_2_jin` | buildings | Town Center |
| `building_town_center_capital_jin` | buildings | Capital Town Center |
| `building_university_4_jin` | buildings | University |

## Core: abilities

Every ability event re-reads its executer's blueprint. Abilities with an effect base data can't name are left to plugins. Code: [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313).

| Blueprint | Category | Name |
|---|---|---|
| `bribe_jin` | abilities | Bribe |
| `establish_tributary_jin` | abilities | Establish Tributary |
| `grassland_influence_info_jin` | abilities | Grassland Influence |
| `heaven_shaking_thunder_aura_jin` | abilities | Heaven Shaking Thunder |
| `horse_grassland_horse_spawn` | abilities | horse_grassland_horse_spawn |
| `horseman_grassland_production_jin` | abilities | Horseman |
| `machine_workshop_repair_aura_jin` | abilities | Siege Repairs |
| `mengan_mouke_activation` | abilities | mengan_mouke_activation |
| `mengan_mouke_point_generator` | abilities | mengan_mouke_point_generator |
| `mohe_grassland_production_jin` | abilities | Mohe Tribesman |
| `mountain_hall_karma_manager` | abilities | mountain_hall_karma_manager |
| `mountain_hall_monastery_discount` | abilities | mountain_hall_monastery_discount |
| `mountain_hall_point_generator` | abilities | Karma |
| `pagoda_forest_conversion_jin` | abilities | Spiritual Awakening |
| `pagoda_forest_conversion_jin_ring_2` | abilities | Spiritual Awakening |
| `pagoda_forest_conversion_jin_ring_3` | abilities | Spiritual Awakening |
| `pagoda_forest_conversion_jin_ring_4` | abilities | Spiritual Awakening |
| `pagoda_forest_small_debuff_aura` | abilities | Slowing Aura |
| `pagoda_forest_spawn_jin` | abilities | pagoda_forest_spawn_jin |
| `pagoda_grassland_production_jin` | abilities | Veteran Iron Pagoda |
| `place_garden_jin` | abilities | Flower Garden |
| `scout_grassland_production_jin` | abilities | Scout |
| `spearman_gun_jin` | abilities | spearman_gun_jin |
| `trader_grassland_production_jin` | abilities | Trader |
| `tributary_state_control_jin` | abilities | tributary_state_control_jin |

## Core: stat technologies

Base data names every effect, and each is a stat: hp (`hitpoints`) and resources (`goldGeneration`) are read every tick, the rest isn't recorded. Details are the effects. Code: [recorder.scar:629](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L629), [recorder.scar:1038](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1038).

| Blueprint | Category | Name | Details |
|---|---|---|---|
| `upgrade_lamellar_armor_jin` | technologies | Padded Lamellar | hitpoints |
| `upgrade_nestofbees_porcupine_defense` | technologies | Porcupine Defense | fireAttack, meleeAttack, rangedAttack, siegeAttack |
| `upgrade_ram_scaling_jin` | technologies | Lightweight Beams | attackSpeed, buildTime |
| `upgrade_scout_los_increase_chi` | technologies | Spyglass | lineOfSight |
| `upgrade_siege_geometry_jin` | technologies | Geometry | siegeAttack |
| `upgrade_towershields_jin` | technologies | Tower Shields | rangedArmor |
| `upgrade_trebuchet_pilipao_jin` | technologies | Pili Pao | fireAttack, meleeAttack, rangedAttack, siegeAttack |
