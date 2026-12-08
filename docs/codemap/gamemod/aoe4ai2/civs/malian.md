# Malian (`malian`)

Written by the [civ audit](../../../scripts/civ-audit.md) from [`malian.scar`](../../../../../gamemod/aoe4ai2/assets/scar/civs/malian.scar) and base data; rerun it rather than editing this page. Slots: [civ_plugins.md](../civ_plugins.md).

Every blueprint base data gives this race and fewer than half the races, under the code that handles it: Unaccounted 12, Veterancy 15, Nothing to record 1, Core: units 50, Core: buildings 25, Core: abilities 10, Core: stat technologies 7.

## Unaccounted

Nothing in the mod claims these: a plugin slot, a mechanic or a core rule must. Details are base data's effects.

| Blueprint | Category | Name | Base data effects |
|---|---|---|---|
| `activate_stealth_mal` | abilities | Activate Stealth | unknown |
| `building_landmark_age1_landmarka_mal` | buildings | Saharan Trade Network | none |
| `building_landmark_age1_landmarkb_mal` | buildings | Mansa Quarry | none |
| `building_landmark_age2_landmarkc_control_mal` | buildings | Grand Fulani Corral | none |
| `building_landmark_age2_landmarkd_control_mal` | buildings | Farimba Garrison | none |
| `building_landmark_age3_landmarke_mal` | buildings | Griot Bara | none |
| `building_landmark_age3_landmarkf_mal` | buildings | Fort of the Huntress | none |
| `building_wonder_age4_great_mosque_control_mal` | buildings | Great Mosque | none |
| `stealth_landmark_aura_mal` | abilities | Huntress' Stealth | unknown |
| `upgrade_banco_repairs_mal` | technologies | Banco Repairs | none |
| `upgrade_naval_mounted_guns` | technologies | Mounted Guns | none |
| `upgrade_outpost_javelin_slit_mal` | technologies | Javelin Emplacement | none |

## Veterancy

Every `veterancy` entry becomes an `on_upgrade` hook (`load_plugins`) that re-reads every blueprint of the upgrade's owner for a few ticks. Code: [recorder.scar:1244](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1244), [recorder.scar:1263](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1263).

| Blueprint | Category | Name | Entry |
|---|---|---|---|
| `upgrade_unit_archer_3_mal` | upgrades | Upgrade to Veteran | [malian.scar:27](../../../../../gamemod/aoe4ai2/assets/scar/civs/malian.scar#L27) |
| `upgrade_unit_archer_4_mal` | upgrades | Upgrade to Elite | [malian.scar:28](../../../../../gamemod/aoe4ai2/assets/scar/civs/malian.scar#L28) |
| `upgrade_unit_freebornwarrior_4_mal` | upgrades | Upgrade to Elite | [malian.scar:29](../../../../../gamemod/aoe4ai2/assets/scar/civs/malian.scar#L29) |
| `upgrade_unit_horseman_3_mal` | upgrades | Upgrade to Veteran | [malian.scar:30](../../../../../gamemod/aoe4ai2/assets/scar/civs/malian.scar#L30) |
| `upgrade_unit_horseman_4_mal` | upgrades | Upgrade to Elite | [malian.scar:31](../../../../../gamemod/aoe4ai2/assets/scar/civs/malian.scar#L31) |
| `upgrade_unit_javelin_3_mal` | upgrades | Upgrade to Veteran | [malian.scar:32](../../../../../gamemod/aoe4ai2/assets/scar/civs/malian.scar#L32) |
| `upgrade_unit_javelin_4_mal` | upgrades | Upgrade to Elite | [malian.scar:33](../../../../../gamemod/aoe4ai2/assets/scar/civs/malian.scar#L33) |
| `upgrade_unit_mansa_musofadi_3_mal` | upgrades | Upgrade to Veteran | [malian.scar:34](../../../../../gamemod/aoe4ai2/assets/scar/civs/malian.scar#L34) |
| `upgrade_unit_mansa_musofadi_4_mal` | upgrades | Upgrade to Elite | [malian.scar:35](../../../../../gamemod/aoe4ai2/assets/scar/civs/malian.scar#L35) |
| `upgrade_unit_scout_mal_2` | upgrades | Warrior Scout | [malian.scar:36](../../../../../gamemod/aoe4ai2/assets/scar/civs/malian.scar#L36) |
| `upgrade_unit_scout_mal_3` | upgrades | Veteran Warrior Scout | [malian.scar:37](../../../../../gamemod/aoe4ai2/assets/scar/civs/malian.scar#L37) |
| `upgrade_unit_scout_mal_4` | upgrades | Elite Warrior Scout | [malian.scar:38](../../../../../gamemod/aoe4ai2/assets/scar/civs/malian.scar#L38) |
| `upgrade_unit_spearman_2_mal` | upgrades | Upgrade to Hardened | [malian.scar:39](../../../../../gamemod/aoe4ai2/assets/scar/civs/malian.scar#L39) |
| `upgrade_unit_spearman_3_mal` | upgrades | Upgrade to Veteran | [malian.scar:40](../../../../../gamemod/aoe4ai2/assets/scar/civs/malian.scar#L40) |
| `upgrade_unit_spearman_4_mal` | upgrades | Upgrade to Elite | [malian.scar:41](../../../../../gamemod/aoe4ai2/assets/scar/civs/malian.scar#L41) |

## Nothing to record

Listed in `none_needed`, each with why; the recorder doesn't report them as unknown civ content (`check_known`). Code: [recorder.scar:1253](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1253).

| Blueprint | Category | Name | Details | Entry |
|---|---|---|---|---|
| `upgrade_unit_religious_tithe_barn_4_mal` | technologies | Tithe Barns | Tithe Barns: a technology, not a unit upgrade | [malian.scar:45](../../../../../gamemod/aoe4ai2/assets/scar/civs/malian.scar#L45) |

## Core: units

Every player's squads are read in full every tick. Code: [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889).

| Blueprint | Category | Name |
|---|---|---|
| `unit_archer_2_mal` | units | Archer |
| `unit_archer_3_mal` | units | Veteran Archer |
| `unit_archer_4_mal` | units | Elite Archer |
| `unit_bombard_4_mal` | units | Bombard |
| `unit_cannon_4_mal` | units | Cannon |
| `unit_culverin_4_mal` | units | Culverin |
| `unit_freebornwarrior_3_mal` | units | Freeborn Warrior |
| `unit_freebornwarrior_4_mal` | units | Elite Freeborn Warrior |
| `unit_gbeto_2_mal` | units | Musofadi Warrior |
| `unit_gbeto_3_mal` | units | Veteran Musofadi Warrior |
| `unit_gbeto_4_mal` | units | Elite Musofadi Warrior |
| `unit_handcannon_4_mal` | units | Musofadi Gunner |
| `unit_horseman_2_mal` | units | Sofa |
| `unit_horseman_3_mal` | units | Veteran Sofa |
| `unit_horseman_4_mal` | units | Elite Sofa |
| `unit_javelin_2_mal` | units | Javelin Thrower |
| `unit_javelin_3_mal` | units | Veteran Javelin Thrower |
| `unit_javelin_4_mal` | units | Elite Javelin Thrower |
| `unit_king_1_mal` | units | King |
| `unit_mangonel_3_mal` | units | Mangonel |
| `unit_mansa_javelin_2_mal` | units | Mansa Javelineer |
| `unit_mansa_javelin_3_mal` | units | Veteran Mansa Javelineer |
| `unit_mansa_javelin_4_mal` | units | Elite Mansa Javelineer |
| `unit_mansa_musofadi_2_mal` | units | Mansa Musofadi Warrior |
| `unit_mansa_musofadi_3_mal` | units | Veteran Mansa Musofadi Warrior |
| `unit_mansa_musofadi_4_mal` | units | Elite Mansa Musofadi Warrior |
| `unit_monk_3_mal` | units | Imam |
| `unit_naval_combat_ship_2_mal` | units | War Canoe |
| `unit_naval_fireship_3_mal` | units | Demolition Ship |
| `unit_naval_fishing_boat_2_mal` | units | Fishing Boat |
| `unit_naval_light_combat_ship_2_mal` | units | Hunting Canoe |
| `unit_naval_scout_2_mal` | units | Scout Ship |
| `unit_naval_trade_ship_3_mal` | units | Trade Ship |
| `unit_naval_transport_ship_2_mal` | units | Transport Ship |
| `unit_ribauldequin_4_mal` | units | Ribauldequin |
| `unit_scout_1_mal` | units | Vanguard Scout |
| `unit_scout_2_mal` | units | Warrior Scout |
| `unit_scout_3_mal` | units | Veteran Warrior Scout |
| `unit_scout_4_mal` | units | Elite Warrior Scout |
| `unit_siege_tower_3_mal` | units | Siege Tower |
| `unit_spearman_1_mal` | units | Donso |
| `unit_spearman_2_mal` | units | Hardened Donso |
| `unit_spearman_3_mal` | units | Veteran Donso |
| `unit_spearman_4_mal` | units | Elite Donso |
| `unit_springald_3_mal` | units | Springald |
| `unit_trade_cart_mal` | units | Trader |
| `unit_trebuchet_4_cw_mal` | units | Counterweight Trebuchet |
| `unit_trebuchet_4_tr_mal` | units | Traction Trebuchet |
| `unit_villager_1_mal` | units | Villager |
| `unit_workshop_ram_3_mal` | units | Battering Ram |

## Core: buildings

Every player's buildings are read in full every tick, and a finished construction re-reads its owner's blueprints. Landmarks and wonders are left to hooks. Code: [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300).

| Blueprint | Category | Name |
|---|---|---|
| `building_defense_keep_mal` | buildings | Keep |
| `building_defense_outpost_mal` | buildings | Toll Outpost |
| `building_defense_palisade_gate_mal` | buildings | Palisade Gate |
| `building_defense_palisade_mal` | buildings | Palisade |
| `building_defense_tower_mal` | buildings | Stone Wall Tower |
| `building_defense_wall_gate_mal` | buildings | Stone Wall Gate |
| `building_defense_wall_mal` | buildings | Stone Wall |
| `building_econ_food_mal` | buildings | Mill |
| `building_econ_market_mal` | buildings | Market |
| `building_econ_mining_camp_mal` | buildings | Mining Camp |
| `building_econ_ranch_mal` | buildings | Cattle Ranch |
| `building_econ_wood_mal` | buildings | Lumber Camp |
| `building_house_mal` | buildings | House |
| `building_open_pit_mine_small_mal` | buildings | Pit Mine |
| `building_resource_farm_mal` | buildings | Farm |
| `building_tech_unit_infantry_mal` | buildings | Blacksmith |
| `building_tech_university_mal` | buildings | Madrasa |
| `building_town_center_capital_mal` | buildings | Capital Town Center |
| `building_town_center_mal` | buildings | Town Center |
| `building_unit_cavalry_mal` | buildings | Stable |
| `building_unit_infantry_mal` | buildings | Barracks |
| `building_unit_naval_mal` | buildings | Dock |
| `building_unit_ranged_mal` | buildings | Archery Range |
| `building_unit_religious_mal` | buildings | Mosque |
| `building_unit_siege_mal` | buildings | Siege Workshop |

## Core: abilities

Every ability event re-reads its executer's blueprint. Abilities with an effect base data can't name are left to plugins. Code: [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313).

| Blueprint | Category | Name |
|---|---|---|
| `book_trade_mal` | abilities | Manuscript Trade |
| `docks_speed_bonus_mal` | abilities | Coastal Navigation |
| `donso_javelin_throw_mal` | abilities | donso_javelin_throw_mal |
| `festival_food_mal` | abilities | Food Festival |
| `festival_military_mal` | abilities | Military Festival |
| `festival_siege_mal` | abilities | Siege Festival |
| `gbeto_ambush_buff_mal` | abilities | First Strike |
| `gbeto_ambush_mal` | abilities | gbeto_ambush_mal |
| `local_knowledge_healing_mal` | abilities | Local Knowledge |
| `sofa_speed_aura_mal` | abilities | Farima Leadership |

## Core: stat technologies

Base data names every effect, and each is a stat: hp (`hitpoints`) and resources (`goldGeneration`) are read every tick, the rest isn't recorded. Details are the effects. Code: [recorder.scar:629](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L629), [recorder.scar:1038](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1038).

| Blueprint | Category | Name | Details |
|---|---|---|---|
| `upgrade_archer_poison_arrow_mal` | technologies | Poisoned Arrows | rangedAttack |
| `upgrade_donso_precision_training_mal` | technologies | Precision Training | as above |
| `upgrade_naval_javelin_ships_mal` | technologies | Canoe Tactics | as above |
| `upgrade_scout_los_increase_mal` | technologies | Spyglass | lineOfSight |
| `upgrade_sofa_armor_mal` | technologies | Imported Armor | meleeArmor, rangedArmor |
| `upgrade_sofa_farima_leadership_mal` | technologies | Farima Leadership | moveSpeed |
| `upgrade_stealth_healing_mal` | technologies | Local Knowledge | healingRate |
