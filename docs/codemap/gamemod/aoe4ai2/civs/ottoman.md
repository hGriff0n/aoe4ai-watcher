# Ottoman (`ottoman`)

Written by the [civ audit](../../../scripts/civ-audit.md) from [`ottoman.scar`](../../../../../gamemod/aoe4ai2/assets/scar/civs/ottoman.scar) and base data; rerun it rather than editing this page. Slots: [civ_plugins.md](../civ_plugins.md).

Every blueprint base data gives this race and fewer than half the races, under the code that handles it: Unaccounted 13, Hooks: spawners 1, Veterancy 13, Nothing to record 1, Core: units 47, Core: buildings 24, Core: abilities 27, Core: stat technologies 5.

## Unaccounted

Nothing in the mod claims these: a plugin slot, a mechanic or a core rule must. Details are base data's effects.

| Blueprint | Category | Name | Base data effects |
|---|---|---|---|
| `building_landmark_age1_han_caravanserai_ott` | buildings | Sultanhani Trade Network | none |
| `building_landmark_age2_tophane_armory_ott` | buildings | Mehmed Imperial Armory | none |
| `building_landmark_age2_topkapi_palace_ott` | buildings | Istanbul Imperial Palace | none |
| `building_landmark_age3_istanbul_observatory_ott` | buildings | Istanbul Observatory | none |
| `building_landmark_age3_kilitbahir_castle_ott` | buildings | Sea Gate Castle | none |
| `building_wonder_age4_blue_mosque_ott` | buildings | Azure Mosque | none |
| `sipahi_stamina_ott` | abilities | Fortitude | attackSpeed, unknown |
| `upgrade_imperial_janissary_company_ott` | technologies | Janissary Company | none |
| `upgrade_imperial_manned_siege_ott` | technologies | Siege Crews | none |
| `upgrade_imperial_military_campus_ott` | technologies | Military Campus | none |
| `upgrade_imperial_military_training_ott` | technologies | Advanced Academy | none |
| `upgrade_imperial_trader_capacity_ott` | technologies | Trade Bags | none |
| `upgrade_keep_great_bombard` | technologies | Great Bombard Emplacement | none |

## Hooks: spawners

A landmark that spawns world-owned nodes no spawn event reports (2026-12-02): the ground within k.radius is searched at its pulses, every k.every s, for node blueprints containing k.match, adding the ones not yet polled, until k.want are found (nil: while it stands). Code: [civ.scar:148](../../../../../gamemod/aoe4ai2/assets/scar/civs/civ.scar#L148).

| Blueprint | Category | Name | Details | Entry |
|---|---|---|---|---|
| `building_landmark_age1_cifte_minareli_medrese_ott` | buildings | Twin Minaret Medrese | on_built `every=10, match=cifte_orchard, radius=20, want=4`: grows 4 orchards (berry bushes) one by one, about 40 s apart | [ottoman.scar:30](../../../../../gamemod/aoe4ai2/assets/scar/civs/ottoman.scar#L30) |

## Veterancy

Every `veterancy` entry becomes an `on_upgrade` hook (`load_plugins`) that re-reads every blueprint of the upgrade's owner for a few ticks. Code: [recorder.scar:1244](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1244), [recorder.scar:1263](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1263).

| Blueprint | Category | Name | Entry |
|---|---|---|---|
| `upgrade_unit_archer_3` | upgrades | Upgrade to Veteran | [ottoman.scar:34](../../../../../gamemod/aoe4ai2/assets/scar/civs/ottoman.scar#L34) |
| `upgrade_unit_archer_4` | upgrades | Upgrade to Elite | [ottoman.scar:35](../../../../../gamemod/aoe4ai2/assets/scar/civs/ottoman.scar#L35) |
| `upgrade_unit_crossbowman_4` | upgrades | Upgrade to Elite | [ottoman.scar:36](../../../../../gamemod/aoe4ai2/assets/scar/civs/ottoman.scar#L36) |
| `upgrade_unit_handcannon_4_ott` | upgrades | Upgrade to Elite | [ottoman.scar:37](../../../../../gamemod/aoe4ai2/assets/scar/civs/ottoman.scar#L37) |
| `upgrade_unit_horsearcher_3_ott` | upgrades | Upgrade to Veteran | [ottoman.scar:38](../../../../../gamemod/aoe4ai2/assets/scar/civs/ottoman.scar#L38) |
| `upgrade_unit_horsearcher_4_ott` | upgrades | Upgrade to Elite | [ottoman.scar:39](../../../../../gamemod/aoe4ai2/assets/scar/civs/ottoman.scar#L39) |
| `upgrade_unit_horseman_3_ott` | upgrades | Upgrade to Veteran | [ottoman.scar:40](../../../../../gamemod/aoe4ai2/assets/scar/civs/ottoman.scar#L40) |
| `upgrade_unit_horseman_4_ott` | upgrades | Upgrade to Elite | [ottoman.scar:41](../../../../../gamemod/aoe4ai2/assets/scar/civs/ottoman.scar#L41) |
| `upgrade_unit_knight_4` | upgrades | Upgrade to Elite | [ottoman.scar:42](../../../../../gamemod/aoe4ai2/assets/scar/civs/ottoman.scar#L42) |
| `upgrade_unit_manatarms_4` | upgrades | Upgrade to Elite | [ottoman.scar:43](../../../../../gamemod/aoe4ai2/assets/scar/civs/ottoman.scar#L43) |
| `upgrade_unit_spearman_2` | upgrades | Upgrade to Hardened | [ottoman.scar:44](../../../../../gamemod/aoe4ai2/assets/scar/civs/ottoman.scar#L44) |
| `upgrade_unit_spearman_3` | upgrades | Upgrade to Veteran | [ottoman.scar:45](../../../../../gamemod/aoe4ai2/assets/scar/civs/ottoman.scar#L45) |
| `upgrade_unit_spearman_4` | upgrades | Upgrade to Elite | [ottoman.scar:46](../../../../../gamemod/aoe4ai2/assets/scar/civs/ottoman.scar#L46) |

## Nothing to record

Listed in `none_needed`, each with why; the recorder doesn't report them as unknown civ content (`check_known`). Code: [recorder.scar:1253](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1253).

| Blueprint | Category | Name | Details | Entry |
|---|---|---|---|---|
| `upgrade_unit_religious_tithe_barn_4_ott` | technologies | Tithe Barns | Tithe Barns: a technology, not a unit upgrade | [ottoman.scar:50](../../../../../gamemod/aoe4ai2/assets/scar/civs/ottoman.scar#L50) |

## Core: units

Every player's squads are read in full every tick. Code: [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889).

| Blueprint | Category | Name |
|---|---|---|
| `unit_archer_2_ott` | units | Archer |
| `unit_archer_3_ott` | units | Veteran Archer |
| `unit_archer_4_ott` | units | Elite Archer |
| `unit_bombard_4_ott` | units | Bombard |
| `unit_cannon_4_ott` | units | Cannon |
| `unit_crossbowman_3_ott` | units | Crossbowman |
| `unit_crossbowman_4_ott` | units | Elite Crossbowman |
| `unit_culverin_4_ott` | units | Culverin |
| `unit_great_bombard_3_ott` | units | Great Bombard |
| `unit_great_bombard_4_ott` | units | Great Bombard |
| `unit_handcannon_3_ott` | units | Janissary |
| `unit_handcannon_4_ott` | units | Elite Janissary |
| `unit_horsearcher_2_ott` | units | Akinji |
| `unit_horsearcher_3_ott` | units | Veteran Akinji |
| `unit_horsearcher_4_ott` | units | Elite Akinji |
| `unit_horseman_2_ott` | units | Sipahi |
| `unit_horseman_3_ott` | units | Veteran Sipahi |
| `unit_horseman_4_ott` | units | Elite Sipahi |
| `unit_king_1_ott` | units | King |
| `unit_knight_3_ott` | units | Lancer |
| `unit_knight_4_ott` | units | Elite Lancer |
| `unit_manatarms_3_ott` | units | Man-at-Arms |
| `unit_manatarms_4_ott` | units | Elite Man-at-Arms |
| `unit_mangonel_3_ott` | units | Mangonel |
| `unit_mehter_2_ott` | units | Mehter |
| `unit_monk_3_ott` | units | Imam |
| `unit_naval_combat_ship_2_ott` | units | Hulk |
| `unit_naval_combat_warship_4_ott` | units | Carrack |
| `unit_naval_dhow_2_ott` | units | Dhow |
| `unit_naval_fireship_3_ott` | units | Demolition Ship |
| `unit_naval_fishing_boat_2_ott` | units | Fishing Boat |
| `unit_naval_galleass_4_ott` | units | Grand Galley |
| `unit_naval_trade_ship_3_ott` | units | Trade Ship |
| `unit_naval_transport_ship_2_ott` | units | Transport Ship |
| `unit_ribauldequin_4_ott` | units | Ribauldequin |
| `unit_scout_1_ott` | units | Scout |
| `unit_siege_tower_3_ott` | units | Siege Tower |
| `unit_spearman_1_ott` | units | Spearman |
| `unit_spearman_2_ott` | units | Hardened Spearman |
| `unit_spearman_3_ott` | units | Veteran Spearman |
| `unit_spearman_4_ott` | units | Elite Spearman |
| `unit_springald_3_ott` | units | Springald |
| `unit_trade_cart_ott` | units | Trader |
| `unit_trebuchet_4_cw_ott` | units | Counterweight Trebuchet |
| `unit_trebuchet_4_tr_ott` | units | Traction Trebuchet |
| `unit_villager_1_ott` | units | Villager |
| `unit_workshop_ram_3_ott` | units | Battering Ram |

## Core: buildings

Every player's buildings are read in full every tick, and a finished construction re-reads its owner's blueprints. Landmarks and wonders are left to hooks. Code: [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300).

| Blueprint | Category | Name |
|---|---|---|
| `building_defense_keep_ott` | buildings | Keep |
| `building_defense_outpost_ott` | buildings | Outpost |
| `building_defense_palisade_gate_ott` | buildings | Palisade Gate |
| `building_defense_palisade_ott` | buildings | Palisade |
| `building_defense_tower_ott` | buildings | Stone Wall Tower |
| `building_defense_wall_gate_ott` | buildings | Stone Wall Gate |
| `building_defense_wall_ott` | buildings | Stone Wall |
| `building_econ_food_ott` | buildings | Mill |
| `building_econ_market_ott` | buildings | Market |
| `building_econ_mining_camp_ott` | buildings | Mining Camp |
| `building_econ_wood_ott` | buildings | Lumber Camp |
| `building_house_ott` | buildings | House |
| `building_military_school_ott` | buildings | Military School |
| `building_resource_farm_ott` | buildings | Farm |
| `building_tech_unit_infantry_ott` | buildings | Blacksmith |
| `building_tech_university_ott` | buildings | University |
| `building_town_center_capital_ott` | buildings | Capital Town Center |
| `building_town_center_ott` | buildings | Town Center |
| `building_unit_cavalry_ott` | buildings | Stable |
| `building_unit_infantry_ott` | buildings | Barracks |
| `building_unit_naval_ott` | buildings | Dock |
| `building_unit_ranged_ott` | buildings | Archery Range |
| `building_unit_religious_ott` | buildings | Mosque |
| `building_unit_siege_ott` | buildings | Siege Workshop |

## Core: abilities

Every ability event re-reads its executer's blueprint. Abilities with an effect base data can't name are left to plugins. Code: [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313).

| Blueprint | Category | Name |
|---|---|---|
| `cant_pickup_relic_sul` | abilities | (translation not found) (undefined) |
| `galleass_production_buff_ott` | abilities | galleass_production_buff_ott |
| `grand_galley_archer_production_ott` | abilities | Archer Training |
| `grand_galley_crossbow_production_ott` | abilities | Crossbow Training |
| `grand_galley_handcannon_production_ott` | abilities | Janissary Training |
| `grand_galley_horsearcher_production_ott` | abilities | Akinji Training |
| `grand_galley_horsemen_production_ott` | abilities | Sipahi Training |
| `grand_galley_knight_production_ott` | abilities | Lancer Training |
| `grand_galley_manatarms_production_ott` | abilities | Man-at-Arms Training |
| `grand_galley_mehter_production_ott` | abilities | Mehter Training |
| `grand_galley_spearmen_production_ott` | abilities | Spearman Training |
| `grand_galley_weapon_activation_ott` | abilities | Man the Guns (On) |
| `imperial_council_manager_ott` | abilities | imperial_council_manager_ott |
| `infantry_repair` | abilities | Patch Job |
| `janissary_formation_ott` | abilities | janissary_formation_ott |
| `keep_trader_speed_boost_aura_ott` | abilities | Trade Protection |
| `mehter_attack_buff_ott` | abilities | Attack Drums |
| `mehter_default_formation_ott` | abilities | Mehter Speed Bonus |
| `mehter_melee_armor_buff_ott` | abilities | Melee Defense Drums |
| `mehter_ranged_armor_buff_ott` | abilities | Ranged Defense Drums |
| `military_school_production_mod_ott` | abilities | military_school_production_mod_ott |
| `monk_formation_heal_ott` | abilities | Field Work |
| `sea_gate_defence_dmg_ott` | abilities | Sea Gate Castle |
| `siege_hold_unload_ott` | abilities | Unload Garrison |
| `siege_unload_all_ott` | abilities | Ungarrison All Units |
| `sipahi_weapon_change_ott` | abilities | sipahi_weapon_change_ott |
| `university_blacksmith_influence_ott` | abilities | Blacksmith and University Influence |

## Core: stat technologies

Base data names every effect, and each is a stat: hp (`hitpoints`) and resources (`goldGeneration`) are read every tick, the rest isn't recorded. Details are the effects. Code: [recorder.scar:629](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L629), [recorder.scar:1038](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1038).

| Blueprint | Category | Name | Details |
|---|---|---|---|
| `upgrade_anatolian_hills_ott` | technologies | Anatolian Hills | goldGatherRate, stoneGatherRate |
| `upgrade_imperial_mehter_drums_ott` | technologies | Mehter Drums | moveSpeed |
| `upgrade_imperial_monk_formation_ott` | technologies | Field Work | healingRate |
| `upgrade_naval_imperial_fleet_ott` | technologies | Imperial Fleet | moveSpeed, productionSpeed |
| `upgrade_ranged_janissary_guns_ott` | technologies | Janissary Guns | rangedAttack |
