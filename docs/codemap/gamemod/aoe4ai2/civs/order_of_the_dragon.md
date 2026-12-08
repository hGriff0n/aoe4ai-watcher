# Order of the Dragon (`hre_ha_01`)

Written by the [civ audit](../../../scripts/civ-audit.md) from [`order_of_the_dragon.scar`](../../../../../gamemod/aoe4ai2/assets/scar/civs/order_of_the_dragon.scar) and base data; rerun it rather than editing this page. Slots: [civ_plugins.md](../civ_plugins.md).

Every blueprint base data gives this race and fewer than half the races, and every state-model key of it, mapped to what handles it in the mod: UNACCOUNTED 12, core 81, none_needed 2, veterancy 12. `core` is the recorder's own rule for the category; the rules are in [civ-audit.md](../../../scripts/civ-audit.md).

| Blueprint or key | Category | Name | Handled by | How | Code |
|---|---|---|---|---|---|
| `building_landmark_age1_imperial_palace_of_paderborn_hre_ha_01` | buildings | Meinwerk Palace | UNACCOUNTED | base data effects: none | - |
| `building_landmark_age1_palantine_chapel_hre_ha_01` | buildings | Aachen Chapel | UNACCOUNTED | base data effects: none | - |
| `building_landmark_age2_bamberg_cathedral_hre_ha_01` | buildings | Regnitz Cathedral | UNACCOUNTED | base data effects: none | - |
| `building_landmark_age2_nuremberg_castle_hre_ha_01` | buildings | Burgrave Palace | UNACCOUNTED | base data effects: none | - |
| `building_landmark_age3_eltz_castle_hre_ha_01` | buildings | Elzbach Palace | UNACCOUNTED | base data effects: none | - |
| `building_landmark_age3_hohenzollern_castle_hre_ha_01` | buildings | Palace of Swabia | UNACCOUNTED | base data effects: none | - |
| `building_wonder_age4_glucksburg_castle_hre_ha_01` | buildings | Great Palace of Flensburg | UNACCOUNTED | base data effects: none | - |
| `upgrade_archer_armor_hre_ha_01` | technologies | Scale Armor | UNACCOUNTED | base data effects: none | - |
| `upgrade_dragon_fire_hre_ha_01` | technologies | Heavy Torches | UNACCOUNTED | base data effects: none | - |
| `upgrade_golden_cuirass_hre_ha_01` | technologies | Golden Cuirass | UNACCOUNTED | base data effects: unknown | - |
| `upgrade_knight_war_horses_hre_ha_01` | technologies | War Horses | UNACCOUNTED | base data effects: unknown | - |
| `upgrade_zornhau_hre_ha_01` | technologies | Zornhau | UNACCOUNTED | base data effects: unknown | - |
| `cant_pickup_relic_hre` | abilities | (translation not found) (undefined) | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| `dragon_knight_war_horses_hre_ha_01` | abilities | Dragon War Horse | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| `influence_auto_repair_hre` | abilities | Emergency Repairs | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| `inspired_infantry_hre` | abilities | Inspired Warriors | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| `inspired_villager_hre_ha_01` | abilities | Inspired | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| `manatarms_golden_cuirass_hre_ha_01` | abilities | Golden Cuirass | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| `monk_inspire_target_hre_ha_01` | abilities | Holy Inspiration | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| `relic_dock_bonus_hre` | abilities | Relic Garrisoned in Docks | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| `relic_tower_keep_bonus_hre` | abilities | Relic Garrisoned in Defensive Structures | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| `building_defense_keep_hre_ha_01` | buildings | Keep | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_defense_outpost_hre_ha_01` | buildings | Outpost | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_defense_palisade_gate_hre_ha_01` | buildings | Palisade Gate | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_defense_palisade_hre_ha_01` | buildings | Palisade | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_defense_tower_hre_ha_01` | buildings | Stone Wall Tower | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_defense_wall_gate_hre_ha_01` | buildings | Stone Wall Gate | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_defense_wall_hre_ha_01` | buildings | Stone Wall | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_econ_food_control_hre_ha_01` | buildings | Mill | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_econ_market_control_hre_ha_01` | buildings | Market | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_econ_mining_camp_control_hre_ha_01` | buildings | Mining Camp | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_econ_wood_control_hre_ha_01` | buildings | Lumber Camp | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_house_control_hre_ha_01` | buildings | House | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_resource_farm_hre_ha_01` | buildings | Farm | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_tech_unit_infantry_control_hre_ha_01` | buildings | Blacksmith | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_tech_university_control_hre_ha_01` | buildings | University | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_town_center_capital_hre_ha_01` | buildings | Capital Town Center | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_town_center_hre_ha_01` | buildings | Town Center | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_unit_cavalry_control_hre_ha_01` | buildings | Stable | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_unit_infantry_control_hre_ha_01` | buildings | Barracks | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_unit_naval_hre_ha_01` | buildings | Dock | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_unit_ranged_control_hre_ha_01` | buildings | Archery Range | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_unit_religious_control_hre_ha_01` | buildings | Monastery | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_unit_siege_control_hre_ha_01` | buildings | Siege Workshop | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `upgrade_building_fire_armor_hre` | technologies | Slate and Stone Construction | core | stats only, none recorded | - |
| `upgrade_crossbow_siege_damage_hre_ha_01` | technologies | Bodkin Bolts | core | stats only, none recorded | - |
| `upgrade_inspired_infantry_hre` | technologies | Inspired Warriors | core | stats only, none recorded | - |
| `upgrade_naval_firestations_hre` | technologies | Fire Stations | core | stats only, none recorded | - |
| `upgrade_reinforced_defenses_hre` | technologies | Reinforced Defenses | core | stats only; hp read every tick | [recorder.scar:629](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L629) |
| `upgrade_unit_religious_herbal_medicine_4_hre` | technologies | Herbal Medicine | none_needed | Herbal Medicine: a technology, not a unit upgrade | [order_of_the_dragon.scar:38](../../../../../gamemod/aoe4ai2/assets/scar/civs/order_of_the_dragon.scar#L38) |
| `upgrade_unit_religious_piety_4_hre` | technologies | Piety | none_needed | Piety: a technology, not a unit upgrade | [order_of_the_dragon.scar:39](../../../../../gamemod/aoe4ai2/assets/scar/civs/order_of_the_dragon.scar#L39) |
| `unit_archer_2_hre_ha_01` | units | Gilded Archer | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_archer_3_hre_ha_01` | units | Veteran Gilded Archer | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_archer_4_hre_ha_01` | units | Elite Gilded Archer | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_bombard_4_hre_ha_01` | units | Bombard | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_cannon_4_hre_ha_01` | units | Cannon | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_crossbowman_3_hre_ha_01` | units | Gilded Crossbowman | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_crossbowman_4_hre_ha_01` | units | Elite Gilded Crossbowman | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_culverin_4_hre_ha_01` | units | Culverin | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_handcannon_4_hre_ha_01` | units | Gilded Handcannoneer | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_horseman_2_hre_ha_01` | units | Gilded Horseman | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_horseman_3_hre_ha_01` | units | Veteran Gilded Horseman | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_horseman_4_hre_ha_01` | units | Elite Gilded Horseman | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_king_1_hre_ha_01` | units | King | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_knight_3_hre_ha_01` | units | Gilded Knight | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_knight_4_hre_ha_01` | units | Elite Gilded Knight | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_landsknecht_3_hre_ha_01` | units | Gilded Landsknecht | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_landsknecht_4_hre_ha_01` | units | Elite Gilded Landsknecht | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_landsknecht_mercenaries_hre_ha_01` | units | Landsknecht Mercenaries | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_manatarms_2_hre_ha_01` | units | Early Gilded Man-at-Arms | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_manatarms_3_hre_ha_01` | units | Gilded Man-at-Arms | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_manatarms_4_hre_ha_01` | units | Elite Gilded Man-at-Arms | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_mangonel_3_hre_ha_01` | units | Mangonel | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_monk_1_hre_ha_01` | units | Prelate | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_naval_combat_ship_2_hre_ha_01` | units | Hulk | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_naval_combat_warship_4_hre_ha_01` | units | Carrack | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_naval_fireship_3_hre_ha_01` | units | Demolition Ship | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_naval_fishing_boat_2_hre_ha_01` | units | Fishing Boat | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_naval_scout_2_hre_ha_01` | units | Scout Ship | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_naval_trade_ship_3_hre_ha_01` | units | Trade Ship | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_naval_transport_ship_2_hre_ha_01` | units | Transport Ship | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_naval_war_galley_3_hre_ha_01` | units | Galley | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_ribauldequin_4_hre_ha_01` | units | Ribauldequin | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_scout_1_hre_ha_01` | units | Scout | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_siege_tower_3_hre_ha_01` | units | Siege Tower | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_spearman_1_hre_ha_01` | units | Gilded Spearman | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_spearman_2_hre_ha_01` | units | Hardened Gilded Spearman | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_spearman_3_hre_ha_01` | units | Veteran Gilded Spearman | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_spearman_4_hre_ha_01` | units | Elite Gilded Spearman | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_springald_3_hre_ha_01` | units | Springald | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_trade_cart_hre_ha_01` | units | Trader | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_trebuchet_4_cw_hre_ha_01` | units | Counterweight Trebuchet | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_trebuchet_4_tr_hre_ha_01` | units | Traction Trebuchet | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_villager_1_hre_ha_01` | units | Gilded Villager | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_workshop_ram_3_hre_ha_01` | units | Battering Ram | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `upgrade_unit_archer_3_hre_ha_01` | upgrades |  | veterancy | re-reads its owner's blueprints | [order_of_the_dragon.scar:23](../../../../../gamemod/aoe4ai2/assets/scar/civs/order_of_the_dragon.scar#L23) |
| `upgrade_unit_archer_4_hre_ha_01` | upgrades |  | veterancy | re-reads its owner's blueprints | [order_of_the_dragon.scar:24](../../../../../gamemod/aoe4ai2/assets/scar/civs/order_of_the_dragon.scar#L24) |
| `upgrade_unit_crossbowman_4_hre_ha_01` | upgrades |  | veterancy | re-reads its owner's blueprints | [order_of_the_dragon.scar:25](../../../../../gamemod/aoe4ai2/assets/scar/civs/order_of_the_dragon.scar#L25) |
| `upgrade_unit_horseman_3_hre_ha_01` | upgrades |  | veterancy | re-reads its owner's blueprints | [order_of_the_dragon.scar:26](../../../../../gamemod/aoe4ai2/assets/scar/civs/order_of_the_dragon.scar#L26) |
| `upgrade_unit_horseman_4_hre_ha_01` | upgrades |  | veterancy | re-reads its owner's blueprints | [order_of_the_dragon.scar:27](../../../../../gamemod/aoe4ai2/assets/scar/civs/order_of_the_dragon.scar#L27) |
| `upgrade_unit_knight_4_hre_ha_01` | upgrades |  | veterancy | re-reads its owner's blueprints | [order_of_the_dragon.scar:28](../../../../../gamemod/aoe4ai2/assets/scar/civs/order_of_the_dragon.scar#L28) |
| `upgrade_unit_landsknecht_4_hre_ha_01` | upgrades |  | veterancy | re-reads its owner's blueprints | [order_of_the_dragon.scar:29](../../../../../gamemod/aoe4ai2/assets/scar/civs/order_of_the_dragon.scar#L29) |
| `upgrade_unit_manatarms_3_hre_ha_01` | upgrades |  | veterancy | re-reads its owner's blueprints | [order_of_the_dragon.scar:30](../../../../../gamemod/aoe4ai2/assets/scar/civs/order_of_the_dragon.scar#L30) |
| `upgrade_unit_manatarms_4_hre_ha_01` | upgrades |  | veterancy | re-reads its owner's blueprints | [order_of_the_dragon.scar:31](../../../../../gamemod/aoe4ai2/assets/scar/civs/order_of_the_dragon.scar#L31) |
| `upgrade_unit_spearman_2_hre_ha_01` | upgrades |  | veterancy | re-reads its owner's blueprints | [order_of_the_dragon.scar:32](../../../../../gamemod/aoe4ai2/assets/scar/civs/order_of_the_dragon.scar#L32) |
| `upgrade_unit_spearman_3_hre_ha_01` | upgrades |  | veterancy | re-reads its owner's blueprints | [order_of_the_dragon.scar:33](../../../../../gamemod/aoe4ai2/assets/scar/civs/order_of_the_dragon.scar#L33) |
| `upgrade_unit_spearman_4_hre_ha_01` | upgrades |  | veterancy | re-reads its owner's blueprints | [order_of_the_dragon.scar:34](../../../../../gamemod/aoe4ai2/assets/scar/civs/order_of_the_dragon.scar#L34) |
