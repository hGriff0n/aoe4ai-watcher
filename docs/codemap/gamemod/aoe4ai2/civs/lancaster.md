# Lancaster (`lancaster`)

Written by the [civ audit](../../../scripts/civ-audit.md) from [`lancaster.scar`](../../../../../gamemod/aoe4ai2/assets/scar/civs/lancaster.scar) and base data; rerun it rather than editing this page. Slots: [civ_plugins.md](../civ_plugins.md).

Every blueprint base data gives this race and fewer than half the races, under the code that handles it: Unaccounted 19, Veterancy 10, Core: units 47, Core: buildings 24, Core: abilities 13, Core: stat technologies 6.

## Unaccounted

Nothing in the mod claims these: a plugin slot, a mechanic or a core rule must. Details are base data's effects.

| Blueprint | Category | Name | Base data effects |
|---|---|---|---|
| `building_landmark_age1_abbey_lan` | buildings | Abbey of Kings | none |
| `building_landmark_age1_lancastercastle_lan` | buildings | Lancaster Castle | none |
| `building_landmark_age2_kingscollege_lan` | buildings | King's College | none |
| `building_landmark_age2_white_tower_lan` | buildings | The White Tower | none |
| `building_landmark_age3_berkshire_lan` | buildings | Berkshire Palace | none |
| `building_landmark_age3_wynguard_lan` | buildings | Wynguard Palace | none |
| `building_wonder_age4_lan` | buildings | Cathedral of St. Thomas | none |
| `general_heal_self` | abilities | Fortitude | attackSpeed, unknown |
| `upgrade_burgundianimports_lan` | technologies | Burgundian Imports | none |
| `upgrade_collarofesses_lan` | technologies | Collar of Esses | none |
| `upgrade_hill_training_lan` | technologies | Hill Training | none |
| `upgrade_manor_gold_lan` | technologies | Scutage | none |
| `upgrade_militarytactics_lan` | technologies | Military Tactics Training | none |
| `upgrade_naval_shipwrights_eng` | technologies | Admiralty | none |
| `upgrade_puncture_throw_lan` | technologies | Throwing Dagger Drills | none |
| `upgrade_shire_levy_2` | technologies | Muster the Nobles | none |
| `upgrade_shire_levy_3` | technologies | Shire Levy | none |
| `upgrade_shire_levy_4` | technologies | Exact Militia Program | none |
| `upgrade_synchronizedshot_lan` | technologies | Synchronized Shot | none |

## Veterancy

Every `veterancy` entry becomes an `on_upgrade` hook (`load_plugins`) that re-reads every blueprint of the upgrade's owner for a few ticks. Code: [recorder.scar:1244](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1244), [recorder.scar:1263](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1263).

| Blueprint | Category | Name | Entry |
|---|---|---|---|
| `upgrade_unit_champion_4_lan` | upgrades | Upgrade to Elite | [lancaster.scar:24](../../../../../gamemod/aoe4ai2/assets/scar/civs/lancaster.scar#L24) |
| `upgrade_unit_crossbowman_4` | upgrades | Upgrade to Elite | [lancaster.scar:25](../../../../../gamemod/aoe4ai2/assets/scar/civs/lancaster.scar#L25) |
| `upgrade_unit_hobelar_3_lan` | upgrades | Upgrade to Veteran | [lancaster.scar:26](../../../../../gamemod/aoe4ai2/assets/scar/civs/lancaster.scar#L26) |
| `upgrade_unit_hobelar_4_lan` | upgrades | Upgrade to Elite | [lancaster.scar:27](../../../../../gamemod/aoe4ai2/assets/scar/civs/lancaster.scar#L27) |
| `upgrade_unit_knight_4` | upgrades | Upgrade to Elite | [lancaster.scar:28](../../../../../gamemod/aoe4ai2/assets/scar/civs/lancaster.scar#L28) |
| `upgrade_unit_spearman_2` | upgrades | Upgrade to Hardened | [lancaster.scar:29](../../../../../gamemod/aoe4ai2/assets/scar/civs/lancaster.scar#L29) |
| `upgrade_unit_spearman_3` | upgrades | Upgrade to Veteran | [lancaster.scar:30](../../../../../gamemod/aoe4ai2/assets/scar/civs/lancaster.scar#L30) |
| `upgrade_unit_spearman_4` | upgrades | Upgrade to Elite | [lancaster.scar:31](../../../../../gamemod/aoe4ai2/assets/scar/civs/lancaster.scar#L31) |
| `upgrade_unit_yeoman_3_lan` | upgrades | Upgrade to Veteran | [lancaster.scar:32](../../../../../gamemod/aoe4ai2/assets/scar/civs/lancaster.scar#L32) |
| `upgrade_unit_yeoman_4_lan` | upgrades | Upgrade to Elite | [lancaster.scar:33](../../../../../gamemod/aoe4ai2/assets/scar/civs/lancaster.scar#L33) |

## Core: units

Every player's squads are read in full every tick. Code: [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889).

| Blueprint | Category | Name |
|---|---|---|
| `unit_abbey_king_2_lan` | units | Lord of Lancaster |
| `unit_crossbowman_3_lan` | units | Crossbowman |
| `unit_crossbowman_4_lan` | units | Elite Crossbowman |
| `unit_earlsguard_3_lan` | units | Earl's Guard |
| `unit_earlsguard_4_lan` | units | Elite Earl's Guard |
| `unit_handcannon_3_lan_college` | units | Early Handcannoneer |
| `unit_handcannon_4_lan` | units | Handcannoneer |
| `unit_henry_5_cmp_lan` | units | King Henry V |
| `unit_hobelar_2_lan` | units | Hobelar |
| `unit_hobelar_3_lan` | units | Veteran Hobelar |
| `unit_hobelar_4_lan` | units | Elite Hobelar |
| `unit_king_1_lan` | units | King |
| `unit_knight_3_lan` | units | Knight |
| `unit_knight_4_lan` | units | Elite Knight |
| `unit_monk_3_lan` | units | Monk |
| `unit_mounted_man_at_arm_2_lan` | units | Demilancer |
| `unit_mounted_man_at_arm_3_lan` | units | Veteran Demilancer |
| `unit_mounted_man_at_arm_4_lan` | units | Elite Demilancer |
| `unit_naval_carrack_lan` | units | Carrack |
| `unit_naval_demo_lan` | units | Demolition Ship |
| `unit_naval_fishing_boat_lan` | units | Fishing Boat |
| `unit_naval_hulk_lan` | units | Hulk |
| `unit_naval_trade_ship_lan` | units | Trade Ship |
| `unit_naval_transport_ship_lan` | units | Transport Ship |
| `unit_naval_war_galley_lan` | units | Galley |
| `unit_scout_1_lan` | units | Scout |
| `unit_siege_bombard_4_lan` | units | Bombard |
| `unit_siege_culverin_4_lan` | units | Culverin |
| `unit_siege_mangonel_3_lan` | units | Mangonel |
| `unit_siege_ram_3_lan` | units | Battering Ram |
| `unit_siege_ribauldequin_4_lan` | units | Ribauldequin |
| `unit_siege_springald_3_lan` | units | Springald |
| `unit_siege_tower_3_lan` | units | Siege Tower |
| `unit_siege_trebuchet_4_cw_lan` | units | Counterweight Trebuchet |
| `unit_spearman_1_lan` | units | Spearman |
| `unit_spearman_2_lan` | units | Hardened Spearman |
| `unit_spearman_3_lan` | units | Veteran Spearman |
| `unit_spearman_4_lan` | units | Elite Spearman |
| `unit_trade_cart_lan` | units | Trader |
| `unit_villager_1_nomad_lan` | units | Villager |
| `unit_wynguard_army_lan` | units | Wynguard Army |
| `unit_wynguard_earls_retinue_lan` | units | Earl's Retinue |
| `unit_wynguard_garrison_command_lan` | units | Garrison Command |
| `unit_wynguard_gunpowder_contingent_lan` | units | Gunpowder Contingent |
| `unit_yeoman_2_lan` | units | Yeoman |
| `unit_yeoman_3_lan` | units | Veteran Yeoman |
| `unit_yeoman_4_lan` | units | Elite Yeoman |

## Core: buildings

Every player's buildings are read in full every tick, and a finished construction re-reads its owner's blueprints. Landmarks and wonders are left to hooks. Code: [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300).

| Blueprint | Category | Name |
|---|---|---|
| `building_defense_keep_lan` | buildings | Keep |
| `building_defense_outpost_lan` | buildings | Outpost |
| `building_defense_palisade_gate_lan` | buildings | Palisade Gate |
| `building_defense_palisade_lan` | buildings | Palisade |
| `building_defense_tower_lan` | buildings | Stone Wall Tower |
| `building_defense_wall_gate_lan` | buildings | Stone Wall Gate |
| `building_defense_wall_lan` | buildings | Stone Wall |
| `building_econ_market_lan` | buildings | Market |
| `building_econ_mill_lan` | buildings | Mill |
| `building_econ_mining_camp_lan` | buildings | Mining Camp |
| `building_econ_wood_lan` | buildings | Lumber Camp |
| `building_house_lan` | buildings | House |
| `building_manor_lan` | buildings | Manor |
| `building_resource_farm_lan` | buildings | Farm |
| `building_tech_blacksmith_lan` | buildings | Blacksmith |
| `building_tech_university_lan` | buildings | University |
| `building_town_center_capital_lan` | buildings | Capital Town Center |
| `building_town_center_lan` | buildings | Town Center |
| `building_unit_barracks_lan` | buildings | Barracks |
| `building_unit_dock_lan` | buildings | Dock |
| `building_unit_monastery_lan` | buildings | Monastery |
| `building_unit_range_lan` | buildings | Archery Range |
| `building_unit_siege_workshop_lan` | buildings | Siege Workshop |
| `building_unit_stable_lan` | buildings | Stable |

## Core: abilities

Every ability event re-reads its executer's blueprint. Abilities with an effect base data can't name are left to plugins. Code: [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313).

| Blueprint | Category | Name |
|---|---|---|
| `a_house_unifed_lan_damage` | abilities | A House Unified |
| `abbey_of_kings_heal_aura_eng` | abilities | Abbey Healing |
| `billmen_armor_debuff_lan` | abilities | Billmen |
| `castle_lancaster_influence` | abilities | Lancaster Castle |
| `deploy_campfire_eng` | abilities | Setup Camp |
| `donso_javelin_throw_mal` | abilities | donso_javelin_throw_mal |
| `kings_college_research_speed` | abilities | King's College |
| `leader_rally_yeomen_cmp_lan` | abilities | Rally Once More |
| `lord_of_lancaster_aura_lan` | abilities | Lord of Lancaster Inspiration |
| `manor_resource_generation_lan` | abilities | manor_resource_generation_lan |
| `silver_prospecting_gatherrateaoe_lan` | abilities | Manor Homesteads |
| `wool_industries_lan` | abilities | Wool Industries |
| `yeoman_synchronized_lan` | abilities | Synchronized Shot |

## Core: stat technologies

Base data names every effect, and each is a stat: hp (`hitpoints`) and resources (`goldGeneration`) are read every tick, the rest isn't recorded. Details are the effects. Code: [recorder.scar:629](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L629), [recorder.scar:1038](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1038).

| Blueprint | Category | Name | Details |
|---|---|---|---|
| `upgrade_billmen_lan` | technologies | Billmen | meleeArmor, rangedArmor |
| `upgrade_condensedlandpractices_lan` | technologies | Condensed Land Practices | hitpoints |
| `upgrade_condensedlandpractices_lan_2` | technologies | Open Field System | as above |
| `upgrade_paddedjack_lan` | technologies | Padded Jack | meleeArmor |
| `upgrade_shipofthecrown_lan` | technologies | Ships of the Crown | fireAttack, hitpoints, meleeAttack, rangedAttack, siegeAttack |
| `upgrade_warwolf_lan` | technologies | Warwolf Trebuchet | hitpoints |
