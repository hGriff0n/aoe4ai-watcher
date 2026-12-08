# Order of the Dragon (`hre_ha_01`)

Written by the [civ audit](../../../scripts/civ-audit.md) from [`order_of_the_dragon.scar`](../../../../../gamemod/aoe4ai2/assets/scar/civs/order_of_the_dragon.scar) and base data; rerun it rather than editing this page. Slots: [civ_plugins.md](../civ_plugins.md).

Every blueprint base data gives this race and fewer than half the races, under the code that handles it: Unaccounted 12, Veterancy 12, Nothing to record 2, Core: units 44, Core: buildings 23, Core: abilities 9, Core: stat technologies 5.

## Unaccounted

Nothing in the mod claims these: a plugin slot, a mechanic or a core rule must. Details are base data's effects.

| Blueprint | Category | Name | Base data effects |
|---|---|---|---|
| `building_landmark_age1_imperial_palace_of_paderborn_hre_ha_01` | buildings | Meinwerk Palace | none |
| `building_landmark_age1_palantine_chapel_hre_ha_01` | buildings | Aachen Chapel | none |
| `building_landmark_age2_bamberg_cathedral_hre_ha_01` | buildings | Regnitz Cathedral | none |
| `building_landmark_age2_nuremberg_castle_hre_ha_01` | buildings | Burgrave Palace | none |
| `building_landmark_age3_eltz_castle_hre_ha_01` | buildings | Elzbach Palace | none |
| `building_landmark_age3_hohenzollern_castle_hre_ha_01` | buildings | Palace of Swabia | none |
| `building_wonder_age4_glucksburg_castle_hre_ha_01` | buildings | Great Palace of Flensburg | none |
| `upgrade_archer_armor_hre_ha_01` | technologies | Scale Armor | none |
| `upgrade_dragon_fire_hre_ha_01` | technologies | Heavy Torches | none |
| `upgrade_golden_cuirass_hre_ha_01` | technologies | Golden Cuirass | unknown |
| `upgrade_knight_war_horses_hre_ha_01` | technologies | War Horses | unknown |
| `upgrade_zornhau_hre_ha_01` | technologies | Zornhau | unknown |

## Veterancy

Every `veterancy` entry becomes an `on_upgrade` hook (`load_plugins`) that re-reads every blueprint of the upgrade's owner for a few ticks. Code: [recorder.scar:1244](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1244), [recorder.scar:1263](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1263).

| Blueprint | Category | Name | Entry |
|---|---|---|---|
| `upgrade_unit_archer_3_hre_ha_01` | upgrades | Upgrade to Veteran | [order_of_the_dragon.scar:23](../../../../../gamemod/aoe4ai2/assets/scar/civs/order_of_the_dragon.scar#L23) |
| `upgrade_unit_archer_4_hre_ha_01` | upgrades | Upgrade to Elite | [order_of_the_dragon.scar:24](../../../../../gamemod/aoe4ai2/assets/scar/civs/order_of_the_dragon.scar#L24) |
| `upgrade_unit_crossbowman_4_hre_ha_01` | upgrades | Upgrade to Elite | [order_of_the_dragon.scar:25](../../../../../gamemod/aoe4ai2/assets/scar/civs/order_of_the_dragon.scar#L25) |
| `upgrade_unit_horseman_3_hre_ha_01` | upgrades | Upgrade to Veteran | [order_of_the_dragon.scar:26](../../../../../gamemod/aoe4ai2/assets/scar/civs/order_of_the_dragon.scar#L26) |
| `upgrade_unit_horseman_4_hre_ha_01` | upgrades | Upgrade to Elite | [order_of_the_dragon.scar:27](../../../../../gamemod/aoe4ai2/assets/scar/civs/order_of_the_dragon.scar#L27) |
| `upgrade_unit_knight_4_hre_ha_01` | upgrades | Upgrade to Elite | [order_of_the_dragon.scar:28](../../../../../gamemod/aoe4ai2/assets/scar/civs/order_of_the_dragon.scar#L28) |
| `upgrade_unit_landsknecht_4_hre_ha_01` | upgrades | Upgrade to Elite | [order_of_the_dragon.scar:29](../../../../../gamemod/aoe4ai2/assets/scar/civs/order_of_the_dragon.scar#L29) |
| `upgrade_unit_manatarms_3_hre_ha_01` | upgrades | Upgrade to Man-at-Arms | [order_of_the_dragon.scar:30](../../../../../gamemod/aoe4ai2/assets/scar/civs/order_of_the_dragon.scar#L30) |
| `upgrade_unit_manatarms_4_hre_ha_01` | upgrades | Upgrade to Elite | [order_of_the_dragon.scar:31](../../../../../gamemod/aoe4ai2/assets/scar/civs/order_of_the_dragon.scar#L31) |
| `upgrade_unit_spearman_2_hre_ha_01` | upgrades | Upgrade to Hardened | [order_of_the_dragon.scar:32](../../../../../gamemod/aoe4ai2/assets/scar/civs/order_of_the_dragon.scar#L32) |
| `upgrade_unit_spearman_3_hre_ha_01` | upgrades | Upgrade to Veteran | [order_of_the_dragon.scar:33](../../../../../gamemod/aoe4ai2/assets/scar/civs/order_of_the_dragon.scar#L33) |
| `upgrade_unit_spearman_4_hre_ha_01` | upgrades | Upgrade to Elite | [order_of_the_dragon.scar:34](../../../../../gamemod/aoe4ai2/assets/scar/civs/order_of_the_dragon.scar#L34) |

## Nothing to record

Listed in `none_needed`, each with why; the recorder doesn't report them as unknown civ content (`check_known`). Code: [recorder.scar:1253](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1253).

| Blueprint | Category | Name | Details | Entry |
|---|---|---|---|---|
| `upgrade_unit_religious_herbal_medicine_4_hre` | technologies | Herbal Medicine | Herbal Medicine: a technology, not a unit upgrade | [order_of_the_dragon.scar:38](../../../../../gamemod/aoe4ai2/assets/scar/civs/order_of_the_dragon.scar#L38) |
| `upgrade_unit_religious_piety_4_hre` | technologies | Piety | Piety: a technology, not a unit upgrade | [order_of_the_dragon.scar:39](../../../../../gamemod/aoe4ai2/assets/scar/civs/order_of_the_dragon.scar#L39) |

## Core: units

Every player's squads are read in full every tick. Code: [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889).

| Blueprint | Category | Name |
|---|---|---|
| `unit_archer_2_hre_ha_01` | units | Gilded Archer |
| `unit_archer_3_hre_ha_01` | units | Veteran Gilded Archer |
| `unit_archer_4_hre_ha_01` | units | Elite Gilded Archer |
| `unit_bombard_4_hre_ha_01` | units | Bombard |
| `unit_cannon_4_hre_ha_01` | units | Cannon |
| `unit_crossbowman_3_hre_ha_01` | units | Gilded Crossbowman |
| `unit_crossbowman_4_hre_ha_01` | units | Elite Gilded Crossbowman |
| `unit_culverin_4_hre_ha_01` | units | Culverin |
| `unit_handcannon_4_hre_ha_01` | units | Gilded Handcannoneer |
| `unit_horseman_2_hre_ha_01` | units | Gilded Horseman |
| `unit_horseman_3_hre_ha_01` | units | Veteran Gilded Horseman |
| `unit_horseman_4_hre_ha_01` | units | Elite Gilded Horseman |
| `unit_king_1_hre_ha_01` | units | King |
| `unit_knight_3_hre_ha_01` | units | Gilded Knight |
| `unit_knight_4_hre_ha_01` | units | Elite Gilded Knight |
| `unit_landsknecht_3_hre_ha_01` | units | Gilded Landsknecht |
| `unit_landsknecht_4_hre_ha_01` | units | Elite Gilded Landsknecht |
| `unit_landsknecht_mercenaries_hre_ha_01` | units | Landsknecht Mercenaries |
| `unit_manatarms_2_hre_ha_01` | units | Early Gilded Man-at-Arms |
| `unit_manatarms_3_hre_ha_01` | units | Gilded Man-at-Arms |
| `unit_manatarms_4_hre_ha_01` | units | Elite Gilded Man-at-Arms |
| `unit_mangonel_3_hre_ha_01` | units | Mangonel |
| `unit_monk_1_hre_ha_01` | units | Prelate |
| `unit_naval_combat_ship_2_hre_ha_01` | units | Hulk |
| `unit_naval_combat_warship_4_hre_ha_01` | units | Carrack |
| `unit_naval_fireship_3_hre_ha_01` | units | Demolition Ship |
| `unit_naval_fishing_boat_2_hre_ha_01` | units | Fishing Boat |
| `unit_naval_scout_2_hre_ha_01` | units | Scout Ship |
| `unit_naval_trade_ship_3_hre_ha_01` | units | Trade Ship |
| `unit_naval_transport_ship_2_hre_ha_01` | units | Transport Ship |
| `unit_naval_war_galley_3_hre_ha_01` | units | Galley |
| `unit_ribauldequin_4_hre_ha_01` | units | Ribauldequin |
| `unit_scout_1_hre_ha_01` | units | Scout |
| `unit_siege_tower_3_hre_ha_01` | units | Siege Tower |
| `unit_spearman_1_hre_ha_01` | units | Gilded Spearman |
| `unit_spearman_2_hre_ha_01` | units | Hardened Gilded Spearman |
| `unit_spearman_3_hre_ha_01` | units | Veteran Gilded Spearman |
| `unit_spearman_4_hre_ha_01` | units | Elite Gilded Spearman |
| `unit_springald_3_hre_ha_01` | units | Springald |
| `unit_trade_cart_hre_ha_01` | units | Trader |
| `unit_trebuchet_4_cw_hre_ha_01` | units | Counterweight Trebuchet |
| `unit_trebuchet_4_tr_hre_ha_01` | units | Traction Trebuchet |
| `unit_villager_1_hre_ha_01` | units | Gilded Villager |
| `unit_workshop_ram_3_hre_ha_01` | units | Battering Ram |

## Core: buildings

Every player's buildings are read in full every tick, and a finished construction re-reads its owner's blueprints. Landmarks and wonders are left to hooks. Code: [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300).

| Blueprint | Category | Name |
|---|---|---|
| `building_defense_keep_hre_ha_01` | buildings | Keep |
| `building_defense_outpost_hre_ha_01` | buildings | Outpost |
| `building_defense_palisade_gate_hre_ha_01` | buildings | Palisade Gate |
| `building_defense_palisade_hre_ha_01` | buildings | Palisade |
| `building_defense_tower_hre_ha_01` | buildings | Stone Wall Tower |
| `building_defense_wall_gate_hre_ha_01` | buildings | Stone Wall Gate |
| `building_defense_wall_hre_ha_01` | buildings | Stone Wall |
| `building_econ_food_control_hre_ha_01` | buildings | Mill |
| `building_econ_market_control_hre_ha_01` | buildings | Market |
| `building_econ_mining_camp_control_hre_ha_01` | buildings | Mining Camp |
| `building_econ_wood_control_hre_ha_01` | buildings | Lumber Camp |
| `building_house_control_hre_ha_01` | buildings | House |
| `building_resource_farm_hre_ha_01` | buildings | Farm |
| `building_tech_unit_infantry_control_hre_ha_01` | buildings | Blacksmith |
| `building_tech_university_control_hre_ha_01` | buildings | University |
| `building_town_center_capital_hre_ha_01` | buildings | Capital Town Center |
| `building_town_center_hre_ha_01` | buildings | Town Center |
| `building_unit_cavalry_control_hre_ha_01` | buildings | Stable |
| `building_unit_infantry_control_hre_ha_01` | buildings | Barracks |
| `building_unit_naval_hre_ha_01` | buildings | Dock |
| `building_unit_ranged_control_hre_ha_01` | buildings | Archery Range |
| `building_unit_religious_control_hre_ha_01` | buildings | Monastery |
| `building_unit_siege_control_hre_ha_01` | buildings | Siege Workshop |

## Core: abilities

Every ability event re-reads its executer's blueprint. Abilities with an effect base data can't name are left to plugins. Code: [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313).

| Blueprint | Category | Name |
|---|---|---|
| `cant_pickup_relic_hre` | abilities | (translation not found) (undefined) |
| `dragon_knight_war_horses_hre_ha_01` | abilities | Dragon War Horse |
| `influence_auto_repair_hre` | abilities | Emergency Repairs |
| `inspired_infantry_hre` | abilities | Inspired Warriors |
| `inspired_villager_hre_ha_01` | abilities | Inspired |
| `manatarms_golden_cuirass_hre_ha_01` | abilities | Golden Cuirass |
| `monk_inspire_target_hre_ha_01` | abilities | Holy Inspiration |
| `relic_dock_bonus_hre` | abilities | Relic Garrisoned in Docks |
| `relic_tower_keep_bonus_hre` | abilities | Relic Garrisoned in Defensive Structures |

## Core: stat technologies

Base data names every effect, and each is a stat: hp (`hitpoints`) and resources (`goldGeneration`) are read every tick, the rest isn't recorded. Details are the effects. Code: [recorder.scar:629](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L629), [recorder.scar:1038](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1038).

| Blueprint | Category | Name | Details |
|---|---|---|---|
| `upgrade_building_fire_armor_hre` | technologies | Slate and Stone Construction | fireArmor |
| `upgrade_crossbow_siege_damage_hre_ha_01` | technologies | Bodkin Bolts | rangedAttack |
| `upgrade_inspired_infantry_hre` | technologies | Inspired Warriors | meleeArmor, meleeAttack, moveSpeed, rangedArmor, rangedAttack |
| `upgrade_naval_firestations_hre` | technologies | Fire Stations | healingRate |
| `upgrade_reinforced_defenses_hre` | technologies | Reinforced Defenses | hitpoints |
