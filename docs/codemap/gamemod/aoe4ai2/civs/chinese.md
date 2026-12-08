# Chinese (`chinese`)

Written by the [civ audit](../../../scripts/civ-audit.md) from [`chinese.scar`](../../../../../gamemod/aoe4ai2/assets/scar/civs/chinese.scar) and base data; rerun it rather than editing this page. Slots: [civ_plugins.md](../civ_plugins.md).

## Player keys

| Key | Kind |
|---|---|
| `age1_wonders_built_chi` | float |
| `current_dynasty_chi` | float |
| `district_spec_permanent_dynasty_bonuses_chi` | bool |
| `dynasty_1_was_completed_chi` | bool |
| `dynasty_2_was_completed_chi` | bool |
| `dynasty_3_was_completed_chi` | bool |

## Traits

| Blueprint pattern | Traits | Item keys |
|---|---|---|
| `^unit_official` | - | `additional_carry_gold_amount` |
| `^building_.*_chi` | - | `additional_carry_gold_amount` |

## Veterancy

13 upgrades re-read their owner's blueprints: `upgrade_unit_archer_3`, `upgrade_unit_archer_4`, `upgrade_unit_crossbowman_4`, `upgrade_unit_firelancer_4_chi`, `upgrade_unit_horseman_3`, `upgrade_unit_horseman_4`, `upgrade_unit_knight_4`, `upgrade_unit_manatarms_4_chi`, `upgrade_unit_repeater_crossbow_3_chi`, `upgrade_unit_repeater_crossbow_4_chi`, `upgrade_unit_spearman_2`, `upgrade_unit_spearman_3`, `upgrade_unit_spearman_4`.

## Ledger

Every blueprint base data gives this race and fewer than half the races, and what handles it: UNACCOUNTED 11, core 99, key ok 7. `core` is the recorder's own rule for the category; the rules and verdicts are in [civ-audit.md](../../../scripts/civ-audit.md).

## Blueprints

| Verdict | Category | Blueprint | Name | Handled by | How | Code |
|---|---|---|---|---|---|---|
| UNACCOUNTED | abilities | `imperial_spies` | Imperial Spies | - | base data effects: unknown | - |
| UNACCOUNTED | abilities | `official_supervise_building_target_chi` | Supervise | - | base data effects: unknown | - |
| UNACCOUNTED | abilities | `tower_repair_nearby_walls_chi` | Extra Materials | - | base data effects: unknown | - |
| UNACCOUNTED | buildings | `building_landmark_age1_academy_control_chi` | Imperial Academy | - | base data effects: none | - |
| UNACCOUNTED | buildings | `building_landmark_age1_gatehouse_control_chi` | Barbican of the Sun | - | base data effects: none | - |
| UNACCOUNTED | buildings | `building_landmark_age2_clocktower_control_chi` | Astronomical Clocktower | - | base data effects: none | - |
| UNACCOUNTED | buildings | `building_landmark_age2_palace_control_chi` | Imperial Palace | - | base data effects: none | - |
| UNACCOUNTED | buildings | `building_landmark_age3_great_wall_control_rogue_chi` | Great Wall Gatehouse | - | base data effects: none | - |
| UNACCOUNTED | buildings | `building_landmark_age3_spirit_way_control_chi` | Spirit Way | - | base data effects: none | - |
| UNACCOUNTED | buildings | `building_wonder_age4_forbidden_control_chi` | Enclave of the Emperor | - | base data effects: none | - |
| UNACCOUNTED | technologies | `upgrade_outpost_handcannonslits_chi` | Handcannon Slits | - | base data effects: unknown | - |
| ok | abilities | `elite_deathrattle_chi` | Deathrattle | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `great_wall_buff_chi` | The Long Wall | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `greatwall_chi` | greatwall_chi | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `official_auto_collect_tax_chi` | official_auto_collect_tax_chi | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `official_auto_collect_tax_toggle_chi` | Automatic Tax Collection (Off) | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `official_collect_tax_target_chi` | Collect Tax | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `official_drop_off_tax_target_chi` | Return Tax | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `spirit_way` | Spirit Way Ancestors | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | buildings | `building_defense_keep_chi` | Keep | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_defense_outpost_chi` | Outpost | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_defense_palisade_chi` | Palisade | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_defense_palisade_gate_chi` | Palisade Gate | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_defense_tower_chi` | Stone Wall Tower | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_defense_wall_chi` | Stone Wall | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_defense_wall_gate_chi` | Stone Wall Gate | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_dynasty_granary_control_chi` | Granary | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_dynasty_pagoda_control_chi` | Pagoda | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_dynasty_village_control_chi` | Village | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_econ_food_control_chi` | Mill | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_econ_market_control_chi` | Market | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_econ_mining_camp_control_chi` | Mining Camp | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_econ_wood_control_chi` | Lumber Camp | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_house_control_chi` | House | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_resource_farm_chi` | Farm | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_tech_unit_infantry_control_chi` | Blacksmith | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_tech_university_control_chi` | University | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_town_center_capital_chi` | Capital Town Center | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_town_center_chi` | Town Center | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_unit_cavalry_control_chi` | Stable | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_unit_infantry_control_chi` | Barracks | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_unit_naval_chi` | Dock | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_unit_ranged_control_chi` | Archery Range | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_unit_religious_control_chi` | Monastery | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_unit_siege_control_chi` | Siege Workshop | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | technologies | `upgrade_dynasty_econ_bonus_chi` | Ancient Techniques | core | stats only, none recorded | - |
| ok | technologies | `upgrade_gunpowder_cost_chi` | Additional Barrels | core | stats only, none recorded | - |
| ok | technologies | `upgrade_gunpowder_damage_chi` | Pyrotechnics | core | stats only, none recorded | - |
| ok | technologies | `upgrade_imperial_examinations_chi` | Imperial Examinations | core | stats only, none recorded | - |
| ok | technologies | `upgrade_manatarms_battle_hardened_chi` | Battle Hardened | core | stats only; hp read every tick | [recorder.scar:629](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L629) |
| ok | technologies | `upgrade_naval_explosive_techniques_chi` | Thunderclap Bombs | core | stats only, none recorded | - |
| ok | technologies | `upgrade_reload_drills_chi` | Reload Drills | core | stats only, none recorded | - |
| ok | technologies | `upgrade_scout_los_increase_chi` | Spyglass | core | stats only, none recorded | - |
| ok | technologies | `upgrade_wall_repair_chi` | Extra Materials | core | stats only, none recorded | - |
| ok | units | `unit_archer_4_chi` | Elite Archer | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_bombard_4_chi` | Bombard | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_bombard_4_clocktower_chi` | Clocktower Bombard | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_cannon_4_chi` | Cannon | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_crossbowman_3_chi` | Crossbowman | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_crossbowman_4_chi` | Elite Crossbowman | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_culverin_4_chi` | Culverin | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_firelancer_3_chi` | Fire Lancer | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_firelancer_4_chi` | Elite Fire Lancer | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_grenadier_2_chi` | Archer | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_grenadier_3_chi` | Archer | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_grenadier_4_chi` | Grenadier | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_handcannon_4_chi` | Handcannoneer | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_horseman_2_chi` | Horseman | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_horseman_3_chi` | Veteran Horseman | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_horseman_4_chi` | Elite Horseman | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_king_1_chi` | King | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_knight_3_chi` | Lancer | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_knight_4_chi` | Elite Lancer | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_manatarms_3_chi` | Palace Guard | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_manatarms_4_chi` | Elite Palace Guard | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_mangonel_3_chi` | Mangonel | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_mangonel_3_clocktower_chi` | Clocktower Mangonel | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_militia_cmp_chi` | Militia | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_monk_3_chi` | Monk | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_naval_combat_ship_2_chi` | War Junk | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_naval_combat_warship_4_chi` | Baochuan | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_naval_fireship_3_chi` | Explosive Junk | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_naval_fishing_boat_2_chi` | Fishing Boat | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_naval_scout_2_chi` | Scout Ship | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_naval_trade_ship_3_chi` | Trade Ship | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_naval_transport_ship_2_chi` | Transport Ship | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_naval_war_galley_3_chi` | Junk | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_nest_of_bees_4_chi` | Nest of Bees | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_nest_of_bees_4_clocktower_chi` | Clocktower Nest of Bees | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_official_1_chi` | Imperial Official | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_ram_3_clocktower_chi` | Clocktower Battering Ram | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_repeater_crossbowman_2_chi` | Zhuge Nu | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_repeater_crossbowman_3_chi` | Veteran Zhuge Nu | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_repeater_crossbowman_4_chi` | Elite Zhuge Nu | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_scout_1_chi` | Scout | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_siege_tower_3_chi` | Siege Tower | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_spearman_1_chi` | Spearman | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_spearman_2_chi` | Hardened Spearman | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_spearman_3_chi` | Veteran Spearman | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_spearman_4_chi` | Elite Spearman | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_springald_3_chi` | Springald | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_springald_3_clocktower_chi` | Clocktower Springald | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_supply_cart_chi` | Trader with Supplies | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_trade_cart_chi` | Trader | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_trebuchet_4_cw_chi` | Counterweight Trebuchet | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_trebuchet_4_cw_clocktower_chi` | Clocktower Counterweight Trebuchet | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_trebuchet_4_tr_chi` | Traction Trebuchet | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_trebuchet_4_tr_clocktower_chi` | Clocktower Traction Trebuchet | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_villager_1_chi` | Villager | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_workshop_ram_3_chi` | Battering Ram | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |

## State-model keys

| Verdict | Key | Bound by | Read by | Code |
|---|---|---|---|---|
| ok | `additional_carry_gold_amount` | Leader.Float | trait `^unit_official`, trait `^building_.*_chi` | [chinese.scar:31](../../../../../gamemod/aoe4ai2/assets/scar/civs/chinese.scar#L31), [chinese.scar:31](../../../../../gamemod/aoe4ai2/assets/scar/civs/chinese.scar#L31) |
| ok | `age1_wonders_built_chi` | Float training/chinesetrainingconditions.scar:214 | player_keys | [chinese.scar:23](../../../../../gamemod/aoe4ai2/assets/scar/civs/chinese.scar#L23) |
| ok | `current_dynasty_chi` | Float gameplay/chi/current_dynasty_ui.scar:601 | player_keys | [chinese.scar:22](../../../../../gamemod/aoe4ai2/assets/scar/civs/chinese.scar#L22) |
| ok | `district_spec_permanent_dynasty_bonuses_chi` | Bool gameplay/chi/current_dynasty_ui.scar:587 | player_keys | [chinese.scar:24](../../../../../gamemod/aoe4ai2/assets/scar/civs/chinese.scar#L24) |
| ok | `dynasty_1_was_completed_chi` | Bool gameplay/chi/current_dynasty_ui.scar:595 | player_keys | [chinese.scar:25](../../../../../gamemod/aoe4ai2/assets/scar/civs/chinese.scar#L25) |
| ok | `dynasty_2_was_completed_chi` | Bool gameplay/chi/current_dynasty_ui.scar:592 | player_keys | [chinese.scar:26](../../../../../gamemod/aoe4ai2/assets/scar/civs/chinese.scar#L26) |
| ok | `dynasty_3_was_completed_chi` | Bool gameplay/chi/current_dynasty_ui.scar:589 | player_keys | [chinese.scar:27](../../../../../gamemod/aoe4ai2/assets/scar/civs/chinese.scar#L27) |
