# Lancaster (`lancaster`)

Written by the [civ audit](../../../scripts/civ-audit.md) from [`lancaster.scar`](../../../../../gamemod/aoe4ai2/assets/scar/civs/lancaster.scar) and base data; rerun it rather than editing this page. Slots: [civ_plugins.md](../civ_plugins.md).

Every blueprint base data gives this race and fewer than half the races, and every state-model key of it, mapped to what handles it in the mod: UNACCOUNTED 19, core 90, player_keys 1, veterancy 10. `core` is the recorder's own rule for the category; the rules are in [civ-audit.md](../../../scripts/civ-audit.md).

| Blueprint or key | Category | Name | Handled by | How | Code |
|---|---|---|---|---|---|
| `general_heal_self` | abilities | Fortitude | UNACCOUNTED | base data effects: attackSpeed, unknown | - |
| `building_landmark_age1_abbey_lan` | buildings | Abbey of Kings | UNACCOUNTED | base data effects: none | - |
| `building_landmark_age1_lancastercastle_lan` | buildings | Lancaster Castle | UNACCOUNTED | base data effects: none | - |
| `building_landmark_age2_kingscollege_lan` | buildings | King's College | UNACCOUNTED | base data effects: none | - |
| `building_landmark_age2_white_tower_lan` | buildings | The White Tower | UNACCOUNTED | base data effects: none | - |
| `building_landmark_age3_berkshire_lan` | buildings | Berkshire Palace | UNACCOUNTED | base data effects: none | - |
| `building_landmark_age3_wynguard_lan` | buildings | Wynguard Palace | UNACCOUNTED | base data effects: none | - |
| `building_wonder_age4_lan` | buildings | Cathedral of St. Thomas | UNACCOUNTED | base data effects: none | - |
| `upgrade_burgundianimports_lan` | technologies | Burgundian Imports | UNACCOUNTED | base data effects: none | - |
| `upgrade_collarofesses_lan` | technologies | Collar of Esses | UNACCOUNTED | base data effects: none | - |
| `upgrade_hill_training_lan` | technologies | Hill Training | UNACCOUNTED | base data effects: none | - |
| `upgrade_manor_gold_lan` | technologies | Scutage | UNACCOUNTED | base data effects: none | - |
| `upgrade_militarytactics_lan` | technologies | Military Tactics Training | UNACCOUNTED | base data effects: none | - |
| `upgrade_naval_shipwrights_eng` | technologies | Admiralty | UNACCOUNTED | base data effects: none | - |
| `upgrade_puncture_throw_lan` | technologies | Throwing Dagger Drills | UNACCOUNTED | base data effects: none | - |
| `upgrade_shire_levy_2` | technologies | Muster the Nobles | UNACCOUNTED | base data effects: none | - |
| `upgrade_shire_levy_3` | technologies | Shire Levy | UNACCOUNTED | base data effects: none | - |
| `upgrade_shire_levy_4` | technologies | Exact Militia Program | UNACCOUNTED | base data effects: none | - |
| `upgrade_synchronizedshot_lan` | technologies | Synchronized Shot | UNACCOUNTED | base data effects: none | - |
| `a_house_unifed_lan_damage` | abilities | A House Unified | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| `abbey_of_kings_heal_aura_eng` | abilities | Abbey Healing | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| `billmen_armor_debuff_lan` | abilities | Billmen | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| `castle_lancaster_influence` | abilities | Lancaster Castle | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| `deploy_campfire_eng` | abilities | Setup Camp | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| `donso_javelin_throw_mal` | abilities | donso_javelin_throw_mal | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| `kings_college_research_speed` | abilities | King's College | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| `leader_rally_yeomen_cmp_lan` | abilities | Rally Once More | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| `lord_of_lancaster_aura_lan` | abilities | Lord of Lancaster Inspiration | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| `manor_resource_generation_lan` | abilities | manor_resource_generation_lan | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| `silver_prospecting_gatherrateaoe_lan` | abilities | Manor Homesteads | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| `wool_industries_lan` | abilities | Wool Industries | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| `yeoman_synchronized_lan` | abilities | Synchronized Shot | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| `building_defense_keep_lan` | buildings | Keep | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_defense_outpost_lan` | buildings | Outpost | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_defense_palisade_gate_lan` | buildings | Palisade Gate | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_defense_palisade_lan` | buildings | Palisade | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_defense_tower_lan` | buildings | Stone Wall Tower | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_defense_wall_gate_lan` | buildings | Stone Wall Gate | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_defense_wall_lan` | buildings | Stone Wall | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_econ_market_lan` | buildings | Market | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_econ_mill_lan` | buildings | Mill | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_econ_mining_camp_lan` | buildings | Mining Camp | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_econ_wood_lan` | buildings | Lumber Camp | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_house_lan` | buildings | House | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_manor_lan` | buildings | Manor | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_resource_farm_lan` | buildings | Farm | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_tech_blacksmith_lan` | buildings | Blacksmith | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_tech_university_lan` | buildings | University | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_town_center_capital_lan` | buildings | Capital Town Center | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_town_center_lan` | buildings | Town Center | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_unit_barracks_lan` | buildings | Barracks | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_unit_dock_lan` | buildings | Dock | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_unit_monastery_lan` | buildings | Monastery | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_unit_range_lan` | buildings | Archery Range | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_unit_siege_workshop_lan` | buildings | Siege Workshop | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_unit_stable_lan` | buildings | Stable | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `total_manor_count_lan` | state-model key | LocalPlayer.Int | player_keys | read every tick | [lancaster.scar:21](../../../../../gamemod/aoe4ai2/assets/scar/civs/lancaster.scar#L21) |
| `upgrade_billmen_lan` | technologies | Billmen | core | stats only, none recorded | - |
| `upgrade_condensedlandpractices_lan` | technologies | Condensed Land Practices | core | stats only; hp read every tick | [recorder.scar:629](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L629) |
| `upgrade_condensedlandpractices_lan_2` | technologies | Open Field System | core | stats only; hp read every tick | [recorder.scar:629](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L629) |
| `upgrade_paddedjack_lan` | technologies | Padded Jack | core | stats only, none recorded | - |
| `upgrade_shipofthecrown_lan` | technologies | Ships of the Crown | core | stats only; hp read every tick | [recorder.scar:629](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L629) |
| `upgrade_warwolf_lan` | technologies | Warwolf Trebuchet | core | stats only; hp read every tick | [recorder.scar:629](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L629) |
| `unit_abbey_king_2_lan` | units | Lord of Lancaster | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_crossbowman_3_lan` | units | Crossbowman | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_crossbowman_4_lan` | units | Elite Crossbowman | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_earlsguard_3_lan` | units | Earl's Guard | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_earlsguard_4_lan` | units | Elite Earl's Guard | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_handcannon_3_lan_college` | units | Early Handcannoneer | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_handcannon_4_lan` | units | Handcannoneer | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_henry_5_cmp_lan` | units | King Henry V | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_hobelar_2_lan` | units | Hobelar | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_hobelar_3_lan` | units | Veteran Hobelar | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_hobelar_4_lan` | units | Elite Hobelar | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_king_1_lan` | units | King | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_knight_3_lan` | units | Knight | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_knight_4_lan` | units | Elite Knight | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_monk_3_lan` | units | Monk | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_mounted_man_at_arm_2_lan` | units | Demilancer | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_mounted_man_at_arm_3_lan` | units | Veteran Demilancer | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_mounted_man_at_arm_4_lan` | units | Elite Demilancer | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_naval_carrack_lan` | units | Carrack | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_naval_demo_lan` | units | Demolition Ship | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_naval_fishing_boat_lan` | units | Fishing Boat | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_naval_hulk_lan` | units | Hulk | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_naval_trade_ship_lan` | units | Trade Ship | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_naval_transport_ship_lan` | units | Transport Ship | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_naval_war_galley_lan` | units | Galley | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_scout_1_lan` | units | Scout | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_siege_bombard_4_lan` | units | Bombard | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_siege_culverin_4_lan` | units | Culverin | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_siege_mangonel_3_lan` | units | Mangonel | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_siege_ram_3_lan` | units | Battering Ram | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_siege_ribauldequin_4_lan` | units | Ribauldequin | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_siege_springald_3_lan` | units | Springald | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_siege_tower_3_lan` | units | Siege Tower | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_siege_trebuchet_4_cw_lan` | units | Counterweight Trebuchet | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_spearman_1_lan` | units | Spearman | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_spearman_2_lan` | units | Hardened Spearman | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_spearman_3_lan` | units | Veteran Spearman | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_spearman_4_lan` | units | Elite Spearman | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_trade_cart_lan` | units | Trader | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_villager_1_nomad_lan` | units | Villager | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_wynguard_army_lan` | units | Wynguard Army | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_wynguard_earls_retinue_lan` | units | Earl's Retinue | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_wynguard_garrison_command_lan` | units | Garrison Command | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_wynguard_gunpowder_contingent_lan` | units | Gunpowder Contingent | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_yeoman_2_lan` | units | Yeoman | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_yeoman_3_lan` | units | Veteran Yeoman | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_yeoman_4_lan` | units | Elite Yeoman | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `upgrade_unit_champion_4_lan` | upgrades |  | veterancy | re-reads its owner's blueprints | [lancaster.scar:24](../../../../../gamemod/aoe4ai2/assets/scar/civs/lancaster.scar#L24) |
| `upgrade_unit_crossbowman_4` | upgrades |  | veterancy | re-reads its owner's blueprints | [lancaster.scar:25](../../../../../gamemod/aoe4ai2/assets/scar/civs/lancaster.scar#L25) |
| `upgrade_unit_hobelar_3_lan` | upgrades |  | veterancy | re-reads its owner's blueprints | [lancaster.scar:26](../../../../../gamemod/aoe4ai2/assets/scar/civs/lancaster.scar#L26) |
| `upgrade_unit_hobelar_4_lan` | upgrades |  | veterancy | re-reads its owner's blueprints | [lancaster.scar:27](../../../../../gamemod/aoe4ai2/assets/scar/civs/lancaster.scar#L27) |
| `upgrade_unit_knight_4` | upgrades |  | veterancy | re-reads its owner's blueprints | [lancaster.scar:28](../../../../../gamemod/aoe4ai2/assets/scar/civs/lancaster.scar#L28) |
| `upgrade_unit_spearman_2` | upgrades |  | veterancy | re-reads its owner's blueprints | [lancaster.scar:29](../../../../../gamemod/aoe4ai2/assets/scar/civs/lancaster.scar#L29) |
| `upgrade_unit_spearman_3` | upgrades |  | veterancy | re-reads its owner's blueprints | [lancaster.scar:30](../../../../../gamemod/aoe4ai2/assets/scar/civs/lancaster.scar#L30) |
| `upgrade_unit_spearman_4` | upgrades |  | veterancy | re-reads its owner's blueprints | [lancaster.scar:31](../../../../../gamemod/aoe4ai2/assets/scar/civs/lancaster.scar#L31) |
| `upgrade_unit_yeoman_3_lan` | upgrades |  | veterancy | re-reads its owner's blueprints | [lancaster.scar:32](../../../../../gamemod/aoe4ai2/assets/scar/civs/lancaster.scar#L32) |
| `upgrade_unit_yeoman_4_lan` | upgrades |  | veterancy | re-reads its owner's blueprints | [lancaster.scar:33](../../../../../gamemod/aoe4ai2/assets/scar/civs/lancaster.scar#L33) |
