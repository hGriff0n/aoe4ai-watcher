# Ayyubid (`abbasid_ha_01`)

Written by the [civ audit](../../../scripts/civ-audit.md) from [`ayyubid.scar`](../../../../../gamemod/aoe4ai2/assets/scar/civs/ayyubid.scar) and base data; rerun it rather than editing this page. Slots: [civ_plugins.md](../civ_plugins.md).

Every blueprint base data gives this race and fewer than half the races, under the code that handles it: Unaccounted 41, Hooks: re-read nodes by trait 8, Hooks: berry mills 1, Veterancy 12, Nothing to record 1, Core: units 48, Core: buildings 23, Core: abilities 30, Core: stat technologies 4.

## Unaccounted

Nothing in the mod claims these: a plugin slot, a mechanic or a core rule must. Details are base data's effects.

| Blueprint | Category | Name | Base data effects |
|---|---|---|---|
| `building_wonder_age4_great_mosque_control_abb_ha_01` | buildings | Prayer Hall of Uqba | none |
| `camel_knight_charge_damage` | abilities | Tactical Charge | unknown |
| `camel_trader_buff_abb` | abilities | Atabeg Supervision | unknown |
| `ghulam_attack_abb` | abilities | Quick Strike | unknown |
| `golden_age_tier_1_ha_01` | abilities | Golden Age Tier 1 | unknown |
| `golden_age_tier_2_ha_01` | abilities | Golden Age Tier 2 | unknown |
| `golden_age_tier_3_ha_01` | abilities | Golden Age Tier 3 | unknown |
| `golden_age_tier_4_ha_01` | abilities | Golden Age Tier 4 | unknown |
| `golden_age_tier_5_ha_01` | abilities | Golden Age Tier 5 | unknown |
| `mamluk_swap_to_bow_weapon` | abilities | Desert Raider Bow | unknown |
| `mamluk_swap_to_sword_weapon` | abilities | Desert Raider Blade | unknown |
| `mamluke_anti_cavalry_aura_abb` | abilities | Camel Unease | unknown |
| `mangonel_swap_to_incendiary_weapon` | abilities | Swap Weapon (Incendiary) | unknown |
| `mangonel_swap_to_kinetic_weapon` | abilities | Swap Weapon (Kinetic) | unknown |
| `monk_aoe_heal` | abilities | Mass Heal | unknown |
| `upgrade_add_culture_wing_castle_a_abb_ha_01` | technologies | Advancement (Imperial Culture Wing) | none |
| `upgrade_add_culture_wing_castle_b_abb_ha_01` | technologies | Logistics (Imperial Culture Wing) | none |
| `upgrade_add_culture_wing_dark_a_abb_ha_01` | technologies | Advancement (Feudal Culture Wing) | none |
| `upgrade_add_culture_wing_dark_b_abb_ha_01` | technologies | Logistics (Feudal Culture Wing) | none |
| `upgrade_add_culture_wing_feudal_a_abb_ha_01` | technologies | Advancement (Castle Culture Wing) | none |
| `upgrade_add_culture_wing_feudal_b_abb_ha_01` | technologies | Logistics (Castle Culture Wing) | none |
| `upgrade_add_culture_wing_imperial_a_abb_ha_01` | technologies | Advancement (Bonus Culture Wing) | none |
| `upgrade_add_culture_wing_imperial_b_abb_ha_01` | technologies | Logistics (Bonus Culture Wing) | none |
| `upgrade_add_military_wing_castle_a_abb_ha_01` | technologies | Reinforcement (Imperial Military Wing) | none |
| `upgrade_add_military_wing_castle_b_abb_ha_01` | technologies | Master Smiths (Imperial Military Wing) | none |
| `upgrade_add_military_wing_dark_a_abb_ha_01` | technologies | Reinforcement (Feudal Military Wing) | none |
| `upgrade_add_military_wing_dark_b_abb_ha_01` | technologies | Master Smiths (Feudal Military Wing) | none |
| `upgrade_add_military_wing_feudal_a_abb_ha_01` | technologies | Reinforcement (Castle Military Wing) | none |
| `upgrade_add_military_wing_feudal_b_abb_ha_01` | technologies | Master Smiths (Castle Military Wing) | none |
| `upgrade_add_military_wing_imperial_a_abb_ha_01` | technologies | Reinforcement (Bonus Military Wing) | none |
| `upgrade_add_military_wing_imperial_b_abb_ha_01` | technologies | Master Smiths (Bonus Military Wing) | none |
| `upgrade_add_trade_wing_castle_a_abb_ha_01` | technologies | Bazaar (Imperial Trade Wing) | none |
| `upgrade_add_trade_wing_castle_b_abb_ha_01` | technologies | Advisors (Imperial Trade Wing) | none |
| `upgrade_add_trade_wing_dark_a_abb_ha_01` | technologies | Bazaar (Feudal Trade Wing) | none |
| `upgrade_add_trade_wing_dark_b_abb_ha_01` | technologies | Advisors (Feudal Trade Wing) | none |
| `upgrade_add_trade_wing_feudal_a_abb_ha_01` | technologies | Bazaar (Castle Trade Wing) | none |
| `upgrade_add_trade_wing_feudal_b_abb_ha_01` | technologies | Advisors (Castle Trade Wing) | none |
| `upgrade_add_trade_wing_imperial_a_abb_ha_01` | technologies | Bazaar (Bonus Trade Wing) | none |
| `upgrade_add_trade_wing_imperial_b_abb_ha_01` | technologies | Advisors (Bonus Trade Wing) | none |
| `upgrade_mil_infantry_support_abb_ha_01` | technologies | Infantry Support | none |
| `upgrade_siege_carpentry_abb_ha_01` | technologies | Siege Carpentry | none |

## Hooks: re-read nodes by trait

A hook that re-reads, within a second, every polled node with that trait. Code: [civ.scar:133](../../../../../gamemod/aoe4ai2/assets/scar/civs/civ.scar#L133).

| Blueprint | Category | Name | Details | Entry |
|---|---|---|---|---|
| `upgrade_add_economy_wing_castle_a_abb_ha_01` | technologies | Growth (Imperial Economic Wing) | on_upgrade `berry`: Economic wings: the wing taken at any age-up offers a choice between options, one of which adds food to orchards, the berry bushes under a mill's influence not yet gathered out. Each wing has one blueprint per age it is taken in (dark: the Feudal age-up, feudal: Castle, castle: Imperial, imperial: the bonus wing) and per option (a, b). Every economic wing re-reads every bush, a superset that can't miss the orchard option, whichever blueprint it is. | [ayyubid.scar:35](../../../../../gamemod/aoe4ai2/assets/scar/civs/ayyubid.scar#L35) |
| `upgrade_add_economy_wing_castle_b_abb_ha_01` | technologies | Industry (Imperial Economic Wing) | as above | [ayyubid.scar:36](../../../../../gamemod/aoe4ai2/assets/scar/civs/ayyubid.scar#L36) |
| `upgrade_add_economy_wing_dark_a_abb_ha_01` | technologies | Growth (Feudal Economic Wing) | as above | [ayyubid.scar:31](../../../../../gamemod/aoe4ai2/assets/scar/civs/ayyubid.scar#L31) |
| `upgrade_add_economy_wing_dark_b_abb_ha_01` | technologies | Industry (Feudal Economic Wing) | as above | [ayyubid.scar:32](../../../../../gamemod/aoe4ai2/assets/scar/civs/ayyubid.scar#L32) |
| `upgrade_add_economy_wing_feudal_a_abb_ha_01` | technologies | Growth (Castle Economic Wing) | as above | [ayyubid.scar:33](../../../../../gamemod/aoe4ai2/assets/scar/civs/ayyubid.scar#L33) |
| `upgrade_add_economy_wing_feudal_b_abb_ha_01` | technologies | Industry (Castle Economic Wing) | as above | [ayyubid.scar:34](../../../../../gamemod/aoe4ai2/assets/scar/civs/ayyubid.scar#L34) |
| `upgrade_add_economy_wing_imperial_a_abb_ha_01` | technologies | Growth (Bonus Economic Wing) | as above | [ayyubid.scar:37](../../../../../gamemod/aoe4ai2/assets/scar/civs/ayyubid.scar#L37) |
| `upgrade_add_economy_wing_imperial_b_abb_ha_01` | technologies | Industry (Bonus Economic Wing) | as above | [ayyubid.scar:38](../../../../../gamemod/aoe4ai2/assets/scar/civs/ayyubid.scar#L38) |

## Hooks: berry mills

A mill that adds food to the berry bushes near it when built: every bush is re-read, a superset. Code: [civ.scar:139](../../../../../gamemod/aoe4ai2/assets/scar/civs/civ.scar#L139).

| Blueprint | Category | Name | Details | Entry |
|---|---|---|---|---|
| `building_econ_food_control_abb_ha_01` | buildings | Mill | on_built: adds 100 food to the berry bushes near it when built | [ayyubid.scar:23](../../../../../gamemod/aoe4ai2/assets/scar/civs/ayyubid.scar#L23) |

## Veterancy

Every `veterancy` entry becomes an `on_upgrade` hook (`load_plugins`) that re-reads every blueprint of the upgrade's owner for a few ticks. Code: [recorder.scar:1244](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1244), [recorder.scar:1263](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1263).

| Blueprint | Category | Name | Entry |
|---|---|---|---|
| `upgrade_unit_archer_3` | upgrades | Upgrade to Veteran | [ayyubid.scar:42](../../../../../gamemod/aoe4ai2/assets/scar/civs/ayyubid.scar#L42) |
| `upgrade_unit_archer_4` | upgrades | Upgrade to Elite | [ayyubid.scar:43](../../../../../gamemod/aoe4ai2/assets/scar/civs/ayyubid.scar#L43) |
| `upgrade_unit_camel_lancer_4_abb_ha_01` | upgrades | Upgrade to Elite | [ayyubid.scar:44](../../../../../gamemod/aoe4ai2/assets/scar/civs/ayyubid.scar#L44) |
| `upgrade_unit_crossbowman_4` | upgrades | Upgrade to Elite | [ayyubid.scar:45](../../../../../gamemod/aoe4ai2/assets/scar/civs/ayyubid.scar#L45) |
| `upgrade_unit_horseman_3` | upgrades | Upgrade to Veteran | [ayyubid.scar:46](../../../../../gamemod/aoe4ai2/assets/scar/civs/ayyubid.scar#L46) |
| `upgrade_unit_horseman_4` | upgrades | Upgrade to Elite | [ayyubid.scar:47](../../../../../gamemod/aoe4ai2/assets/scar/civs/ayyubid.scar#L47) |
| `upgrade_unit_mamluk_3_abb_ha_01` | upgrades | Upgrade to Veteran | [ayyubid.scar:48](../../../../../gamemod/aoe4ai2/assets/scar/civs/ayyubid.scar#L48) |
| `upgrade_unit_mamluk_4_abb_ha_01` | upgrades | Upgrade to Elite | [ayyubid.scar:49](../../../../../gamemod/aoe4ai2/assets/scar/civs/ayyubid.scar#L49) |
| `upgrade_unit_manatarms_4_abb` | upgrades | Upgrade to Elite | [ayyubid.scar:50](../../../../../gamemod/aoe4ai2/assets/scar/civs/ayyubid.scar#L50) |
| `upgrade_unit_spearman_2` | upgrades | Upgrade to Hardened | [ayyubid.scar:51](../../../../../gamemod/aoe4ai2/assets/scar/civs/ayyubid.scar#L51) |
| `upgrade_unit_spearman_3` | upgrades | Upgrade to Veteran | [ayyubid.scar:52](../../../../../gamemod/aoe4ai2/assets/scar/civs/ayyubid.scar#L52) |
| `upgrade_unit_spearman_4` | upgrades | Upgrade to Elite | [ayyubid.scar:53](../../../../../gamemod/aoe4ai2/assets/scar/civs/ayyubid.scar#L53) |

## Nothing to record

Listed in `none_needed`, each with why; the recorder doesn't report them as unknown civ content (`check_known`). Code: [recorder.scar:1253](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1253).

| Blueprint | Category | Name | Details | Entry |
|---|---|---|---|---|
| `upgrade_unit_religious_tithe_barn_4_abb` | technologies | Tithe Barns | Tithe Barns: a technology, not a unit upgrade | [ayyubid.scar:57](../../../../../gamemod/aoe4ai2/assets/scar/civs/ayyubid.scar#L57) |

## Core: units

Every player's squads are read in full every tick. Code: [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889).

| Blueprint | Category | Name |
|---|---|---|
| `unit_archer_2_abb_ha_01` | units | Archer |
| `unit_archer_3_abb_ha_01` | units | Veteran Archer |
| `unit_archer_4_abb_ha_01` | units | Elite Archer |
| `unit_bombard_4_abb_ha_01` | units | Bombard |
| `unit_camel_rider_3_abb_ha_01` | units | Camel Rider |
| `unit_camel_rider_4_abb_ha_01` | units | Elite Camel Rider |
| `unit_cannon_4_abb_ha_01` | units | Cannon |
| `unit_crossbowman_3_abb_ha_01` | units | Crossbowman |
| `unit_crossbowman_4_abb_ha_01` | units | Elite Crossbowman |
| `unit_culverin_4_abb_ha_01` | units | Culverin |
| `unit_handcannon_4_abb_ha_01` | units | Handcannoneer |
| `unit_horseman_2_abb_ha_01` | units | Horseman |
| `unit_horseman_3_abb_ha_01` | units | Veteran Horseman |
| `unit_horseman_4_abb_ha_01` | units | Elite Horseman |
| `unit_javelin_2_abb_ha_01` | units | Bedouin Skirmisher |
| `unit_king_1_abb_ha_01` | units | King |
| `unit_knight_3_abb_ha_01` | units | Camel Lancer |
| `unit_knight_4_abb_ha_01` | units | Elite Camel Lancer |
| `unit_mamluk_2_abb_ha_01` | units | Desert Raider |
| `unit_mamluk_3_abb_ha_01` | units | Veteran Desert Raider |
| `unit_mamluk_4_abb_ha_01` | units | Elite Desert Raider |
| `unit_manatarms_3_abb_ha_01` | units | Ghulam |
| `unit_manatarms_4_abb_ha_01` | units | Elite Ghulam |
| `unit_mangonel_3_abb_ha_01` | units | Manjaniq |
| `unit_monk_3_cambulance_abb_ha_01` | units | Dervish |
| `unit_naval_combat_ship_2_abb_ha_01` | units | Baghlah |
| `unit_naval_combat_warship_4_abb_ha_01` | units | Xebec |
| `unit_naval_dhow_2_abb_ha_01` | units | Dhow |
| `unit_naval_fireship_3_abb_ha_01` | units | Explosive Dhow |
| `unit_naval_fishing_boat_2_abb_ha_01` | units | Fishing Boat |
| `unit_naval_scout_2_abb_ha_01` | units | Scout Ship |
| `unit_naval_trade_ship_3_abb_ha_01` | units | Trade Ship |
| `unit_naval_transport_ship_2_abb_ha_01` | units | Transport Ship |
| `unit_pirate_abb_ha_01` | units | Bedouin Swordsman |
| `unit_ram_tower_3_abb_ha_01` | units | Tower of the Sultan |
| `unit_ribauldequin_4_abb_ha_01` | units | Ribauldequin |
| `unit_scout_1_abb_ha_01` | units | Scout |
| `unit_spearman_1_abb_ha_01` | units | Spearman |
| `unit_spearman_2_abb_ha_01` | units | Hardened Spearman |
| `unit_spearman_3_abb_ha_01` | units | Veteran Spearman |
| `unit_spearman_4_abb_ha_01` | units | Elite Spearman |
| `unit_springald_3_abb_ha_01` | units | Springald |
| `unit_trade_camel_abb_ha_01` | units | Atabeg |
| `unit_trade_cart_abb_ha_01` | units | Trade Caravan |
| `unit_trebuchet_4_cw_abb_ha_01` | units | Counterweight Trebuchet |
| `unit_trebuchet_4_tr_abb_ha_01` | units | Traction Trebuchet |
| `unit_villager_1_abb_ha_01` | units | Villager |
| `unit_workshop_ram_3_abb_ha_01` | units | Battering Ram |

## Core: buildings

Every player's buildings are read in full every tick, and a finished construction re-reads its owner's blueprints. Landmarks and wonders are left to hooks. Code: [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300).

| Blueprint | Category | Name |
|---|---|---|
| `building_defense_keep_control_abb_ha_01` | buildings | Keep |
| `building_defense_outpost_control_abb_ha_01` | buildings | Outpost |
| `building_defense_palisade_abb_ha_01` | buildings | Palisade |
| `building_defense_palisade_gate_abb_ha_01` | buildings | Palisade Gate |
| `building_defense_tower_abb_ha_01` | buildings | Stone Wall Tower |
| `building_defense_wall_abb_ha_01` | buildings | Stone Wall |
| `building_defense_wall_gate_abb_ha_01` | buildings | Stone Wall Gate |
| `building_econ_market_control_abb_ha_01` | buildings | Market |
| `building_econ_mining_camp_control_abb_ha_01` | buildings | Mining Camp |
| `building_econ_wood_control_abb_ha_01` | buildings | Lumber Camp |
| `building_house_control_abb_ha_01` | buildings | House |
| `building_house_of_wisdom_control_abb_ha_01` | buildings | House of Wisdom |
| `building_resource_farm_control_abb_ha_01` | buildings | Farm |
| `building_tech_unit_infantry_control_abb_ha_01` | buildings | Blacksmith |
| `building_tech_university_control_abb_ha_01` | buildings | Madrasa |
| `building_town_center_abb_ha_01` | buildings | Town Center |
| `building_town_center_capital_abb_ha_01` | buildings | Capital Town Center |
| `building_unit_cavalry_control_abb_ha_01` | buildings | Stable |
| `building_unit_infantry_control_abb_ha_01` | buildings | Barracks |
| `building_unit_naval_abb_ha_01` | buildings | Dock |
| `building_unit_ranged_control_abb_ha_01` | buildings | Archery Range |
| `building_unit_religious_control_abb_ha_01` | buildings | Mosque |
| `building_unit_siege_control_abb_ha_01` | buildings | Siege Workshop |

## Core: abilities

Every ability event re-reads its executer's blueprint. Abilities with an effect base data can't name are left to plugins. Code: [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313).

| Blueprint | Category | Name |
|---|---|---|
| `cambulance_speed_aura_abb_ha_01` | abilities | Field Support |
| `how_influence_abb` | abilities | House of Wisdom Influence |
| `infantry_support_aura_abb_ha_01` | abilities | Infantry Support |
| `mass_heal_passive_abb_ha_01` | abilities | Passive Mass Heal |
| `naval_hold_unload` | abilities | Unload Garrison |
| `siege_carpentry_abb_ha_01` | abilities | Structural Reinforcements |
| `trade_cart_transform_to_villager_abb_ha_01` | abilities | Villager |
| `trade_wing_manager_abb_ha_01` | abilities | trade_wing_manager_abb_ha_01 |
| `trade_wing_trader_food_2_abb_ha` | abilities | Buy Food |
| `trade_wing_trader_food_3_abb_ha` | abilities | Buy Food |
| `trade_wing_trader_food_4_abb_ha` | abilities | Buy Food |
| `trade_wing_trader_skirmisher_2_abb_ha` | abilities | Hire Bedouin Skirmisher |
| `trade_wing_trader_skirmisher_3_abb_ha` | abilities | Hire Bedouin Skirmisher |
| `trade_wing_trader_skirmisher_4_abb_ha` | abilities | Hire Bedouin Skirmisher |
| `trade_wing_trader_stone_2_abb_ha` | abilities | Buy Stone |
| `trade_wing_trader_stone_3_abb_ha` | abilities | Buy Stone |
| `trade_wing_trader_stone_4_abb_ha` | abilities | Buy Stone |
| `trade_wing_trader_swordmaster_2_abb_ha` | abilities | Hire Bedouin Swordsman |
| `trade_wing_trader_swordmaster_3_abb_ha` | abilities | Hire Bedouin Swordsman |
| `trade_wing_trader_swordmaster_4_abb_ha` | abilities | Hire Bedouin Swordsman |
| `trade_wing_trader_trader_2_abb_ha` | abilities | Hire Trader |
| `trade_wing_trader_trader_3_abb_ha` | abilities | Hire Trader |
| `trade_wing_trader_trader_4_abb_ha` | abilities | Hire Trader |
| `trade_wing_trader_villager_2_abb_ha` | abilities | Hire Villager |
| `trade_wing_trader_villager_3_abb_ha` | abilities | Hire Villager |
| `trade_wing_trader_villager_4_abb_ha` | abilities | Hire Villager |
| `trade_wing_trader_wood_2_abb_ha` | abilities | Buy Wood |
| `trade_wing_trader_wood_3_abb_ha` | abilities | Buy Wood |
| `trade_wing_trader_wood_4_abb_ha` | abilities | Buy Wood |
| `villager_transform_to_trade_cart_abb_ha_01` | abilities | Trader |

## Core: stat technologies

Base data names every effect, and each is a stat: hp (`hitpoints`) and resources (`goldGeneration`) are read every tick, the rest isn't recorded. Details are the effects. Code: [recorder.scar:629](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L629), [recorder.scar:1038](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1038).

| Blueprint | Category | Name | Details |
|---|---|---|---|
| `upgrade_camel_archer_comp_bow_abb` | technologies | Phalanx | maxRange |
| `upgrade_infantry_kill_bonus_abb_ha_01` | technologies | Sultan's Mamluks | fireAttack, meleeAttack, rangedAttack, siegeAttack |
| `upgrade_naval_teak_masts_abb` | technologies | Teak Masts | hitpoints |
| `upgrade_scout_los_increase_abb_ha_01` | technologies | Spyglass | lineOfSight |
