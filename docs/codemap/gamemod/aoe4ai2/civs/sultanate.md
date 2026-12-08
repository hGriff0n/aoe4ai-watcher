# Sultanate (`sultanate`)

Written by the [civ audit](../../../scripts/civ-audit.md) from [`sultanate.scar`](../../../../../gamemod/aoe4ai2/assets/scar/civs/sultanate.scar) and base data; rerun it rather than editing this page. Slots: [civ_plugins.md](../civ_plugins.md).

## Player keys

| Key | Kind |
|---|---|
| `buildings_researching_sul` | int |
| `khilji_mosque_tier_2_sul` | bool |
| `scholar_availability_level_sul` | int |
| `scholar_count_sul` | int |

## Hooks

| Event | Blueprint | Hook | Why |
|---|---|---|---|
| on_built | `building_econ_food_control_sul` | recheck berry | adds 100 food to the berry bushes near it when built |

## Nothing to record (`none_needed`)

| Blueprint | Why |
|---|---|
| `upgrade_unit_religious_herbal_medicine_4_sul` | Herbal Medicine: a technology, not a unit upgrade |
| `upgrade_unit_religious_piety_4_sul` | Piety: a technology, not a unit upgrade |
| `upgrade_unit_religious_sanctity_4_sul` | Sanctity: a technology, not a unit upgrade |
| `upgrade_unit_religious_tithe_barn_4_sul` | Tithe Barns: a technology, not a unit upgrade |
| `upgrade_unit_religious_zealous_4_sul` | Zeal: a technology, not a unit upgrade |

## Veterancy

10 upgrades re-read their owner's blueprints: `upgrade_unit_archer_3_sul`, `upgrade_unit_archer_4_sul`, `upgrade_unit_crossbowman_4_sul`, `upgrade_unit_horseman_3_sul`, `upgrade_unit_horseman_4_sul`, `upgrade_unit_knight_4_sul`, `upgrade_unit_manatarms_4_sul`, `upgrade_unit_spearman_2_sul`, `upgrade_unit_spearman_3_sul`, `upgrade_unit_spearman_4_sul`.

## Ledger

Every blueprint base data gives this race and fewer than half the races, and what handles it: UNACCOUNTED 17, core 135, key ok 4, none_needed 5, on_built 1. `core` is the recorder's own rule for the category; the rules and verdicts are in [civ-audit.md](../../../scripts/civ-audit.md).

## Blueprints

| Verdict | Category | Blueprint | Name | Handled by | How | Code |
|---|---|---|---|---|---|---|
| UNACCOUNTED | buildings | `building_landmark_age1_qutub_minar_control_sul` | Tower of Victory | - | base data effects: none | - |
| UNACCOUNTED | buildings | `building_landmark_age1_quwwat_ul_islam_control_sul` | Dome of the Faith | - | base data effects: none | - |
| UNACCOUNTED | buildings | `building_landmark_age2_khiji_mosque_control_sul` | House of Learning | - | base data effects: none | - |
| UNACCOUNTED | buildings | `building_landmark_age2_siri_fort_control_sul` | Compound of the Defender | - | base data effects: none | - |
| UNACCOUNTED | buildings | `building_landmark_age3_bijay_mandal_palace_control_sul` | Palace of the Sultan | - | base data effects: none | - |
| UNACCOUNTED | buildings | `building_landmark_age3_madrasa_e_firoz_sul` | Hisar Academy | - | base data effects: none | - |
| UNACCOUNTED | buildings | `building_wonder_age4_agra_fort_control_sul` | Great Palace of Agra | - | base data effects: none | - |
| UNACCOUNTED | technologies | `upgrade_age2_keep_town_center_sul` | Village Fortresses | - | base data effects: unknown | - |
| UNACCOUNTED | technologies | `upgrade_econ_resource_gold_harvest_rate_3_sul` | Shaft Mining | - | base data effects: none | - |
| UNACCOUNTED | technologies | `upgrade_econ_resource_wood_fell_rate_1_sul` | Forestry | - | base data effects: unknown | - |
| UNACCOUNTED | technologies | `upgrade_landmark_mahouts_sul` | Mahouts | - | base data effects: none | - |
| UNACCOUNTED | technologies | `upgrade_landmark_paiks_sul` | Paiks | - | base data effects: none | - |
| UNACCOUNTED | technologies | `upgrade_naval_patchwork_repairs_sul` | Salvaged Materials | - | base data effects: none | - |
| UNACCOUNTED | technologies | `upgrade_ranged_archer_silkstring_sul` | Silk Bowstrings | - | base data effects: none | - |
| UNACCOUNTED | technologies | `upgrade_ranged_leadshot_sul` | Serpentine Powder | - | base data effects: none | - |
| UNACCOUNTED | technologies | `upgrade_siege_engineers_sul` | Siege Engineering | - | base data effects: unknown | - |
| UNACCOUNTED | technologies | `upgrade_tech_university_murder_holes_4_sul` | Boiling Oil | - | base data effects: unknown | - |
| ok | abilities | `bijay_mandal_palace_timer_sul` | bijay_mandal_palace_timer_sul | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `cant_pickup_relic_sul` | (translation not found) (undefined) | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `improved_swords_sul` | improved_swords_sul | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `infantry_block_stone_wall_construction_sul` | infantry_block_stone_wall_construction_sul | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `infantry_forced_march_sul` | Forced March | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `mosque_heal_radius_sul` | Healing Aura | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `scholar_mapping_sul` | Mapping | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `siri_fort_construction_cost_reduction_sul` | siri_fort_construction_cost_reduction_sul | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `tower_of_victory_aura_sul` | Tower of Victory Aura | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `war_elephant_speed_aura_sul` | War Elephant Caravan | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | buildings | `building_defense_keep_control_sul` | Keep | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_defense_outpost_control_sul` | Outpost | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_defense_palisade_gate_sul` | Palisade Gate | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_defense_palisade_sul` | Palisade | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_defense_tower_sul` | Stone Wall Tower | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_defense_wall_gate_sul` | Stone Wall Gate | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_defense_wall_sul` | Stone Wall | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_econ_food_control_sul` | Mill | on_built | hook: recheck berry | [sultanate.scar:29](../../../../../gamemod/aoe4ai2/assets/scar/civs/sultanate.scar#L29) |
| ok | buildings | `building_econ_market_control_sul` | Market | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_econ_mining_camp_control_sul` | Mining Camp | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_econ_wood_control_sul` | Lumber Camp | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_house_control_sul` | House | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_resource_farm_control_sul` | Farm | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_tech_unit_infantry_control_sul` | Blacksmith | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_tech_university_control_sul` | Madrasa | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_town_center_capital_sul` | Capital Town Center | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_town_center_sul` | Town Center | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_unit_cavalry_control_sul` | Stable | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_unit_infantry_control_sul` | Barracks | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_unit_naval_sul` | Dock | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_unit_ranged_control_sul` | Archery Range | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_unit_religious_control_sul` | Mosque | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_unit_siege_control_sul` | Siege Workshop | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | technologies | `upgrade_age2_scholar_military_production_sul` | Efficient Production | core | stats only, none recorded | - |
| ok | technologies | `upgrade_age3_war_elephant_elite_sul` | Armored Beasts | core | stats only; hp read every tick | [recorder.scar:629](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L629) |
| ok | technologies | `upgrade_econ_drift_nets_sul` | Drift Nets | core | stats only, none recorded | - |
| ok | technologies | `upgrade_econ_extended_lines_sul` | Extended Lines | core | stats only, none recorded | - |
| ok | technologies | `upgrade_econ_resource_food_harvest_rate_2_sul` | Horticulture | core | stats only, none recorded | - |
| ok | technologies | `upgrade_econ_resource_food_harvest_rate_3_sul` | Fertilization | core | stats only, none recorded | - |
| ok | technologies | `upgrade_econ_resource_food_harvest_rate_4_sul` | Precision Cross-Breeding | core | stats only, none recorded | - |
| ok | technologies | `upgrade_econ_resource_gold_harvest_rate_2_sul` | Specialized Pick | core | stats only, none recorded | - |
| ok | technologies | `upgrade_econ_resource_gold_harvest_rate_4_sul` | Cupellation | core | stats only, none recorded | - |
| ok | technologies | `upgrade_econ_resource_wood_harvest_rate_2_sul` | Double Broadax | core | stats only, none recorded | - |
| ok | technologies | `upgrade_econ_resource_wood_harvest_rate_3_sul` | Lumber Preservation | core | stats only, none recorded | - |
| ok | technologies | `upgrade_econ_resource_wood_harvest_rate_4_sul` | Crosscut Saw | core | stats only, none recorded | - |
| ok | technologies | `upgrade_econ_villager_hunting_gear_1_sul` | Survival Techniques | core | stats only, none recorded | - |
| ok | technologies | `upgrade_improved_swords_sul` | Honed Blades | core | stats only, none recorded | - |
| ok | technologies | `upgrade_landmark_force_march_sul` | Forced March | core | stats only, none recorded | - |
| ok | technologies | `upgrade_landmark_hearty_rations_sul` | Hearty Rations | core | stats only, none recorded | - |
| ok | technologies | `upgrade_landmark_house_popcap_sul` | Reinforced Foundations | core | stats only; hp read every tick | [recorder.scar:629](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L629) |
| ok | technologies | `upgrade_landmark_keep_defense_compond_sul` | Slow-Burning Defenses | core | stats only, none recorded | - |
| ok | technologies | `upgrade_landmark_keep_defense_sul` | Slow-Burning Defenses | core | stats only, none recorded | - |
| ok | technologies | `upgrade_landmark_mosque_heal_sul` | Tranquil Venue | core | stats only, none recorded | - |
| ok | technologies | `upgrade_landmark_scholar_sight_range_sul` | All-Seeing Eye | core | stats only, none recorded | - |
| ok | technologies | `upgrade_landmark_scholar_speed_sul` | Swiftness | core | stats only, none recorded | - |
| ok | technologies | `upgrade_landmark_siege_elephant_sul` | Howdahs | core | stats only; hp read every tick | [recorder.scar:629](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L629) |
| ok | technologies | `upgrade_manatarms_elite_army_tactics_sul` | Elite Army Tactics | core | stats only; hp read every tick | [recorder.scar:629](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L629) |
| ok | technologies | `upgrade_melee_armor_i_sul` | Fitted Leatherwork | core | stats only, none recorded | - |
| ok | technologies | `upgrade_melee_armor_ii_sul` | Insulated Helm | core | stats only, none recorded | - |
| ok | technologies | `upgrade_melee_armor_iii_sul` | Master Smiths | core | stats only, none recorded | - |
| ok | technologies | `upgrade_melee_damage_i_sul` | Bloomery | core | stats only, none recorded | - |
| ok | technologies | `upgrade_melee_damage_ii_sul` | Decarbonization | core | stats only, none recorded | - |
| ok | technologies | `upgrade_melee_damage_iii_sul` | Damascus Steel | core | stats only, none recorded | - |
| ok | technologies | `upgrade_naval_armored_hull_sul` | Armored Hull | core | stats only; hp read every tick | [recorder.scar:629](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L629) |
| ok | technologies | `upgrade_naval_explosives_sul` | Explosives | core | stats only, none recorded | - |
| ok | technologies | `upgrade_naval_extra_hammocks_sul` | Extra Hammocks | core | stats only, none recorded | - |
| ok | technologies | `upgrade_naval_heated_shot_sul` | Heated Shot | core | stats only, none recorded | - |
| ok | technologies | `upgrade_naval_incendiaries_sul` | Incendiaries | core | stats only, none recorded | - |
| ok | technologies | `upgrade_naval_shipwrights_sul` | Shipwrights | core | stats only; hp read every tick | [recorder.scar:629](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L629) |
| ok | technologies | `upgrade_naval_springald_ship_upgrade_1_sul` | Springald Crews | core | stats only, none recorded | - |
| ok | technologies | `upgrade_naval_swivel_cannon_sul` | Swivel Cannon | core | stats only, none recorded | - |
| ok | technologies | `upgrade_ram_scaling_sul` | Lightweight Beams | core | stats only, none recorded | - |
| ok | technologies | `upgrade_ranged_armor_i_sul` | Iron Undermesh | core | stats only, none recorded | - |
| ok | technologies | `upgrade_ranged_armor_ii_sul` | Wedge Rivets | core | stats only, none recorded | - |
| ok | technologies | `upgrade_ranged_armor_iii_sul` | Angled Surfaces | core | stats only, none recorded | - |
| ok | technologies | `upgrade_ranged_damage_i_sul` | Steeled Arrow | core | stats only, none recorded | - |
| ok | technologies | `upgrade_ranged_damage_ii_sul` | Balanced Projectiles | core | stats only, none recorded | - |
| ok | technologies | `upgrade_ranged_damage_iii_sul` | Platecutter Point | core | stats only, none recorded | - |
| ok | technologies | `upgrade_ranged_incendiary_sul` | Incendiary Arrows | core | stats only, none recorded | - |
| ok | technologies | `upgrade_scout_forester_sul` | Professional Scouts | core | stats only, none recorded | - |
| ok | technologies | `upgrade_scout_los_increase_sul` | Spyglass | core | stats only, none recorded | - |
| ok | technologies | `upgrade_siege_adjustable_crossbar_sul` | Adjustable Crossbars | core | stats only, none recorded | - |
| ok | technologies | `upgrade_siege_chemistry_sul` | Chemistry | core | stats only, none recorded | - |
| ok | technologies | `upgrade_siege_mathematics_sul` | Geometry | core | stats only, none recorded | - |
| ok | technologies | `upgrade_siege_roller_trigger_sul` | Roller Shutter Triggers | core | stats only, none recorded | - |
| ok | technologies | `upgrade_siege_weapon_speed_sul` | Greased Axles | core | stats only, none recorded | - |
| ok | technologies | `upgrade_siege_works_sul` | Siege Works | core | stats only; hp read every tick | [recorder.scar:629](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L629) |
| ok | technologies | `upgrade_tech_military_academy_sul` | Military Academy | core | stats only, none recorded | - |
| ok | technologies | `upgrade_tech_university_architecture_4_sul` | Court Architects | core | stats only; hp read every tick | [recorder.scar:629](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L629) |
| ok | technologies | `upgrade_tech_university_architecture_compound_sul` | Court Architects | core | stats only; hp read every tick | [recorder.scar:629](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L629) |
| ok | technologies | `upgrade_tech_university_biology_sul` | Biology | core | stats only; hp read every tick | [recorder.scar:629](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L629) |
| ok | technologies | `upgrade_unit_religious_herbal_medicine_4_sul` | Herbal Medicine | none_needed | Herbal Medicine: a technology, not a unit upgrade | [sultanate.scar:46](../../../../../gamemod/aoe4ai2/assets/scar/civs/sultanate.scar#L46) |
| ok | technologies | `upgrade_unit_religious_piety_4_sul` | Piety | none_needed | Piety: a technology, not a unit upgrade | [sultanate.scar:47](../../../../../gamemod/aoe4ai2/assets/scar/civs/sultanate.scar#L47) |
| ok | technologies | `upgrade_unit_religious_sanctity_4_sul` | Sanctity | none_needed | Sanctity: a technology, not a unit upgrade | [sultanate.scar:48](../../../../../gamemod/aoe4ai2/assets/scar/civs/sultanate.scar#L48) |
| ok | technologies | `upgrade_unit_religious_tithe_barn_4_sul` | Tithe Barns | none_needed | Tithe Barns: a technology, not a unit upgrade | [sultanate.scar:49](../../../../../gamemod/aoe4ai2/assets/scar/civs/sultanate.scar#L49) |
| ok | technologies | `upgrade_unit_religious_zealous_4_sul` | Zeal | none_needed | Zeal: a technology, not a unit upgrade | [sultanate.scar:50](../../../../../gamemod/aoe4ai2/assets/scar/civs/sultanate.scar#L50) |
| ok | technologies | `upgrade_unit_town_center_wheelbarrow_1_sul` | Wheelbarrow | core | stats only, none recorded | - |
| ok | technologies | `upgrade_villager_health_sul` | Textiles | core | stats only; hp read every tick | [recorder.scar:629](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L629) |
| ok | units | `unit_archer_2_sul` | Archer | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_archer_3_sul` | Veteran Archer | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_archer_4_sul` | Elite Archer | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_bombard_4_sul` | Bombard | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_cannon_4_sul` | Cannon | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_crossbowman_3_sul` | Crossbowman | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_crossbowman_4_sul` | Elite Crossbowman | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_culverin_4_sul` | Culverin | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_handcannon_4_sul` | Handcannoneer | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_horseman_2_sul` | Ghazi Raider | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_horseman_3_sul` | Veteran Ghazi Raider | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_horseman_4_sul` | Elite Ghazi Raider | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_king_1_sul` | King | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_knight_3_sul` | Lancer | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_knight_4_sul` | Elite Lancer | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_manatarms_3_sul` | Man-at-Arms | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_manatarms_4_sul` | Elite Man-at-Arms | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_mangonel_3_sul` | Mangonel | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_monk_2_sul` | Scholar | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_naval_combat_ship_2_sul` | Baghlah | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_naval_combat_warship_4_sul` | Xebec | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_naval_dhow_2_sul` | Dhow | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_naval_fireship_3_sul` | Explosive Dhow | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_naval_fishing_boat_2_sul` | Fishing Boat | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_naval_scout_2_sul` | Scout Ship | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_naval_trade_ship_3_sul` | Trade Ship | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_naval_transport_ship_2_sul` | Transport Ship | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_ribauldequin_4_sul` | Ribauldequin | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_scout_1_sul` | Scout | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_siege_tower_3_sul` | Siege Tower | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_spearman_1_sul` | Spearman | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_spearman_2_sul` | Hardened Spearman | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_spearman_3_sul` | Veteran Spearman | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_spearman_4_sul` | Elite Spearman | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_springald_3_sul` | Springald | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_trade_cart_sul` | Trader | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_trebuchet_4_cw_sul` | Counterweight Trebuchet | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_trebuchet_4_tr_sul` | Traction Trebuchet | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_villager_1_sul` | Villager | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_war_elephant_3_sul` | War Elephant | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_war_elephant_tower2_4_sul` | Sultan's Elite Tower Elephant | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_war_elephant_tower_4_sul` | Tower Elephant | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_workshop_ram_3_sul` | Battering Ram | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |

## State-model keys

| Verdict | Key | Bound by | Read by | Code |
|---|---|---|---|---|
| ok | `buildings_researching_sul` | LocalPlayer.Int | player_keys | [sultanate.scar:24](../../../../../gamemod/aoe4ai2/assets/scar/civs/sultanate.scar#L24) |
| ok | `khilji_mosque_tier_2_sul` | Bool training/sultanatetrainingconditions.scar:182 | player_keys | [sultanate.scar:25](../../../../../gamemod/aoe4ai2/assets/scar/civs/sultanate.scar#L25) |
| ok | `scholar_availability_level_sul` | LocalPlayer.Int | player_keys | [sultanate.scar:23](../../../../../gamemod/aoe4ai2/assets/scar/civs/sultanate.scar#L23) |
| ok | `scholar_count_sul` | LocalPlayer.Int | player_keys | [sultanate.scar:22](../../../../../gamemod/aoe4ai2/assets/scar/civs/sultanate.scar#L22) |
