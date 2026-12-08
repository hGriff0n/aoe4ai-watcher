# HRE (`hre`)

Written by the [civ audit](../../../scripts/civ-audit.md) from [`hre.scar`](../../../../../gamemod/aoe4ai2/assets/scar/civs/hre.scar) and base data; rerun it rather than editing this page. Slots: [civ_plugins.md](../civ_plugins.md).

## Player keys

| Key | Kind |
|---|---|
| `black_rider_count` | int |

## Currencies

| Key |
|---|
| `militia_hre` |

## Nothing to record (`none_needed`)

| Blueprint | Why |
|---|---|
| `upgrade_unit_religious_herbal_medicine_4_hre` | Herbal Medicine: a technology, not a unit upgrade |
| `upgrade_unit_religious_piety_4_hre` | Piety: a technology, not a unit upgrade |
| `upgrade_unit_religious_tithe_barn_4_hre` | Tithe Barns: a technology, not a unit upgrade |

## Veterancy

12 upgrades re-read their owner's blueprints: `upgrade_unit_archer_3`, `upgrade_unit_archer_4`, `upgrade_unit_crossbowman_4`, `upgrade_unit_horseman_3`, `upgrade_unit_horseman_4`, `upgrade_unit_knight_4`, `upgrade_unit_landsknecht_4_hre`, `upgrade_unit_manatarms_3_hre`, `upgrade_unit_manatarms_4_hre`, `upgrade_unit_spearman_2`, `upgrade_unit_spearman_3`, `upgrade_unit_spearman_4`.

## Ledger

Every blueprint base data gives this race and fewer than half the races, and what handles it: UNACCOUNTED 8, core 93, key ok 1, none_needed 3. `core` is the recorder's own rule for the category; the rules and verdicts are in [civ-audit.md](../../../scripts/civ-audit.md).

## Blueprints

| Verdict | Category | Blueprint | Name | Handled by | How | Code |
|---|---|---|---|---|---|---|
| UNACCOUNTED | buildings | `building_landmark_age1_imperial_palace_of_paderborn_hre` | Meinwerk Palace | - | base data effects: none | - |
| UNACCOUNTED | buildings | `building_landmark_age1_palantine_chapel_hre` | Aachen Chapel | - | base data effects: none | - |
| UNACCOUNTED | buildings | `building_landmark_age2_bamberg_cathedral_hre` | Regnitz Cathedral | - | base data effects: none | - |
| UNACCOUNTED | buildings | `building_landmark_age2_nuremberg_castle_hre` | Burgrave Palace | - | base data effects: none | - |
| UNACCOUNTED | buildings | `building_landmark_age3_eltz_castle_hre` | Elzbach Palace | - | base data effects: none | - |
| UNACCOUNTED | buildings | `building_landmark_age3_hohenzollern_castle_hre` | Palace of Swabia | - | base data effects: none | - |
| UNACCOUNTED | buildings | `building_wonder_age4_glucksburg_castle_hre` | Great Palace of Flensburg | - | base data effects: none | - |
| UNACCOUNTED | technologies | `upgrade_benediction_hre` | Cistercian Abbeys | - | base data effects: none | - |
| ok | abilities | `aachen_inspire_aoe_disabled_hre` | Mass Inspire | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `auto_heal_inspire_toggle_fre` | Automatic Heal/Inspire (Off) | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `cant_pickup_relic_hre` | (translation not found) (undefined) | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `caracole_hre` | Caracole | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `elzbach_influence_hre` | Elzbach Palace Influence | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `flame_douse_hre` | Flame Douse | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `influence_auto_repair_hre` | Emergency Repairs | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `inspired_infantry_hre` | Inspired Warriors | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `inspired_villager_hre` | Inspired | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `keep_tc_influence_hre` | Keep and Town Center Influence | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `landsknecht_charge_stagger_hre` | Furious Charge | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `monastery_inspire_aoe_hre` | Cistercian Abbeys | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `monk_inspire_target_hre` | Holy Inspiration | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `relic_dock_bonus_hre` | Relic Garrisoned in Docks | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `relic_tower_keep_bonus_hre` | Relic Garrisoned in Defensive Structures | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | buildings | `building_defense_keep_hre` | Keep | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_defense_outpost_hre` | Outpost | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_defense_palisade_gate_hre` | Palisade Gate | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_defense_palisade_hre` | Palisade | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_defense_tower_hre` | Stone Wall Tower | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_defense_wall_gate_hre` | Stone Wall Gate | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_defense_wall_hre` | Stone Wall | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_econ_food_control_hre` | Mill | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_econ_market_control_hre` | Market | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_econ_mining_camp_control_hre` | Mining Camp | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_econ_wood_control_hre` | Lumber Camp | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_house_control_hre` | House | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_resource_farm_hre` | Farm | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_tech_unit_infantry_control_hre` | Blacksmith | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_tech_university_control_hre` | University | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_town_center_capital_hre` | Capital Town Center | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_town_center_hre` | Town Center | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_unit_cavalry_control_hre` | Stable | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_unit_infantry_control_hre` | Barracks | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_unit_naval_hre` | Dock | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_unit_ranged_control_hre` | Archery Range | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_unit_religious_control_hre` | Monastery | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_unit_siege_control_hre` | Siege Workshop | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | technologies | `upgrade_building_fire_armor_hre` | Slate and Stone Construction | core | stats only, none recorded | - |
| ok | technologies | `upgrade_devoutness_hre` | Devoutness | core | stats only, none recorded | - |
| ok | technologies | `upgrade_inspired_infantry_hre` | Inspired Warriors | core | stats only, none recorded | - |
| ok | technologies | `upgrade_knight_barding_hre` | Steel Barding | core | stats only, none recorded | - |
| ok | technologies | `upgrade_man_at_arms_maces_hre` | Heavy Maces | core | stats only, none recorded | - |
| ok | technologies | `upgrade_man_at_arms_two_handed_hre` | Two-Handed Weapons | core | stats only, none recorded | - |
| ok | technologies | `upgrade_naval_firestations_hre` | Fire Stations | core | stats only, none recorded | - |
| ok | technologies | `upgrade_reinforced_defenses_hre` | Reinforced Defenses | core | stats only; hp read every tick | [recorder.scar:629](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L629) |
| ok | technologies | `upgrade_spear_horseman_damage_hre` | Awl Pikes | core | stats only, none recorded | - |
| ok | technologies | `upgrade_unit_religious_herbal_medicine_4_hre` | Herbal Medicine | none_needed | Herbal Medicine: a technology, not a unit upgrade | [hre.scar:41](../../../../../gamemod/aoe4ai2/assets/scar/civs/hre.scar#L41) |
| ok | technologies | `upgrade_unit_religious_piety_4_hre` | Piety | none_needed | Piety: a technology, not a unit upgrade | [hre.scar:42](../../../../../gamemod/aoe4ai2/assets/scar/civs/hre.scar#L42) |
| ok | technologies | `upgrade_unit_religious_tithe_barn_4_hre` | Tithe Barns | none_needed | Tithe Barns: a technology, not a unit upgrade | [hre.scar:43](../../../../../gamemod/aoe4ai2/assets/scar/civs/hre.scar#L43) |
| ok | units | `unit_archer_2_hre` | Archer | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_archer_3_hre` | Veteran Archer | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_archer_4_hre` | Elite Archer | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_black_rider_hre` | Black Rider | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_bombard_4_hre` | Bombard | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_cannon_4_hre` | Cannon | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_crossbowman_3_hre` | Crossbowman | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_crossbowman_4_hre` | Elite Crossbowman | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_culverin_4_hre` | Culverin | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_handcannon_4_hre` | Handcannoneer | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_horseman_2_hre` | Horseman | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_horseman_3_hre` | Veteran Horseman | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_horseman_4_hre` | Elite Horseman | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_king_1_hre` | King | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_knight_3_hre` | Knight | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_knight_4_hre` | Elite Knight | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_landsknecht_3_hre` | Landsknecht | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_landsknecht_4_hre` | Elite Landsknecht | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_landsknecht_mercenaries_hre` | Landsknecht Mercenaries | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_landsknecht_mercenary_3_hre_cmp` | German Mercenary | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_manatarms_2_hre` | Early Man-at-Arms | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_manatarms_3_hre` | Man-at-Arms | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_manatarms_4_hre` | Elite Man-at-Arms | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_mangonel_3_hre` | Mangonel | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_monk_1_hre` | Prelate | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_naval_combat_ship_2_hre` | Hulk | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_naval_combat_warship_4_hre` | Carrack | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_naval_fireship_3_hre` | Demolition Ship | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_naval_fishing_boat_2_hre` | Fishing Boat | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_naval_scout_2_hre` | Scout Ship | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_naval_trade_ship_3_hre` | Trade Ship | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_naval_transport_ship_2_hre` | Transport Ship | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_naval_war_galley_3_hre` | Galley | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_ribauldequin_4_hre` | Ribauldequin | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_scout_1_hre` | Scout | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_siege_tower_3_hre` | Siege Tower | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_spearman_1_hre` | Spearman | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_spearman_2_hre` | Hardened Spearman | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_spearman_3_hre` | Veteran Spearman | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_spearman_4_hre` | Elite Spearman | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_springald_3_hre` | Springald | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_trade_cart_hre` | Trader | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_trebuchet_4_cw_hre` | Counterweight Trebuchet | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_trebuchet_4_tr_hre` | Traction Trebuchet | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_villager_1_hre` | Villager | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_workshop_ram_3_hre` | Battering Ram | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |

## State-model keys

| Verdict | Key | Bound by | Read by | Code |
|---|---|---|---|---|
| ok | `black_rider_count` | LocalPlayer.Int | player_keys | [hre.scar:21](../../../../../gamemod/aoe4ai2/assets/scar/civs/hre.scar#L21) |
