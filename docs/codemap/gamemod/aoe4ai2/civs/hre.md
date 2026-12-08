# HRE (`hre`)

Written by the [civ audit](../../../scripts/civ-audit.md) from [`hre.scar`](../../../../../gamemod/aoe4ai2/assets/scar/civs/hre.scar) and base data; rerun it rather than editing this page. Slots: [civ_plugins.md](../civ_plugins.md).

Every blueprint base data gives this race and fewer than half the races, under the code that handles it: Unaccounted 8, Veterancy 12, Nothing to record 3, Core: units 46, Core: buildings 23, Core: abilities 15, Core: stat technologies 9.

## Unaccounted

Nothing in the mod claims these: a plugin slot, a mechanic or a core rule must. Details are base data's effects.

| Blueprint | Category | Name | Base data effects |
|---|---|---|---|
| `building_landmark_age1_imperial_palace_of_paderborn_hre` | buildings | Meinwerk Palace | none |
| `building_landmark_age1_palantine_chapel_hre` | buildings | Aachen Chapel | none |
| `building_landmark_age2_bamberg_cathedral_hre` | buildings | Regnitz Cathedral | none |
| `building_landmark_age2_nuremberg_castle_hre` | buildings | Burgrave Palace | none |
| `building_landmark_age3_eltz_castle_hre` | buildings | Elzbach Palace | none |
| `building_landmark_age3_hohenzollern_castle_hre` | buildings | Palace of Swabia | none |
| `building_wonder_age4_glucksburg_castle_hre` | buildings | Great Palace of Flensburg | none |
| `upgrade_benediction_hre` | technologies | Cistercian Abbeys | none |

## Veterancy

Every `veterancy` entry becomes an `on_upgrade` hook (`load_plugins`) that re-reads every blueprint of the upgrade's owner for a few ticks. Code: [recorder.scar:1244](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1244), [recorder.scar:1263](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1263).

| Blueprint | Category | Name | Entry |
|---|---|---|---|
| `upgrade_unit_archer_3` | upgrades | Upgrade to Veteran | [hre.scar:26](../../../../../gamemod/aoe4ai2/assets/scar/civs/hre.scar#L26) |
| `upgrade_unit_archer_4` | upgrades | Upgrade to Elite | [hre.scar:27](../../../../../gamemod/aoe4ai2/assets/scar/civs/hre.scar#L27) |
| `upgrade_unit_crossbowman_4` | upgrades | Upgrade to Elite | [hre.scar:28](../../../../../gamemod/aoe4ai2/assets/scar/civs/hre.scar#L28) |
| `upgrade_unit_horseman_3` | upgrades | Upgrade to Veteran | [hre.scar:29](../../../../../gamemod/aoe4ai2/assets/scar/civs/hre.scar#L29) |
| `upgrade_unit_horseman_4` | upgrades | Upgrade to Elite | [hre.scar:30](../../../../../gamemod/aoe4ai2/assets/scar/civs/hre.scar#L30) |
| `upgrade_unit_knight_4` | upgrades | Upgrade to Elite | [hre.scar:31](../../../../../gamemod/aoe4ai2/assets/scar/civs/hre.scar#L31) |
| `upgrade_unit_landsknecht_4_hre` | upgrades | Upgrade to Elite | [hre.scar:32](../../../../../gamemod/aoe4ai2/assets/scar/civs/hre.scar#L32) |
| `upgrade_unit_manatarms_3_hre` | upgrades | Upgrade to Man-at-Arms | [hre.scar:33](../../../../../gamemod/aoe4ai2/assets/scar/civs/hre.scar#L33) |
| `upgrade_unit_manatarms_4_hre` | upgrades | Upgrade to Elite | [hre.scar:34](../../../../../gamemod/aoe4ai2/assets/scar/civs/hre.scar#L34) |
| `upgrade_unit_spearman_2` | upgrades | Upgrade to Hardened | [hre.scar:35](../../../../../gamemod/aoe4ai2/assets/scar/civs/hre.scar#L35) |
| `upgrade_unit_spearman_3` | upgrades | Upgrade to Veteran | [hre.scar:36](../../../../../gamemod/aoe4ai2/assets/scar/civs/hre.scar#L36) |
| `upgrade_unit_spearman_4` | upgrades | Upgrade to Elite | [hre.scar:37](../../../../../gamemod/aoe4ai2/assets/scar/civs/hre.scar#L37) |

## Nothing to record

Listed in `none_needed`, each with why; the recorder doesn't report them as unknown civ content (`check_known`). Code: [recorder.scar:1253](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1253).

| Blueprint | Category | Name | Details | Entry |
|---|---|---|---|---|
| `upgrade_unit_religious_herbal_medicine_4_hre` | technologies | Herbal Medicine | Herbal Medicine: a technology, not a unit upgrade | [hre.scar:41](../../../../../gamemod/aoe4ai2/assets/scar/civs/hre.scar#L41) |
| `upgrade_unit_religious_piety_4_hre` | technologies | Piety | Piety: a technology, not a unit upgrade | [hre.scar:42](../../../../../gamemod/aoe4ai2/assets/scar/civs/hre.scar#L42) |
| `upgrade_unit_religious_tithe_barn_4_hre` | technologies | Tithe Barns | Tithe Barns: a technology, not a unit upgrade | [hre.scar:43](../../../../../gamemod/aoe4ai2/assets/scar/civs/hre.scar#L43) |

## Core: units

Every player's squads are read in full every tick. Code: [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889).

| Blueprint | Category | Name |
|---|---|---|
| `unit_archer_2_hre` | units | Archer |
| `unit_archer_3_hre` | units | Veteran Archer |
| `unit_archer_4_hre` | units | Elite Archer |
| `unit_black_rider_hre` | units | Black Rider |
| `unit_bombard_4_hre` | units | Bombard |
| `unit_cannon_4_hre` | units | Cannon |
| `unit_crossbowman_3_hre` | units | Crossbowman |
| `unit_crossbowman_4_hre` | units | Elite Crossbowman |
| `unit_culverin_4_hre` | units | Culverin |
| `unit_handcannon_4_hre` | units | Handcannoneer |
| `unit_horseman_2_hre` | units | Horseman |
| `unit_horseman_3_hre` | units | Veteran Horseman |
| `unit_horseman_4_hre` | units | Elite Horseman |
| `unit_king_1_hre` | units | King |
| `unit_knight_3_hre` | units | Knight |
| `unit_knight_4_hre` | units | Elite Knight |
| `unit_landsknecht_3_hre` | units | Landsknecht |
| `unit_landsknecht_4_hre` | units | Elite Landsknecht |
| `unit_landsknecht_mercenaries_hre` | units | Landsknecht Mercenaries |
| `unit_landsknecht_mercenary_3_hre_cmp` | units | German Mercenary |
| `unit_manatarms_2_hre` | units | Early Man-at-Arms |
| `unit_manatarms_3_hre` | units | Man-at-Arms |
| `unit_manatarms_4_hre` | units | Elite Man-at-Arms |
| `unit_mangonel_3_hre` | units | Mangonel |
| `unit_monk_1_hre` | units | Prelate |
| `unit_naval_combat_ship_2_hre` | units | Hulk |
| `unit_naval_combat_warship_4_hre` | units | Carrack |
| `unit_naval_fireship_3_hre` | units | Demolition Ship |
| `unit_naval_fishing_boat_2_hre` | units | Fishing Boat |
| `unit_naval_scout_2_hre` | units | Scout Ship |
| `unit_naval_trade_ship_3_hre` | units | Trade Ship |
| `unit_naval_transport_ship_2_hre` | units | Transport Ship |
| `unit_naval_war_galley_3_hre` | units | Galley |
| `unit_ribauldequin_4_hre` | units | Ribauldequin |
| `unit_scout_1_hre` | units | Scout |
| `unit_siege_tower_3_hre` | units | Siege Tower |
| `unit_spearman_1_hre` | units | Spearman |
| `unit_spearman_2_hre` | units | Hardened Spearman |
| `unit_spearman_3_hre` | units | Veteran Spearman |
| `unit_spearman_4_hre` | units | Elite Spearman |
| `unit_springald_3_hre` | units | Springald |
| `unit_trade_cart_hre` | units | Trader |
| `unit_trebuchet_4_cw_hre` | units | Counterweight Trebuchet |
| `unit_trebuchet_4_tr_hre` | units | Traction Trebuchet |
| `unit_villager_1_hre` | units | Villager |
| `unit_workshop_ram_3_hre` | units | Battering Ram |

## Core: buildings

Every player's buildings are read in full every tick, and a finished construction re-reads its owner's blueprints. Landmarks and wonders are left to hooks. Code: [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300).

| Blueprint | Category | Name |
|---|---|---|
| `building_defense_keep_hre` | buildings | Keep |
| `building_defense_outpost_hre` | buildings | Outpost |
| `building_defense_palisade_gate_hre` | buildings | Palisade Gate |
| `building_defense_palisade_hre` | buildings | Palisade |
| `building_defense_tower_hre` | buildings | Stone Wall Tower |
| `building_defense_wall_gate_hre` | buildings | Stone Wall Gate |
| `building_defense_wall_hre` | buildings | Stone Wall |
| `building_econ_food_control_hre` | buildings | Mill |
| `building_econ_market_control_hre` | buildings | Market |
| `building_econ_mining_camp_control_hre` | buildings | Mining Camp |
| `building_econ_wood_control_hre` | buildings | Lumber Camp |
| `building_house_control_hre` | buildings | House |
| `building_resource_farm_hre` | buildings | Farm |
| `building_tech_unit_infantry_control_hre` | buildings | Blacksmith |
| `building_tech_university_control_hre` | buildings | University |
| `building_town_center_capital_hre` | buildings | Capital Town Center |
| `building_town_center_hre` | buildings | Town Center |
| `building_unit_cavalry_control_hre` | buildings | Stable |
| `building_unit_infantry_control_hre` | buildings | Barracks |
| `building_unit_naval_hre` | buildings | Dock |
| `building_unit_ranged_control_hre` | buildings | Archery Range |
| `building_unit_religious_control_hre` | buildings | Monastery |
| `building_unit_siege_control_hre` | buildings | Siege Workshop |

## Core: abilities

Every ability event re-reads its executer's blueprint. Abilities with an effect base data can't name are left to plugins. Code: [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313).

| Blueprint | Category | Name |
|---|---|---|
| `aachen_inspire_aoe_disabled_hre` | abilities | Mass Inspire |
| `auto_heal_inspire_toggle_fre` | abilities | Automatic Heal/Inspire (Off) |
| `cant_pickup_relic_hre` | abilities | (translation not found) (undefined) |
| `caracole_hre` | abilities | Caracole |
| `elzbach_influence_hre` | abilities | Elzbach Palace Influence |
| `flame_douse_hre` | abilities | Flame Douse |
| `influence_auto_repair_hre` | abilities | Emergency Repairs |
| `inspired_infantry_hre` | abilities | Inspired Warriors |
| `inspired_villager_hre` | abilities | Inspired |
| `keep_tc_influence_hre` | abilities | Keep and Town Center Influence |
| `landsknecht_charge_stagger_hre` | abilities | Furious Charge |
| `monastery_inspire_aoe_hre` | abilities | Cistercian Abbeys |
| `monk_inspire_target_hre` | abilities | Holy Inspiration |
| `relic_dock_bonus_hre` | abilities | Relic Garrisoned in Docks |
| `relic_tower_keep_bonus_hre` | abilities | Relic Garrisoned in Defensive Structures |

## Core: stat technologies

Base data names every effect, and each is a stat: hp (`hitpoints`) and resources (`goldGeneration`) are read every tick, the rest isn't recorded. Details are the effects. Code: [recorder.scar:629](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L629), [recorder.scar:1038](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1038).

| Blueprint | Category | Name | Details |
|---|---|---|---|
| `upgrade_building_fire_armor_hre` | technologies | Slate and Stone Construction | fireArmor |
| `upgrade_devoutness_hre` | technologies | Devoutness | buildTime, foodGatherRate, goldGatherRate, stoneGatherRate, woodGatherRate |
| `upgrade_inspired_infantry_hre` | technologies | Inspired Warriors | meleeArmor, meleeAttack, moveSpeed, rangedArmor, rangedAttack |
| `upgrade_knight_barding_hre` | technologies | Steel Barding | meleeArmor, rangedArmor |
| `upgrade_man_at_arms_maces_hre` | technologies | Heavy Maces | meleeAttack |
| `upgrade_man_at_arms_two_handed_hre` | technologies | Two-Handed Weapons | as above |
| `upgrade_naval_firestations_hre` | technologies | Fire Stations | healingRate |
| `upgrade_reinforced_defenses_hre` | technologies | Reinforced Defenses | hitpoints |
| `upgrade_spear_horseman_damage_hre` | technologies | Awl Pikes | fireAttack, meleeAttack, rangedAttack, siegeAttack |
