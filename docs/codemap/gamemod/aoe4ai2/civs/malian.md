# Malian (`malian`)

Written by the [civ audit](../../../scripts/civ-audit.md) from [`malian.scar`](../../../../../gamemod/aoe4ai2/assets/scar/civs/malian.scar) and base data; rerun it rather than editing this page. Slots: [civ_plugins.md](../civ_plugins.md).

Every blueprint base data gives this race and fewer than half the races, and every state-model key of it, mapped to what handles it in the mod: UNACCOUNTED 12, core 92, none_needed 1, trait 1, veterancy 15. `core` is the recorder's own rule for the category; the rules are in [civ-audit.md](../../../scripts/civ-audit.md).

| Blueprint or key | Category | Name | Handled by | How | Code |
|---|---|---|---|---|---|
| `activate_stealth_mal` | abilities | Activate Stealth | UNACCOUNTED | base data effects: unknown | - |
| `stealth_landmark_aura_mal` | abilities | Huntress' Stealth | UNACCOUNTED | base data effects: unknown | - |
| `building_landmark_age1_landmarka_mal` | buildings | Saharan Trade Network | UNACCOUNTED | base data effects: none | - |
| `building_landmark_age1_landmarkb_mal` | buildings | Mansa Quarry | UNACCOUNTED | base data effects: none | - |
| `building_landmark_age2_landmarkc_control_mal` | buildings | Grand Fulani Corral | UNACCOUNTED | base data effects: none | - |
| `building_landmark_age2_landmarkd_control_mal` | buildings | Farimba Garrison | UNACCOUNTED | base data effects: none | - |
| `building_landmark_age3_landmarke_mal` | buildings | Griot Bara | UNACCOUNTED | base data effects: none | - |
| `building_landmark_age3_landmarkf_mal` | buildings | Fort of the Huntress | UNACCOUNTED | base data effects: none | - |
| `building_wonder_age4_great_mosque_control_mal` | buildings | Great Mosque | UNACCOUNTED | base data effects: none | - |
| `upgrade_banco_repairs_mal` | technologies | Banco Repairs | UNACCOUNTED | base data effects: none | - |
| `upgrade_naval_mounted_guns` | technologies | Mounted Guns | UNACCOUNTED | base data effects: none | - |
| `upgrade_outpost_javelin_slit_mal` | technologies | Javelin Emplacement | UNACCOUNTED | base data effects: none | - |
| `book_trade_mal` | abilities | Manuscript Trade | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| `docks_speed_bonus_mal` | abilities | Coastal Navigation | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| `donso_javelin_throw_mal` | abilities | donso_javelin_throw_mal | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| `festival_food_mal` | abilities | Food Festival | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| `festival_military_mal` | abilities | Military Festival | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| `festival_siege_mal` | abilities | Siege Festival | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| `gbeto_ambush_buff_mal` | abilities | First Strike | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| `gbeto_ambush_mal` | abilities | gbeto_ambush_mal | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| `local_knowledge_healing_mal` | abilities | Local Knowledge | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| `sofa_speed_aura_mal` | abilities | Farima Leadership | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| `building_defense_keep_mal` | buildings | Keep | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_defense_outpost_mal` | buildings | Toll Outpost | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_defense_palisade_gate_mal` | buildings | Palisade Gate | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_defense_palisade_mal` | buildings | Palisade | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_defense_tower_mal` | buildings | Stone Wall Tower | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_defense_wall_gate_mal` | buildings | Stone Wall Gate | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_defense_wall_mal` | buildings | Stone Wall | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_econ_food_mal` | buildings | Mill | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_econ_market_mal` | buildings | Market | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_econ_mining_camp_mal` | buildings | Mining Camp | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_econ_ranch_mal` | buildings | Cattle Ranch | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_econ_wood_mal` | buildings | Lumber Camp | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_house_mal` | buildings | House | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_open_pit_mine_small_mal` | buildings | Pit Mine | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_resource_farm_mal` | buildings | Farm | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_tech_unit_infantry_mal` | buildings | Blacksmith | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_tech_university_mal` | buildings | Madrasa | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_town_center_capital_mal` | buildings | Capital Town Center | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_town_center_mal` | buildings | Town Center | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_unit_cavalry_mal` | buildings | Stable | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_unit_infantry_mal` | buildings | Barracks | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_unit_naval_mal` | buildings | Dock | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_unit_ranged_mal` | buildings | Archery Range | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_unit_religious_mal` | buildings | Mosque | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_unit_siege_mal` | buildings | Siege Workshop | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `tolls_max` | state-model key | Leader.Float | trait `outpost_mal`, trait `landmarka_mal` | read every tick | [malian.scar:22](../../../../../gamemod/aoe4ai2/assets/scar/civs/malian.scar#L22), [malian.scar:23](../../../../../gamemod/aoe4ai2/assets/scar/civs/malian.scar#L23) |
| `upgrade_archer_poison_arrow_mal` | technologies | Poisoned Arrows | core | stats only, none recorded | - |
| `upgrade_donso_precision_training_mal` | technologies | Precision Training | core | stats only, none recorded | - |
| `upgrade_naval_javelin_ships_mal` | technologies | Canoe Tactics | core | stats only, none recorded | - |
| `upgrade_scout_los_increase_mal` | technologies | Spyglass | core | stats only, none recorded | - |
| `upgrade_sofa_armor_mal` | technologies | Imported Armor | core | stats only, none recorded | - |
| `upgrade_sofa_farima_leadership_mal` | technologies | Farima Leadership | core | stats only, none recorded | - |
| `upgrade_stealth_healing_mal` | technologies | Local Knowledge | core | stats only, none recorded | - |
| `upgrade_unit_religious_tithe_barn_4_mal` | technologies | Tithe Barns | none_needed | Tithe Barns: a technology, not a unit upgrade | [malian.scar:45](../../../../../gamemod/aoe4ai2/assets/scar/civs/malian.scar#L45) |
| `unit_archer_2_mal` | units | Archer | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_archer_3_mal` | units | Veteran Archer | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_archer_4_mal` | units | Elite Archer | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_bombard_4_mal` | units | Bombard | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_cannon_4_mal` | units | Cannon | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_culverin_4_mal` | units | Culverin | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_freebornwarrior_3_mal` | units | Freeborn Warrior | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_freebornwarrior_4_mal` | units | Elite Freeborn Warrior | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_gbeto_2_mal` | units | Musofadi Warrior | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_gbeto_3_mal` | units | Veteran Musofadi Warrior | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_gbeto_4_mal` | units | Elite Musofadi Warrior | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_handcannon_4_mal` | units | Musofadi Gunner | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_horseman_2_mal` | units | Sofa | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_horseman_3_mal` | units | Veteran Sofa | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_horseman_4_mal` | units | Elite Sofa | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_javelin_2_mal` | units | Javelin Thrower | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_javelin_3_mal` | units | Veteran Javelin Thrower | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_javelin_4_mal` | units | Elite Javelin Thrower | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_king_1_mal` | units | King | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_mangonel_3_mal` | units | Mangonel | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_mansa_javelin_2_mal` | units | Mansa Javelineer | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_mansa_javelin_3_mal` | units | Veteran Mansa Javelineer | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_mansa_javelin_4_mal` | units | Elite Mansa Javelineer | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_mansa_musofadi_2_mal` | units | Mansa Musofadi Warrior | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_mansa_musofadi_3_mal` | units | Veteran Mansa Musofadi Warrior | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_mansa_musofadi_4_mal` | units | Elite Mansa Musofadi Warrior | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_monk_3_mal` | units | Imam | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_naval_combat_ship_2_mal` | units | War Canoe | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_naval_fireship_3_mal` | units | Demolition Ship | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_naval_fishing_boat_2_mal` | units | Fishing Boat | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_naval_light_combat_ship_2_mal` | units | Hunting Canoe | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_naval_scout_2_mal` | units | Scout Ship | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_naval_trade_ship_3_mal` | units | Trade Ship | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_naval_transport_ship_2_mal` | units | Transport Ship | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_ribauldequin_4_mal` | units | Ribauldequin | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_scout_1_mal` | units | Vanguard Scout | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_scout_2_mal` | units | Warrior Scout | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_scout_3_mal` | units | Veteran Warrior Scout | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_scout_4_mal` | units | Elite Warrior Scout | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_siege_tower_3_mal` | units | Siege Tower | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_spearman_1_mal` | units | Donso | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_spearman_2_mal` | units | Hardened Donso | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_spearman_3_mal` | units | Veteran Donso | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_spearman_4_mal` | units | Elite Donso | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_springald_3_mal` | units | Springald | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_trade_cart_mal` | units | Trader | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_trebuchet_4_cw_mal` | units | Counterweight Trebuchet | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_trebuchet_4_tr_mal` | units | Traction Trebuchet | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_villager_1_mal` | units | Villager | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_workshop_ram_3_mal` | units | Battering Ram | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `upgrade_unit_archer_3_mal` | upgrades |  | veterancy | re-reads its owner's blueprints | [malian.scar:27](../../../../../gamemod/aoe4ai2/assets/scar/civs/malian.scar#L27) |
| `upgrade_unit_archer_4_mal` | upgrades |  | veterancy | re-reads its owner's blueprints | [malian.scar:28](../../../../../gamemod/aoe4ai2/assets/scar/civs/malian.scar#L28) |
| `upgrade_unit_freebornwarrior_4_mal` | upgrades |  | veterancy | re-reads its owner's blueprints | [malian.scar:29](../../../../../gamemod/aoe4ai2/assets/scar/civs/malian.scar#L29) |
| `upgrade_unit_horseman_3_mal` | upgrades |  | veterancy | re-reads its owner's blueprints | [malian.scar:30](../../../../../gamemod/aoe4ai2/assets/scar/civs/malian.scar#L30) |
| `upgrade_unit_horseman_4_mal` | upgrades |  | veterancy | re-reads its owner's blueprints | [malian.scar:31](../../../../../gamemod/aoe4ai2/assets/scar/civs/malian.scar#L31) |
| `upgrade_unit_javelin_3_mal` | upgrades |  | veterancy | re-reads its owner's blueprints | [malian.scar:32](../../../../../gamemod/aoe4ai2/assets/scar/civs/malian.scar#L32) |
| `upgrade_unit_javelin_4_mal` | upgrades |  | veterancy | re-reads its owner's blueprints | [malian.scar:33](../../../../../gamemod/aoe4ai2/assets/scar/civs/malian.scar#L33) |
| `upgrade_unit_mansa_musofadi_3_mal` | upgrades |  | veterancy | re-reads its owner's blueprints | [malian.scar:34](../../../../../gamemod/aoe4ai2/assets/scar/civs/malian.scar#L34) |
| `upgrade_unit_mansa_musofadi_4_mal` | upgrades |  | veterancy | re-reads its owner's blueprints | [malian.scar:35](../../../../../gamemod/aoe4ai2/assets/scar/civs/malian.scar#L35) |
| `upgrade_unit_scout_mal_2` | upgrades |  | veterancy | re-reads its owner's blueprints | [malian.scar:36](../../../../../gamemod/aoe4ai2/assets/scar/civs/malian.scar#L36) |
| `upgrade_unit_scout_mal_3` | upgrades |  | veterancy | re-reads its owner's blueprints | [malian.scar:37](../../../../../gamemod/aoe4ai2/assets/scar/civs/malian.scar#L37) |
| `upgrade_unit_scout_mal_4` | upgrades |  | veterancy | re-reads its owner's blueprints | [malian.scar:38](../../../../../gamemod/aoe4ai2/assets/scar/civs/malian.scar#L38) |
| `upgrade_unit_spearman_2_mal` | upgrades |  | veterancy | re-reads its owner's blueprints | [malian.scar:39](../../../../../gamemod/aoe4ai2/assets/scar/civs/malian.scar#L39) |
| `upgrade_unit_spearman_3_mal` | upgrades |  | veterancy | re-reads its owner's blueprints | [malian.scar:40](../../../../../gamemod/aoe4ai2/assets/scar/civs/malian.scar#L40) |
| `upgrade_unit_spearman_4_mal` | upgrades |  | veterancy | re-reads its owner's blueprints | [malian.scar:41](../../../../../gamemod/aoe4ai2/assets/scar/civs/malian.scar#L41) |
