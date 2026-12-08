# Zhu Xi (`chinese_ha_01`)

Written by the [civ audit](../../../scripts/civ-audit.md) from [`zhu_xi.scar`](../../../../../gamemod/aoe4ai2/assets/scar/civs/zhu_xi.scar) and base data; rerun it rather than editing this page. Slots: [civ_plugins.md](../civ_plugins.md).

## Traits

| Blueprint pattern | Traits | Item keys |
|---|---|---|
| `prefecture_chi_ha_01` | - | `jiangnan_tower_unit_index` |
| `^unit_official` | - | `additional_carry_gold_amount` |
| `^building_.*_chi` | - | `additional_carry_gold_amount` |

## Hooks

| Event | Blueprint | Hook | Why |
|---|---|---|---|
| on_built | `building_landmark_age1_meditation_gardens_control_chi_ha_01` | booster | adds to the gold, stone, berries and trees within 8 tiles on a 30 s cadence, 12 times. radius: 8 tiles of 4 units plus the landmark's half-width; too wide is pruned |

## Mechanics

| Mechanic | How | Blueprints | Code |
|---|---|---|---|
| Meditation Gardens aura | the landmark's own aura, a separate blueprint: the landmark's on_built booster re-reads what it changes | `meditation_gardens_resource_generation` | civs/zhu_xi.scar:building_landmark_age1_meditation_gardens_control_chi_ha_01 |

## Veterancy

12 upgrades re-read their owner's blueprints: `upgrade_unit_crossbowman_4`, `upgrade_unit_grenadier_4_chi_ha_01`, `upgrade_unit_horseman_3`, `upgrade_unit_horseman_4`, `upgrade_unit_knight_4`, `upgrade_unit_manatarms_3_chi_ha_01`, `upgrade_unit_manatarms_4_chi_ha_01`, `upgrade_unit_repeater_crossbow_3_chi_ha_01`, `upgrade_unit_repeater_crossbow_4_chi_ha_01`, `upgrade_unit_spearman_2`, `upgrade_unit_spearman_3`, `upgrade_unit_spearman_4`.

## Ledger

Every blueprint base data gives this race and fewer than half the races, and what handles it: UNACCOUNTED 23, core 101, key UNACCOUNTED 6, key ok 2, mechanic 1, on_built 1. `core` is the recorder's own rule for the category; the rules and verdicts are in [civ-audit.md](../../../scripts/civ-audit.md).

## Blueprints

| Verdict | Category | Blueprint | Name | Handled by | How | Code |
|---|---|---|---|---|---|---|
| UNACCOUNTED | abilities | `official_supervise_building_target_chi` | Supervise | - | base data effects: unknown | - |
| UNACCOUNTED | abilities | `shaolin_monk_passive_heal_self` | Ascetic Recovery | - | base data effects: unknown | - |
| UNACCOUNTED | abilities | `shaolin_monk_ranged_damage_reduction` | Body of Iron | - | base data effects: unknown | - |
| UNACCOUNTED | abilities | `toggle_temple_of_the_sun_range_chi_ha_01` | Divine Defense | - | base data effects: maxRange, unknown | - |
| UNACCOUNTED | abilities | `toggle_temple_of_the_sun_regen_chi_ha_01` | Divine Vitality | - | base data effects: healingRate, unknown | - |
| UNACCOUNTED | abilities | `toggle_temple_of_the_sun_speed_chi_ha_01` | Divine Haste | - | base data effects: moveSpeed, unknown | - |
| UNACCOUNTED | buildings | `building_landmark_age1_prefecture_chi_ha_01` | Jiangnan Tower | - | base data effects: none | - |
| UNACCOUNTED | buildings | `building_landmark_age2_shaolin_temple_control_chi_ha_01` | Shaolin Monastery | - | base data effects: none | - |
| UNACCOUNTED | buildings | `building_landmark_age2_white_deer_grotto_control_chi_ha_01` | Mount Lu Academy | - | base data effects: none | - |
| UNACCOUNTED | buildings | `building_landmark_age3_library_chi_ha_01` | Zhu Xi's Library | - | base data effects: none | - |
| UNACCOUNTED | buildings | `building_landmark_age3_temple_of_the_sun_control_chi_ha_01` | Temple of the Sun | - | base data effects: none | - |
| UNACCOUNTED | buildings | `building_wonder_age4_forbidden_control_chi_ha_01` | Enclave of the Emperor | - | base data effects: none | - |
| UNACCOUNTED | technologies | `upgrade_dali_horses_chi_ha_01` | Dali Horses | - | base data effects: none | - |
| UNACCOUNTED | technologies | `upgrade_gunpowder_damage_chi_ha_01` | Hard Cased Bombs | - | base data effects: none | - |
| UNACCOUNTED | technologies | `upgrade_library_flaming_charge` | Roar of the Dragon | - | base data effects: unknown | - |
| UNACCOUNTED | technologies | `upgrade_library_siege_works` | Cloud of Terror | - | base data effects: none | - |
| UNACCOUNTED | technologies | `upgrade_library_unfailing_grit` | Dynastic Protectors | - | base data effects: unknown | - |
| UNACCOUNTED | technologies | `upgrade_official_limit` | Imperial Red Seals | - | base data effects: none | - |
| UNACCOUNTED | technologies | `upgrade_official_movement_speed` | Single Whip Reform | - | base data effects: none | - |
| UNACCOUNTED | technologies | `upgrade_official_supervise` | Regional Inspection | - | base data effects: none | - |
| UNACCOUNTED | technologies | `upgrade_official_supervise_defensive` | Military Affairs Bureau | - | base data effects: none | - |
| UNACCOUNTED | technologies | `upgrade_outpost_handcannonslits_chi` | Handcannon Slits | - | base data effects: unknown | - |
| UNACCOUNTED | technologies | `upgrade_repeater_damage_chi_ha_01` | Bolt Magazines | - | base data effects: none | - |
| ok | abilities | `meditation_gardens_depletion_bonus` | meditation_gardens_depletion_bonus | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `meditation_gardens_resource_generation` | Bounty of Solitude | mechanic: Meditation Gardens aura | the landmark's own aura, a separate blueprint: the landmark's on_built booster re-reads what it changes | [zhu_xi.scar:33](../../../../../gamemod/aoe4ai2/assets/scar/civs/zhu_xi.scar#L33), [zhu_xi.scar:30](../../../../../gamemod/aoe4ai2/assets/scar/civs/zhu_xi.scar#L30) |
| ok | abilities | `official_auto_collect_tax_chi` | official_auto_collect_tax_chi | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `official_auto_collect_tax_toggle_chi` | Automatic Tax Collection (Off) | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `official_collect_tax_target_auto_chi` | Collect Tax | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `official_drop_off_tax_target_chi` | Return Tax | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `shaolin_monk_passive_relic_gold` | Relic Gold Generation | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `swap_to_ming_dynasty` | Ming Dynasty | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `swap_to_song_dynasty` | Song Dynasty | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `swap_to_tang_dynasty` | Tang Dynasty | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `swap_to_yuan_dynasty` | Yuan Dynasty | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `toggle_jiangnan_spear` | Provincial Levy | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `toggle_jiangnan_xbow` | Ranged Specialists | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `toggle_jiangnan_yuan` | Imperial Retinue | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `toggle_jiangnan_zhuge` | City Guard | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `toggle_temple_of_the_sun_damage_chi_ha_01` | Divine Charge | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | buildings | `building_defense_keep_chi_ha_01` | Keep | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_defense_outpost_chi_ha_01` | Outpost | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_defense_palisade_chi_ha_01` | Palisade | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_defense_palisade_gate_chi_ha_01` | Palisade Gate | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_defense_tower_chi_ha_01` | Stone Wall Tower | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_defense_wall_chi_ha_01` | Stone Wall | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_defense_wall_gate_chi_ha_01` | Stone Wall Gate | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_dynasty_granary_control_chi_ha_01` | Granary | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_dynasty_pagoda_control_chi_ha_01` | Pagoda | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_dynasty_village_control_chi_ha_01` | Village | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_econ_food_control_chi_ha_01` | Mill | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_econ_market_control_chi_ha_01` | Market | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_econ_mining_camp_control_chi_ha_01` | Mining Camp | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_econ_wood_control_chi_ha_01` | Lumber Camp | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_house_control_chi_ha_01` | House | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_landmark_age1_meditation_gardens_control_chi_ha_01` | Meditation Gardens | on_built | hook: booster | [zhu_xi.scar:30](../../../../../gamemod/aoe4ai2/assets/scar/civs/zhu_xi.scar#L30) |
| ok | buildings | `building_resource_farm_chi_ha_01` | Farm | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_tech_unit_infantry_control_chi_ha_01` | Blacksmith | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_tech_university_control_chi_ha_01` | University | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_town_center_capital_chi_ha_01` | Capital Town Center | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_town_center_chi_ha_01` | Town Center | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_unit_cavalry_control_chi_ha_01` | Stable | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_unit_infantry_control_chi_ha_01` | Barracks | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_unit_naval_chi_ha_01` | Dock | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_unit_ranged_control_chi_ha_01` | Archery Range | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_unit_religious_control_chi_ha_01` | Monastery | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_unit_siege_control_chi_ha_01` | Siege Workshop | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | technologies | `upgrade_gunpowder_cost_chi` | Additional Barrels | core | stats only, none recorded | - |
| ok | technologies | `upgrade_library_crossbow_upgrade` | 10000 Bolts | core | stats only, none recorded | - |
| ok | technologies | `upgrade_library_improved_officials` | Advanced Administration | core | stats only; hp read every tick | [recorder.scar:629](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L629) |
| ok | technologies | `upgrade_naval_explosive_techniques_chi` | Thunderclap Bombs | core | stats only, none recorded | - |
| ok | technologies | `upgrade_ranged_incendiary_chi_ha_01` | Incendiary Arrows | core | stats only, none recorded | - |
| ok | technologies | `upgrade_scout_los_increase_chi` | Spyglass | core | stats only, none recorded | - |
| ok | technologies | `upgrade_siege_chemistry_chi_ha_01` | Chemistry | core | stats only, none recorded | - |
| ok | units | `unit_archer_3_chi_ha_01` | Veteran Archer | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_archer_4_chi_ha_01` | Elite Archer | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_bombard_4_chi_ha_01` | Bombard | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_cannon_4_chi_ha_01` | Cannon | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_crossbowman_3_chi_ha_01` | Crossbowman | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_crossbowman_4_chi_ha_01` | Elite Crossbowman | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_culverin_4_chi_ha_01` | Culverin | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_firelancer_2_chi_ha_01` | Early Fire Lancer | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_firelancer_3_chi_ha_01` | Fire Lancer | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_firelancer_4_chi_ha_01` | Elite Fire Lancer | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_grenadier_2_chi_ha_01` | Archer | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_grenadier_3_chi_ha_01` | Early Grenadier | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_grenadier_4_chi_ha_01` | Grenadier | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_handcannon_4_chi_ha_01` | Handcannoneer | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_horseman_2_chi_ha_01` | Horseman | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_horseman_3_chi_ha_01` | Veteran Horseman | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_horseman_4_chi_ha_01` | Elite Horseman | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_king_1_chi_ha_01` | King | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_knight_3_chi_ha_01` | Lancer | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_knight_4_chi_ha_01` | Elite Lancer | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_manatarms_2_chi_ha_01` | Early Palace Guard | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_manatarms_3_chi_ha_01` | Palace Guard | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_manatarms_4_chi_ha_01` | Elite Palace Guard | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_mangonel_3_chi_ha_01` | Mangonel | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_ming_guard_chi_ha_01` | Imperial Guard | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_monk_3_chi_ha_01` | Monk | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_monk_shaolin_3_chi_ha_01` | Shaolin Monk | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_naval_combat_ship_2_chi_ha_01` | War Junk | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_naval_combat_warship_4_chi_ha_01` | Baochuan | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_naval_fireship_3_chi_ha_01` | Explosive Junk | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_naval_fishing_boat_2_chi_ha_01` | Fishing Boat | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_naval_scout_2_chi_ha_01` | Scout Ship | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_naval_trade_ship_3_chi_ha_01` | Trade Ship | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_naval_transport_ship_2_chi_ha_01` | Transport Ship | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_naval_war_galley_3_chi_ha_01` | Junk | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_nest_of_bees_4_chi_ha_01` | Nest of Bees | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_official_1_chi_ha_01` | Imperial Official | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_repeater_crossbowman_2_chi_ha_01` | Zhuge Nu | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_repeater_crossbowman_3_chi_ha_01` | Veteran Zhuge Nu | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_repeater_crossbowman_4_chi_ha_01` | Elite Zhuge Nu | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_scout_1_chi` | Scout | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_siege_tower_3_chi_ha_01` | Siege Tower | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_spearman_1_chi_ha_01` | Spearman | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_spearman_2_chi_ha_01` | Hardened Spearman | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_spearman_3_chi_ha_01` | Veteran Spearman | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_spearman_4_chi_ha_01` | Elite Spearman | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_springald_3_chi_ha_01` | Springald | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_trade_cart_chi_ha_01` | Trader | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_trebuchet_4_cw_chi_ha_01` | Counterweight Trebuchet | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_trebuchet_4_tr_chi_ha_01` | Traction Trebuchet | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_villager_1_chi_ha_01` | Villager | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_workshop_ram_3_chi_ha_01` | Battering Ram | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_yuan_guard_4_chi_ha_01` | Yuan Raider | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |

## State-model keys

| Verdict | Key | Bound by | Read by | Code |
|---|---|---|---|---|
| UNACCOUNTED | `age1_wonders_built_chi` | Float training/chinesetrainingconditions.scar:214 | - | - |
| UNACCOUNTED | `current_dynasty_chi` | Float gameplay/chi/current_dynasty_ui.scar:601 | - | - |
| UNACCOUNTED | `district_spec_permanent_dynasty_bonuses_chi` | Bool gameplay/chi/current_dynasty_ui.scar:587 | - | - |
| UNACCOUNTED | `dynasty_1_was_completed_chi` | Bool gameplay/chi/current_dynasty_ui.scar:595 | - | - |
| UNACCOUNTED | `dynasty_2_was_completed_chi` | Bool gameplay/chi/current_dynasty_ui.scar:592 | - | - |
| UNACCOUNTED | `dynasty_3_was_completed_chi` | Bool gameplay/chi/current_dynasty_ui.scar:589 | - | - |
| ok | `additional_carry_gold_amount` | Leader.Float | trait `^unit_official`, trait `^building_.*_chi` | [zhu_xi.scar:24](../../../../../gamemod/aoe4ai2/assets/scar/civs/zhu_xi.scar#L24), [zhu_xi.scar:24](../../../../../gamemod/aoe4ai2/assets/scar/civs/zhu_xi.scar#L24) |
| ok | `jiangnan_tower_unit_index` | Entity.Int | trait `prefecture_chi_ha_01` | [zhu_xi.scar:22](../../../../../gamemod/aoe4ai2/assets/scar/civs/zhu_xi.scar#L22) |
