# Zhu Xi (`chinese_ha_01`)

Written by the [civ audit](../../../scripts/civ-audit.md) from [`zhu_xi.scar`](../../../../../gamemod/aoe4ai2/assets/scar/civs/zhu_xi.scar) and base data; rerun it rather than editing this page. Slots: [civ_plugins.md](../civ_plugins.md).

Every blueprint base data gives this race and fewer than half the races, and every state-model key of it, mapped to what handles it in the mod: UNACCOUNTED 29, core 101, mechanic 1, on_built 1, trait 2, veterancy 12. `core` is the recorder's own rule for the category; the rules are in [civ-audit.md](../../../scripts/civ-audit.md).

| Blueprint or key | Category | Name | Handled by | How | Code |
|---|---|---|---|---|---|
| `official_supervise_building_target_chi` | abilities | Supervise | UNACCOUNTED | base data effects: unknown | - |
| `shaolin_monk_passive_heal_self` | abilities | Ascetic Recovery | UNACCOUNTED | base data effects: unknown | - |
| `shaolin_monk_ranged_damage_reduction` | abilities | Body of Iron | UNACCOUNTED | base data effects: unknown | - |
| `toggle_temple_of_the_sun_range_chi_ha_01` | abilities | Divine Defense | UNACCOUNTED | base data effects: maxRange, unknown | - |
| `toggle_temple_of_the_sun_regen_chi_ha_01` | abilities | Divine Vitality | UNACCOUNTED | base data effects: healingRate, unknown | - |
| `toggle_temple_of_the_sun_speed_chi_ha_01` | abilities | Divine Haste | UNACCOUNTED | base data effects: moveSpeed, unknown | - |
| `building_landmark_age1_prefecture_chi_ha_01` | buildings | Jiangnan Tower | UNACCOUNTED | base data effects: none | - |
| `building_landmark_age2_shaolin_temple_control_chi_ha_01` | buildings | Shaolin Monastery | UNACCOUNTED | base data effects: none | - |
| `building_landmark_age2_white_deer_grotto_control_chi_ha_01` | buildings | Mount Lu Academy | UNACCOUNTED | base data effects: none | - |
| `building_landmark_age3_library_chi_ha_01` | buildings | Zhu Xi's Library | UNACCOUNTED | base data effects: none | - |
| `building_landmark_age3_temple_of_the_sun_control_chi_ha_01` | buildings | Temple of the Sun | UNACCOUNTED | base data effects: none | - |
| `building_wonder_age4_forbidden_control_chi_ha_01` | buildings | Enclave of the Emperor | UNACCOUNTED | base data effects: none | - |
| `age1_wonders_built_chi` | state-model key | Float training/chinesetrainingconditions.scar:214 | UNACCOUNTED | - | - |
| `current_dynasty_chi` | state-model key | Float gameplay/chi/current_dynasty_ui.scar:601 | UNACCOUNTED | - | - |
| `district_spec_permanent_dynasty_bonuses_chi` | state-model key | Bool gameplay/chi/current_dynasty_ui.scar:587 | UNACCOUNTED | - | - |
| `dynasty_1_was_completed_chi` | state-model key | Bool gameplay/chi/current_dynasty_ui.scar:595 | UNACCOUNTED | - | - |
| `dynasty_2_was_completed_chi` | state-model key | Bool gameplay/chi/current_dynasty_ui.scar:592 | UNACCOUNTED | - | - |
| `dynasty_3_was_completed_chi` | state-model key | Bool gameplay/chi/current_dynasty_ui.scar:589 | UNACCOUNTED | - | - |
| `upgrade_dali_horses_chi_ha_01` | technologies | Dali Horses | UNACCOUNTED | base data effects: none | - |
| `upgrade_gunpowder_damage_chi_ha_01` | technologies | Hard Cased Bombs | UNACCOUNTED | base data effects: none | - |
| `upgrade_library_flaming_charge` | technologies | Roar of the Dragon | UNACCOUNTED | base data effects: unknown | - |
| `upgrade_library_siege_works` | technologies | Cloud of Terror | UNACCOUNTED | base data effects: none | - |
| `upgrade_library_unfailing_grit` | technologies | Dynastic Protectors | UNACCOUNTED | base data effects: unknown | - |
| `upgrade_official_limit` | technologies | Imperial Red Seals | UNACCOUNTED | base data effects: none | - |
| `upgrade_official_movement_speed` | technologies | Single Whip Reform | UNACCOUNTED | base data effects: none | - |
| `upgrade_official_supervise` | technologies | Regional Inspection | UNACCOUNTED | base data effects: none | - |
| `upgrade_official_supervise_defensive` | technologies | Military Affairs Bureau | UNACCOUNTED | base data effects: none | - |
| `upgrade_outpost_handcannonslits_chi` | technologies | Handcannon Slits | UNACCOUNTED | base data effects: unknown | - |
| `upgrade_repeater_damage_chi_ha_01` | technologies | Bolt Magazines | UNACCOUNTED | base data effects: none | - |
| `meditation_gardens_depletion_bonus` | abilities | meditation_gardens_depletion_bonus | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| `meditation_gardens_resource_generation` | abilities | Bounty of Solitude | mechanic: Meditation Gardens aura | the landmark's own aura, a separate blueprint: the landmark's on_built booster re-reads what it changes | [zhu_xi.scar:33](../../../../../gamemod/aoe4ai2/assets/scar/civs/zhu_xi.scar#L33), [zhu_xi.scar:30](../../../../../gamemod/aoe4ai2/assets/scar/civs/zhu_xi.scar#L30) |
| `official_auto_collect_tax_chi` | abilities | official_auto_collect_tax_chi | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| `official_auto_collect_tax_toggle_chi` | abilities | Automatic Tax Collection (Off) | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| `official_collect_tax_target_auto_chi` | abilities | Collect Tax | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| `official_drop_off_tax_target_chi` | abilities | Return Tax | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| `shaolin_monk_passive_relic_gold` | abilities | Relic Gold Generation | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| `swap_to_ming_dynasty` | abilities | Ming Dynasty | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| `swap_to_song_dynasty` | abilities | Song Dynasty | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| `swap_to_tang_dynasty` | abilities | Tang Dynasty | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| `swap_to_yuan_dynasty` | abilities | Yuan Dynasty | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| `toggle_jiangnan_spear` | abilities | Provincial Levy | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| `toggle_jiangnan_xbow` | abilities | Ranged Specialists | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| `toggle_jiangnan_yuan` | abilities | Imperial Retinue | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| `toggle_jiangnan_zhuge` | abilities | City Guard | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| `toggle_temple_of_the_sun_damage_chi_ha_01` | abilities | Divine Charge | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| `building_defense_keep_chi_ha_01` | buildings | Keep | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_defense_outpost_chi_ha_01` | buildings | Outpost | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_defense_palisade_chi_ha_01` | buildings | Palisade | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_defense_palisade_gate_chi_ha_01` | buildings | Palisade Gate | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_defense_tower_chi_ha_01` | buildings | Stone Wall Tower | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_defense_wall_chi_ha_01` | buildings | Stone Wall | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_defense_wall_gate_chi_ha_01` | buildings | Stone Wall Gate | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_dynasty_granary_control_chi_ha_01` | buildings | Granary | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_dynasty_pagoda_control_chi_ha_01` | buildings | Pagoda | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_dynasty_village_control_chi_ha_01` | buildings | Village | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_econ_food_control_chi_ha_01` | buildings | Mill | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_econ_market_control_chi_ha_01` | buildings | Market | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_econ_mining_camp_control_chi_ha_01` | buildings | Mining Camp | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_econ_wood_control_chi_ha_01` | buildings | Lumber Camp | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_house_control_chi_ha_01` | buildings | House | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_landmark_age1_meditation_gardens_control_chi_ha_01` | buildings | Meditation Gardens | on_built | booster: adds to the gold, stone, berries and trees within 8 tiles on a 30 s cadence, 12 times. radius: 8 tiles of 4 units plus the landmark's half-width; too wide is pruned | [zhu_xi.scar:30](../../../../../gamemod/aoe4ai2/assets/scar/civs/zhu_xi.scar#L30) |
| `building_resource_farm_chi_ha_01` | buildings | Farm | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_tech_unit_infantry_control_chi_ha_01` | buildings | Blacksmith | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_tech_university_control_chi_ha_01` | buildings | University | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_town_center_capital_chi_ha_01` | buildings | Capital Town Center | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_town_center_chi_ha_01` | buildings | Town Center | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_unit_cavalry_control_chi_ha_01` | buildings | Stable | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_unit_infantry_control_chi_ha_01` | buildings | Barracks | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_unit_naval_chi_ha_01` | buildings | Dock | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_unit_ranged_control_chi_ha_01` | buildings | Archery Range | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_unit_religious_control_chi_ha_01` | buildings | Monastery | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_unit_siege_control_chi_ha_01` | buildings | Siege Workshop | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `additional_carry_gold_amount` | state-model key | Leader.Float | trait `^unit_official`, trait `^building_.*_chi` | read every tick | [zhu_xi.scar:24](../../../../../gamemod/aoe4ai2/assets/scar/civs/zhu_xi.scar#L24), [zhu_xi.scar:25](../../../../../gamemod/aoe4ai2/assets/scar/civs/zhu_xi.scar#L25) |
| `jiangnan_tower_unit_index` | state-model key | Entity.Int | trait `prefecture_chi_ha_01` | read every tick | [zhu_xi.scar:22](../../../../../gamemod/aoe4ai2/assets/scar/civs/zhu_xi.scar#L22) |
| `upgrade_gunpowder_cost_chi` | technologies | Additional Barrels | core | stats only, none recorded | - |
| `upgrade_library_crossbow_upgrade` | technologies | 10000 Bolts | core | stats only, none recorded | - |
| `upgrade_library_improved_officials` | technologies | Advanced Administration | core | stats only; hp read every tick | [recorder.scar:629](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L629) |
| `upgrade_naval_explosive_techniques_chi` | technologies | Thunderclap Bombs | core | stats only, none recorded | - |
| `upgrade_ranged_incendiary_chi_ha_01` | technologies | Incendiary Arrows | core | stats only, none recorded | - |
| `upgrade_scout_los_increase_chi` | technologies | Spyglass | core | stats only, none recorded | - |
| `upgrade_siege_chemistry_chi_ha_01` | technologies | Chemistry | core | stats only, none recorded | - |
| `unit_archer_3_chi_ha_01` | units | Veteran Archer | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_archer_4_chi_ha_01` | units | Elite Archer | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_bombard_4_chi_ha_01` | units | Bombard | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_cannon_4_chi_ha_01` | units | Cannon | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_crossbowman_3_chi_ha_01` | units | Crossbowman | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_crossbowman_4_chi_ha_01` | units | Elite Crossbowman | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_culverin_4_chi_ha_01` | units | Culverin | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_firelancer_2_chi_ha_01` | units | Early Fire Lancer | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_firelancer_3_chi_ha_01` | units | Fire Lancer | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_firelancer_4_chi_ha_01` | units | Elite Fire Lancer | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_grenadier_2_chi_ha_01` | units | Archer | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_grenadier_3_chi_ha_01` | units | Early Grenadier | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_grenadier_4_chi_ha_01` | units | Grenadier | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_handcannon_4_chi_ha_01` | units | Handcannoneer | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_horseman_2_chi_ha_01` | units | Horseman | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_horseman_3_chi_ha_01` | units | Veteran Horseman | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_horseman_4_chi_ha_01` | units | Elite Horseman | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_king_1_chi_ha_01` | units | King | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_knight_3_chi_ha_01` | units | Lancer | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_knight_4_chi_ha_01` | units | Elite Lancer | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_manatarms_2_chi_ha_01` | units | Early Palace Guard | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_manatarms_3_chi_ha_01` | units | Palace Guard | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_manatarms_4_chi_ha_01` | units | Elite Palace Guard | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_mangonel_3_chi_ha_01` | units | Mangonel | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_ming_guard_chi_ha_01` | units | Imperial Guard | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_monk_3_chi_ha_01` | units | Monk | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_monk_shaolin_3_chi_ha_01` | units | Shaolin Monk | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_naval_combat_ship_2_chi_ha_01` | units | War Junk | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_naval_combat_warship_4_chi_ha_01` | units | Baochuan | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_naval_fireship_3_chi_ha_01` | units | Explosive Junk | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_naval_fishing_boat_2_chi_ha_01` | units | Fishing Boat | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_naval_scout_2_chi_ha_01` | units | Scout Ship | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_naval_trade_ship_3_chi_ha_01` | units | Trade Ship | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_naval_transport_ship_2_chi_ha_01` | units | Transport Ship | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_naval_war_galley_3_chi_ha_01` | units | Junk | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_nest_of_bees_4_chi_ha_01` | units | Nest of Bees | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_official_1_chi_ha_01` | units | Imperial Official | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_repeater_crossbowman_2_chi_ha_01` | units | Zhuge Nu | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_repeater_crossbowman_3_chi_ha_01` | units | Veteran Zhuge Nu | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_repeater_crossbowman_4_chi_ha_01` | units | Elite Zhuge Nu | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_scout_1_chi` | units | Scout | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_siege_tower_3_chi_ha_01` | units | Siege Tower | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_spearman_1_chi_ha_01` | units | Spearman | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_spearman_2_chi_ha_01` | units | Hardened Spearman | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_spearman_3_chi_ha_01` | units | Veteran Spearman | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_spearman_4_chi_ha_01` | units | Elite Spearman | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_springald_3_chi_ha_01` | units | Springald | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_trade_cart_chi_ha_01` | units | Trader | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_trebuchet_4_cw_chi_ha_01` | units | Counterweight Trebuchet | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_trebuchet_4_tr_chi_ha_01` | units | Traction Trebuchet | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_villager_1_chi_ha_01` | units | Villager | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_workshop_ram_3_chi_ha_01` | units | Battering Ram | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_yuan_guard_4_chi_ha_01` | units | Yuan Raider | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `upgrade_unit_crossbowman_4` | upgrades |  | veterancy | re-reads its owner's blueprints | [zhu_xi.scar:39](../../../../../gamemod/aoe4ai2/assets/scar/civs/zhu_xi.scar#L39) |
| `upgrade_unit_grenadier_4_chi_ha_01` | upgrades |  | veterancy | re-reads its owner's blueprints | [zhu_xi.scar:40](../../../../../gamemod/aoe4ai2/assets/scar/civs/zhu_xi.scar#L40) |
| `upgrade_unit_horseman_3` | upgrades |  | veterancy | re-reads its owner's blueprints | [zhu_xi.scar:41](../../../../../gamemod/aoe4ai2/assets/scar/civs/zhu_xi.scar#L41) |
| `upgrade_unit_horseman_4` | upgrades |  | veterancy | re-reads its owner's blueprints | [zhu_xi.scar:42](../../../../../gamemod/aoe4ai2/assets/scar/civs/zhu_xi.scar#L42) |
| `upgrade_unit_knight_4` | upgrades |  | veterancy | re-reads its owner's blueprints | [zhu_xi.scar:43](../../../../../gamemod/aoe4ai2/assets/scar/civs/zhu_xi.scar#L43) |
| `upgrade_unit_manatarms_3_chi_ha_01` | upgrades |  | veterancy | re-reads its owner's blueprints | [zhu_xi.scar:44](../../../../../gamemod/aoe4ai2/assets/scar/civs/zhu_xi.scar#L44) |
| `upgrade_unit_manatarms_4_chi_ha_01` | upgrades |  | veterancy | re-reads its owner's blueprints | [zhu_xi.scar:45](../../../../../gamemod/aoe4ai2/assets/scar/civs/zhu_xi.scar#L45) |
| `upgrade_unit_repeater_crossbow_3_chi_ha_01` | upgrades |  | veterancy | re-reads its owner's blueprints | [zhu_xi.scar:46](../../../../../gamemod/aoe4ai2/assets/scar/civs/zhu_xi.scar#L46) |
| `upgrade_unit_repeater_crossbow_4_chi_ha_01` | upgrades |  | veterancy | re-reads its owner's blueprints | [zhu_xi.scar:47](../../../../../gamemod/aoe4ai2/assets/scar/civs/zhu_xi.scar#L47) |
| `upgrade_unit_spearman_2` | upgrades |  | veterancy | re-reads its owner's blueprints | [zhu_xi.scar:48](../../../../../gamemod/aoe4ai2/assets/scar/civs/zhu_xi.scar#L48) |
| `upgrade_unit_spearman_3` | upgrades |  | veterancy | re-reads its owner's blueprints | [zhu_xi.scar:49](../../../../../gamemod/aoe4ai2/assets/scar/civs/zhu_xi.scar#L49) |
| `upgrade_unit_spearman_4` | upgrades |  | veterancy | re-reads its owner's blueprints | [zhu_xi.scar:50](../../../../../gamemod/aoe4ai2/assets/scar/civs/zhu_xi.scar#L50) |
