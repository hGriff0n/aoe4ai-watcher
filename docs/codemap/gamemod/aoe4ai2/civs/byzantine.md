# Byzantine (`byzantine`)

Written by the [civ audit](../../../scripts/civ-audit.md) from [`byzantine.scar`](../../../../../gamemod/aoe4ai2/assets/scar/civs/byzantine.scar) and base data; rerun it rather than editing this page. Slots: [civ_plugins.md](../civ_plugins.md).

Every blueprint base data gives this race and fewer than half the races, under the code that handles it: Unaccounted 29, Veterancy 12, Core: units 85, Core: buildings 26, Core: abilities 26, Core: stat technologies 11.

## Unaccounted

Nothing in the mod claims these: a plugin slot, a mechanic or a core rule must. Details are base data's effects.

| Blueprint | Category | Name | Base data effects |
|---|---|---|---|
| `activate_stealth_mal` | abilities | Activate Stealth | unknown |
| `building_landmark_age1_hippodrome_byz` | buildings | Imperial Hippodrome | none |
| `building_landmark_age1_winery_byz` | buildings | Grand Winery | none |
| `building_landmark_age2_cistern_byz` | buildings | Cistern of the First Hill | none |
| `building_landmark_age2_galata_tower_byz` | buildings | Golden Horn Tower | none |
| `building_landmark_age3_eastern_merc_house_byz` | buildings | Foreign Engineering Company | none |
| `building_landmark_age3_western_merc_house_byz` | buildings | Palatine School | none |
| `building_wonder_age4_hagia_sophia_byz` | buildings | Cathedral of Divine Wisdom | none |
| `cistern_influence_gathering_bonus_1_byz` | abilities | Irrigated | unknown |
| `field_stone_buff_info_byz` | abilities | Field Stones | unknown |
| `mamluk_swap_to_bow_weapon` | abilities | Desert Raider Bow | unknown |
| `mamluk_swap_to_sword_weapon` | abilities | Desert Raider Blade | unknown |
| `merc_contract_01_byz` | technologies | Eastern Mercenary Contract | none |
| `merc_contract_02_byz` | technologies | Western Mercenary Contract | none |
| `merc_contract_03_byz` | technologies | Silk Road Mercenary Contract | none |
| `naval_transport_movespeed_unload_byz` | abilities | Naval Deployment | unknown |
| `oil_villager_fish_dropoff_byz` | abilities | Oil Commerce | unknown |
| `pilgrim_flask_byz` | abilities | Pilgrim Flask | unknown |
| `sipahi_stamina_ott` | abilities | Fortitude | attackSpeed, unknown |
| `toggle_automatic_flask_byz` | abilities | Automatic Pilgrim Flask | unknown |
| `toggle_landmark_cistern_influence_2_byz` | abilities | Conscriptio | unknown |
| `toggle_landmark_cistern_influence_3_byz` | abilities | Dialecticus | unknown |
| `toggle_landmark_cistern_influence_4_byz` | abilities | Praesidium | unknown |
| `upgrade_fireship_liquid_explosives_byz` | technologies | Liquid Explosives | unknown |
| `upgrade_heavy_dromon_byz` | technologies | Heavy Dromon | unknown |
| `upgrade_hippodrome_cataphract_byz` | technologies | Numeri | unknown |
| `upgrade_hippodrome_scout_byz` | technologies | Trapezites | none |
| `upgrade_keep_mangonel_byz` | technologies | Mangonel Emplacement | unknown |
| `winery_food_dropoff_imp_byz` | abilities | Synergistic Crops | unknown |

## Veterancy

Every `veterancy` entry becomes an `on_upgrade` hook (`load_plugins`) that re-reads every blueprint of the upgrade's owner for a few ticks. Code: [recorder.scar:1244](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1244), [recorder.scar:1263](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1263).

| Blueprint | Category | Name | Entry |
|---|---|---|---|
| `upgrade_unit_archer_3` | upgrades | Upgrade to Veteran | [byzantine.scar:28](../../../../../gamemod/aoe4ai2/assets/scar/civs/byzantine.scar#L28) |
| `upgrade_unit_archer_4` | upgrades | Upgrade to Elite | [byzantine.scar:29](../../../../../gamemod/aoe4ai2/assets/scar/civs/byzantine.scar#L29) |
| `upgrade_unit_crossbowman_4` | upgrades | Upgrade to Elite | [byzantine.scar:30](../../../../../gamemod/aoe4ai2/assets/scar/civs/byzantine.scar#L30) |
| `upgrade_unit_horseman_3` | upgrades | Upgrade to Veteran | [byzantine.scar:31](../../../../../gamemod/aoe4ai2/assets/scar/civs/byzantine.scar#L31) |
| `upgrade_unit_horseman_4` | upgrades | Upgrade to Elite | [byzantine.scar:32](../../../../../gamemod/aoe4ai2/assets/scar/civs/byzantine.scar#L32) |
| `upgrade_unit_knight_4_byz` | upgrades | Upgrade to Elite | [byzantine.scar:33](../../../../../gamemod/aoe4ai2/assets/scar/civs/byzantine.scar#L33) |
| `upgrade_unit_manatarms_4_byz` | upgrades | Upgrade to Elite | [byzantine.scar:34](../../../../../gamemod/aoe4ai2/assets/scar/civs/byzantine.scar#L34) |
| `upgrade_unit_mercenary_3_tower_alt_byz` | technologies | Veteran Contract | [byzantine.scar:35](../../../../../gamemod/aoe4ai2/assets/scar/civs/byzantine.scar#L35) |
| `upgrade_unit_mercenary_4_tower_alt_byz` | technologies | Elite Contract | [byzantine.scar:36](../../../../../gamemod/aoe4ai2/assets/scar/civs/byzantine.scar#L36) |
| `upgrade_unit_spearman_2_byz` | upgrades | Upgrade to Hardened | [byzantine.scar:37](../../../../../gamemod/aoe4ai2/assets/scar/civs/byzantine.scar#L37) |
| `upgrade_unit_spearman_3_byz` | upgrades | Upgrade to Veteran | [byzantine.scar:38](../../../../../gamemod/aoe4ai2/assets/scar/civs/byzantine.scar#L38) |
| `upgrade_unit_spearman_4_byz` | upgrades | Upgrade to Elite | [byzantine.scar:39](../../../../../gamemod/aoe4ai2/assets/scar/civs/byzantine.scar#L39) |

## Core: units

Every player's squads are read in full every tick. Code: [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889).

| Blueprint | Category | Name |
|---|---|---|
| `unit_archer_2_byz` | units | Archer |
| `unit_archer_3_byz` | units | Veteran Archer |
| `unit_archer_4_byz` | units | Elite Archer |
| `unit_bombard_4_byz` | units | Bombard |
| `unit_camel_archer_2_merc_byz` | units | Camel Archer |
| `unit_camel_archer_3_merc_byz` | units | Veteran Camel Archer |
| `unit_camel_archer_4_merc_byz` | units | Elite Camel Archer |
| `unit_camel_rider_3_merc_byz` | units | Camel Rider |
| `unit_camel_rider_4_merc_byz` | units | Elite Camel Rider |
| `unit_cannon_4_byz` | units | Cannon |
| `unit_cannon_4_royal_merc_byz` | units | Royal Cannon |
| `unit_crossbowman_3_byz` | units | Crossbowman |
| `unit_crossbowman_3_merc_byz` | units | Arbalétrier |
| `unit_crossbowman_4_byz` | units | Elite Crossbowman |
| `unit_crossbowman_4_merc_byz` | units | Elite Arbalétrier |
| `unit_culverin_4_byz` | units | Culverin |
| `unit_gbeto_2_merc_byz` | units | Musofadi Warrior |
| `unit_gbeto_3_merc_byz` | units | Veteran Musofadi Warrior |
| `unit_gbeto_4_merc_byz` | units | Elite Musofadi Warrior |
| `unit_ghulam_3_merc_byz` | units | Ghulam |
| `unit_ghulam_4_merc_byz` | units | Elite Ghulam |
| `unit_grenadier_4_merc_byz` | units | Grenadier |
| `unit_handcannon_4_byz` | units | Handcannoneer |
| `unit_horsearcher_3_merc_byz` | units | Horse Archer |
| `unit_horsearcher_4_merc_byz` | units | Elite Horse Archer |
| `unit_horseman_2_byz` | units | Horseman |
| `unit_horseman_3_byz` | units | Veteran Horseman |
| `unit_horseman_4_byz` | units | Elite Horseman |
| `unit_javelin_2_merc_byz` | units | Javelin Thrower |
| `unit_javelin_3_merc_byz` | units | Veteran Javelin Thrower |
| `unit_javelin_4_merc_byz` | units | Elite Javelin Thrower |
| `unit_keshik_2_merc_byz` | units | Keshik |
| `unit_keshik_3_merc_byz` | units | Veteran Keshik |
| `unit_keshik_4_merc_byz` | units | Elite Keshik |
| `unit_king_1_byz` | units | King |
| `unit_knight_3_byz` | units | Cataphract |
| `unit_knight_4_byz` | units | Elite Cataphract |
| `unit_landsknecht_3_merc_byz` | units | Landsknecht |
| `unit_landsknecht_4_merc_byz` | units | Elite Landsknecht |
| `unit_longbowman_2_merc_byz` | units | Longbowman |
| `unit_longbowman_3_merc_byz` | units | Veteran Longbowman |
| `unit_longbowman_4_merc_byz` | units | Elite Longbowman |
| `unit_mamluk_2_merc_byz` | units | Desert Raider |
| `unit_mamluk_3_merc_byz` | units | Veteran Desert Raider |
| `unit_mamluk_4_merc_byz` | units | Elite Desert Raider |
| `unit_manatarms_3_byz` | units | Varangian Guard |
| `unit_manatarms_4_byz` | units | Elite Varangian Guard |
| `unit_mangonel_3_byz` | units | Mangonel |
| `unit_mangudai_2_merc_byz` | units | Mangudai |
| `unit_mangudai_3_merc_byz` | units | Veteran Mangudai |
| `unit_mangudai_4_merc_byz` | units | Elite Mangudai |
| `unit_monk_2_byz` | units | Monk |
| `unit_naval_combat_ship_2_byz` | units | Dromon |
| `unit_naval_combat_warship_4_byz` | units | Carrack |
| `unit_naval_fireship_3_byz` | units | Demolition Ship |
| `unit_naval_fishing_boat_2_byz` | units | Fishing Boat |
| `unit_naval_scout_2_byz` | units | Scout Ship |
| `unit_naval_trade_ship_3_byz` | units | Trade Ship |
| `unit_naval_transport_ship_field_construct_2_byz` | units | Transport Ship |
| `unit_naval_war_galley_3_byz` | units | Galley |
| `unit_nest_of_bees_4_merc_byz` | units | Nest of Bees |
| `unit_ram_fire_3_byz` | units | Cheirosiphon |
| `unit_repeater_crossbowman_2_merc_byz` | units | Zhuge Nu |
| `unit_repeater_crossbowman_3_merc_byz` | units | Veteran Zhuge Nu |
| `unit_repeater_crossbowman_4_merc_byz` | units | Elite Zhuge Nu |
| `unit_ribauldequin_4_byz` | units | Ribauldequin |
| `unit_royal_knight_2_merc_byz` | units | Royal Knight |
| `unit_royal_knight_3_merc_byz` | units | Veteran Royal Knight |
| `unit_royal_knight_4_merc_byz` | units | Elite Royal Knight |
| `unit_scout_1_byz` | units | Scout |
| `unit_siege_tower_3_byz` | units | Siege Tower |
| `unit_sipahi_2_byz` | units | Sipahi |
| `unit_sipahi_3_byz` | units | Veteran Sipahi |
| `unit_sipahi_4_byz` | units | Elite Sipahi |
| `unit_spearman_1_byz` | units | Limitanei |
| `unit_spearman_2_byz` | units | Hardened Limitanei |
| `unit_spearman_3_byz` | units | Veteran Limitanei |
| `unit_spearman_4_byz` | units | Elite Limitanei |
| `unit_springald_3_byz` | units | Springald |
| `unit_streltsy_4_merc_byz` | units | Streltsy |
| `unit_trade_cart_byz` | units | Trader |
| `unit_trebuchet_4_cw_byz` | units | Counterweight Trebuchet |
| `unit_villager_1_byz` | units | Villager |
| `unit_war_elephant_3_merc_byz` | units | War Elephant |
| `unit_war_elephant_tower_4_merc_byz` | units | Tower Elephant |

## Core: buildings

Every player's buildings are read in full every tick, and a finished construction re-reads its owner's blueprints. Landmarks and wonders are left to hooks. Code: [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300).

| Blueprint | Category | Name |
|---|---|---|
| `building_aqueduct_bastion_byz` | buildings | Aqueduct |
| `building_cistern_byz` | buildings | Cistern |
| `building_defense_keep_byz` | buildings | Keep |
| `building_defense_outpost_byz` | buildings | Outpost |
| `building_defense_palisade_byz` | buildings | Palisade |
| `building_defense_palisade_gate_byz` | buildings | Palisade Gate |
| `building_defense_tower_byz` | buildings | Stone Wall Tower |
| `building_defense_wall_byz` | buildings | Stone Wall |
| `building_defense_wall_gate_byz` | buildings | Stone Wall Gate |
| `building_econ_food_control_byz` | buildings | Mill |
| `building_econ_market_control_byz` | buildings | Market |
| `building_econ_mining_camp_control_byz` | buildings | Mining Camp |
| `building_econ_wood_control_byz` | buildings | Lumber Camp |
| `building_house_control_byz` | buildings | House |
| `building_resource_farm_byz` | buildings | Olive Grove |
| `building_tech_unit_infantry_control_byz` | buildings | Blacksmith |
| `building_tech_university_control_byz` | buildings | University |
| `building_town_center_byz` | buildings | Town Center |
| `building_town_center_capital_byz` | buildings | Capital Town Center |
| `building_unit_cavalry_control_byz` | buildings | Stable |
| `building_unit_infantry_control_byz` | buildings | Barracks |
| `building_unit_mercenary_house_byz` | buildings | Mercenary House |
| `building_unit_naval_byz` | buildings | Dock |
| `building_unit_ranged_control_byz` | buildings | Archery Range |
| `building_unit_religious_control_byz` | buildings | Monastery |
| `building_unit_siege_control_byz` | buildings | Siege Workshop |

## Core: abilities

Every ability event re-reads its executer's blueprint. Abilities with an effect base data can't name are left to plugins. Code: [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313).

| Blueprint | Category | Name |
|---|---|---|
| `auto_pilgrim_flask_byz` | abilities | auto_pilgrim_flask_byz |
| `border_settlement_byz` | abilities | Border Settlement |
| `cannon_swap_byz` | abilities | Artillery Shot |
| `cataphract_trample_byz` | abilities | Trample |
| `cistern_villager_buff_byz` | abilities | cistern_villager_buff_byz |
| `deploy_palings` | abilities | Place Palings |
| `deploy_pavise_fre` | abilities | Deploy Pavise |
| `hippodrome_scout_torch_byz` | abilities | Improved Torch |
| `hippodrome_triumph_byz` | abilities | Triumph |
| `horse_archer_mounted_training_gallop_rus` | abilities | Gallop |
| `inspired_infantry_hre` | abilities | Inspired Warriors |
| `lancer_charge_bonus_damage` | abilities | Royal Knight Charge Damage |
| `lancer_charge_melee_boost_fre` | abilities | Melee Boost |
| `landmark_activate_akritoi_byz` | abilities | Akritoi Defense |
| `longbow_rate_of_fire_ability` | abilities | Arrow Volley |
| `longbow_set_up_camp` | abilities | Setup Camp |
| `oil_farm_dropoff_byz` | abilities | Olive Harvest |
| `ram_greek_fire_shot_byz` | abilities | Greek Fire |
| `streltsy_static_deployment_ability_rus` | abilities | Static Deployment |
| `toggle_landmark_cistern_influence_1_byz` | abilities | Gathering |
| `toggle_spearman_shield_wall_off_byz` | abilities | Leave Shield Wall |
| `toggle_spearman_shield_wall_on_byz` | abilities | Shield Wall |
| `varangian_berserk_byz` | abilities | Berserking |
| `varangian_berserking_byz` | abilities | Varangian Berserking |
| `varangian_landmark_armor_aura_byz` | abilities | Emperor's Guard |
| `winery_villager_buff_byz` | abilities | winery_villager_buff_byz |

## Core: stat technologies

Base data names every effect, and each is a stat: hp (`hitpoints`) and resources (`goldGeneration`) are read every tick, the rest isn't recorded. Details are the effects. Code: [recorder.scar:629](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L629), [recorder.scar:1038](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1038).

| Blueprint | Category | Name | Details |
|---|---|---|---|
| `upgrade_econ_resource_food_harvest_rate_2_byz` | technologies | Horticulture | foodGatherRate |
| `upgrade_econ_resource_food_harvest_rate_3_byz` | technologies | Fertilization | as above |
| `upgrade_econ_resource_food_harvest_rate_4_byz` | technologies | Precision Cross-Breeding | as above |
| `upgrade_econ_villager_hunting_gear_1_byz` | technologies | Survival Techniques | huntGatherRate |
| `upgrade_greek_fire_trebuchet_byz` | technologies | Greek Fire Projectiles | siegeAttack |
| `upgrade_hippodrome_horseman_byz` | technologies | Expilatores | meleeAttack |
| `upgrade_house_vision_byz` | technologies | Border Settlements | lineOfSight |
| `upgrade_scout_forester_byz` | technologies | Professional Scouts | huntCarryCapacity, rangedAttack |
| `upgrade_teardrop_shields_byz` | technologies | Teardrop Shields | attackSpeed, meleeArmor, moveSpeed |
| `upgrade_unit_town_center_wheelbarrow_byz` | technologies | Wheelbarrow | carryCapacity, moveSpeed |
| `upgrade_varangian_berserk_speed_byz` | technologies | Ferocious Speed | moveSpeed |
