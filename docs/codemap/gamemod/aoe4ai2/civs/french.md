# French (`french`)

Written by the [civ audit](../../../scripts/civ-audit.md) from [`french.scar`](../../../../../gamemod/aoe4ai2/assets/scar/civs/french.scar) and base data; rerun it rather than editing this page. Slots: [civ_plugins.md](../civ_plugins.md).

Every blueprint base data gives this race and fewer than half the races, and every state-model key of it, mapped to what handles it in the mod: UNACCOUNTED 10, core 111, trait 2, veterancy 11. `core` is the recorder's own rule for the category; the rules are in [civ-audit.md](../../../scripts/civ-audit.md).

| Blueprint or key | Category | Name | Handled by | How | Code |
|---|---|---|---|---|---|
| `general_heal_self` | abilities | Fortitude | UNACCOUNTED | base data effects: attackSpeed, unknown | - |
| `building_landmark_age1_casernes_centrales_fre` | buildings | School of Cavalry | UNACCOUNTED | base data effects: none | - |
| `building_landmark_age1_chamber_of_commerce_fre` | buildings | Chamber of Commerce | UNACCOUNTED | base data effects: none | - |
| `building_landmark_age2_guild_hall_fre` | buildings | Guild Hall | UNACCOUNTED | base data effects: none | - |
| `building_landmark_age2_la_chateau_rouge_fre` | buildings | Red Palace | UNACCOUNTED | base data effects: none | - |
| `building_landmark_age3_ecole_de_poudre_a_canon_fre` | buildings | College of Artillery | UNACCOUNTED | base data effects: none | - |
| `building_landmark_age3_le_grande_university_fre` | buildings | Royal Institute | UNACCOUNTED | base data effects: none | - |
| `building_wonder_age4_la_grande_cathedral_fre` | buildings | Notre Dame | UNACCOUNTED | base data effects: none | - |
| `upgrade_enlistment_incentives_fre` | technologies | Enlistment Incentives | UNACCOUNTED | base data effects: unknown | - |
| `upgrade_landmark_enlistment_incentives_fre` | technologies | Enlistment Incentives | UNACCOUNTED | base data effects: unknown | - |
| `cannon_swap_fre` | abilities | Artillery Shot | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| `deploy_pavise_fre` | abilities | Deploy Pavise | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| `general_aura_combat` | abilities | Conqueror | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| `keep_influence_fre` | abilities | Royal Institute Influence | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| `lancer_charge_bonus_damage` | abilities | Royal Knight Charge Damage | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| `lancer_charge_bonus_fre` | abilities | lancer_charge_bonus_fre | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| `lancer_charge_melee_boost_fre` | abilities | Melee Boost | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| `leader_attack_speed_activated_lowcd` | abilities | Attack Speed | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| `leader_decay_armor_activated_lowcd` | abilities | Armor | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| `leader_healing_activated` | abilities | Healing | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| `leader_move_speed_activated_lowcd` | abilities | Movement | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| `leader_reduce_armor_activated_lowcd` | abilities | Sunder | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| `market_passive_gold_generation_fre` | abilities | Merchant Guilds | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| `town_center_production_age1_fre` | abilities | Dark Age Town Center Production Speed | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| `town_center_production_age2_fre` | abilities | Feudal Age Town Center Production Speed | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| `town_center_production_age3_fre` | abilities | Castle Age Town Center Production Speed | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| `trade_resource_modifiers_fre` | abilities | trade_resource_modifiers_fre | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| `villager_faster_with_resources_fre` | abilities | villager_faster_with_resources_fre | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| `building_defense_keep_fre` | buildings | Keep | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_defense_outpost_fre` | buildings | Outpost | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_defense_palisade_fre` | buildings | Palisade | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_defense_palisade_gate_fre` | buildings | Palisade Gate | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_defense_tower_fre` | buildings | Stone Wall Tower | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_defense_wall_fre` | buildings | Stone Wall | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_defense_wall_gate_fre` | buildings | Stone Wall Gate | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_econ_food_control_fre` | buildings | Mill | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_econ_market_control_fre` | buildings | Market | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_econ_mining_camp_control_fre` | buildings | Mining Camp | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_econ_wood_control_fre` | buildings | Lumber Camp | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_house_control_fre` | buildings | House | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_resource_farm_fre` | buildings | Farm | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_tech_unit_infantry_control_fre` | buildings | Blacksmith | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_tech_university_control_fre` | buildings | University | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_town_center_capital_fre` | buildings | Capital Town Center | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_town_center_fre` | buildings | Town Center | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_unit_cavalry_control_fre` | buildings | Stable | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_unit_infantry_control_fre` | buildings | Barracks | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_unit_naval_fre` | buildings | Dock | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_unit_ranged_control_fre` | buildings | Archery Range | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_unit_religious_control_fre` | buildings | Monastery | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_unit_siege_control_fre` | buildings | Siege Workshop | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `guild_hall_resource_bank_fre` | state-model key | FrenchGuildHallEntity.Float | trait `guild_hall` | read every tick | [french.scar:22](../../../../../gamemod/aoe4ai2/assets/scar/civs/french.scar#L22) |
| `guild_hall_resource_type_fre` | state-model key | FrenchGuildHallEntity.Float | trait `guild_hall` | read every tick | [french.scar:22](../../../../../gamemod/aoe4ai2/assets/scar/civs/french.scar#L22) |
| `upgrade_cavalry_bloodline_fre` | technologies | Royal Bloodlines | core | stats only; hp read every tick | [recorder.scar:629](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L629) |
| `upgrade_cavalry_cantled_saddle_fre` | technologies | Cantled Saddles | core | stats only, none recorded | - |
| `upgrade_cavalry_chivalry_fre` | technologies | Chivalry | core | stats only, none recorded | - |
| `upgrade_landmark_cavalry_bloodline_fre` | technologies | Royal Bloodlines | core | stats only; hp read every tick | [recorder.scar:629](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L629) |
| `upgrade_landmark_cavalry_chivalry_fre` | technologies | Chivalry | core | stats only, none recorded | - |
| `upgrade_landmark_ranged_crossbow_stirrups_fre` | technologies | Crossbow Stirrups | core | stats only, none recorded | - |
| `upgrade_market_trickle_fre` | technologies | Merchant Guilds | core | stats only, none recorded | - |
| `upgrade_naval_long_guns_fre` | technologies | Long Guns | core | stats only, none recorded | - |
| `upgrade_ranged_crossbow_drills_fre` | technologies | Gambesons | core | stats only, none recorded | - |
| `upgrade_ranged_crossbow_stirrups_fre` | technologies | Crossbow Stirrups | core | stats only, none recorded | - |
| `unit_archer_2_fre` | units | Archer | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_archer_3_fre` | units | Veteran Archer | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_archer_4_fre` | units | Elite Archer | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_bombard_4_fre` | units | Bombard | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_boucicaut_cmp_fre` | units | Boucicaut | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_cannon_4_form_fre` | units | Cannon | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_cannon_4_royal_fre` | units | Royal Cannon | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_cannon_rouen_fre` | units | Proto-Cannon | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_caron_de_bosdegas_cmp_fre` | units | Caron de Bosdegas | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_charles_d_albret_cmp_fre` | units | Charles d'Albret | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_crossbowman_3_fre` | units | Arbalétrier | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_crossbowman_4_fre` | units | Elite Arbalétrier | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_culverin_4_fre` | units | Culverin | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_culverin_4_royal_fre` | units | Royal Culverin | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_duke_william_cmp_frc` | units | Duke William | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_edward_iii_cmp_fre` | units | Edward III Duke of Bar | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_geoffroy_du_blois_cmp_fre` | units | Geoffroy du Bois | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_guy_de_rochefort_cmp_fre` | units | Guy de Rochefort | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_handcannon_4_fre` | units | Handcannoneer | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_horseman_2_fre` | units | Horseman | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_horseman_3_fre` | units | Veteran Horseman | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_horseman_4_fre` | units | Elite Horseman | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_jean_de_beaumanoir_cmp_fre` | units | Jean de Beaumanoir | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_joan_of_arc_cmp_fre` | units | Jeanne d'Arc | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_john_i_cmp_fre` | units | John I Duke of Alencon | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_king_1_fre` | units | King | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_king_louis_cmp_fre` | units | King Louis | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_knight_2_fre` | units | Royal Knight | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_knight_3_fre` | units | Veteran Royal Knight | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_knight_4_fre` | units | Elite Royal Knight | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_manatarms_3_fre` | units | Man-at-Arms | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_manatarms_4_fre` | units | Elite Man-at-Arms | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_mangonel_3_fre` | units | Mangonel | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_monk_3_fre` | units | Monk | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_naval_combat_ship_2_fre` | units | War Cog | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_naval_combat_warship_4_fre` | units | Carrack | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_naval_fireship_3_fre` | units | Demolition Ship | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_naval_fishing_boat_2_fre` | units | Fishing Boat | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_naval_galleass_4_fre` | units | Galleass | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_naval_scout_2_fre` | units | Scout Ship | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_naval_trade_ship_3_fre` | units | Trade Ship | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_naval_transport_ship_2_fre` | units | Transport Ship | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_naval_wargalley_med_3_fre` | units | Galley | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_olivier_arrel_cmp_fre` | units | Olivier Arrel | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_ribauldequin_4_form_fre` | units | Ribauldequin | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_ribauldequin_4_royal_fre` | units | Royal Ribauldequin | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_scout_1_fre` | units | Scout | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_shield_villager_cmp_fre` | units | Militia | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_siege_tower_3_fre` | units | Siege Tower | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_spearman_1_fre` | units | Spearman | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_spearman_2_fre` | units | Hardened Spearman | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_spearman_3_fre` | units | Veteran Spearman | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_spearman_4_fre` | units | Elite Spearman | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_springald_3_fre` | units | Springald | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_trade_cart_fre` | units | Trader | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_trebuchet_4_cw_fre` | units | Counterweight Trebuchet | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_trebuchet_4_tr_fre` | units | Traction Trebuchet | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_villager_1_fre` | units | Villager | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_workshop_ram_3_fre` | units | Battering Ram | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_yves_charruel_cmp_fre` | units | Yves Charruel | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `upgrade_unit_archer_3` | upgrades |  | veterancy | re-reads its owner's blueprints | [french.scar:26](../../../../../gamemod/aoe4ai2/assets/scar/civs/french.scar#L26) |
| `upgrade_unit_archer_4` | upgrades |  | veterancy | re-reads its owner's blueprints | [french.scar:27](../../../../../gamemod/aoe4ai2/assets/scar/civs/french.scar#L27) |
| `upgrade_unit_crossbowman_4_fre` | upgrades |  | veterancy | re-reads its owner's blueprints | [french.scar:28](../../../../../gamemod/aoe4ai2/assets/scar/civs/french.scar#L28) |
| `upgrade_unit_horseman_3` | upgrades |  | veterancy | re-reads its owner's blueprints | [french.scar:29](../../../../../gamemod/aoe4ai2/assets/scar/civs/french.scar#L29) |
| `upgrade_unit_horseman_4` | upgrades |  | veterancy | re-reads its owner's blueprints | [french.scar:30](../../../../../gamemod/aoe4ai2/assets/scar/civs/french.scar#L30) |
| `upgrade_unit_knight_3_fre` | upgrades |  | veterancy | re-reads its owner's blueprints | [french.scar:31](../../../../../gamemod/aoe4ai2/assets/scar/civs/french.scar#L31) |
| `upgrade_unit_knight_4_fre` | upgrades |  | veterancy | re-reads its owner's blueprints | [french.scar:32](../../../../../gamemod/aoe4ai2/assets/scar/civs/french.scar#L32) |
| `upgrade_unit_manatarms_4` | upgrades |  | veterancy | re-reads its owner's blueprints | [french.scar:33](../../../../../gamemod/aoe4ai2/assets/scar/civs/french.scar#L33) |
| `upgrade_unit_spearman_2` | upgrades |  | veterancy | re-reads its owner's blueprints | [french.scar:34](../../../../../gamemod/aoe4ai2/assets/scar/civs/french.scar#L34) |
| `upgrade_unit_spearman_3` | upgrades |  | veterancy | re-reads its owner's blueprints | [french.scar:35](../../../../../gamemod/aoe4ai2/assets/scar/civs/french.scar#L35) |
| `upgrade_unit_spearman_4` | upgrades |  | veterancy | re-reads its owner's blueprints | [french.scar:36](../../../../../gamemod/aoe4ai2/assets/scar/civs/french.scar#L36) |
