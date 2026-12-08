# English (`english`)

Written by the [civ audit](../../../scripts/civ-audit.md) from [`english.scar`](../../../../../gamemod/aoe4ai2/assets/scar/civs/english.scar) and base data; rerun it rather than editing this page. Slots: [civ_plugins.md](../civ_plugins.md).

Every blueprint base data gives this race and fewer than half the races, and every state-model key of it, mapped to what handles it in the mod: UNACCOUNTED 9, core 108, veterancy 11. `core` is the recorder's own rule for the category; the rules are in [civ-audit.md](../../../scripts/civ-audit.md).

| Blueprint or key | Category | Name | Handled by | How | Code |
|---|---|---|---|---|---|
| `general_heal_self` | abilities | Fortitude | UNACCOUNTED | base data effects: attackSpeed, unknown | - |
| `building_landmark_age1_westminster_abbey_eng` | buildings | Abbey of Kings | UNACCOUNTED | base data effects: none | - |
| `building_landmark_age1_westminster_hall_eng` | buildings | Council Hall | UNACCOUNTED | base data effects: none | - |
| `building_landmark_age2_westminster_palace_eng` | buildings | King's Palace | UNACCOUNTED | base data effects: none | - |
| `building_landmark_age2_white_tower_eng` | buildings | The White Tower | UNACCOUNTED | base data effects: none | - |
| `building_landmark_age3_whitehall_palace_eng` | buildings | Wynguard Palace | UNACCOUNTED | base data effects: none | - |
| `building_landmark_age3_windsor_castle_eng` | buildings | Berkshire Palace | UNACCOUNTED | base data effects: none | - |
| `building_wonder_age4_canterbury_cathedral_eng` | buildings | Cathedral of St. Thomas | UNACCOUNTED | base data effects: none | - |
| `upgrade_naval_shipwrights_eng` | technologies | Admiralty | UNACCOUNTED | base data effects: none | - |
| `abbey_of_kings_heal_aura_eng` | abilities | Abbey Healing | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| `abbey_of_kings_king_heal_aura_smaller_eng` | abilities | Kingly Presence | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| `archer_established_line_eng` | abilities | archer_established_line_eng | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| `deploy_campfire_eng` | abilities | Setup Camp | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| `deploy_palings` | abilities | Place Palings | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| `district_spec_siege_projectile_eng` | abilities | district_spec_siege_projectile_eng | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| `farm_enclosure_eng` | abilities | Enclosures | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| `general_aura_combat` | abilities | Conqueror | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| `leader_decay_armor_activated` | abilities | Armor | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| `leader_knight_damage_move_speed_activated` | abilities | Charge | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| `leader_move_speed_activated` | abilities | Movement | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| `leader_ranged_attack_speed_activated` | abilities | Reload Speed | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| `longbow_rate_of_fire_ability` | abilities | Arrow Volley | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| `longbow_set_up_camp` | abilities | Setup Camp | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| `longbow_speed_out_of_combat` | abilities | Double Time | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| `militarization_vil_equip_weapons_statetree_eng` | abilities | militarization_vil_equip_weapons_statetree_eng | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| `mill_influence_eng` | abilities | Mill Influence | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| `naval_hold_unload` | abilities | Unload Garrison | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| `network_of_citadels_eng` | abilities | Network of Citadels | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| `tower_outpost_alert_aura_eng` | abilities | Network of Castles | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| `building_defense_keep_eng` | buildings | Keep | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_defense_outpost_eng` | buildings | Outpost | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_defense_palisade_eng` | buildings | Palisade | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_defense_palisade_gate_eng` | buildings | Palisade Gate | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_defense_tower_eng` | buildings | Stone Wall Tower | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_defense_wall_eng` | buildings | Stone Wall | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_defense_wall_gate_eng` | buildings | Stone Wall Gate | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_econ_food_control_eng` | buildings | Mill | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_econ_market_control_eng` | buildings | Market | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_econ_mining_camp_control_eng` | buildings | Mining Camp | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_econ_wood_control_eng` | buildings | Lumber Camp | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_house_control_eng` | buildings | House | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_resource_farm_eng` | buildings | Farm | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_tech_unit_infantry_control_eng` | buildings | Blacksmith | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_tech_university_control_eng` | buildings | University | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_town_center_capital_eng` | buildings | Capital Town Center | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_town_center_eng` | buildings | Town Center | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_unit_cavalry_control_eng` | buildings | Stable | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_unit_infantry_control_eng` | buildings | Barracks | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_unit_naval_eng` | buildings | Dock | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_unit_ranged_control_eng` | buildings | Archery Range | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_unit_religious_control_eng` | buildings | Monastery | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_unit_siege_control_eng` | buildings | Siege Workshop | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `upgrade_abbey_king_castle_1` | technologies | Castle Age King | core | stats only; hp read every tick | [recorder.scar:629](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L629) |
| `upgrade_abbey_king_imp_2` | technologies | Imperial Age King | core | stats only; hp read every tick | [recorder.scar:629](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L629) |
| `upgrade_armor_clad_eng` | technologies | Armor Clad | core | stats only, none recorded | - |
| `upgrade_farm_improved_enclosures_eng` | technologies | Enclosures | core | stats only, none recorded | - |
| `upgrade_network_of_citadels_eng` | technologies | Network of Citadels | core | stats only, none recorded | - |
| `upgrade_ranged_longbow_arrow_volley_eng` | technologies | Arrow Volley | core | stats only, none recorded | - |
| `upgrade_trebuchet_aoe_eng` | technologies | Shattering Projectiles | core | stats only, none recorded | - |
| `unit_abbey_king_2` | units | King | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_archer_2_eng` | units | Longbowman | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_archer_3_eng` | units | Veteran Longbowman | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_archer_4_eng` | units | Elite Longbowman | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_bombard_4_eng` | units | Bombard | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_cannon_4_eng` | units | Cannon | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_crossbowman_3_eng` | units | Crossbowman | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_crossbowman_4_eng` | units | Elite Crossbowman | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_culverin_4_eng` | units | Culverin | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_earl_harold_cmp_eng` | units | Earl Harold | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_foot_knight_2_cmp_eng` | units | Dismounted Knight | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_footman_wynguard_4_eng` | units | Wynguard Footman | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_handcannon_4_eng` | units | Handcannoneer | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_horseman_2_eng` | units | Horseman | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_horseman_3_eng` | units | Veteran Horseman | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_horseman_4_eng` | units | Elite Horseman | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_king_1_eng` | units | King | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_king_harold_cmp_eng` | units | King Harold | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_king_henry_cmp_eng` | units | King Henry I | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_king_stephen_cmp_eng` | units | King Stephen | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_knight_3_eng` | units | Knight | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_knight_4_eng` | units | Elite Knight | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_manatarms_1_eng` | units | Vanguard Man-at-Arms | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_manatarms_2_eng` | units | Early Man-at-Arms | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_manatarms_3_eng` | units | Man-at-Arms | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_manatarms_4_eng` | units | Elite Man-at-Arms | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_mangonel_3_eng` | units | Mangonel | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_monk_3_eng` | units | Monk | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_naval_carrack_4_eng` | units | Carrack | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_naval_combat_ship_2_eng` | units | Hulk | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_naval_fireship_3_eng` | units | Demolition Ship | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_naval_fishing_boat_2_eng` | units | Fishing Boat | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_naval_scout_2_eng` | units | Scout Ship | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_naval_trade_ship_3_eng` | units | Trade Ship | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_naval_transport_ship_2_eng` | units | Transport Ship | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_naval_war_galley_3_eng` | units | Galley | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_raider_dane` | units | Danish Raider | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_ranger_wynguard_4_eng` | units | Wynguard Ranger | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_ribauldequin_4_eng` | units | Ribauldequin | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_robert_curthose_cmp_eng_disarmed` | units | Robert Curthose | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_scout_1_eng` | units | Scout | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_shield_villager_cmp_eng` | units | Militia | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_siege_tower_3` | units | Siege Tower | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_spearman_2_eng` | units | Hardened Spearman | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_spearman_3_eng` | units | Veteran Spearman | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_spearman_4_eng` | units | Elite Spearman | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_springald_3_eng` | units | Springald | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_supply_cart_eng` | units | Trader | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_trebuchet_4_cw_eng` | units | Counterweight Trebuchet | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_trebuchet_4_tr_eng` | units | Traction Trebuchet | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_villager_1_nomad_eng` | units | Villager | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_william_marshal_cmp_eng` | units | William Marshal | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_willikin_cmp_eng` | units | Willikin of the Weald | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_workshop_ram_3_eng` | units | Battering Ram | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_wynguard_army_eng` | units | Wynguard Army | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_wynguard_footman_eng` | units | Wynguard Footmen | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_wynguard_raiders_eng` | units | Wynguard Raiders | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_wynguard_rangers_eng` | units | Wynguard Rangers | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `upgrade_unit_archer_3_eng` | upgrades |  | veterancy | re-reads its owner's blueprints | [english.scar:23](../../../../../gamemod/aoe4ai2/assets/scar/civs/english.scar#L23) |
| `upgrade_unit_archer_4_eng` | upgrades |  | veterancy | re-reads its owner's blueprints | [english.scar:24](../../../../../gamemod/aoe4ai2/assets/scar/civs/english.scar#L24) |
| `upgrade_unit_crossbowman_4` | upgrades |  | veterancy | re-reads its owner's blueprints | [english.scar:25](../../../../../gamemod/aoe4ai2/assets/scar/civs/english.scar#L25) |
| `upgrade_unit_horseman_3` | upgrades |  | veterancy | re-reads its owner's blueprints | [english.scar:26](../../../../../gamemod/aoe4ai2/assets/scar/civs/english.scar#L26) |
| `upgrade_unit_horseman_4` | upgrades |  | veterancy | re-reads its owner's blueprints | [english.scar:27](../../../../../gamemod/aoe4ai2/assets/scar/civs/english.scar#L27) |
| `upgrade_unit_knight_4` | upgrades |  | veterancy | re-reads its owner's blueprints | [english.scar:28](../../../../../gamemod/aoe4ai2/assets/scar/civs/english.scar#L28) |
| `upgrade_unit_manatarms_2_eng` | upgrades |  | veterancy | re-reads its owner's blueprints | [english.scar:29](../../../../../gamemod/aoe4ai2/assets/scar/civs/english.scar#L29) |
| `upgrade_unit_manatarms_3_eng` | upgrades |  | veterancy | re-reads its owner's blueprints | [english.scar:30](../../../../../gamemod/aoe4ai2/assets/scar/civs/english.scar#L30) |
| `upgrade_unit_manatarms_4_eng` | upgrades |  | veterancy | re-reads its owner's blueprints | [english.scar:31](../../../../../gamemod/aoe4ai2/assets/scar/civs/english.scar#L31) |
| `upgrade_unit_spearman_3_eng` | upgrades |  | veterancy | re-reads its owner's blueprints | [english.scar:32](../../../../../gamemod/aoe4ai2/assets/scar/civs/english.scar#L32) |
| `upgrade_unit_spearman_4_eng` | upgrades |  | veterancy | re-reads its owner's blueprints | [english.scar:33](../../../../../gamemod/aoe4ai2/assets/scar/civs/english.scar#L33) |
