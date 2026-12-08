# English (`english`)

Written by the [civ audit](../../../scripts/civ-audit.md) from [`english.scar`](../../../../../gamemod/aoe4ai2/assets/scar/civs/english.scar) and base data; rerun it rather than editing this page. Slots: [civ_plugins.md](../civ_plugins.md).

Every blueprint base data gives this race and fewer than half the races, under the code that handles it: Unaccounted 9, Veterancy 11, Core: units 58, Core: buildings 23, Core: abilities 20, Core: stat technologies 7.

## Unaccounted

Nothing in the mod claims these: a plugin slot, a mechanic or a core rule must. Details are base data's effects.

| Blueprint | Category | Name | Base data effects |
|---|---|---|---|
| `building_landmark_age1_westminster_abbey_eng` | buildings | Abbey of Kings | none |
| `building_landmark_age1_westminster_hall_eng` | buildings | Council Hall | none |
| `building_landmark_age2_westminster_palace_eng` | buildings | King's Palace | none |
| `building_landmark_age2_white_tower_eng` | buildings | The White Tower | none |
| `building_landmark_age3_whitehall_palace_eng` | buildings | Wynguard Palace | none |
| `building_landmark_age3_windsor_castle_eng` | buildings | Berkshire Palace | none |
| `building_wonder_age4_canterbury_cathedral_eng` | buildings | Cathedral of St. Thomas | none |
| `general_heal_self` | abilities | Fortitude | attackSpeed, unknown |
| `upgrade_naval_shipwrights_eng` | technologies | Admiralty | none |

## Veterancy

Every `veterancy` entry becomes an `on_upgrade` hook (`load_plugins`) that re-reads every blueprint of the upgrade's owner for a few ticks. Code: [recorder.scar:1244](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1244), [recorder.scar:1263](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1263).

| Blueprint | Category | Name | Entry |
|---|---|---|---|
| `upgrade_unit_archer_3_eng` | upgrades | Upgrade to Veteran | [english.scar:23](../../../../../gamemod/aoe4ai2/assets/scar/civs/english.scar#L23) |
| `upgrade_unit_archer_4_eng` | upgrades | Upgrade to Elite | [english.scar:24](../../../../../gamemod/aoe4ai2/assets/scar/civs/english.scar#L24) |
| `upgrade_unit_crossbowman_4` | upgrades | Upgrade to Elite | [english.scar:25](../../../../../gamemod/aoe4ai2/assets/scar/civs/english.scar#L25) |
| `upgrade_unit_horseman_3` | upgrades | Upgrade to Veteran | [english.scar:26](../../../../../gamemod/aoe4ai2/assets/scar/civs/english.scar#L26) |
| `upgrade_unit_horseman_4` | upgrades | Upgrade to Elite | [english.scar:27](../../../../../gamemod/aoe4ai2/assets/scar/civs/english.scar#L27) |
| `upgrade_unit_knight_4` | upgrades | Upgrade to Elite | [english.scar:28](../../../../../gamemod/aoe4ai2/assets/scar/civs/english.scar#L28) |
| `upgrade_unit_manatarms_2_eng` | upgrades | Upgrade to Early | [english.scar:29](../../../../../gamemod/aoe4ai2/assets/scar/civs/english.scar#L29) |
| `upgrade_unit_manatarms_3_eng` | upgrades | Upgrade to Man-at-Arms | [english.scar:30](../../../../../gamemod/aoe4ai2/assets/scar/civs/english.scar#L30) |
| `upgrade_unit_manatarms_4_eng` | upgrades | Upgrade to Elite | [english.scar:31](../../../../../gamemod/aoe4ai2/assets/scar/civs/english.scar#L31) |
| `upgrade_unit_spearman_3_eng` | upgrades | Upgrade to Veteran | [english.scar:32](../../../../../gamemod/aoe4ai2/assets/scar/civs/english.scar#L32) |
| `upgrade_unit_spearman_4_eng` | upgrades | Upgrade to Elite | [english.scar:33](../../../../../gamemod/aoe4ai2/assets/scar/civs/english.scar#L33) |

## Core: units

Every player's squads are read in full every tick. Code: [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889).

| Blueprint | Category | Name |
|---|---|---|
| `unit_abbey_king_2` | units | King |
| `unit_archer_2_eng` | units | Longbowman |
| `unit_archer_3_eng` | units | Veteran Longbowman |
| `unit_archer_4_eng` | units | Elite Longbowman |
| `unit_bombard_4_eng` | units | Bombard |
| `unit_cannon_4_eng` | units | Cannon |
| `unit_crossbowman_3_eng` | units | Crossbowman |
| `unit_crossbowman_4_eng` | units | Elite Crossbowman |
| `unit_culverin_4_eng` | units | Culverin |
| `unit_earl_harold_cmp_eng` | units | Earl Harold |
| `unit_foot_knight_2_cmp_eng` | units | Dismounted Knight |
| `unit_footman_wynguard_4_eng` | units | Wynguard Footman |
| `unit_handcannon_4_eng` | units | Handcannoneer |
| `unit_horseman_2_eng` | units | Horseman |
| `unit_horseman_3_eng` | units | Veteran Horseman |
| `unit_horseman_4_eng` | units | Elite Horseman |
| `unit_king_1_eng` | units | King |
| `unit_king_harold_cmp_eng` | units | King Harold |
| `unit_king_henry_cmp_eng` | units | King Henry I |
| `unit_king_stephen_cmp_eng` | units | King Stephen |
| `unit_knight_3_eng` | units | Knight |
| `unit_knight_4_eng` | units | Elite Knight |
| `unit_manatarms_1_eng` | units | Vanguard Man-at-Arms |
| `unit_manatarms_2_eng` | units | Early Man-at-Arms |
| `unit_manatarms_3_eng` | units | Man-at-Arms |
| `unit_manatarms_4_eng` | units | Elite Man-at-Arms |
| `unit_mangonel_3_eng` | units | Mangonel |
| `unit_monk_3_eng` | units | Monk |
| `unit_naval_carrack_4_eng` | units | Carrack |
| `unit_naval_combat_ship_2_eng` | units | Hulk |
| `unit_naval_fireship_3_eng` | units | Demolition Ship |
| `unit_naval_fishing_boat_2_eng` | units | Fishing Boat |
| `unit_naval_scout_2_eng` | units | Scout Ship |
| `unit_naval_trade_ship_3_eng` | units | Trade Ship |
| `unit_naval_transport_ship_2_eng` | units | Transport Ship |
| `unit_naval_war_galley_3_eng` | units | Galley |
| `unit_raider_dane` | units | Danish Raider |
| `unit_ranger_wynguard_4_eng` | units | Wynguard Ranger |
| `unit_ribauldequin_4_eng` | units | Ribauldequin |
| `unit_robert_curthose_cmp_eng_disarmed` | units | Robert Curthose |
| `unit_scout_1_eng` | units | Scout |
| `unit_shield_villager_cmp_eng` | units | Militia |
| `unit_siege_tower_3` | units | Siege Tower |
| `unit_spearman_2_eng` | units | Hardened Spearman |
| `unit_spearman_3_eng` | units | Veteran Spearman |
| `unit_spearman_4_eng` | units | Elite Spearman |
| `unit_springald_3_eng` | units | Springald |
| `unit_supply_cart_eng` | units | Trader |
| `unit_trebuchet_4_cw_eng` | units | Counterweight Trebuchet |
| `unit_trebuchet_4_tr_eng` | units | Traction Trebuchet |
| `unit_villager_1_nomad_eng` | units | Villager |
| `unit_william_marshal_cmp_eng` | units | William Marshal |
| `unit_willikin_cmp_eng` | units | Willikin of the Weald |
| `unit_workshop_ram_3_eng` | units | Battering Ram |
| `unit_wynguard_army_eng` | units | Wynguard Army |
| `unit_wynguard_footman_eng` | units | Wynguard Footmen |
| `unit_wynguard_raiders_eng` | units | Wynguard Raiders |
| `unit_wynguard_rangers_eng` | units | Wynguard Rangers |

## Core: buildings

Every player's buildings are read in full every tick, and a finished construction re-reads its owner's blueprints. Landmarks and wonders are left to hooks. Code: [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300).

| Blueprint | Category | Name |
|---|---|---|
| `building_defense_keep_eng` | buildings | Keep |
| `building_defense_outpost_eng` | buildings | Outpost |
| `building_defense_palisade_eng` | buildings | Palisade |
| `building_defense_palisade_gate_eng` | buildings | Palisade Gate |
| `building_defense_tower_eng` | buildings | Stone Wall Tower |
| `building_defense_wall_eng` | buildings | Stone Wall |
| `building_defense_wall_gate_eng` | buildings | Stone Wall Gate |
| `building_econ_food_control_eng` | buildings | Mill |
| `building_econ_market_control_eng` | buildings | Market |
| `building_econ_mining_camp_control_eng` | buildings | Mining Camp |
| `building_econ_wood_control_eng` | buildings | Lumber Camp |
| `building_house_control_eng` | buildings | House |
| `building_resource_farm_eng` | buildings | Farm |
| `building_tech_unit_infantry_control_eng` | buildings | Blacksmith |
| `building_tech_university_control_eng` | buildings | University |
| `building_town_center_capital_eng` | buildings | Capital Town Center |
| `building_town_center_eng` | buildings | Town Center |
| `building_unit_cavalry_control_eng` | buildings | Stable |
| `building_unit_infantry_control_eng` | buildings | Barracks |
| `building_unit_naval_eng` | buildings | Dock |
| `building_unit_ranged_control_eng` | buildings | Archery Range |
| `building_unit_religious_control_eng` | buildings | Monastery |
| `building_unit_siege_control_eng` | buildings | Siege Workshop |

## Core: abilities

Every ability event re-reads its executer's blueprint. Abilities with an effect base data can't name are left to plugins. Code: [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313).

| Blueprint | Category | Name |
|---|---|---|
| `abbey_of_kings_heal_aura_eng` | abilities | Abbey Healing |
| `abbey_of_kings_king_heal_aura_smaller_eng` | abilities | Kingly Presence |
| `archer_established_line_eng` | abilities | archer_established_line_eng |
| `deploy_campfire_eng` | abilities | Setup Camp |
| `deploy_palings` | abilities | Place Palings |
| `district_spec_siege_projectile_eng` | abilities | district_spec_siege_projectile_eng |
| `farm_enclosure_eng` | abilities | Enclosures |
| `general_aura_combat` | abilities | Conqueror |
| `leader_decay_armor_activated` | abilities | Armor |
| `leader_knight_damage_move_speed_activated` | abilities | Charge |
| `leader_move_speed_activated` | abilities | Movement |
| `leader_ranged_attack_speed_activated` | abilities | Reload Speed |
| `longbow_rate_of_fire_ability` | abilities | Arrow Volley |
| `longbow_set_up_camp` | abilities | Setup Camp |
| `longbow_speed_out_of_combat` | abilities | Double Time |
| `militarization_vil_equip_weapons_statetree_eng` | abilities | militarization_vil_equip_weapons_statetree_eng |
| `mill_influence_eng` | abilities | Mill Influence |
| `naval_hold_unload` | abilities | Unload Garrison |
| `network_of_citadels_eng` | abilities | Network of Citadels |
| `tower_outpost_alert_aura_eng` | abilities | Network of Castles |

## Core: stat technologies

Base data names every effect, and each is a stat: hp (`hitpoints`) and resources (`goldGeneration`) are read every tick, the rest isn't recorded. Details are the effects. Code: [recorder.scar:629](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L629), [recorder.scar:1038](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1038).

| Blueprint | Category | Name | Details |
|---|---|---|---|
| `upgrade_abbey_king_castle_1` | technologies | Castle Age King | hitpoints, meleeArmor, meleeAttack, rangedArmor |
| `upgrade_abbey_king_imp_2` | technologies | Imperial Age King | as above |
| `upgrade_armor_clad_eng` | technologies | Armor Clad | meleeArmor, rangedArmor |
| `upgrade_farm_improved_enclosures_eng` | technologies | Enclosures | goldGatherRate |
| `upgrade_network_of_citadels_eng` | technologies | Network of Citadels | attackSpeed |
| `upgrade_ranged_longbow_arrow_volley_eng` | technologies | Arrow Volley | as above |
| `upgrade_trebuchet_aoe_eng` | technologies | Shattering Projectiles | areaOfEffect |
