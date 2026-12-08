# Templar (`templar`)

Written by the [civ audit](../../../scripts/civ-audit.md) from [`templar.scar`](../../../../../gamemod/aoe4ai2/assets/scar/civs/templar.scar) and base data; rerun it rather than editing this page. Slots: [civ_plugins.md](../civ_plugins.md).

Every blueprint base data gives this race and fewer than half the races, under the code that handles it: Unaccounted 17, Veterancy 19, Core: units 54, Core: buildings 23, Core: abilities 23, Core: stat technologies 9.

## Unaccounted

Nothing in the mod claims these: a plugin slot, a mechanic or a core rule must. Details are base data's effects.

| Blueprint | Category | Name | Base data effects |
|---|---|---|---|
| `age_up_dark_1_tem` | technologies | Path of the Archer | none |
| `building_wonder_tem` | buildings | Notre Dame | none |
| `general_heal_self` | abilities | Fortitude | attackSpeed, unknown |
| `upgrade_age_castle_com_3_tem` | technologies | Republic of Venice | none |
| `upgrade_age_dark_com_2_tem` | technologies | Kingdom of France | none |
| `upgrade_age_feudal_com_2_tem` | technologies | Republic of Genoa | none |
| `upgrade_brigandine_tem` | technologies | Brigandine | none |
| `upgrade_desert_citadels` | technologies | Desert Citadels | none |
| `upgrade_iron_clamps_tem` | technologies | Iron Clamps | none |
| `upgrade_keep_trebuchet` | technologies | Trebuchet Emplacement | none |
| `upgrade_lettre_de_change_tem` | technologies | Lettre de Change | none |
| `upgrade_naval_crusading_fleets` | technologies | Crusader Fleets | none |
| `upgrade_naval_springald_emplacement_tem` | technologies | Naval Springald Emplacement | none |
| `upgrade_safe_passage_tem` | technologies | Safe Passage | none |
| `upgrade_sanctuary_tem` | technologies | Sanctuary | none |
| `upgrade_treasure_tower_tem` | technologies | Treasure Towers | none |
| `upgrade_trebuchet_projectiles` | technologies | Counterweight Defenses | none |

## Veterancy

Every `veterancy` entry becomes an `on_upgrade` hook (`load_plugins`) that re-reads every blueprint of the upgrade's owner for a few ticks. Code: [recorder.scar:1244](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1244), [recorder.scar:1263](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1263).

| Blueprint | Category | Name | Entry |
|---|---|---|---|
| `upgrade_unit_archer_3` | upgrades | Upgrade to Veteran | [templar.scar:23](../../../../../gamemod/aoe4ai2/assets/scar/civs/templar.scar#L23) |
| `upgrade_unit_archer_4` | upgrades | Upgrade to Elite | [templar.scar:24](../../../../../gamemod/aoe4ai2/assets/scar/civs/templar.scar#L24) |
| `upgrade_unit_confrere_3_tem` | upgrades | Upgrade to Veteran | [templar.scar:25](../../../../../gamemod/aoe4ai2/assets/scar/civs/templar.scar#L25) |
| `upgrade_unit_confrere_4_tem` | upgrades | Upgrade to Elite | [templar.scar:26](../../../../../gamemod/aoe4ai2/assets/scar/civs/templar.scar#L26) |
| `upgrade_unit_crossbowman_4` | upgrades | Upgrade to Elite | [templar.scar:27](../../../../../gamemod/aoe4ai2/assets/scar/civs/templar.scar#L27) |
| `upgrade_unit_genitour_4_tem` | upgrades | Upgrade to Elite | [templar.scar:28](../../../../../gamemod/aoe4ai2/assets/scar/civs/templar.scar#L28) |
| `upgrade_unit_genoese_crossbow_4_tem` | upgrades | Upgrade to Elite | [templar.scar:29](../../../../../gamemod/aoe4ai2/assets/scar/civs/templar.scar#L29) |
| `upgrade_unit_heavy_spearman_4_tem` | upgrades | Upgrade to Elite | [templar.scar:30](../../../../../gamemod/aoe4ai2/assets/scar/civs/templar.scar#L30) |
| `upgrade_unit_horseman_3` | upgrades | Upgrade to Veteran | [templar.scar:31](../../../../../gamemod/aoe4ai2/assets/scar/civs/templar.scar#L31) |
| `upgrade_unit_horseman_4` | upgrades | Upgrade to Elite | [templar.scar:32](../../../../../gamemod/aoe4ai2/assets/scar/civs/templar.scar#L32) |
| `upgrade_unit_hospitaller_3_tem` | upgrades | Upgrade to Veteran | [templar.scar:33](../../../../../gamemod/aoe4ai2/assets/scar/civs/templar.scar#L33) |
| `upgrade_unit_hospitaller_4_tem` | upgrades | Upgrade to Elite | [templar.scar:34](../../../../../gamemod/aoe4ai2/assets/scar/civs/templar.scar#L34) |
| `upgrade_unit_knight_templar_4_tem` | upgrades | Upgrade to Elite | [templar.scar:35](../../../../../gamemod/aoe4ai2/assets/scar/civs/templar.scar#L35) |
| `upgrade_unit_manatarms_4` | upgrades | Upgrade to Elite | [templar.scar:36](../../../../../gamemod/aoe4ai2/assets/scar/civs/templar.scar#L36) |
| `upgrade_unit_serjeant_3_tem` | upgrades | Upgrade to Veteran | [templar.scar:37](../../../../../gamemod/aoe4ai2/assets/scar/civs/templar.scar#L37) |
| `upgrade_unit_serjeant_4_tem` | upgrades | Upgrade to Elite | [templar.scar:38](../../../../../gamemod/aoe4ai2/assets/scar/civs/templar.scar#L38) |
| `upgrade_unit_spearman_2` | upgrades | Upgrade to Hardened | [templar.scar:39](../../../../../gamemod/aoe4ai2/assets/scar/civs/templar.scar#L39) |
| `upgrade_unit_spearman_3` | upgrades | Upgrade to Veteran | [templar.scar:40](../../../../../gamemod/aoe4ai2/assets/scar/civs/templar.scar#L40) |
| `upgrade_unit_spearman_4` | upgrades | Upgrade to Elite | [templar.scar:41](../../../../../gamemod/aoe4ai2/assets/scar/civs/templar.scar#L41) |

## Core: units

Every player's squads are read in full every tick. Code: [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889).

| Blueprint | Category | Name |
|---|---|---|
| `unit_archer_2_tem` | units | Archer |
| `unit_archer_3_tem` | units | Veteran Archer |
| `unit_archer_4_tem` | units | Elite Archer |
| `unit_baldwin_cmp_tem` | units | King Baldwin IV |
| `unit_chevalier_confrere_2_tem` | units | Chevalier Confrere |
| `unit_chevalier_confrere_3_tem` | units | Veteran Chevalier Confrere |
| `unit_chevalier_confrere_4_tem` | units | Elite Chevalier Confrere |
| `unit_condottiero_4_tem` | units | Condottiero |
| `unit_crossbowman_3_tem` | units | Crossbowman |
| `unit_crossbowman_4_tem` | units | Elite Crossbowman |
| `unit_genitour_3_tem` | units | Genitour |
| `unit_genitour_4_tem` | units | Elite Genitour |
| `unit_genoese_crossbow_3_tem` | units | Genoese Crossbowman |
| `unit_genoese_crossbow_4_tem` | units | Elite Genoese Crossbowman |
| `unit_heavy_spearman_3_tem` | units | Heavy Spearman |
| `unit_heavy_spearman_4_tem` | units | Elite Heavy Spearman |
| `unit_horseman_2_tem` | units | Horseman |
| `unit_horseman_3_tem` | units | Veteran Horseman |
| `unit_horseman_4_tem` | units | Elite Horseman |
| `unit_king_1_tem` | units | King |
| `unit_knight_hospitaller_2_tem` | units | Hospitaller Knight |
| `unit_knight_hospitaller_3_tem` | units | Veteran Hospitaller Knight |
| `unit_knight_hospitaller_4_tem` | units | Elite Hospitaller Knight |
| `unit_knight_templar_3_tem` | units | Templar Brother |
| `unit_knight_templar_4_tem` | units | Elite Templar Brother |
| `unit_manatarms_3_tem` | units | Man-at-Arms |
| `unit_manatarms_4_tem` | units | Elite Man-at-Arms |
| `unit_mangonel_3_tem` | units | Mangonel |
| `unit_monk_3_tem` | units | Monk |
| `unit_naval_combat_ship_2_tem` | units | Hulk |
| `unit_naval_combat_warship_4_tem` | units | Carrack |
| `unit_naval_fireship_3_tem` | units | Demolition Ship |
| `unit_naval_fishing_boat_2_tem` | units | Fishing Boat |
| `unit_naval_galleass_4_tem` | units | Venetian Galley |
| `unit_naval_transport_ship_2_tem` | units | Transport Ship |
| `unit_naval_war_galley_3_tem` | units | Galley |
| `unit_odo_cmp_tem` | units | Odo of St. Amand |
| `unit_pilgrim_tem` | units | Pilgrim |
| `unit_scout_1_tem` | units | Scout |
| `unit_serjeant_2_tem` | units | Serjeant |
| `unit_serjeant_3_tem` | units | Veteran Serjeant |
| `unit_serjeant_4_tem` | units | Elite Serjeant |
| `unit_siege_tower_3_tem` | units | Siege Tower |
| `unit_spearman_1_tem` | units | Spearman |
| `unit_spearman_2_tem` | units | Hardened Spearman |
| `unit_spearman_3_tem` | units | Veteran Spearman |
| `unit_spearman_4_tem` | units | Elite Spearman |
| `unit_springald_3_tem` | units | Springald |
| `unit_szlatcha_knight_4_tem` | units | Szlachta Cavalry |
| `unit_teutonic_knight_4_tem` | units | Teutonic Knight |
| `unit_trebuchet_4_cw_tem` | units | Counterweight Trebuchet |
| `unit_venetian_trader_4_tem` | units | Venetian Trader |
| `unit_villager_1_tem` | units | Villager |
| `unit_workshop_ram_3_tem` | units | Battering Ram |

## Core: buildings

Every player's buildings are read in full every tick, and a finished construction re-reads its owner's blueprints. Landmarks and wonders are left to hooks. Code: [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300).

| Blueprint | Category | Name |
|---|---|---|
| `building_archery_range_tem` | buildings | Archery Range |
| `building_barracks_tem` | buildings | Barracks |
| `building_defense_fortress_tem` | buildings | Fortress |
| `building_defense_outpost_tem` | buildings | Outpost |
| `building_defense_palisade_gate_tem` | buildings | Palisade Gate |
| `building_defense_palisade_wall_tem` | buildings | Palisade |
| `building_defense_stone_tower_tem` | buildings | Stone Wall Tower |
| `building_defense_stone_wall_gate_tem` | buildings | Stone Wall Gate |
| `building_defense_stone_wall_tem` | buildings | Stone Wall |
| `building_dock_tem` | buildings | Dock |
| `building_house_control_tem` | buildings | House |
| `building_lumbercamp_tem` | buildings | Landscape Preservation |
| `building_market_tem` | buildings | Market |
| `building_mill_tem` | buildings | Mill |
| `building_mining_camp_tem` | buildings | Mining Camp |
| `building_monastery_tem` | buildings | Monastery |
| `building_resource_farm_tem` | buildings | Farm |
| `building_siege_workshop_tem` | buildings | Siege Workshop |
| `building_stable_tem` | buildings | Stable |
| `building_tech_blacksmith_tem` | buildings | Blacksmith |
| `building_tech_university_tem` | buildings | University |
| `building_town_center_capital_tem` | buildings | Capital Town Center |
| `building_town_center_tem` | buildings | Town Center |

## Core: abilities

Every ability event re-reads its executer's blueprint. Abilities with an effect base data can't name are left to plugins. Code: [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313).

| Blueprint | Category | Name |
|---|---|---|
| `aura_desert_citadels` | abilities | Desert Citadels |
| `condo_damage_resistanc_gunpowder_tem` | abilities | Warfare Experience |
| `confrere_buff_nearby_allies` | abilities | Knightly Brotherood |
| `fanaticism_tem` | abilities | Golden Cuirass |
| `influence_enable_weapons_tem` | abilities | influence_enable_weapons_tem |
| `inspired_infantry_hre` | abilities | Inspired Warriors |
| `keep_influence_tem_buff_info` | abilities | Fortress Influence |
| `lancer_charge_melee_boost_fre` | abilities | Melee Boost |
| `landscape_preservation` | abilities | Landscape Preservation |
| `leader_knight_damage_move_speed_activated_tem` | abilities | Charge |
| `pilgrim_loan_large_tem` | abilities | Pilgrim Loan (Large) |
| `pilgrim_loan_medium_tem` | abilities | Pilgrim Loan (Medium) |
| `pilgrim_loan_small_tem` | abilities | Pilgrim Loan (Small) |
| `pilgrim_spawn_tem` | abilities | pilgrim_spawn_tem |
| `pilgrim_target_tem` | abilities | Pilgrim Destination |
| `relentless_attack_cmp_tem` | abilities | Relentless Attack |
| `rule_tenplar_tem` | abilities | Rule of Templars |
| `szlachta_attacking_debuff` | abilities | Bludgeoning Attacks |
| `templar_master_attack_speed_tem` | abilities | Templar Assault |
| `teutonic_anti_armor_aura` | abilities | Teutonic Wrath |
| `teutonic_knight_buffinfo_bag` | abilities | Battle Glory |
| `the_kings_rally_cmp_tem` | abilities | The King's Rally |
| `treasure_tower_tem` | abilities | Treasure Towers |

## Core: stat technologies

Base data names every effect, and each is a stat: hp (`hitpoints`) and resources (`goldGeneration`) are read every tick, the rest isn't recorded. Details are the effects. Code: [recorder.scar:629](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L629), [recorder.scar:1038](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1038).

| Blueprint | Category | Name | Details |
|---|---|---|---|
| `upgrade_age_castle_com_1_tem` | technologies | Kingdom of Poland | fireAttack, hitpoints, meleeAttack, rangedAttack, siegeAttack |
| `upgrade_age_castle_com_2_tem` | technologies | Teutonic Order | meleeArmor |
| `upgrade_age_dark_com_1_tem` | technologies | Knights Hospitaller | hitpoints |
| `upgrade_age_dark_com_3_tem` | technologies | Principality of Antioch | fireAttack, meleeAttack, rangedAttack, siegeAttack |
| `upgrade_age_feudal_com_1_tem` | technologies | Angevin Empire | hitpoints |
| `upgrade_age_feudal_com_3_tem` | technologies | Kingdom of Castile | fireAttack, meleeAttack, rangedAttack, siegeAttack |
| `upgrade_cranequin_tem` | technologies | Cranequins | as above |
| `upgrade_fanaticism` | technologies | Fanaticism | as above |
| `upgrade_rule_of_templars_tem` | technologies | Rule of Templars | as above |
