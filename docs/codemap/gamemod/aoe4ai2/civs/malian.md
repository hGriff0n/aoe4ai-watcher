# Malian (`malian`)

Written by the [civ audit](../../../scripts/civ-audit.md) from [`malian.scar`](../../../../../gamemod/aoe4ai2/assets/scar/civs/malian.scar) and base data; rerun it rather than editing this page. Slots: [civ_plugins.md](../civ_plugins.md).

## Traits

| Blueprint pattern | Traits | Item keys |
|---|---|---|
| `outpost_mal` | - | `tolls_max` |
| `landmarka_mal` | - | `tolls_max` |

## Nothing to record (`none_needed`)

| Blueprint | Why |
|---|---|
| `upgrade_unit_religious_tithe_barn_4_mal` | Tithe Barns: a technology, not a unit upgrade |

## Veterancy

15 upgrades re-read their owner's blueprints: `upgrade_unit_archer_3_mal`, `upgrade_unit_archer_4_mal`, `upgrade_unit_freebornwarrior_4_mal`, `upgrade_unit_horseman_3_mal`, `upgrade_unit_horseman_4_mal`, `upgrade_unit_javelin_3_mal`, `upgrade_unit_javelin_4_mal`, `upgrade_unit_mansa_musofadi_3_mal`, `upgrade_unit_mansa_musofadi_4_mal`, `upgrade_unit_scout_mal_2`, `upgrade_unit_scout_mal_3`, `upgrade_unit_scout_mal_4`, `upgrade_unit_spearman_2_mal`, `upgrade_unit_spearman_3_mal`, `upgrade_unit_spearman_4_mal`.

## Ledger

Every blueprint base data gives this race and fewer than half the races, and what handles it: UNACCOUNTED 12, core 92, key ok 1, none_needed 1. `core` is the recorder's own rule for the category; the rules and verdicts are in [civ-audit.md](../../../scripts/civ-audit.md).

## Blueprints

| Verdict | Category | Blueprint | Name | Handled by | How | Code |
|---|---|---|---|---|---|---|
| UNACCOUNTED | abilities | `activate_stealth_mal` | Activate Stealth | - | base data effects: unknown | - |
| UNACCOUNTED | abilities | `stealth_landmark_aura_mal` | Huntress' Stealth | - | base data effects: unknown | - |
| UNACCOUNTED | buildings | `building_landmark_age1_landmarka_mal` | Saharan Trade Network | - | base data effects: none | - |
| UNACCOUNTED | buildings | `building_landmark_age1_landmarkb_mal` | Mansa Quarry | - | base data effects: none | - |
| UNACCOUNTED | buildings | `building_landmark_age2_landmarkc_control_mal` | Grand Fulani Corral | - | base data effects: none | - |
| UNACCOUNTED | buildings | `building_landmark_age2_landmarkd_control_mal` | Farimba Garrison | - | base data effects: none | - |
| UNACCOUNTED | buildings | `building_landmark_age3_landmarke_mal` | Griot Bara | - | base data effects: none | - |
| UNACCOUNTED | buildings | `building_landmark_age3_landmarkf_mal` | Fort of the Huntress | - | base data effects: none | - |
| UNACCOUNTED | buildings | `building_wonder_age4_great_mosque_control_mal` | Great Mosque | - | base data effects: none | - |
| UNACCOUNTED | technologies | `upgrade_banco_repairs_mal` | Banco Repairs | - | base data effects: none | - |
| UNACCOUNTED | technologies | `upgrade_naval_mounted_guns` | Mounted Guns | - | base data effects: none | - |
| UNACCOUNTED | technologies | `upgrade_outpost_javelin_slit_mal` | Javelin Emplacement | - | base data effects: none | - |
| ok | abilities | `book_trade_mal` | Manuscript Trade | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `docks_speed_bonus_mal` | Coastal Navigation | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `donso_javelin_throw_mal` | donso_javelin_throw_mal | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `festival_food_mal` | Food Festival | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `festival_military_mal` | Military Festival | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `festival_siege_mal` | Siege Festival | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `gbeto_ambush_buff_mal` | First Strike | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `gbeto_ambush_mal` | gbeto_ambush_mal | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `local_knowledge_healing_mal` | Local Knowledge | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `sofa_speed_aura_mal` | Farima Leadership | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | buildings | `building_defense_keep_mal` | Keep | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_defense_outpost_mal` | Toll Outpost | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_defense_palisade_gate_mal` | Palisade Gate | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_defense_palisade_mal` | Palisade | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_defense_tower_mal` | Stone Wall Tower | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_defense_wall_gate_mal` | Stone Wall Gate | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_defense_wall_mal` | Stone Wall | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_econ_food_mal` | Mill | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_econ_market_mal` | Market | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_econ_mining_camp_mal` | Mining Camp | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_econ_ranch_mal` | Cattle Ranch | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_econ_wood_mal` | Lumber Camp | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_house_mal` | House | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_open_pit_mine_small_mal` | Pit Mine | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_resource_farm_mal` | Farm | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_tech_unit_infantry_mal` | Blacksmith | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_tech_university_mal` | Madrasa | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_town_center_capital_mal` | Capital Town Center | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_town_center_mal` | Town Center | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_unit_cavalry_mal` | Stable | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_unit_infantry_mal` | Barracks | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_unit_naval_mal` | Dock | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_unit_ranged_mal` | Archery Range | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_unit_religious_mal` | Mosque | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_unit_siege_mal` | Siege Workshop | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | technologies | `upgrade_archer_poison_arrow_mal` | Poisoned Arrows | core | stats only, none recorded | - |
| ok | technologies | `upgrade_donso_precision_training_mal` | Precision Training | core | stats only, none recorded | - |
| ok | technologies | `upgrade_naval_javelin_ships_mal` | Canoe Tactics | core | stats only, none recorded | - |
| ok | technologies | `upgrade_scout_los_increase_mal` | Spyglass | core | stats only, none recorded | - |
| ok | technologies | `upgrade_sofa_armor_mal` | Imported Armor | core | stats only, none recorded | - |
| ok | technologies | `upgrade_sofa_farima_leadership_mal` | Farima Leadership | core | stats only, none recorded | - |
| ok | technologies | `upgrade_stealth_healing_mal` | Local Knowledge | core | stats only, none recorded | - |
| ok | technologies | `upgrade_unit_religious_tithe_barn_4_mal` | Tithe Barns | none_needed | Tithe Barns: a technology, not a unit upgrade | [malian.scar:45](../../../../../gamemod/aoe4ai2/assets/scar/civs/malian.scar#L45) |
| ok | units | `unit_archer_2_mal` | Archer | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_archer_3_mal` | Veteran Archer | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_archer_4_mal` | Elite Archer | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_bombard_4_mal` | Bombard | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_cannon_4_mal` | Cannon | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_culverin_4_mal` | Culverin | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_freebornwarrior_3_mal` | Freeborn Warrior | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_freebornwarrior_4_mal` | Elite Freeborn Warrior | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_gbeto_2_mal` | Musofadi Warrior | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_gbeto_3_mal` | Veteran Musofadi Warrior | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_gbeto_4_mal` | Elite Musofadi Warrior | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_handcannon_4_mal` | Musofadi Gunner | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_horseman_2_mal` | Sofa | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_horseman_3_mal` | Veteran Sofa | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_horseman_4_mal` | Elite Sofa | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_javelin_2_mal` | Javelin Thrower | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_javelin_3_mal` | Veteran Javelin Thrower | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_javelin_4_mal` | Elite Javelin Thrower | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_king_1_mal` | King | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_mangonel_3_mal` | Mangonel | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_mansa_javelin_2_mal` | Mansa Javelineer | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_mansa_javelin_3_mal` | Veteran Mansa Javelineer | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_mansa_javelin_4_mal` | Elite Mansa Javelineer | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_mansa_musofadi_2_mal` | Mansa Musofadi Warrior | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_mansa_musofadi_3_mal` | Veteran Mansa Musofadi Warrior | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_mansa_musofadi_4_mal` | Elite Mansa Musofadi Warrior | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_monk_3_mal` | Imam | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_naval_combat_ship_2_mal` | War Canoe | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_naval_fireship_3_mal` | Demolition Ship | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_naval_fishing_boat_2_mal` | Fishing Boat | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_naval_light_combat_ship_2_mal` | Hunting Canoe | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_naval_scout_2_mal` | Scout Ship | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_naval_trade_ship_3_mal` | Trade Ship | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_naval_transport_ship_2_mal` | Transport Ship | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_ribauldequin_4_mal` | Ribauldequin | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_scout_1_mal` | Vanguard Scout | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_scout_2_mal` | Warrior Scout | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_scout_3_mal` | Veteran Warrior Scout | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_scout_4_mal` | Elite Warrior Scout | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_siege_tower_3_mal` | Siege Tower | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_spearman_1_mal` | Donso | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_spearman_2_mal` | Hardened Donso | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_spearman_3_mal` | Veteran Donso | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_spearman_4_mal` | Elite Donso | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_springald_3_mal` | Springald | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_trade_cart_mal` | Trader | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_trebuchet_4_cw_mal` | Counterweight Trebuchet | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_trebuchet_4_tr_mal` | Traction Trebuchet | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_villager_1_mal` | Villager | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_workshop_ram_3_mal` | Battering Ram | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |

## State-model keys

| Verdict | Key | Bound by | Read by | Code |
|---|---|---|---|---|
| ok | `tolls_max` | Leader.Float | trait `outpost_mal`, trait `landmarka_mal` | [malian.scar:22](../../../../../gamemod/aoe4ai2/assets/scar/civs/malian.scar#L22), [malian.scar:22](../../../../../gamemod/aoe4ai2/assets/scar/civs/malian.scar#L22) |
