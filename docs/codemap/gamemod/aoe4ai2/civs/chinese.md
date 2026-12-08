# Chinese (`chinese`)

Written by the [civ audit](../../../scripts/civ-audit.md) from [`chinese.scar`](../../../../../gamemod/aoe4ai2/assets/scar/civs/chinese.scar) and base data; rerun it rather than editing this page. Slots: [civ_plugins.md](../civ_plugins.md).

Every blueprint base data gives this race and fewer than half the races, and every state-model key of it, mapped to what handles it in the mod: UNACCOUNTED 11, core 99, player_keys 6, trait 1, veterancy 13. `core` is the recorder's own rule for the category; the rules are in [civ-audit.md](../../../scripts/civ-audit.md).

| Blueprint or key | Category | Name | Handled by | How | Code |
|---|---|---|---|---|---|
| `imperial_spies` | abilities | Imperial Spies | UNACCOUNTED | base data effects: unknown | - |
| `official_supervise_building_target_chi` | abilities | Supervise | UNACCOUNTED | base data effects: unknown | - |
| `tower_repair_nearby_walls_chi` | abilities | Extra Materials | UNACCOUNTED | base data effects: unknown | - |
| `building_landmark_age1_academy_control_chi` | buildings | Imperial Academy | UNACCOUNTED | base data effects: none | - |
| `building_landmark_age1_gatehouse_control_chi` | buildings | Barbican of the Sun | UNACCOUNTED | base data effects: none | - |
| `building_landmark_age2_clocktower_control_chi` | buildings | Astronomical Clocktower | UNACCOUNTED | base data effects: none | - |
| `building_landmark_age2_palace_control_chi` | buildings | Imperial Palace | UNACCOUNTED | base data effects: none | - |
| `building_landmark_age3_great_wall_control_rogue_chi` | buildings | Great Wall Gatehouse | UNACCOUNTED | base data effects: none | - |
| `building_landmark_age3_spirit_way_control_chi` | buildings | Spirit Way | UNACCOUNTED | base data effects: none | - |
| `building_wonder_age4_forbidden_control_chi` | buildings | Enclave of the Emperor | UNACCOUNTED | base data effects: none | - |
| `upgrade_outpost_handcannonslits_chi` | technologies | Handcannon Slits | UNACCOUNTED | base data effects: unknown | - |
| `elite_deathrattle_chi` | abilities | Deathrattle | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| `great_wall_buff_chi` | abilities | The Long Wall | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| `greatwall_chi` | abilities | greatwall_chi | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| `official_auto_collect_tax_chi` | abilities | official_auto_collect_tax_chi | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| `official_auto_collect_tax_toggle_chi` | abilities | Automatic Tax Collection (Off) | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| `official_collect_tax_target_chi` | abilities | Collect Tax | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| `official_drop_off_tax_target_chi` | abilities | Return Tax | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| `spirit_way` | abilities | Spirit Way Ancestors | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| `building_defense_keep_chi` | buildings | Keep | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_defense_outpost_chi` | buildings | Outpost | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_defense_palisade_chi` | buildings | Palisade | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_defense_palisade_gate_chi` | buildings | Palisade Gate | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_defense_tower_chi` | buildings | Stone Wall Tower | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_defense_wall_chi` | buildings | Stone Wall | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_defense_wall_gate_chi` | buildings | Stone Wall Gate | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_dynasty_granary_control_chi` | buildings | Granary | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_dynasty_pagoda_control_chi` | buildings | Pagoda | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_dynasty_village_control_chi` | buildings | Village | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_econ_food_control_chi` | buildings | Mill | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_econ_market_control_chi` | buildings | Market | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_econ_mining_camp_control_chi` | buildings | Mining Camp | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_econ_wood_control_chi` | buildings | Lumber Camp | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_house_control_chi` | buildings | House | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_resource_farm_chi` | buildings | Farm | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_tech_unit_infantry_control_chi` | buildings | Blacksmith | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_tech_university_control_chi` | buildings | University | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_town_center_capital_chi` | buildings | Capital Town Center | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_town_center_chi` | buildings | Town Center | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_unit_cavalry_control_chi` | buildings | Stable | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_unit_infantry_control_chi` | buildings | Barracks | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_unit_naval_chi` | buildings | Dock | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_unit_ranged_control_chi` | buildings | Archery Range | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_unit_religious_control_chi` | buildings | Monastery | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_unit_siege_control_chi` | buildings | Siege Workshop | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `additional_carry_gold_amount` | state-model key | Leader.Float | trait `^unit_official`, trait `^building_.*_chi` | read every tick | [chinese.scar:31](../../../../../gamemod/aoe4ai2/assets/scar/civs/chinese.scar#L31), [chinese.scar:32](../../../../../gamemod/aoe4ai2/assets/scar/civs/chinese.scar#L32) |
| `age1_wonders_built_chi` | state-model key | Float training/chinesetrainingconditions.scar:214 | player_keys | read every tick | [chinese.scar:23](../../../../../gamemod/aoe4ai2/assets/scar/civs/chinese.scar#L23) |
| `current_dynasty_chi` | state-model key | Float gameplay/chi/current_dynasty_ui.scar:601 | player_keys | read every tick | [chinese.scar:22](../../../../../gamemod/aoe4ai2/assets/scar/civs/chinese.scar#L22) |
| `district_spec_permanent_dynasty_bonuses_chi` | state-model key | Bool gameplay/chi/current_dynasty_ui.scar:587 | player_keys | read every tick | [chinese.scar:24](../../../../../gamemod/aoe4ai2/assets/scar/civs/chinese.scar#L24) |
| `dynasty_1_was_completed_chi` | state-model key | Bool gameplay/chi/current_dynasty_ui.scar:595 | player_keys | read every tick | [chinese.scar:25](../../../../../gamemod/aoe4ai2/assets/scar/civs/chinese.scar#L25) |
| `dynasty_2_was_completed_chi` | state-model key | Bool gameplay/chi/current_dynasty_ui.scar:592 | player_keys | read every tick | [chinese.scar:26](../../../../../gamemod/aoe4ai2/assets/scar/civs/chinese.scar#L26) |
| `dynasty_3_was_completed_chi` | state-model key | Bool gameplay/chi/current_dynasty_ui.scar:589 | player_keys | read every tick | [chinese.scar:27](../../../../../gamemod/aoe4ai2/assets/scar/civs/chinese.scar#L27) |
| `upgrade_dynasty_econ_bonus_chi` | technologies | Ancient Techniques | core | stats only, none recorded | - |
| `upgrade_gunpowder_cost_chi` | technologies | Additional Barrels | core | stats only, none recorded | - |
| `upgrade_gunpowder_damage_chi` | technologies | Pyrotechnics | core | stats only, none recorded | - |
| `upgrade_imperial_examinations_chi` | technologies | Imperial Examinations | core | stats only, none recorded | - |
| `upgrade_manatarms_battle_hardened_chi` | technologies | Battle Hardened | core | stats only; hp read every tick | [recorder.scar:629](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L629) |
| `upgrade_naval_explosive_techniques_chi` | technologies | Thunderclap Bombs | core | stats only, none recorded | - |
| `upgrade_reload_drills_chi` | technologies | Reload Drills | core | stats only, none recorded | - |
| `upgrade_scout_los_increase_chi` | technologies | Spyglass | core | stats only, none recorded | - |
| `upgrade_wall_repair_chi` | technologies | Extra Materials | core | stats only, none recorded | - |
| `unit_archer_4_chi` | units | Elite Archer | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_bombard_4_chi` | units | Bombard | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_bombard_4_clocktower_chi` | units | Clocktower Bombard | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_cannon_4_chi` | units | Cannon | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_crossbowman_3_chi` | units | Crossbowman | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_crossbowman_4_chi` | units | Elite Crossbowman | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_culverin_4_chi` | units | Culverin | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_firelancer_3_chi` | units | Fire Lancer | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_firelancer_4_chi` | units | Elite Fire Lancer | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_grenadier_2_chi` | units | Archer | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_grenadier_3_chi` | units | Archer | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_grenadier_4_chi` | units | Grenadier | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_handcannon_4_chi` | units | Handcannoneer | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_horseman_2_chi` | units | Horseman | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_horseman_3_chi` | units | Veteran Horseman | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_horseman_4_chi` | units | Elite Horseman | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_king_1_chi` | units | King | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_knight_3_chi` | units | Lancer | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_knight_4_chi` | units | Elite Lancer | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_manatarms_3_chi` | units | Palace Guard | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_manatarms_4_chi` | units | Elite Palace Guard | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_mangonel_3_chi` | units | Mangonel | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_mangonel_3_clocktower_chi` | units | Clocktower Mangonel | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_militia_cmp_chi` | units | Militia | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_monk_3_chi` | units | Monk | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_naval_combat_ship_2_chi` | units | War Junk | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_naval_combat_warship_4_chi` | units | Baochuan | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_naval_fireship_3_chi` | units | Explosive Junk | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_naval_fishing_boat_2_chi` | units | Fishing Boat | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_naval_scout_2_chi` | units | Scout Ship | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_naval_trade_ship_3_chi` | units | Trade Ship | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_naval_transport_ship_2_chi` | units | Transport Ship | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_naval_war_galley_3_chi` | units | Junk | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_nest_of_bees_4_chi` | units | Nest of Bees | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_nest_of_bees_4_clocktower_chi` | units | Clocktower Nest of Bees | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_official_1_chi` | units | Imperial Official | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_ram_3_clocktower_chi` | units | Clocktower Battering Ram | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_repeater_crossbowman_2_chi` | units | Zhuge Nu | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_repeater_crossbowman_3_chi` | units | Veteran Zhuge Nu | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_repeater_crossbowman_4_chi` | units | Elite Zhuge Nu | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_scout_1_chi` | units | Scout | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_siege_tower_3_chi` | units | Siege Tower | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_spearman_1_chi` | units | Spearman | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_spearman_2_chi` | units | Hardened Spearman | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_spearman_3_chi` | units | Veteran Spearman | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_spearman_4_chi` | units | Elite Spearman | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_springald_3_chi` | units | Springald | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_springald_3_clocktower_chi` | units | Clocktower Springald | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_supply_cart_chi` | units | Trader with Supplies | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_trade_cart_chi` | units | Trader | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_trebuchet_4_cw_chi` | units | Counterweight Trebuchet | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_trebuchet_4_cw_clocktower_chi` | units | Clocktower Counterweight Trebuchet | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_trebuchet_4_tr_chi` | units | Traction Trebuchet | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_trebuchet_4_tr_clocktower_chi` | units | Clocktower Traction Trebuchet | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_villager_1_chi` | units | Villager | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_workshop_ram_3_chi` | units | Battering Ram | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `upgrade_unit_archer_3` | upgrades |  | veterancy | re-reads its owner's blueprints | [chinese.scar:36](../../../../../gamemod/aoe4ai2/assets/scar/civs/chinese.scar#L36) |
| `upgrade_unit_archer_4` | upgrades |  | veterancy | re-reads its owner's blueprints | [chinese.scar:37](../../../../../gamemod/aoe4ai2/assets/scar/civs/chinese.scar#L37) |
| `upgrade_unit_crossbowman_4` | upgrades |  | veterancy | re-reads its owner's blueprints | [chinese.scar:38](../../../../../gamemod/aoe4ai2/assets/scar/civs/chinese.scar#L38) |
| `upgrade_unit_firelancer_4_chi` | upgrades |  | veterancy | re-reads its owner's blueprints | [chinese.scar:39](../../../../../gamemod/aoe4ai2/assets/scar/civs/chinese.scar#L39) |
| `upgrade_unit_horseman_3` | upgrades |  | veterancy | re-reads its owner's blueprints | [chinese.scar:40](../../../../../gamemod/aoe4ai2/assets/scar/civs/chinese.scar#L40) |
| `upgrade_unit_horseman_4` | upgrades |  | veterancy | re-reads its owner's blueprints | [chinese.scar:41](../../../../../gamemod/aoe4ai2/assets/scar/civs/chinese.scar#L41) |
| `upgrade_unit_knight_4` | upgrades |  | veterancy | re-reads its owner's blueprints | [chinese.scar:42](../../../../../gamemod/aoe4ai2/assets/scar/civs/chinese.scar#L42) |
| `upgrade_unit_manatarms_4_chi` | upgrades |  | veterancy | re-reads its owner's blueprints | [chinese.scar:43](../../../../../gamemod/aoe4ai2/assets/scar/civs/chinese.scar#L43) |
| `upgrade_unit_repeater_crossbow_3_chi` | upgrades |  | veterancy | re-reads its owner's blueprints | [chinese.scar:44](../../../../../gamemod/aoe4ai2/assets/scar/civs/chinese.scar#L44) |
| `upgrade_unit_repeater_crossbow_4_chi` | upgrades |  | veterancy | re-reads its owner's blueprints | [chinese.scar:45](../../../../../gamemod/aoe4ai2/assets/scar/civs/chinese.scar#L45) |
| `upgrade_unit_spearman_2` | upgrades |  | veterancy | re-reads its owner's blueprints | [chinese.scar:46](../../../../../gamemod/aoe4ai2/assets/scar/civs/chinese.scar#L46) |
| `upgrade_unit_spearman_3` | upgrades |  | veterancy | re-reads its owner's blueprints | [chinese.scar:47](../../../../../gamemod/aoe4ai2/assets/scar/civs/chinese.scar#L47) |
| `upgrade_unit_spearman_4` | upgrades |  | veterancy | re-reads its owner's blueprints | [chinese.scar:48](../../../../../gamemod/aoe4ai2/assets/scar/civs/chinese.scar#L48) |
