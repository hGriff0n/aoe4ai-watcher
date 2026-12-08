# Sultanate (`sultanate`)

Written by the [civ audit](../../../scripts/civ-audit.md) from [`sultanate.scar`](../../../../../gamemod/aoe4ai2/assets/scar/civs/sultanate.scar) and base data; rerun it rather than editing this page. Slots: [civ_plugins.md](../civ_plugins.md).

Every blueprint base data gives this race and fewer than half the races, and every state-model key of it, mapped to what handles it in the mod: UNACCOUNTED 17, core 135, none_needed 5, on_built 1, player_keys 4, veterancy 10. `core` is the recorder's own rule for the category; the rules are in [civ-audit.md](../../../scripts/civ-audit.md).

| Blueprint or key | Category | Name | Handled by | How | Code |
|---|---|---|---|---|---|
| `building_landmark_age1_qutub_minar_control_sul` | buildings | Tower of Victory | UNACCOUNTED | base data effects: none | - |
| `building_landmark_age1_quwwat_ul_islam_control_sul` | buildings | Dome of the Faith | UNACCOUNTED | base data effects: none | - |
| `building_landmark_age2_khiji_mosque_control_sul` | buildings | House of Learning | UNACCOUNTED | base data effects: none | - |
| `building_landmark_age2_siri_fort_control_sul` | buildings | Compound of the Defender | UNACCOUNTED | base data effects: none | - |
| `building_landmark_age3_bijay_mandal_palace_control_sul` | buildings | Palace of the Sultan | UNACCOUNTED | base data effects: none | - |
| `building_landmark_age3_madrasa_e_firoz_sul` | buildings | Hisar Academy | UNACCOUNTED | base data effects: none | - |
| `building_wonder_age4_agra_fort_control_sul` | buildings | Great Palace of Agra | UNACCOUNTED | base data effects: none | - |
| `upgrade_age2_keep_town_center_sul` | technologies | Village Fortresses | UNACCOUNTED | base data effects: unknown | - |
| `upgrade_econ_resource_gold_harvest_rate_3_sul` | technologies | Shaft Mining | UNACCOUNTED | base data effects: none | - |
| `upgrade_econ_resource_wood_fell_rate_1_sul` | technologies | Forestry | UNACCOUNTED | base data effects: unknown | - |
| `upgrade_landmark_mahouts_sul` | technologies | Mahouts | UNACCOUNTED | base data effects: none | - |
| `upgrade_landmark_paiks_sul` | technologies | Paiks | UNACCOUNTED | base data effects: none | - |
| `upgrade_naval_patchwork_repairs_sul` | technologies | Salvaged Materials | UNACCOUNTED | base data effects: none | - |
| `upgrade_ranged_archer_silkstring_sul` | technologies | Silk Bowstrings | UNACCOUNTED | base data effects: none | - |
| `upgrade_ranged_leadshot_sul` | technologies | Serpentine Powder | UNACCOUNTED | base data effects: none | - |
| `upgrade_siege_engineers_sul` | technologies | Siege Engineering | UNACCOUNTED | base data effects: unknown | - |
| `upgrade_tech_university_murder_holes_4_sul` | technologies | Boiling Oil | UNACCOUNTED | base data effects: unknown | - |
| `bijay_mandal_palace_timer_sul` | abilities | bijay_mandal_palace_timer_sul | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| `cant_pickup_relic_sul` | abilities | (translation not found) (undefined) | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| `improved_swords_sul` | abilities | improved_swords_sul | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| `infantry_block_stone_wall_construction_sul` | abilities | infantry_block_stone_wall_construction_sul | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| `infantry_forced_march_sul` | abilities | Forced March | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| `mosque_heal_radius_sul` | abilities | Healing Aura | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| `scholar_mapping_sul` | abilities | Mapping | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| `siri_fort_construction_cost_reduction_sul` | abilities | siri_fort_construction_cost_reduction_sul | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| `tower_of_victory_aura_sul` | abilities | Tower of Victory Aura | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| `war_elephant_speed_aura_sul` | abilities | War Elephant Caravan | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| `building_defense_keep_control_sul` | buildings | Keep | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_defense_outpost_control_sul` | buildings | Outpost | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_defense_palisade_gate_sul` | buildings | Palisade Gate | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_defense_palisade_sul` | buildings | Palisade | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_defense_tower_sul` | buildings | Stone Wall Tower | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_defense_wall_gate_sul` | buildings | Stone Wall Gate | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_defense_wall_sul` | buildings | Stone Wall | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_econ_food_control_sul` | buildings | Mill | on_built | recheck berry: adds 100 food to the berry bushes near it when built | [sultanate.scar:29](../../../../../gamemod/aoe4ai2/assets/scar/civs/sultanate.scar#L29) |
| `building_econ_market_control_sul` | buildings | Market | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_econ_mining_camp_control_sul` | buildings | Mining Camp | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_econ_wood_control_sul` | buildings | Lumber Camp | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_house_control_sul` | buildings | House | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_resource_farm_control_sul` | buildings | Farm | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_tech_unit_infantry_control_sul` | buildings | Blacksmith | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_tech_university_control_sul` | buildings | Madrasa | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_town_center_capital_sul` | buildings | Capital Town Center | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_town_center_sul` | buildings | Town Center | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_unit_cavalry_control_sul` | buildings | Stable | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_unit_infantry_control_sul` | buildings | Barracks | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_unit_naval_sul` | buildings | Dock | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_unit_ranged_control_sul` | buildings | Archery Range | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_unit_religious_control_sul` | buildings | Mosque | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_unit_siege_control_sul` | buildings | Siege Workshop | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `buildings_researching_sul` | state-model key | LocalPlayer.Int | player_keys | read every tick | [sultanate.scar:24](../../../../../gamemod/aoe4ai2/assets/scar/civs/sultanate.scar#L24) |
| `khilji_mosque_tier_2_sul` | state-model key | Bool training/sultanatetrainingconditions.scar:182 | player_keys | read every tick | [sultanate.scar:25](../../../../../gamemod/aoe4ai2/assets/scar/civs/sultanate.scar#L25) |
| `scholar_availability_level_sul` | state-model key | LocalPlayer.Int | player_keys | read every tick | [sultanate.scar:23](../../../../../gamemod/aoe4ai2/assets/scar/civs/sultanate.scar#L23) |
| `scholar_count_sul` | state-model key | LocalPlayer.Int | player_keys | read every tick | [sultanate.scar:22](../../../../../gamemod/aoe4ai2/assets/scar/civs/sultanate.scar#L22) |
| `upgrade_age2_scholar_military_production_sul` | technologies | Efficient Production | core | stats only, none recorded | - |
| `upgrade_age3_war_elephant_elite_sul` | technologies | Armored Beasts | core | stats only; hp read every tick | [recorder.scar:629](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L629) |
| `upgrade_econ_drift_nets_sul` | technologies | Drift Nets | core | stats only, none recorded | - |
| `upgrade_econ_extended_lines_sul` | technologies | Extended Lines | core | stats only, none recorded | - |
| `upgrade_econ_resource_food_harvest_rate_2_sul` | technologies | Horticulture | core | stats only, none recorded | - |
| `upgrade_econ_resource_food_harvest_rate_3_sul` | technologies | Fertilization | core | stats only, none recorded | - |
| `upgrade_econ_resource_food_harvest_rate_4_sul` | technologies | Precision Cross-Breeding | core | stats only, none recorded | - |
| `upgrade_econ_resource_gold_harvest_rate_2_sul` | technologies | Specialized Pick | core | stats only, none recorded | - |
| `upgrade_econ_resource_gold_harvest_rate_4_sul` | technologies | Cupellation | core | stats only, none recorded | - |
| `upgrade_econ_resource_wood_harvest_rate_2_sul` | technologies | Double Broadax | core | stats only, none recorded | - |
| `upgrade_econ_resource_wood_harvest_rate_3_sul` | technologies | Lumber Preservation | core | stats only, none recorded | - |
| `upgrade_econ_resource_wood_harvest_rate_4_sul` | technologies | Crosscut Saw | core | stats only, none recorded | - |
| `upgrade_econ_villager_hunting_gear_1_sul` | technologies | Survival Techniques | core | stats only, none recorded | - |
| `upgrade_improved_swords_sul` | technologies | Honed Blades | core | stats only, none recorded | - |
| `upgrade_landmark_force_march_sul` | technologies | Forced March | core | stats only, none recorded | - |
| `upgrade_landmark_hearty_rations_sul` | technologies | Hearty Rations | core | stats only, none recorded | - |
| `upgrade_landmark_house_popcap_sul` | technologies | Reinforced Foundations | core | stats only; hp read every tick | [recorder.scar:629](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L629) |
| `upgrade_landmark_keep_defense_compond_sul` | technologies | Slow-Burning Defenses | core | stats only, none recorded | - |
| `upgrade_landmark_keep_defense_sul` | technologies | Slow-Burning Defenses | core | stats only, none recorded | - |
| `upgrade_landmark_mosque_heal_sul` | technologies | Tranquil Venue | core | stats only, none recorded | - |
| `upgrade_landmark_scholar_sight_range_sul` | technologies | All-Seeing Eye | core | stats only, none recorded | - |
| `upgrade_landmark_scholar_speed_sul` | technologies | Swiftness | core | stats only, none recorded | - |
| `upgrade_landmark_siege_elephant_sul` | technologies | Howdahs | core | stats only; hp read every tick | [recorder.scar:629](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L629) |
| `upgrade_manatarms_elite_army_tactics_sul` | technologies | Elite Army Tactics | core | stats only; hp read every tick | [recorder.scar:629](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L629) |
| `upgrade_melee_armor_i_sul` | technologies | Fitted Leatherwork | core | stats only, none recorded | - |
| `upgrade_melee_armor_ii_sul` | technologies | Insulated Helm | core | stats only, none recorded | - |
| `upgrade_melee_armor_iii_sul` | technologies | Master Smiths | core | stats only, none recorded | - |
| `upgrade_melee_damage_i_sul` | technologies | Bloomery | core | stats only, none recorded | - |
| `upgrade_melee_damage_ii_sul` | technologies | Decarbonization | core | stats only, none recorded | - |
| `upgrade_melee_damage_iii_sul` | technologies | Damascus Steel | core | stats only, none recorded | - |
| `upgrade_naval_armored_hull_sul` | technologies | Armored Hull | core | stats only; hp read every tick | [recorder.scar:629](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L629) |
| `upgrade_naval_explosives_sul` | technologies | Explosives | core | stats only, none recorded | - |
| `upgrade_naval_extra_hammocks_sul` | technologies | Extra Hammocks | core | stats only, none recorded | - |
| `upgrade_naval_heated_shot_sul` | technologies | Heated Shot | core | stats only, none recorded | - |
| `upgrade_naval_incendiaries_sul` | technologies | Incendiaries | core | stats only, none recorded | - |
| `upgrade_naval_shipwrights_sul` | technologies | Shipwrights | core | stats only; hp read every tick | [recorder.scar:629](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L629) |
| `upgrade_naval_springald_ship_upgrade_1_sul` | technologies | Springald Crews | core | stats only, none recorded | - |
| `upgrade_naval_swivel_cannon_sul` | technologies | Swivel Cannon | core | stats only, none recorded | - |
| `upgrade_ram_scaling_sul` | technologies | Lightweight Beams | core | stats only, none recorded | - |
| `upgrade_ranged_armor_i_sul` | technologies | Iron Undermesh | core | stats only, none recorded | - |
| `upgrade_ranged_armor_ii_sul` | technologies | Wedge Rivets | core | stats only, none recorded | - |
| `upgrade_ranged_armor_iii_sul` | technologies | Angled Surfaces | core | stats only, none recorded | - |
| `upgrade_ranged_damage_i_sul` | technologies | Steeled Arrow | core | stats only, none recorded | - |
| `upgrade_ranged_damage_ii_sul` | technologies | Balanced Projectiles | core | stats only, none recorded | - |
| `upgrade_ranged_damage_iii_sul` | technologies | Platecutter Point | core | stats only, none recorded | - |
| `upgrade_ranged_incendiary_sul` | technologies | Incendiary Arrows | core | stats only, none recorded | - |
| `upgrade_scout_forester_sul` | technologies | Professional Scouts | core | stats only, none recorded | - |
| `upgrade_scout_los_increase_sul` | technologies | Spyglass | core | stats only, none recorded | - |
| `upgrade_siege_adjustable_crossbar_sul` | technologies | Adjustable Crossbars | core | stats only, none recorded | - |
| `upgrade_siege_chemistry_sul` | technologies | Chemistry | core | stats only, none recorded | - |
| `upgrade_siege_mathematics_sul` | technologies | Geometry | core | stats only, none recorded | - |
| `upgrade_siege_roller_trigger_sul` | technologies | Roller Shutter Triggers | core | stats only, none recorded | - |
| `upgrade_siege_weapon_speed_sul` | technologies | Greased Axles | core | stats only, none recorded | - |
| `upgrade_siege_works_sul` | technologies | Siege Works | core | stats only; hp read every tick | [recorder.scar:629](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L629) |
| `upgrade_tech_military_academy_sul` | technologies | Military Academy | core | stats only, none recorded | - |
| `upgrade_tech_university_architecture_4_sul` | technologies | Court Architects | core | stats only; hp read every tick | [recorder.scar:629](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L629) |
| `upgrade_tech_university_architecture_compound_sul` | technologies | Court Architects | core | stats only; hp read every tick | [recorder.scar:629](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L629) |
| `upgrade_tech_university_biology_sul` | technologies | Biology | core | stats only; hp read every tick | [recorder.scar:629](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L629) |
| `upgrade_unit_religious_herbal_medicine_4_sul` | technologies | Herbal Medicine | none_needed | Herbal Medicine: a technology, not a unit upgrade | [sultanate.scar:46](../../../../../gamemod/aoe4ai2/assets/scar/civs/sultanate.scar#L46) |
| `upgrade_unit_religious_piety_4_sul` | technologies | Piety | none_needed | Piety: a technology, not a unit upgrade | [sultanate.scar:47](../../../../../gamemod/aoe4ai2/assets/scar/civs/sultanate.scar#L47) |
| `upgrade_unit_religious_sanctity_4_sul` | technologies | Sanctity | none_needed | Sanctity: a technology, not a unit upgrade | [sultanate.scar:48](../../../../../gamemod/aoe4ai2/assets/scar/civs/sultanate.scar#L48) |
| `upgrade_unit_religious_tithe_barn_4_sul` | technologies | Tithe Barns | none_needed | Tithe Barns: a technology, not a unit upgrade | [sultanate.scar:49](../../../../../gamemod/aoe4ai2/assets/scar/civs/sultanate.scar#L49) |
| `upgrade_unit_religious_zealous_4_sul` | technologies | Zeal | none_needed | Zeal: a technology, not a unit upgrade | [sultanate.scar:50](../../../../../gamemod/aoe4ai2/assets/scar/civs/sultanate.scar#L50) |
| `upgrade_unit_town_center_wheelbarrow_1_sul` | technologies | Wheelbarrow | core | stats only, none recorded | - |
| `upgrade_villager_health_sul` | technologies | Textiles | core | stats only; hp read every tick | [recorder.scar:629](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L629) |
| `unit_archer_2_sul` | units | Archer | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_archer_3_sul` | units | Veteran Archer | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_archer_4_sul` | units | Elite Archer | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_bombard_4_sul` | units | Bombard | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_cannon_4_sul` | units | Cannon | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_crossbowman_3_sul` | units | Crossbowman | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_crossbowman_4_sul` | units | Elite Crossbowman | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_culverin_4_sul` | units | Culverin | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_handcannon_4_sul` | units | Handcannoneer | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_horseman_2_sul` | units | Ghazi Raider | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_horseman_3_sul` | units | Veteran Ghazi Raider | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_horseman_4_sul` | units | Elite Ghazi Raider | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_king_1_sul` | units | King | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_knight_3_sul` | units | Lancer | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_knight_4_sul` | units | Elite Lancer | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_manatarms_3_sul` | units | Man-at-Arms | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_manatarms_4_sul` | units | Elite Man-at-Arms | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_mangonel_3_sul` | units | Mangonel | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_monk_2_sul` | units | Scholar | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_naval_combat_ship_2_sul` | units | Baghlah | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_naval_combat_warship_4_sul` | units | Xebec | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_naval_dhow_2_sul` | units | Dhow | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_naval_fireship_3_sul` | units | Explosive Dhow | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_naval_fishing_boat_2_sul` | units | Fishing Boat | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_naval_scout_2_sul` | units | Scout Ship | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_naval_trade_ship_3_sul` | units | Trade Ship | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_naval_transport_ship_2_sul` | units | Transport Ship | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_ribauldequin_4_sul` | units | Ribauldequin | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_scout_1_sul` | units | Scout | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_siege_tower_3_sul` | units | Siege Tower | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_spearman_1_sul` | units | Spearman | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_spearman_2_sul` | units | Hardened Spearman | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_spearman_3_sul` | units | Veteran Spearman | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_spearman_4_sul` | units | Elite Spearman | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_springald_3_sul` | units | Springald | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_trade_cart_sul` | units | Trader | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_trebuchet_4_cw_sul` | units | Counterweight Trebuchet | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_trebuchet_4_tr_sul` | units | Traction Trebuchet | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_villager_1_sul` | units | Villager | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_war_elephant_3_sul` | units | War Elephant | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_war_elephant_tower2_4_sul` | units | Sultan's Elite Tower Elephant | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_war_elephant_tower_4_sul` | units | Tower Elephant | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_workshop_ram_3_sul` | units | Battering Ram | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `upgrade_unit_archer_3_sul` | upgrades |  | veterancy | re-reads its owner's blueprints | [sultanate.scar:33](../../../../../gamemod/aoe4ai2/assets/scar/civs/sultanate.scar#L33) |
| `upgrade_unit_archer_4_sul` | upgrades |  | veterancy | re-reads its owner's blueprints | [sultanate.scar:34](../../../../../gamemod/aoe4ai2/assets/scar/civs/sultanate.scar#L34) |
| `upgrade_unit_crossbowman_4_sul` | upgrades |  | veterancy | re-reads its owner's blueprints | [sultanate.scar:35](../../../../../gamemod/aoe4ai2/assets/scar/civs/sultanate.scar#L35) |
| `upgrade_unit_horseman_3_sul` | upgrades |  | veterancy | re-reads its owner's blueprints | [sultanate.scar:36](../../../../../gamemod/aoe4ai2/assets/scar/civs/sultanate.scar#L36) |
| `upgrade_unit_horseman_4_sul` | upgrades |  | veterancy | re-reads its owner's blueprints | [sultanate.scar:37](../../../../../gamemod/aoe4ai2/assets/scar/civs/sultanate.scar#L37) |
| `upgrade_unit_knight_4_sul` | upgrades |  | veterancy | re-reads its owner's blueprints | [sultanate.scar:38](../../../../../gamemod/aoe4ai2/assets/scar/civs/sultanate.scar#L38) |
| `upgrade_unit_manatarms_4_sul` | upgrades |  | veterancy | re-reads its owner's blueprints | [sultanate.scar:39](../../../../../gamemod/aoe4ai2/assets/scar/civs/sultanate.scar#L39) |
| `upgrade_unit_spearman_2_sul` | upgrades |  | veterancy | re-reads its owner's blueprints | [sultanate.scar:40](../../../../../gamemod/aoe4ai2/assets/scar/civs/sultanate.scar#L40) |
| `upgrade_unit_spearman_3_sul` | upgrades |  | veterancy | re-reads its owner's blueprints | [sultanate.scar:41](../../../../../gamemod/aoe4ai2/assets/scar/civs/sultanate.scar#L41) |
| `upgrade_unit_spearman_4_sul` | upgrades |  | veterancy | re-reads its owner's blueprints | [sultanate.scar:42](../../../../../gamemod/aoe4ai2/assets/scar/civs/sultanate.scar#L42) |
