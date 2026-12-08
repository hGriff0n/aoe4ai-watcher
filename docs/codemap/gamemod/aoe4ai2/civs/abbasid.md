# Abbasid (`abbasid`)

Written by the [civ audit](../../../scripts/civ-audit.md) from [`abbasid.scar`](../../../../../gamemod/aoe4ai2/assets/scar/civs/abbasid.scar) and base data; rerun it rather than editing this page. Slots: [civ_plugins.md](../civ_plugins.md).

Every blueprint base data gives this race and fewer than half the races, and every state-model key of it, mapped to what handles it in the mod: UNACCOUNTED 11, core 94, none_needed 1, on_built 1, player_keys 1, veterancy 13. `core` is the recorder's own rule for the category; the rules are in [civ-audit.md](../../../scripts/civ-audit.md).

| Blueprint or key | Category | Name | Handled by | How | Code |
|---|---|---|---|---|---|
| `ghulam_attack_abb` | abilities | Quick Strike | UNACCOUNTED | base data effects: unknown | - |
| `golden_age_tier_1` | abilities | Golden Age Tier 1 | UNACCOUNTED | base data effects: foodGatherRate, goldGatherRate, huntGatherRate, stoneGatherRate, unknown, woodGatherRate | - |
| `golden_age_tier_2` | abilities | Golden Age Tier 2 | UNACCOUNTED | base data effects: researchSpeed, unknown | - |
| `golden_age_tier_3` | abilities | Golden Age Tier 3 | UNACCOUNTED | base data effects: foodGatherRate, goldGatherRate, huntGatherRate, productionSpeed, researchSpeed, stoneGatherRate, unknown, woodGatherRate | - |
| `mamluke_anti_cavalry_aura_abb` | abilities | Camel Unease | UNACCOUNTED | base data effects: unknown | - |
| `medical_centers_abb` | abilities | Medical Centers | UNACCOUNTED | base data effects: unknown | - |
| `monk_conversion_faith_abb` | abilities | Proselytize | UNACCOUNTED | base data effects: unknown | - |
| `building_wonder_age4_great_mosque_control_abb` | buildings | Prayer Hall of Uqba | UNACCOUNTED | base data effects: none | - |
| `upgrade_cul_conversion_invuln_abb` | technologies | Proselytization | UNACCOUNTED | base data effects: none | - |
| `upgrade_econ_improved_processing_abb` | technologies | Improved Processing | UNACCOUNTED | base data effects: unknown | - |
| `upgrade_trade_commodity_trade_abb` | technologies | Grand Bazaar | UNACCOUNTED | base data effects: unknown | - |
| `camel_archer_fire_on_the_move_abb` | abilities | Boot Camp | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| `camel_support_aura_abb` | abilities | Camel Support | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| `how_influence_abb` | abilities | House of Wisdom Influence | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| `immune_to_conversion_abb` | abilities | Faith | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| `naval_hold_unload` | abilities | Unload Garrison | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| `building_defense_keep_control_abb` | buildings | Keep | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_defense_outpost_control_abb` | buildings | Outpost | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_defense_palisade_abb` | buildings | Palisade | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_defense_palisade_gate_abb` | buildings | Palisade Gate | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_defense_tower_abb` | buildings | Stone Wall Tower | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_defense_wall_abb` | buildings | Stone Wall | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_defense_wall_gate_abb` | buildings | Stone Wall Gate | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_econ_food_control_abb` | buildings | Mill | on_built | recheck berry: adds 100 food to the berry bushes near it when built | [abbasid.scar:24](../../../../../gamemod/aoe4ai2/assets/scar/civs/abbasid.scar#L24) |
| `building_econ_market_control_abb` | buildings | Market | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_econ_mining_camp_control_abb` | buildings | Mining Camp | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_econ_wood_control_abb` | buildings | Lumber Camp | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_house_control_abb` | buildings | House | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_house_of_wisdom_control_abb` | buildings | House of Wisdom | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_resource_farm_control_abb` | buildings | Farm | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_tech_unit_infantry_control_abb` | buildings | Blacksmith | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_tech_university_control_abb` | buildings | Madrasa | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_town_center_abb` | buildings | Town Center | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_town_center_capital_abb` | buildings | Capital Town Center | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_unit_cavalry_control_abb` | buildings | Stable | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_unit_infantry_control_abb` | buildings | Barracks | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_unit_naval_abb` | buildings | Dock | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_unit_ranged_control_abb` | buildings | Archery Range | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_unit_religious_control_abb` | buildings | Mosque | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_unit_siege_control_abb` | buildings | Siege Workshop | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `golden_age_level_abb` | state-model key | LocalPlayer.Float | player_keys | read every tick | [abbasid.scar:21](../../../../../gamemod/aoe4ai2/assets/scar/civs/abbasid.scar#L21) |
| `upgrade_add_culture_wing` | technologies | Culture Wing | core | stats only; hp read every tick | [recorder.scar:629](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L629) |
| `upgrade_add_economy_wing` | technologies | Economic Wing | core | stats only; hp read every tick | [recorder.scar:629](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L629) |
| `upgrade_add_military_wing` | technologies | Military Wing | core | stats only; hp read every tick | [recorder.scar:629](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L629) |
| `upgrade_add_trade_wing` | technologies | Trade Wing | core | stats only; hp read every tick | [recorder.scar:629](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L629) |
| `upgrade_camel_archer_comp_bow_abb` | technologies | Phalanx | core | stats only, none recorded | - |
| `upgrade_camel_armor_abb` | technologies | Camel Rider Barding | core | stats only, none recorded | - |
| `upgrade_camel_speed_boost_abb` | technologies | Camel Handling | core | stats only, none recorded | - |
| `upgrade_cul_cheaper_research_abb` | technologies | Preservation of Knowledge | core | stats only, none recorded | - |
| `upgrade_cul_medical_centers_abb` | technologies | Medical Centers | core | stats only, none recorded | - |
| `upgrade_cul_public_libraries_abb` | technologies | Public Libraries | core | stats only; hp read every tick | [recorder.scar:629](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L629) |
| `upgrade_econ_agriculture_abb` | technologies | Agriculture | core | stats only, none recorded | - |
| `upgrade_econ_fertile_crescent_abb` | technologies | Fertile Crescent | core | stats only, none recorded | - |
| `upgrade_econ_improved_carry_capacity_abb` | technologies | Fresh Foodstuffs | core | stats only, none recorded | - |
| `upgrade_mameluke_damage_abb` | technologies | Composite Bows | core | stats only, none recorded | - |
| `upgrade_mil_camel_archers_improved_weapon_abb` | technologies | Boot Camp | core | stats only; hp read every tick | [recorder.scar:629](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L629) |
| `upgrade_mil_camel_support_abb` | technologies | Camel Support | core | stats only, none recorded | - |
| `upgrade_mil_mameluke_shields_abb` | technologies | Camel Rider Shields | core | stats only, none recorded | - |
| `upgrade_naval_teak_masts_abb` | technologies | Teak Masts | core | stats only; hp read every tick | [recorder.scar:629](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L629) |
| `upgrade_scout_los_increase_abb` | technologies | Spyglass | core | stats only, none recorded | - |
| `upgrade_trade_gold_income_abb` | technologies | Spice Roads | core | stats only, none recorded | - |
| `upgrade_trade_trader_armor_abb` | technologies | Armored Caravans | core | stats only, none recorded | - |
| `upgrade_unit_religious_tithe_barn_4_abb` | technologies | Tithe Barns | none_needed | Tithe Barns: a technology, not a unit upgrade | [abbasid.scar:44](../../../../../gamemod/aoe4ai2/assets/scar/civs/abbasid.scar#L44) |
| `unit_archer_2_abb` | units | Archer | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_archer_3_abb` | units | Veteran Archer | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_archer_4_abb` | units | Elite Archer | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_bombard_4_abb` | units | Bombard | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_camel_archer_2_abb` | units | Camel Archer | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_camel_archer_3_abb` | units | Veteran Camel Archer | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_camel_archer_4_abb` | units | Elite Camel Archer | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_camel_rider_3_abb` | units | Camel Rider | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_camel_rider_4_abb` | units | Elite Camel Rider | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_cannon_4_abb` | units | Cannon | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_crossbowman_3_abb` | units | Crossbowman | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_crossbowman_4_abb` | units | Elite Crossbowman | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_culverin_4_abb` | units | Culverin | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_handcannon_4_abb` | units | Handcannoneer | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_horseman_2_abb` | units | Horseman | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_horseman_3_abb` | units | Veteran Horseman | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_horseman_4_abb` | units | Elite Horseman | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_king_1_abb` | units | King | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_knight_3_abb` | units | Lancer | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_knight_4_abb` | units | Elite Lancer | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_manatarms_3_abb` | units | Ghulam | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_manatarms_3_generic_abb` | units | Man-at-Arms | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_manatarms_4_abb` | units | Elite Ghulam | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_mangonel_3_abb` | units | Mangonel | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_monk_3_abb` | units | Imam | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_naval_combat_ship_2_abb` | units | Baghlah | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_naval_combat_warship_4_abb` | units | Xebec | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_naval_dhow_2_abb` | units | Dhow | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_naval_fireship_3_abb` | units | Explosive Dhow | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_naval_fishing_boat_2_abb` | units | Fishing Boat | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_naval_scout_2_abb` | units | Scout Ship | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_naval_trade_ship_3_abb` | units | Trade Ship | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_naval_transport_ship_2_abb` | units | Transport Ship | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_ribauldequin_4_abb` | units | Ribauldequin | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_scout_1_abb` | units | Scout | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_spearman_1_abb` | units | Spearman | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_spearman_2_abb` | units | Hardened Spearman | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_spearman_3_abb` | units | Veteran Spearman | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_spearman_4_abb` | units | Elite Spearman | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_springald_3_abb` | units | Springald | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_trade_cart_abb` | units | Trade Caravan | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_trebuchet_4_cw_abb` | units | Counterweight Trebuchet | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_trebuchet_4_tr_abb` | units | Traction Trebuchet | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_villager_1_abb` | units | Villager | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_workshop_ram_3_abb` | units | Battering Ram | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `upgrade_unit_archer_3` | upgrades |  | veterancy | re-reads its owner's blueprints | [abbasid.scar:28](../../../../../gamemod/aoe4ai2/assets/scar/civs/abbasid.scar#L28) |
| `upgrade_unit_archer_4` | upgrades |  | veterancy | re-reads its owner's blueprints | [abbasid.scar:29](../../../../../gamemod/aoe4ai2/assets/scar/civs/abbasid.scar#L29) |
| `upgrade_unit_camel_archer_3_abb` | upgrades |  | veterancy | re-reads its owner's blueprints | [abbasid.scar:30](../../../../../gamemod/aoe4ai2/assets/scar/civs/abbasid.scar#L30) |
| `upgrade_unit_camel_archer_4_abb` | upgrades |  | veterancy | re-reads its owner's blueprints | [abbasid.scar:31](../../../../../gamemod/aoe4ai2/assets/scar/civs/abbasid.scar#L31) |
| `upgrade_unit_camel_rider_4_abb` | upgrades |  | veterancy | re-reads its owner's blueprints | [abbasid.scar:32](../../../../../gamemod/aoe4ai2/assets/scar/civs/abbasid.scar#L32) |
| `upgrade_unit_crossbowman_4` | upgrades |  | veterancy | re-reads its owner's blueprints | [abbasid.scar:33](../../../../../gamemod/aoe4ai2/assets/scar/civs/abbasid.scar#L33) |
| `upgrade_unit_horseman_3` | upgrades |  | veterancy | re-reads its owner's blueprints | [abbasid.scar:34](../../../../../gamemod/aoe4ai2/assets/scar/civs/abbasid.scar#L34) |
| `upgrade_unit_horseman_4` | upgrades |  | veterancy | re-reads its owner's blueprints | [abbasid.scar:35](../../../../../gamemod/aoe4ai2/assets/scar/civs/abbasid.scar#L35) |
| `upgrade_unit_knight_4` | upgrades |  | veterancy | re-reads its owner's blueprints | [abbasid.scar:36](../../../../../gamemod/aoe4ai2/assets/scar/civs/abbasid.scar#L36) |
| `upgrade_unit_manatarms_4_abb` | upgrades |  | veterancy | re-reads its owner's blueprints | [abbasid.scar:37](../../../../../gamemod/aoe4ai2/assets/scar/civs/abbasid.scar#L37) |
| `upgrade_unit_spearman_2` | upgrades |  | veterancy | re-reads its owner's blueprints | [abbasid.scar:38](../../../../../gamemod/aoe4ai2/assets/scar/civs/abbasid.scar#L38) |
| `upgrade_unit_spearman_3` | upgrades |  | veterancy | re-reads its owner's blueprints | [abbasid.scar:39](../../../../../gamemod/aoe4ai2/assets/scar/civs/abbasid.scar#L39) |
| `upgrade_unit_spearman_4` | upgrades |  | veterancy | re-reads its owner's blueprints | [abbasid.scar:40](../../../../../gamemod/aoe4ai2/assets/scar/civs/abbasid.scar#L40) |
