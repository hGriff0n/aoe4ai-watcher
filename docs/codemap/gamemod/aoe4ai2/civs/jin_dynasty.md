# Jin Dynasty (`jin_dynasty`)

Written by the [civ audit](../../../scripts/civ-audit.md) from [`jin_dynasty.scar`](../../../../../gamemod/aoe4ai2/assets/scar/civs/jin_dynasty.scar) and base data; rerun it rather than editing this page. Slots: [civ_plugins.md](../civ_plugins.md).

## Player keys

| Key | Kind |
|---|---|
| `emissary_count_jin` | int |
| `mengan_mouke_active_count_jin` | int |
| `mountain_gate_constructed_jin` | bool |
| `mountain_gate_karma_activation` | bool |
| `mountain_gate_karma_cap` | float |
| `mountain_gate_karma_count` | float |
| `total_horse_count_jin` | int |
| `total_mengan_mouke_emplacement_count_jin` | int |

## Ledger

Every blueprint base data gives this race and fewer than half the races, and what handles it: UNACCOUNTED 23, core 102, key ok 8. `core` is the recorder's own rule for the category; the rules and verdicts are in [civ-audit.md](../../../scripts/civ-audit.md).

## Blueprints

| Verdict | Category | Blueprint | Name | Handled by | How | Code |
|---|---|---|---|---|---|---|
| UNACCOUNTED | buildings | `building_landmark_age1_flower_pagoda_jin` | Flower Pagoda | - | base data effects: none | - |
| UNACCOUNTED | buildings | `building_landmark_age1_great_pasture_jin` | Great Pasture | - | base data effects: none | - |
| UNACCOUNTED | buildings | `building_landmark_age2_dragon_pavilion_jin` | Dragon Pavilion | - | base data effects: none | - |
| UNACCOUNTED | buildings | `building_landmark_age2_mountain_hall_jin` | Mountain Hall | - | base data effects: none | - |
| UNACCOUNTED | buildings | `building_landmark_age3_greatwall_bastion_jin` | Great Wall Bastion | - | base data effects: none | - |
| UNACCOUNTED | buildings | `building_landmark_age3_pagoda_forest_jin` | Pagoda Forest | - | base data effects: none | - |
| UNACCOUNTED | buildings | `building_wonder_4_jin` | Enclave of the Emperor | - | base data effects: none | - |
| UNACCOUNTED | technologies | `upgrade_alliance_conducted_sea_jin` | Alliance Conducted at Sea | - | base data effects: none | - |
| UNACCOUNTED | technologies | `upgrade_collective_hunting_jin` | Collective Hunting | - | base data effects: none | - |
| UNACCOUNTED | technologies | `upgrade_draft_horses_jin` | Draft Horses | - | base data effects: none | - |
| UNACCOUNTED | technologies | `upgrade_heaven_shaking_thunder_jin` | Heaven Shaking Thunder | - | base data effects: none | - |
| UNACCOUNTED | technologies | `upgrade_improved_menganmouke_jin` | Flying Fire Battalions | - | base data effects: none | - |
| UNACCOUNTED | technologies | `upgrade_keep_bedcrossbow_jin` | Bed Crossbow Emplacement | - | base data effects: none | - |
| UNACCOUNTED | technologies | `upgrade_keep_menganmouke_jin` | Meng'an Mouke Emplacement | - | base data effects: none | - |
| UNACCOUNTED | technologies | `upgrade_mohe_ancestry_1_jin` | Mohe Ancestry | - | base data effects: none | - |
| UNACCOUNTED | technologies | `upgrade_mohe_ancestry_2_jin` | Hunting Tradition | - | base data effects: none | - |
| UNACCOUNTED | technologies | `upgrade_naval_bed_crossbow_ship_jin` | Naval Crossbows | - | base data effects: none | - |
| UNACCOUNTED | technologies | `upgrade_outpost_handcannonslits_chi` | Handcannon Slits | - | base data effects: unknown | - |
| UNACCOUNTED | technologies | `upgrade_quilted_armor_jin` | Quilted Armor | - | base data effects: none | - |
| UNACCOUNTED | technologies | `upgrade_siege_weapon_speed_1_jin` | Lightweight Frames | - | base data effects: none | - |
| UNACCOUNTED | technologies | `upgrade_siege_weapon_speed_2_jin` | Reinforced Axles | - | base data effects: none | - |
| UNACCOUNTED | technologies | `upgrade_storm_lances_jin` | Storm Lances | - | base data effects: none | - |
| UNACCOUNTED | technologies | `upgrade_tech_rain_of_fire_jin` | Rain of Fire | - | base data effects: none | - |
| ok | abilities | `bribe_jin` | Bribe | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `establish_tributary_jin` | Establish Tributary | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `grassland_influence_info_jin` | Grassland Influence | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `heaven_shaking_thunder_aura_jin` | Heaven Shaking Thunder | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `horse_grassland_horse_spawn` | horse_grassland_horse_spawn | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `horseman_grassland_production_jin` | Horseman | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `machine_workshop_repair_aura_jin` | Siege Repairs | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `mengan_mouke_activation` | mengan_mouke_activation | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `mengan_mouke_point_generator` | mengan_mouke_point_generator | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `mohe_grassland_production_jin` | Mohe Tribesman | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `mountain_hall_karma_manager` | mountain_hall_karma_manager | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `mountain_hall_monastery_discount` | mountain_hall_monastery_discount | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `mountain_hall_point_generator` | Karma | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `pagoda_forest_conversion_jin` | Spiritual Awakening | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `pagoda_forest_conversion_jin_ring_2` | Spiritual Awakening | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `pagoda_forest_conversion_jin_ring_3` | Spiritual Awakening | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `pagoda_forest_conversion_jin_ring_4` | Spiritual Awakening | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `pagoda_forest_small_debuff_aura` | Slowing Aura | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `pagoda_forest_spawn_jin` | pagoda_forest_spawn_jin | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `pagoda_grassland_production_jin` | Veteran Iron Pagoda | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `place_garden_jin` | Flower Garden | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `scout_grassland_production_jin` | Scout | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `spearman_gun_jin` | spearman_gun_jin | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `trader_grassland_production_jin` | Trader | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `tributary_state_control_jin` | tributary_state_control_jin | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | buildings | `building_barracks_1_jin` | Barracks | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_blacksmith_2_jin` | Blacksmith | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_dock_1_jin` | Dock | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_farm_1_jin` | Farm | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_grassland_2_jin` | Grassland | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_house_1_jin` | House | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_keep_3_jin` | Keep | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_lumbercamp_1_jin` | Lumber Camp | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_machine_workshop_2_jin` | Machine Workshop | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_market_2_jin` | Market | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_mill_1_jin` | Mill | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_mining_camp_1_jin` | Mining Camp | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_monastery_3_jin` | Monastery | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_outpost_1_jin` | Outpost | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_palisade_gate_jin` | Palisade Gate | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_palisade_wall_jin` | Palisade | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_stable_2_jin` | War Stable | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_stone_tower_jin` | Stone Wall Tower | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_stone_wall_gate_jin` | Stone Wall Gate | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_stone_wall_jin` | Stone Wall | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_town_center_2_jin` | Town Center | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_town_center_capital_jin` | Capital Town Center | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_university_4_jin` | University | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | technologies | `upgrade_lamellar_armor_jin` | Padded Lamellar | core | stats only; hp read every tick | [recorder.scar:629](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L629) |
| ok | technologies | `upgrade_nestofbees_porcupine_defense` | Porcupine Defense | core | stats only, none recorded | - |
| ok | technologies | `upgrade_ram_scaling_jin` | Lightweight Beams | core | stats only, none recorded | - |
| ok | technologies | `upgrade_scout_los_increase_chi` | Spyglass | core | stats only, none recorded | - |
| ok | technologies | `upgrade_siege_geometry_jin` | Geometry | core | stats only, none recorded | - |
| ok | technologies | `upgrade_towershields_jin` | Tower Shields | core | stats only, none recorded | - |
| ok | technologies | `upgrade_trebuchet_pilipao_jin` | Pili Pao | core | stats only, none recorded | - |
| ok | units | `unit_bedcrossbow_2_jin` | Bed Crossbow | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_bedcrossbow_3_jin` | Veteran Bed Crossbow | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_bedcrossbow_4_jin` | Elite Bed Crossbow | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_bombard_4_jin` | Bombard | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_crossbowman_3_jin` | Crossbowman | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_crossbowman_4_jin` | Elite Crossbowman | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_emissary_2_jin` | Emissary | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_eruptor_3_jin` | Eruptor | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_eruptor_4_jin` | Eruptor | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_horseman_2_jin_grassland` | Horseman | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_horseman_3_jin_grassland` | Veteran Horseman | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_horseman_4_jin_grassland` | Elite Horseman | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_iron_pagoda_2_jin_grassland` | Iron Pagoda | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_iron_pagoda_3_jin_grassland` | Veteran Iron Pagoda | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_iron_pagoda_4_jin_grassland` | Elite Iron Pagoda | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_king_1_jin` | King | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_manatarms_3_jin` | Man-at-Arms | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_manatarms_4_jin` | Elite Man-at-Arms | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_mengan_mouke_2_jin` | Meng'an Mouke Defender | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_mohe_tribesman_2_jin_grassland` | Mohe Tribesman | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_mohe_tribesman_3_jin_grassland` | Veteran Mohe Tribesman | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_mohe_tribesman_4_jin_grassland` | Elite Mohe Tribesman | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_monk_3_jin` | Monk | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_mounted_grenadier_4_jin` | Mounted Grenadier | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_mounted_villager_1_jin` | Mounted Villager | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_naval_baochuan_4_jin` | Baochuan | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_naval_fireship_2_jin` | Explosive Junk | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_naval_fishing_boat_1_jin` | Fishing Boat | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_naval_junk_2_jin` | Junk | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_naval_trade_ship_2_jin` | Trade Ship | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_naval_transport_ship_2_jin` | Transport Ship | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_naval_war_junk_2_jin` | War Junk | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_nest_of_bees_4_jin` | Nest of Bees | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_scout_1_jin_grassland` | Scout | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_siege_tower_3_jin` | Siege Tower | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_spearman_1_jin` | Spearman | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_spearman_2_jin` | Hardened Spearman | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_spearman_3_jin` | Veteran Spearman | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_spearman_4_jin` | Elite Spearman | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_trade_cart_jin_1` | Reindeer Trader | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_trade_cart_jin_1_grassland` | Trader | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_trebuchet_4_tr_jin` | Traction Trebuchet | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_tributary_fishing_boat_jin` | Tributary Fisherman | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_tributary_peasant_1_jin` | Tributary Peasant | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_villager_1_jin` | Villager | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_workshop_ram_2_jin` | Battering Ram | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_zhanma_swordsman_4_jin` | Zhanma Swordsman | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |

## State-model keys

| Verdict | Key | Bound by | Read by | Code |
|---|---|---|---|---|
| ok | `emissary_count_jin` | LocalPlayer.Int | player_keys | [jin_dynasty.scar:22](../../../../../gamemod/aoe4ai2/assets/scar/civs/jin_dynasty.scar#L22) |
| ok | `mengan_mouke_active_count_jin` | LocalPlayer.Int | player_keys | [jin_dynasty.scar:23](../../../../../gamemod/aoe4ai2/assets/scar/civs/jin_dynasty.scar#L23) |
| ok | `mountain_gate_constructed_jin` | LocalPlayer.Bool | player_keys | [jin_dynasty.scar:26](../../../../../gamemod/aoe4ai2/assets/scar/civs/jin_dynasty.scar#L26) |
| ok | `mountain_gate_karma_activation` | LocalPlayer.Bool | player_keys | [jin_dynasty.scar:27](../../../../../gamemod/aoe4ai2/assets/scar/civs/jin_dynasty.scar#L27) |
| ok | `mountain_gate_karma_cap` | LocalPlayer.Float | player_keys | [jin_dynasty.scar:29](../../../../../gamemod/aoe4ai2/assets/scar/civs/jin_dynasty.scar#L29) |
| ok | `mountain_gate_karma_count` | LocalPlayer.Float | player_keys | [jin_dynasty.scar:28](../../../../../gamemod/aoe4ai2/assets/scar/civs/jin_dynasty.scar#L28) |
| ok | `total_horse_count_jin` | LocalPlayer.Int | player_keys | [jin_dynasty.scar:25](../../../../../gamemod/aoe4ai2/assets/scar/civs/jin_dynasty.scar#L25) |
| ok | `total_mengan_mouke_emplacement_count_jin` | LocalPlayer.Int | player_keys | [jin_dynasty.scar:24](../../../../../gamemod/aoe4ai2/assets/scar/civs/jin_dynasty.scar#L24) |
