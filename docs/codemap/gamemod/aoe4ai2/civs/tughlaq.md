# Tughlaq (`sultanate_ha_tug`)

Written by the [civ audit](../../../scripts/civ-audit.md) from [`tughlaq.scar`](../../../../../gamemod/aoe4ai2/assets/scar/civs/tughlaq.scar) and base data; rerun it rather than editing this page. Slots: [civ_plugins.md](../civ_plugins.md).

Every blueprint base data gives this race and fewer than half the races, and every state-model key of it, mapped to what handles it in the mod: UNACCOUNTED 22, core 125, none_needed 4, veterancy 11. `core` is the recorder's own rule for the category; the rules are in [civ-audit.md](../../../scripts/civ-audit.md).

| Blueprint or key | Category | Name | Handled by | How | Code |
|---|---|---|---|---|---|
| `building_landmark_age1_qutub_minar_control_sul_ha_tug` | buildings | Tower of Victory | UNACCOUNTED | base data effects: none | - |
| `building_landmark_age1_quwwat_ul_islam_control_sul_ha_tug` | buildings | Dome of the Faith | UNACCOUNTED | base data effects: none | - |
| `building_landmark_age2_khiji_mosque_control_sul_ha_tug` | buildings | House of Learning | UNACCOUNTED | base data effects: none | - |
| `building_landmark_age2_siri_fort_control_sul_ha_tug` | buildings | Compound of the Defender | UNACCOUNTED | base data effects: none | - |
| `building_landmark_age3_bijay_mandal_palace_control_sul_ha_tug` | buildings | Palace of the Sultan | UNACCOUNTED | base data effects: none | - |
| `building_landmark_age3_madrasa_e_firoz_sul_ha_tug` | buildings | Hisar Academy | UNACCOUNTED | base data effects: none | - |
| `building_wonder_age4_agra_fort_control_sul_ha_tug` | buildings | Great Palace of Agra | UNACCOUNTED | base data effects: none | - |
| `buildings_researching_sul` | state-model key | LocalPlayer.Int | UNACCOUNTED | - | - |
| `khilji_mosque_tier_2_sul` | state-model key | Bool training/sultanatetrainingconditions.scar:182 | UNACCOUNTED | - | - |
| `scholar_availability_level_sul` | state-model key | LocalPlayer.Int | UNACCOUNTED | - | - |
| `scholar_count_sul` | state-model key | LocalPlayer.Int | UNACCOUNTED | - | - |
| `upgrade_elephant_building_damage_sul_ha_tug` | technologies | Collateral Damage | UNACCOUNTED | base data effects: none | - |
| `upgrade_elephant_caretakers_sul_ha_tug` | technologies | Elephant Caretakers | UNACCOUNTED | base data effects: none | - |
| `upgrade_fort_support_sul_ha_tug` | technologies | Tughlaqabad Fort Overwatch | UNACCOUNTED | base data effects: none | - |
| `upgrade_improved_infantry_charge_sul_ha_tug` | technologies | Khanda Drills | UNACCOUNTED | base data effects: none | - |
| `upgrade_keep_cannon_sul_ha_tug` | technologies | Cannon Emplacement | UNACCOUNTED | base data effects: unknown | - |
| `upgrade_keep_curse_of_the_fort` | technologies | Curse of Auliya | UNACCOUNTED | base data effects: none | - |
| `upgrade_keep_springald_sul_ha_tug` | technologies | Springald Emplacement | UNACCOUNTED | base data effects: unknown | - |
| `upgrade_landmark_mahouts_sul_ha_tug` | technologies | Mahouts | UNACCOUNTED | base data effects: none | - |
| `upgrade_ranged_archer_silkstring_sul_ha_tug` | technologies | Silk Bowstrings | UNACCOUNTED | base data effects: none | - |
| `upgrade_ranged_leadshot_sul_ha_tug` | technologies | Serpentine Powder | UNACCOUNTED | base data effects: none | - |
| `upgrade_siege_engineers_sul_ha_tug` | technologies | Siege Engineering | UNACCOUNTED | base data effects: unknown | - |
| `amir_passive_sul_ha_tug` | abilities | Tughlaqabad Protector | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| `appoint_governor_code_dummy_sul_ha_tug` | abilities | Appoint a Governor | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| `cant_pickup_relic_sul` | abilities | (translation not found) (undefined) | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| `elephant_healer_aoe_sul_ha_tug` | abilities | Elephant Formations | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| `elephant_trample_sul_ha_tug` | abilities | Trample | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| `elephant_wisdom_aoe_heal_sul_ha_tug` | abilities | Elephant Wisdom | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| `fort_dock_aura_sul_ha_tug` | abilities | Tughlaqabad Fort Overwatch | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| `governor_ajmer_passive_tug` | abilities | Ajmer Benefactor | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| `governor_bhakkar_passive_tug` | abilities | Bhakkar Benefactor | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| `governor_jalor_passive_tug` | abilities | Jalor Benefactor | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| `governor_multan_passive_tug` | abilities | Multan Benefactor | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| `governor_sehwan_passive_tug` | abilities | Sehwan Benefactor | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| `governor_uch_passive_tug` | abilities | Uch Benefactor | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| `infantry_block_stone_wall_construction_sul` | abilities | infantry_block_stone_wall_construction_sul | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| `rider_monk_heal_target` | abilities | Heal | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| `siege_supplies_sul_ha_tug` | abilities | Field Repair Site | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| `worker_elephant_production_sul_ha_tug` | abilities | Worker Elephant | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| `worker_elephant_resource_gathering_passive_sul_ha_tug` | abilities | Elephant Economics | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| `building_defense_keep_control_sul_ha_tug` | buildings | Tughlaqabad Fort | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_defense_outpost_control_sul_ha_tug` | buildings | Outpost | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_defense_palisade_gate_sul_ha_tug` | buildings | Palisade Gate | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_defense_palisade_sul_ha_tug` | buildings | Palisade | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_defense_tower_sul_ha_tug` | buildings | Stone Wall Tower | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_defense_wall_gate_sul_ha_tug` | buildings | Stone Wall Gate | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_defense_wall_sul_ha_tug` | buildings | Stone Wall | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_dummy_worker_elephant_sul_ha_tug` | buildings | Worker Elephant | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_econ_market_control_sul_ha_tug` | buildings | Market | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_house_control_sul_ha_tug` | buildings | House | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_resource_farm_control_sul_ha_tug` | buildings | Farm | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_tech_unit_infantry_control_sul_ha_tug` | buildings | Blacksmith | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_tech_university_control_sul_ha_tug` | buildings | Madrasa | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_town_center_capital_sul_ha_tug` | buildings | Capital Town Center | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_town_center_sul_ha_tug` | buildings | Town Center | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_unit_cavalry_control_sul_ha_tug` | buildings | Stable | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_unit_infantry_control_sul_ha_tug` | buildings | Barracks | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_unit_naval_sul_ha_tug` | buildings | Dock | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_unit_ranged_control_sul_ha_tug` | buildings | Archery Range | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_unit_religious_control_sul_ha_tug` | buildings | Mosque | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_unit_siege_control_sul_ha_tug` | buildings | Siege Workshop | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `upgrade_age3_war_elephant_elite_sul_ha_tug` | technologies | Armored Beasts | core | stats only; hp read every tick | [recorder.scar:629](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L629) |
| `upgrade_econ_drift_nets_sul_ha_tug` | technologies | Drift Nets | core | stats only, none recorded | - |
| `upgrade_econ_extended_lines_sul_ha_tug` | technologies | Extended Lines | core | stats only, none recorded | - |
| `upgrade_improved_spearman_sul_ha_tug` | technologies | Neza Training | core | stats only, none recorded | - |
| `upgrade_manatarms_elite_army_tactics_sul_ha_tug` | technologies | Elite Army Tactics | core | stats only; hp read every tick | [recorder.scar:629](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L629) |
| `upgrade_melee_armor_i_sul_ha_tug` | technologies | Fitted Leatherwork | core | stats only, none recorded | - |
| `upgrade_melee_armor_ii_sul_ha_tug` | technologies | Insulated Helm | core | stats only, none recorded | - |
| `upgrade_melee_armor_iii_sul_ha_tug` | technologies | Master Smiths | core | stats only, none recorded | - |
| `upgrade_melee_damage_i_sul_ha_tug` | technologies | Bloomery | core | stats only, none recorded | - |
| `upgrade_melee_damage_ii_sul_ha_tug` | technologies | Decarbonization | core | stats only, none recorded | - |
| `upgrade_melee_damage_iii_sul_ha_tug` | technologies | Damascus Steel | core | stats only, none recorded | - |
| `upgrade_naval_armored_hull_sul_ha_tug` | technologies | Armored Hull | core | stats only; hp read every tick | [recorder.scar:629](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L629) |
| `upgrade_naval_explosives_sul_ha_tug` | technologies | Explosives | core | stats only, none recorded | - |
| `upgrade_naval_extra_hammocks_sul_ha_tug` | technologies | Extra Hammocks | core | stats only, none recorded | - |
| `upgrade_naval_heated_shot_sul_ha_tug` | technologies | Heated Shot | core | stats only, none recorded | - |
| `upgrade_naval_incendiaries_sul_ha_tug` | technologies | Incendiaries | core | stats only, none recorded | - |
| `upgrade_naval_shipwrights_sul_ha_tug` | technologies | Shipwrights | core | stats only; hp read every tick | [recorder.scar:629](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L629) |
| `upgrade_naval_springald_ship_upgrade_1_sul_ha_tug` | technologies | Springald Crews | core | stats only, none recorded | - |
| `upgrade_naval_swivel_cannon_sul_ha_tug` | technologies | Swivel Cannon | core | stats only, none recorded | - |
| `upgrade_ram_scaling_sul_ha_tug` | technologies | Lightweight Beams | core | stats only, none recorded | - |
| `upgrade_ranged_armor_i_sul_ha_tug` | technologies | Iron Undermesh | core | stats only, none recorded | - |
| `upgrade_ranged_armor_ii_sul_ha_tug` | technologies | Wedge Rivets | core | stats only, none recorded | - |
| `upgrade_ranged_armor_iii_sul_ha_tug` | technologies | Angled Surfaces | core | stats only, none recorded | - |
| `upgrade_ranged_damage_i_sul_ha_tug` | technologies | Steeled Arrow | core | stats only, none recorded | - |
| `upgrade_ranged_damage_ii_sul_ha_tug` | technologies | Balanced Projectiles | core | stats only, none recorded | - |
| `upgrade_ranged_damage_iii_sul_ha_tug` | technologies | Platecutter Point | core | stats only, none recorded | - |
| `upgrade_ranged_incendiary_sul_ha_tug` | technologies | Incendiary Arrows | core | stats only, none recorded | - |
| `upgrade_scout_los_increase_sul_ha_tug` | technologies | Spyglass | core | stats only, none recorded | - |
| `upgrade_siege_adjustable_crossbar_sul_ha_tug` | technologies | Adjustable Crossbars | core | stats only, none recorded | - |
| `upgrade_siege_chemistry_sul_ha_tug` | technologies | Chemistry | core | stats only, none recorded | - |
| `upgrade_siege_mathematics_sul_ha_tug` | technologies | Geometry | core | stats only, none recorded | - |
| `upgrade_siege_weapon_speed_sul_ha_tug` | technologies | Greased Axles | core | stats only, none recorded | - |
| `upgrade_siege_works_sul_ha_tug` | technologies | Siege Works | core | stats only; hp read every tick | [recorder.scar:629](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L629) |
| `upgrade_tech_military_academy_sul_ha_tug` | technologies | Military Academy | core | stats only, none recorded | - |
| `upgrade_tech_university_architecture_4_sul_ha_tug` | technologies | Court Architects | core | stats only; hp read every tick | [recorder.scar:629](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L629) |
| `upgrade_tech_university_biology_sul_ha_tug` | technologies | Biology | core | stats only; hp read every tick | [recorder.scar:629](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L629) |
| `upgrade_unit_healer_elephant_4_sul_ha_tug` | technologies |  | veterancy | re-reads its owner's blueprints | [tughlaq.scar:26](../../../../../gamemod/aoe4ai2/assets/scar/civs/tughlaq.scar#L26) |
| `upgrade_unit_religious_herbal_medicine_4_sul_ha_tug` | technologies | Herbal Medicine | none_needed | Herbal Medicine: a technology, not a unit upgrade | [tughlaq.scar:37](../../../../../gamemod/aoe4ai2/assets/scar/civs/tughlaq.scar#L37) |
| `upgrade_unit_religious_piety_4_sul_ha_tug` | technologies | Piety | none_needed | Piety: a technology, not a unit upgrade | [tughlaq.scar:38](../../../../../gamemod/aoe4ai2/assets/scar/civs/tughlaq.scar#L38) |
| `upgrade_unit_religious_tithe_barn_4_sul_ha_tug` | technologies | Tithe Barns | none_needed | Tithe Barns: a technology, not a unit upgrade | [tughlaq.scar:39](../../../../../gamemod/aoe4ai2/assets/scar/civs/tughlaq.scar#L39) |
| `upgrade_unit_war_elephant_ballista_4_sul_ha_tug` | technologies | Reinforced Arm Ballista | none_needed | Reinforced Arm Ballista: a technology, not a unit upgrade | [tughlaq.scar:40](../../../../../gamemod/aoe4ai2/assets/scar/civs/tughlaq.scar#L40) |
| `upgrade_villager_health_sul_ha_tug` | technologies | Textiles | core | stats only; hp read every tick | [recorder.scar:629](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L629) |
| `unit_amir_warrior_sul_ha_tug` | units | Amir Warrior | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_archer_2_sul_ha_tug` | units | Archer | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_archer_3_sul_ha_tug` | units | Veteran Archer | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_archer_4_sul_ha_tug` | units | Elite Archer | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_bombard_4_sul_ha_tug` | units | Bombard | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_crossbowman_3_sul_ha_tug` | units | Crossbowman | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_crossbowman_4_sul_ha_tug` | units | Elite Crossbowman | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_culverin_4_sul_ha_tug` | units | Culverin | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_handcannon_4_sul_ha_tug` | units | Handcannoneer | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_horseman_2_sul_ha_tug` | units | Ghazi Raider | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_horseman_3_sul_ha_tug` | units | Veteran Ghazi Raider | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_horseman_4_sul_ha_tug` | units | Elite Ghazi Raider | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_king_1_sul_ha_tug` | units | King | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_knight_3_sul_ha_tug` | units | Lancer | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_knight_4_sul_ha_tug` | units | Elite Lancer | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_manatarms_3_sul_ha_tug` | units | Man-at-Arms | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_manatarms_4_sul_ha_tug` | units | Elite Man-at-Arms | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_mangonel_3_sul_ha_tug` | units | Mangonel | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_monk_2_sul_ha_tug` | units | Imam | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_naval_combat_ship_2_sul_ha_tug` | units | Baghlah | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_naval_combat_warship_4_sul_ha_tug` | units | Xebec | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_naval_dhow_2_sul_ha_tug` | units | Dhow | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_naval_fireship_3_sul_ha_tug` | units | Explosive Dhow | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_naval_fishing_boat_2_sul_ha_tug` | units | Fishing Boat | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_naval_scout_2_sul_ha_tug` | units | Scout Ship | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_naval_trade_ship_3_sul_ha_tug` | units | Trade Ship | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_naval_transport_ship_2_sul_ha_tug` | units | Transport Ship | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_ribauldequin_4_sul_ha_tug` | units | Ribauldequin | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_scout_1_sul_ha_tug` | units | Scout | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_siege_tower_3_sul_ha_tug` | units | Siege Tower | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_spearman_1_sul_ha_tug` | units | Spearman | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_spearman_2_sul_ha_tug` | units | Hardened Spearman | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_spearman_3_sul_ha_tug` | units | Veteran Spearman | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_spearman_4_sul_ha_tug` | units | Elite Spearman | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_springald_3_sul_ha_tug` | units | Springald | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_trade_cart_sul_ha_tug` | units | Trader | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_trebuchet_4_cw_sul_ha_tug` | units | Counterweight Trebuchet | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_villager_1_sul_ha_tug` | units | Villager | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_war_elephant_3_sul_ha_tug` | units | War Elephant | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_war_elephant_ballista_3_sul_ha_tug` | units | Ballista Elephant | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_war_elephant_ballista_4_sul_ha_tug` | units | Elite Ballista Elephant | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_war_elephant_raider_2_sul_ha_tug` | units | Raider Elephant | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_war_elephant_raider_3_sul_ha_tug` | units | Veteran Raider Elephant | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_war_elephant_raider_4_sul_ha_tug` | units | Elite Raider Elephant | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_war_elephant_tower2_4_sul_ha_tug` | units | Sultan's Elite Tower Elephant | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_war_elephant_tower_healer_3_sul_ha_tug` | units | Healer Elephant | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_war_elephant_tower_healer_4_sul_ha_tug` | units | Elite Healer Elephant | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_worker_elephant_2_sul_ha_tug` | units | Worker Elephant | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_workshop_ram_3_sul_ha_tug` | units | Battering Ram | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `upgrade_unit_archer_3_sul_ha_tug` | upgrades |  | veterancy | re-reads its owner's blueprints | [tughlaq.scar:23](../../../../../gamemod/aoe4ai2/assets/scar/civs/tughlaq.scar#L23) |
| `upgrade_unit_archer_4_sul_ha_tug` | upgrades |  | veterancy | re-reads its owner's blueprints | [tughlaq.scar:24](../../../../../gamemod/aoe4ai2/assets/scar/civs/tughlaq.scar#L24) |
| `upgrade_unit_crossbowman_4_sul_ha_tug` | upgrades |  | veterancy | re-reads its owner's blueprints | [tughlaq.scar:25](../../../../../gamemod/aoe4ai2/assets/scar/civs/tughlaq.scar#L25) |
| `upgrade_unit_knight_4_sul_ha_tug` | upgrades |  | veterancy | re-reads its owner's blueprints | [tughlaq.scar:27](../../../../../gamemod/aoe4ai2/assets/scar/civs/tughlaq.scar#L27) |
| `upgrade_unit_manatarms_4_sul_ha_tug` | upgrades |  | veterancy | re-reads its owner's blueprints | [tughlaq.scar:28](../../../../../gamemod/aoe4ai2/assets/scar/civs/tughlaq.scar#L28) |
| `upgrade_unit_spearman_2_sul_ha_tug` | upgrades |  | veterancy | re-reads its owner's blueprints | [tughlaq.scar:29](../../../../../gamemod/aoe4ai2/assets/scar/civs/tughlaq.scar#L29) |
| `upgrade_unit_spearman_3_sul_ha_tug` | upgrades |  | veterancy | re-reads its owner's blueprints | [tughlaq.scar:30](../../../../../gamemod/aoe4ai2/assets/scar/civs/tughlaq.scar#L30) |
| `upgrade_unit_spearman_4_sul_ha_tug` | upgrades |  | veterancy | re-reads its owner's blueprints | [tughlaq.scar:31](../../../../../gamemod/aoe4ai2/assets/scar/civs/tughlaq.scar#L31) |
| `upgrade_unit_war_elephant_raider_3_sul_ha_tug` | upgrades |  | veterancy | re-reads its owner's blueprints | [tughlaq.scar:32](../../../../../gamemod/aoe4ai2/assets/scar/civs/tughlaq.scar#L32) |
| `upgrade_unit_war_elephant_raider_4_sul_ha_tug` | upgrades |  | veterancy | re-reads its owner's blueprints | [tughlaq.scar:33](../../../../../gamemod/aoe4ai2/assets/scar/civs/tughlaq.scar#L33) |
