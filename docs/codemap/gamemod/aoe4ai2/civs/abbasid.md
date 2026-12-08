# Abbasid (`abbasid`)

Written by the [civ audit](../../../scripts/civ-audit.md) from [`abbasid.scar`](../../../../../gamemod/aoe4ai2/assets/scar/civs/abbasid.scar) and base data; rerun it rather than editing this page. Slots: [civ_plugins.md](../civ_plugins.md).

Every blueprint base data gives this race and fewer than half the races, under the code that handles it: Unaccounted 11, Hooks: berry mills 1, Veterancy 13, Nothing to record 1, Core: units 45, Core: buildings 23, Core: abilities 5, Core: stat technologies 21.

## Unaccounted

Nothing in the mod claims these: a plugin slot, a mechanic or a core rule must. Details are base data's effects.

| Blueprint | Category | Name | Base data effects |
|---|---|---|---|
| `building_wonder_age4_great_mosque_control_abb` | buildings | Prayer Hall of Uqba | none |
| `ghulam_attack_abb` | abilities | Quick Strike | unknown |
| `golden_age_tier_1` | abilities | Golden Age Tier 1 | foodGatherRate, goldGatherRate, huntGatherRate, stoneGatherRate, unknown, woodGatherRate |
| `golden_age_tier_2` | abilities | Golden Age Tier 2 | researchSpeed, unknown |
| `golden_age_tier_3` | abilities | Golden Age Tier 3 | foodGatherRate, goldGatherRate, huntGatherRate, productionSpeed, researchSpeed, stoneGatherRate, unknown, woodGatherRate |
| `mamluke_anti_cavalry_aura_abb` | abilities | Camel Unease | unknown |
| `medical_centers_abb` | abilities | Medical Centers | unknown |
| `monk_conversion_faith_abb` | abilities | Proselytize | unknown |
| `upgrade_cul_conversion_invuln_abb` | technologies | Proselytization | none |
| `upgrade_econ_improved_processing_abb` | technologies | Improved Processing | unknown |
| `upgrade_trade_commodity_trade_abb` | technologies | Grand Bazaar | unknown |

## Hooks: berry mills

A mill that adds food to the berry bushes near it when built: every bush is re-read, a superset. Code: [civ.scar:139](../../../../../gamemod/aoe4ai2/assets/scar/civs/civ.scar#L139).

| Blueprint | Category | Name | Details | Entry |
|---|---|---|---|---|
| `building_econ_food_control_abb` | buildings | Mill | on_built: adds 100 food to the berry bushes near it when built | [abbasid.scar:24](../../../../../gamemod/aoe4ai2/assets/scar/civs/abbasid.scar#L24) |

## Veterancy

Every `veterancy` entry becomes an `on_upgrade` hook (`load_plugins`) that re-reads every blueprint of the upgrade's owner for a few ticks. Code: [recorder.scar:1244](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1244), [recorder.scar:1263](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1263).

| Blueprint | Category | Name | Entry |
|---|---|---|---|
| `upgrade_unit_archer_3` | upgrades | Upgrade to Veteran | [abbasid.scar:28](../../../../../gamemod/aoe4ai2/assets/scar/civs/abbasid.scar#L28) |
| `upgrade_unit_archer_4` | upgrades | Upgrade to Elite | [abbasid.scar:29](../../../../../gamemod/aoe4ai2/assets/scar/civs/abbasid.scar#L29) |
| `upgrade_unit_camel_archer_3_abb` | upgrades | Upgrade to Veteran | [abbasid.scar:30](../../../../../gamemod/aoe4ai2/assets/scar/civs/abbasid.scar#L30) |
| `upgrade_unit_camel_archer_4_abb` | upgrades | Upgrade to Elite | [abbasid.scar:31](../../../../../gamemod/aoe4ai2/assets/scar/civs/abbasid.scar#L31) |
| `upgrade_unit_camel_rider_4_abb` | upgrades | Upgrade to Elite | [abbasid.scar:32](../../../../../gamemod/aoe4ai2/assets/scar/civs/abbasid.scar#L32) |
| `upgrade_unit_crossbowman_4` | upgrades | Upgrade to Elite | [abbasid.scar:33](../../../../../gamemod/aoe4ai2/assets/scar/civs/abbasid.scar#L33) |
| `upgrade_unit_horseman_3` | upgrades | Upgrade to Veteran | [abbasid.scar:34](../../../../../gamemod/aoe4ai2/assets/scar/civs/abbasid.scar#L34) |
| `upgrade_unit_horseman_4` | upgrades | Upgrade to Elite | [abbasid.scar:35](../../../../../gamemod/aoe4ai2/assets/scar/civs/abbasid.scar#L35) |
| `upgrade_unit_knight_4` | upgrades | Upgrade to Elite | [abbasid.scar:36](../../../../../gamemod/aoe4ai2/assets/scar/civs/abbasid.scar#L36) |
| `upgrade_unit_manatarms_4_abb` | upgrades | Upgrade to Elite | [abbasid.scar:37](../../../../../gamemod/aoe4ai2/assets/scar/civs/abbasid.scar#L37) |
| `upgrade_unit_spearman_2` | upgrades | Upgrade to Hardened | [abbasid.scar:38](../../../../../gamemod/aoe4ai2/assets/scar/civs/abbasid.scar#L38) |
| `upgrade_unit_spearman_3` | upgrades | Upgrade to Veteran | [abbasid.scar:39](../../../../../gamemod/aoe4ai2/assets/scar/civs/abbasid.scar#L39) |
| `upgrade_unit_spearman_4` | upgrades | Upgrade to Elite | [abbasid.scar:40](../../../../../gamemod/aoe4ai2/assets/scar/civs/abbasid.scar#L40) |

## Nothing to record

Listed in `none_needed`, each with why; the recorder doesn't report them as unknown civ content (`check_known`). Code: [recorder.scar:1253](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1253).

| Blueprint | Category | Name | Details | Entry |
|---|---|---|---|---|
| `upgrade_unit_religious_tithe_barn_4_abb` | technologies | Tithe Barns | Tithe Barns: a technology, not a unit upgrade | [abbasid.scar:44](../../../../../gamemod/aoe4ai2/assets/scar/civs/abbasid.scar#L44) |

## Core: units

Every player's squads are read in full every tick. Code: [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889).

| Blueprint | Category | Name |
|---|---|---|
| `unit_archer_2_abb` | units | Archer |
| `unit_archer_3_abb` | units | Veteran Archer |
| `unit_archer_4_abb` | units | Elite Archer |
| `unit_bombard_4_abb` | units | Bombard |
| `unit_camel_archer_2_abb` | units | Camel Archer |
| `unit_camel_archer_3_abb` | units | Veteran Camel Archer |
| `unit_camel_archer_4_abb` | units | Elite Camel Archer |
| `unit_camel_rider_3_abb` | units | Camel Rider |
| `unit_camel_rider_4_abb` | units | Elite Camel Rider |
| `unit_cannon_4_abb` | units | Cannon |
| `unit_crossbowman_3_abb` | units | Crossbowman |
| `unit_crossbowman_4_abb` | units | Elite Crossbowman |
| `unit_culverin_4_abb` | units | Culverin |
| `unit_handcannon_4_abb` | units | Handcannoneer |
| `unit_horseman_2_abb` | units | Horseman |
| `unit_horseman_3_abb` | units | Veteran Horseman |
| `unit_horseman_4_abb` | units | Elite Horseman |
| `unit_king_1_abb` | units | King |
| `unit_knight_3_abb` | units | Lancer |
| `unit_knight_4_abb` | units | Elite Lancer |
| `unit_manatarms_3_abb` | units | Ghulam |
| `unit_manatarms_3_generic_abb` | units | Man-at-Arms |
| `unit_manatarms_4_abb` | units | Elite Ghulam |
| `unit_mangonel_3_abb` | units | Mangonel |
| `unit_monk_3_abb` | units | Imam |
| `unit_naval_combat_ship_2_abb` | units | Baghlah |
| `unit_naval_combat_warship_4_abb` | units | Xebec |
| `unit_naval_dhow_2_abb` | units | Dhow |
| `unit_naval_fireship_3_abb` | units | Explosive Dhow |
| `unit_naval_fishing_boat_2_abb` | units | Fishing Boat |
| `unit_naval_scout_2_abb` | units | Scout Ship |
| `unit_naval_trade_ship_3_abb` | units | Trade Ship |
| `unit_naval_transport_ship_2_abb` | units | Transport Ship |
| `unit_ribauldequin_4_abb` | units | Ribauldequin |
| `unit_scout_1_abb` | units | Scout |
| `unit_spearman_1_abb` | units | Spearman |
| `unit_spearman_2_abb` | units | Hardened Spearman |
| `unit_spearman_3_abb` | units | Veteran Spearman |
| `unit_spearman_4_abb` | units | Elite Spearman |
| `unit_springald_3_abb` | units | Springald |
| `unit_trade_cart_abb` | units | Trade Caravan |
| `unit_trebuchet_4_cw_abb` | units | Counterweight Trebuchet |
| `unit_trebuchet_4_tr_abb` | units | Traction Trebuchet |
| `unit_villager_1_abb` | units | Villager |
| `unit_workshop_ram_3_abb` | units | Battering Ram |

## Core: buildings

Every player's buildings are read in full every tick, and a finished construction re-reads its owner's blueprints. Landmarks and wonders are left to hooks. Code: [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300).

| Blueprint | Category | Name |
|---|---|---|
| `building_defense_keep_control_abb` | buildings | Keep |
| `building_defense_outpost_control_abb` | buildings | Outpost |
| `building_defense_palisade_abb` | buildings | Palisade |
| `building_defense_palisade_gate_abb` | buildings | Palisade Gate |
| `building_defense_tower_abb` | buildings | Stone Wall Tower |
| `building_defense_wall_abb` | buildings | Stone Wall |
| `building_defense_wall_gate_abb` | buildings | Stone Wall Gate |
| `building_econ_market_control_abb` | buildings | Market |
| `building_econ_mining_camp_control_abb` | buildings | Mining Camp |
| `building_econ_wood_control_abb` | buildings | Lumber Camp |
| `building_house_control_abb` | buildings | House |
| `building_house_of_wisdom_control_abb` | buildings | House of Wisdom |
| `building_resource_farm_control_abb` | buildings | Farm |
| `building_tech_unit_infantry_control_abb` | buildings | Blacksmith |
| `building_tech_university_control_abb` | buildings | Madrasa |
| `building_town_center_abb` | buildings | Town Center |
| `building_town_center_capital_abb` | buildings | Capital Town Center |
| `building_unit_cavalry_control_abb` | buildings | Stable |
| `building_unit_infantry_control_abb` | buildings | Barracks |
| `building_unit_naval_abb` | buildings | Dock |
| `building_unit_ranged_control_abb` | buildings | Archery Range |
| `building_unit_religious_control_abb` | buildings | Mosque |
| `building_unit_siege_control_abb` | buildings | Siege Workshop |

## Core: abilities

Every ability event re-reads its executer's blueprint. Abilities with an effect base data can't name are left to plugins. Code: [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313).

| Blueprint | Category | Name |
|---|---|---|
| `camel_archer_fire_on_the_move_abb` | abilities | Boot Camp |
| `camel_support_aura_abb` | abilities | Camel Support |
| `how_influence_abb` | abilities | House of Wisdom Influence |
| `immune_to_conversion_abb` | abilities | Faith |
| `naval_hold_unload` | abilities | Unload Garrison |

## Core: stat technologies

Base data names every effect, and each is a stat: hp (`hitpoints`) and resources (`goldGeneration`) are read every tick, the rest isn't recorded. Details are the effects. Code: [recorder.scar:629](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L629), [recorder.scar:1038](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1038).

| Blueprint | Category | Name | Details |
|---|---|---|---|
| `upgrade_add_culture_wing` | technologies | Culture Wing | hitpoints |
| `upgrade_add_economy_wing` | technologies | Economic Wing | as above |
| `upgrade_add_military_wing` | technologies | Military Wing | as above |
| `upgrade_add_trade_wing` | technologies | Trade Wing | as above |
| `upgrade_camel_archer_comp_bow_abb` | technologies | Phalanx | maxRange |
| `upgrade_camel_armor_abb` | technologies | Camel Rider Barding | meleeArmor, rangedArmor |
| `upgrade_camel_speed_boost_abb` | technologies | Camel Handling | moveSpeed |
| `upgrade_cul_cheaper_research_abb` | technologies | Preservation of Knowledge | foodCost, goldCost, woodCost |
| `upgrade_cul_medical_centers_abb` | technologies | Medical Centers | healingRate |
| `upgrade_cul_public_libraries_abb` | technologies | Public Libraries | hitpoints |
| `upgrade_econ_agriculture_abb` | technologies | Agriculture | foodGatherRate |
| `upgrade_econ_fertile_crescent_abb` | technologies | Fertile Crescent | foodCost |
| `upgrade_econ_improved_carry_capacity_abb` | technologies | Fresh Foodstuffs | as above |
| `upgrade_mameluke_damage_abb` | technologies | Composite Bows | attackSpeed |
| `upgrade_mil_camel_archers_improved_weapon_abb` | technologies | Boot Camp | hitpoints |
| `upgrade_mil_camel_support_abb` | technologies | Camel Support | meleeArmor |
| `upgrade_mil_mameluke_shields_abb` | technologies | Camel Rider Shields | as above |
| `upgrade_naval_teak_masts_abb` | technologies | Teak Masts | hitpoints |
| `upgrade_scout_los_increase_abb` | technologies | Spyglass | lineOfSight |
| `upgrade_trade_gold_income_abb` | technologies | Spice Roads | goldGatherRate |
| `upgrade_trade_trader_armor_abb` | technologies | Armored Caravans | meleeArmor, rangedArmor |
