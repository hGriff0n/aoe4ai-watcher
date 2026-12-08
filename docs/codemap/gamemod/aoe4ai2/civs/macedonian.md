# Macedonian (`byzantine_ha_mac`)

Written by the [civ audit](../../../scripts/civ-audit.md) from [`macedonian.scar`](../../../../../gamemod/aoe4ai2/assets/scar/civs/macedonian.scar) and base data; rerun it rather than editing this page. Slots: [civ_plugins.md](../civ_plugins.md).

Every blueprint base data gives this race and fewer than half the races, under the code that handles it: Unaccounted 41, Veterancy 11, Core: units 45, Core: buildings 24, Core: abilities 23, Core: stat technologies 9.

## Unaccounted

Nothing in the mod claims these: a plugin slot, a mechanic or a core rule must. Details are base data's effects.

| Blueprint | Category | Name | Base data effects |
|---|---|---|---|
| `building_landmark_age1_hippodrome_byz_ha_mac` | buildings | Imperial Hippodrome | none |
| `building_landmark_age1_winery_byz_ha_mac` | buildings | Grand Winery | none |
| `building_landmark_age2_cistern_byz_ha_mac` | buildings | Cistern of the First Hill | none |
| `building_landmark_age2_galata_tower_byz_ha_mac` | buildings | Golden Horn Tower | none |
| `building_landmark_age3_eastern_merc_house_byz_ha_mac` | buildings | Foreign Engineering Company | none |
| `building_landmark_age3_western_merc_house_byz_ha_mac` | buildings | Palatine School | none |
| `building_wonder_age4_hagia_sophia_byz_ha_mac` | buildings | Cathedral of Divine Wisdom | none |
| `upgrade_arsenal_building_survivability_2_byz_ha_mac` | technologies | Fortifications | none |
| `upgrade_arsenal_building_survivability_4_byz_ha_mac` | technologies | Fortifications | none |
| `upgrade_arsenal_building_survivability_6_byz_ha_mac` | technologies | Fortifications | none |
| `upgrade_arsenal_cavalry_damage_2_byz_ha_mac` | technologies | Blade Inlaying | none |
| `upgrade_arsenal_cavalry_damage_4_byz_ha_mac` | technologies | Blade Inlaying | none |
| `upgrade_arsenal_cavalry_damage_6_byz_ha_mac` | technologies | Blade Inlaying | none |
| `upgrade_arsenal_cavalry_survivability_2_byz_ha_mac` | technologies | Scale Barding | none |
| `upgrade_arsenal_cavalry_survivability_4_byz_ha_mac` | technologies | Scale Barding | none |
| `upgrade_arsenal_cavalry_survivability_6_byz_ha_mac` | technologies | Scale Barding | none |
| `upgrade_arsenal_melee_infantry_damage_2_byz_ha_mac` | technologies | Pattern Welding | none |
| `upgrade_arsenal_melee_infantry_damage_4_byz_ha_mac` | technologies | Pattern Welding | none |
| `upgrade_arsenal_melee_infantry_damage_6_byz_ha_mac` | technologies | Pattern Welding | none |
| `upgrade_arsenal_melee_infantry_survuvability_2_byz_ha_mac` | technologies | Butted Chainmail | none |
| `upgrade_arsenal_melee_infantry_survuvability_4_byz_ha_mac` | technologies | Butted Chainmail | none |
| `upgrade_arsenal_melee_infantry_survuvability_6_byz_ha_mac` | technologies | Butted Chainmail | none |
| `upgrade_arsenal_ranged_damage_2_byz_ha_mac` | technologies | Sharpening Stones | none |
| `upgrade_arsenal_ranged_damage_4_byz_ha_mac` | technologies | Sharpening Stones | none |
| `upgrade_arsenal_ranged_damage_6_byz_ha_mac` | technologies | Sharpening Stones | none |
| `upgrade_arsenal_ranged_survivability_2_byz_ha_mac` | technologies | Lamellar Armor | none |
| `upgrade_arsenal_ranged_survivability_4_byz_ha_mac` | technologies | Lamellar Armor | none |
| `upgrade_arsenal_ranged_survivability_6_byz_ha_mac` | technologies | Lamellar Armor | none |
| `upgrade_arsenal_siege_survivability_2_byz_ha_mac` | technologies | Iron Fittings | none |
| `upgrade_arsenal_siege_survivability_4_byz_ha_mac` | technologies | Iron Fittings | none |
| `upgrade_arsenal_siege_survivability_6_byz_ha_mac` | technologies | Iron Fittings | none |
| `upgrade_fireship_liquid_explosives_byz` | technologies | Liquid Explosives | unknown |
| `upgrade_flaming_springald_byz_ha_mac` | technologies | Roman Fire | none |
| `upgrade_heavy_dromon_byz` | technologies | Heavy Dromon | unknown |
| `upgrade_keep_mangonel_byz` | technologies | Mangonel Emplacement | unknown |
| `upgrade_palace_pillaging_byz_ha_mac` | technologies | Polutasvarf | none |
| `upgrade_rhomphaia_byz_ha_mac` | technologies | Rhomphaia | none |
| `upgrade_siege_engineers_byz_ha_mac` | technologies | Siege Engineering | unknown |
| `upgrade_siege_setup_damage_byz_ha_mac` | technologies | Prolonged Siege | none |
| `upgrade_tech_stronghold_arrows_byz_ha_mac` | technologies | Stronghold Defensive Arrowslits | none |
| `upgrade_varangian_bowmen_blinding_byz_ha_mac` | technologies | Ruinous Blinding | none |

## Veterancy

Every `veterancy` entry becomes an `on_upgrade` hook (`load_plugins`) that re-reads every blueprint of the upgrade's owner for a few ticks. Code: [recorder.scar:1244](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1244), [recorder.scar:1263](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1263).

| Blueprint | Category | Name | Entry |
|---|---|---|---|
| `upgrade_unit_archer_3_byz_ha_mac` | upgrades | Upgrade to Veteran | [macedonian.scar:32](../../../../../gamemod/aoe4ai2/assets/scar/civs/macedonian.scar#L32) |
| `upgrade_unit_archer_4_byz_ha_mac` | upgrades | Upgrade to Elite | [macedonian.scar:33](../../../../../gamemod/aoe4ai2/assets/scar/civs/macedonian.scar#L33) |
| `upgrade_unit_crossbowman_4` | upgrades | Upgrade to Elite | [macedonian.scar:34](../../../../../gamemod/aoe4ai2/assets/scar/civs/macedonian.scar#L34) |
| `upgrade_unit_horseman_3` | upgrades | Upgrade to Veteran | [macedonian.scar:35](../../../../../gamemod/aoe4ai2/assets/scar/civs/macedonian.scar#L35) |
| `upgrade_unit_horseman_4` | upgrades | Upgrade to Elite | [macedonian.scar:36](../../../../../gamemod/aoe4ai2/assets/scar/civs/macedonian.scar#L36) |
| `upgrade_unit_knight_4_byz_ha_mac` | upgrades | Upgrade to Elite | [macedonian.scar:37](../../../../../gamemod/aoe4ai2/assets/scar/civs/macedonian.scar#L37) |
| `upgrade_unit_manatarms_3_byz_ha_mac` | upgrades | Upgrade to Veteran | [macedonian.scar:38](../../../../../gamemod/aoe4ai2/assets/scar/civs/macedonian.scar#L38) |
| `upgrade_unit_manatarms_4_byz_ha_mac` | upgrades | (translation not found) (11266789) | [macedonian.scar:39](../../../../../gamemod/aoe4ai2/assets/scar/civs/macedonian.scar#L39) |
| `upgrade_unit_spearman_2_byz_ha_mac` | upgrades | Upgrade to Hardened | [macedonian.scar:40](../../../../../gamemod/aoe4ai2/assets/scar/civs/macedonian.scar#L40) |
| `upgrade_unit_spearman_3_byz_ha_mac` | upgrades | Upgrade to Veteran | [macedonian.scar:41](../../../../../gamemod/aoe4ai2/assets/scar/civs/macedonian.scar#L41) |
| `upgrade_unit_spearman_4_byz_ha_mac` | upgrades | Upgrade to Elite | [macedonian.scar:42](../../../../../gamemod/aoe4ai2/assets/scar/civs/macedonian.scar#L42) |

## Core: units

Every player's squads are read in full every tick. Code: [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889).

| Blueprint | Category | Name |
|---|---|---|
| `unit_archer_2_byz_ha_mac` | units | Bogmaðr |
| `unit_archer_3_byz_ha_mac` | units | Veteran Bogmaðr |
| `unit_archer_4_byz_ha_mac` | units | Elite Bogmaðr |
| `unit_bombard_4_byz_ha_mac` | units | Bombard |
| `unit_cannon_4_royal_merc_byz_ha_mac` | units | Cannon |
| `unit_cataphract_4_byz_mac_ha` | units | Elite Cataphract |
| `unit_crossbowman_3_byz_ha_mac` | units | Crossbowman |
| `unit_crossbowman_4_byz_ha_mac` | units | Elite Crossbowman |
| `unit_culverin_4_byz_ha_mac` | units | Culverin |
| `unit_dummy_champion_horseman_byz_ha_mac` | units | Hippodrome Horseman |
| `unit_dummy_champion_knight_byz_ha_mac` | units | Hippodrome Riddari |
| `unit_dummy_champion_scout_byz_ha_mac` | units | Hippodrome Scout |
| `unit_handcannon_4_byz_ha_mac` | units | Handcannoneer |
| `unit_horseman_2_byz_ha_mac` | units | Horseman |
| `unit_horseman_3_byz_ha_mac` | units | Veteran Horseman |
| `unit_horseman_4_byz_ha_mac` | units | Elite Horseman |
| `unit_king_1_byz_ha_mac` | units | King |
| `unit_knight_3_byz_ha_mac` | units | Riddari |
| `unit_knight_4_byz_ha_mac` | units | Elite Riddari |
| `unit_manatarms_2_byz_ha_mac` | units | Early Varangian Guard |
| `unit_manatarms_3_byz_ha_mac` | units | Varangian Guard |
| `unit_manatarms_4_byz_ha_mac` | units | Elite Varangian Guard |
| `unit_mangonel_3_byz_ha_mac` | units | Mangonel |
| `unit_monk_2_byz_ha_mac` | units | Monk |
| `unit_naval_combat_ship_2_byz_ha_mac` | units | Dromon |
| `unit_naval_combat_warship_4_byz_ha_mac` | units | Warship |
| `unit_naval_fireship_3_byz_ha_mac` | units | Demolition Ship |
| `unit_naval_fishing_boat_2_byz_ha_mac` | units | Fishing Boat |
| `unit_naval_lodya_attack_byz_ha_mac` | units | Attack Ship |
| `unit_naval_trade_ship_3_byz_ha_mac` | units | Trade Ship |
| `unit_naval_transport_ship_field_construct_2_byz_ha_mac` | units | Transport Ship |
| `unit_naval_war_galley_3_byz_ha_mac` | units | Galley |
| `unit_nest_of_bees_4_merc_byz_ha_mac` | units | Nest of Bees |
| `unit_ram_fire_3_byz_ha_mac` | units | Cheirosiphon |
| `unit_ribauldequin_4_byz_ha_mac` | units | Ribauldequin |
| `unit_scout_1_byz_ha_mac` | units | Scout |
| `unit_siege_tower_3_byz_ha_mac` | units | Siege Tower |
| `unit_spearman_1_byz_ha_mac` | units | Atgeirmaðr |
| `unit_spearman_2_byz_ha_mac` | units | Hardened Atgeirmaðr |
| `unit_spearman_3_byz_ha_mac` | units | Veteran Atgeirmaðr |
| `unit_spearman_4_byz_ha_mac` | units | Elite Atgeirmaðr |
| `unit_springald_3_byz_ha_mac` | units | Springald |
| `unit_trade_cart_byz_ha_mac` | units | Trader |
| `unit_trebuchet_4_cw_byz_ha_mac` | units | Counterweight Trebuchet |
| `unit_villager_1_byz_ha_mac` | units | Villager |

## Core: buildings

Every player's buildings are read in full every tick, and a finished construction re-reads its owner's blueprints. Landmarks and wonders are left to hooks. Code: [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300).

| Blueprint | Category | Name |
|---|---|---|
| `building_defense_keep_byz_ha_mac` | buildings | Keep |
| `building_defense_outpost_byz_ha_mac` | buildings | Outpost |
| `building_defense_palisade_byz_ha_mac` | buildings | Palisade |
| `building_defense_palisade_gate_byz_ha_mac` | buildings | Palisade Gate |
| `building_defense_tower_byz_ha_mac` | buildings | Stone Wall Tower |
| `building_defense_wall_byz_ha_mac` | buildings | Stone Wall |
| `building_defense_wall_gate_byz_ha_mac` | buildings | Stone Wall Gate |
| `building_econ_food_control_byz_ha_mac` | buildings | Mill |
| `building_econ_market_control_byz_ha_mac` | buildings | Market |
| `building_econ_mining_camp_control_byz_ha_mac` | buildings | Mining Camp |
| `building_econ_wood_control_byz_ha_mac` | buildings | Lumber Camp |
| `building_house_control_byz_ha_mac` | buildings | House |
| `building_resource_farm_byz_ha_mac` | buildings | Farm |
| `building_tech_unit_varangian_byz_ha_mac` | buildings | (translation not found) (11270138) |
| `building_town_center_byz_ha_mac` | buildings | Town Center |
| `building_town_center_capital_byz_ha_mac` | buildings | Capital Town Center |
| `building_unit_cavalry_control_byz_ha_mac` | buildings | Stable |
| `building_unit_naval_byz_ha_mac` | buildings | Dock |
| `building_unit_passive_trait_byz_ha_mac` | buildings | (translation not found) (11266518) |
| `building_unit_ranged_control_byz_ha_mac` | buildings | Archery Range |
| `building_unit_religious_control_byz_ha_mac` | buildings | Monastery |
| `building_unit_siege_control_byz_ha_mac` | buildings | Siege Workshop |
| `building_unit_varangian_warcamp_byz_ha_mac` | buildings | (translation not found) (11270303) |
| `building_varangian_runestone_byz_ha_mac` | buildings | (translation not found) (11269820) |

## Core: abilities

Every ability event re-reads its executer's blueprint. Abilities with an effect base data can't name are left to plugins. Code: [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313).

| Blueprint | Category | Name |
|---|---|---|
| `border_settlement_byz` | abilities | Border Settlement |
| `cannon_swap_fre` | abilities | Artillery Shot |
| `cataphract_trample_byz` | abilities | Trample |
| `champion_spawner_byz_ha_mac` | abilities | champion_spawner_byz_ha_mac |
| `hippodrome_aura_riddari_byz_ha_mac` | abilities | (translation not found) (11271014) |
| `hippodrome_aura_scout_byz_ha_mac` | abilities | Champion's Presence |
| `landmark_cistern_boost_byz_ha_mac` | abilities | (translation not found) (11270839) |
| `passive_trait_bowman_toggle_byz_ha_mac` | abilities | (translation not found) (11266546) |
| `passive_trait_knight_toggle_byz_ha_mac` | abilities | (translation not found) (11266549) |
| `passive_trait_lodya_attack_toggle_byz_ha_mac` | abilities | (translation not found) (11270838) |
| `passive_trait_lodya_galley_toggle_byz_ha_mac` | abilities | (translation not found) (11270832) |
| `passive_trait_spearman_toggle_byz_ha_mac` | abilities | (translation not found) (11270157) |
| `passive_trait_warrior_toggle_byz_ha_mac` | abilities | (translation not found) (11266554) |
| `siege_setup_damage_byz_ha_mac` | abilities | Prolonged Siege |
| `silver_influence_byz_ha_mac` | abilities | (translation not found) (11271412) |
| `varangian_berserk_2_byz` | abilities | Berserking |
| `varangian_berserk_byz` | abilities | Berserking |
| `varangian_bowman_berserk_byz_ha_mac` | abilities | (translation not found) (11270827) |
| `varangian_knight_berserk_byz_ha_mac` | abilities | (translation not found) (11270537) |
| `varangian_spearman_berserk_byz_ha_mac` | abilities | (translation not found) (11270253) |
| `varangian_warrior_berserk_byz_ha_mac` | abilities | Beserking |
| `warcamp_threshold_controller_byz_ha_mac` | abilities | warcamp_threshold_controller_byz_ha_mac |
| `winery_villager_buff_byz_ha_mac` | abilities | winery_villager_buff_byz_ha_mac |

## Core: stat technologies

Base data names every effect, and each is a stat: hp (`hitpoints`) and resources (`goldGeneration`) are read every tick, the rest isn't recorded. Details are the effects. Code: [recorder.scar:629](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L629), [recorder.scar:1038](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1038).

| Blueprint | Category | Name | Details |
|---|---|---|---|
| `upgrade_econ_resource_food_harvest_rate_2_byz` | technologies | Horticulture | foodGatherRate |
| `upgrade_econ_resource_food_harvest_rate_3_byz` | technologies | Fertilization | as above |
| `upgrade_econ_resource_food_harvest_rate_4_byz` | technologies | Precision Cross-Breeding | as above |
| `upgrade_econ_villager_hunting_gear_1_byz` | technologies | Survival Techniques | huntGatherRate |
| `upgrade_greek_fire_trebuchet_byz` | technologies | Greek Fire Projectiles | siegeAttack |
| `upgrade_house_vision_byz` | technologies | Border Settlements | lineOfSight |
| `upgrade_scout_forester_byz` | technologies | Professional Scouts | huntCarryCapacity, rangedAttack |
| `upgrade_tech_military_academy_byz_ha_mac` | technologies | Military Academy | buildTime |
| `upgrade_unit_town_center_wheelbarrow_byz` | technologies | Wheelbarrow | carryCapacity, moveSpeed |
