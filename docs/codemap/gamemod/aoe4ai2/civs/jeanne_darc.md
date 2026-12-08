# Jeanne d'Arc (`french_ha_01`)

Written by the [civ audit](../../../scripts/civ-audit.md) from [`jeanne_darc.scar`](../../../../../gamemod/aoe4ai2/assets/scar/civs/jeanne_darc.scar) and base data; rerun it rather than editing this page. Slots: [civ_plugins.md](../civ_plugins.md).

Every blueprint base data gives this race and fewer than half the races, under the code that handles it: Unaccounted 32, Veterancy 11, Core: units 57, Core: buildings 23, Core: abilities 13, Core: stat technologies 12.

## Unaccounted

Nothing in the mod claims these: a plugin slot, a mechanic or a core rule must. Details are base data's effects.

| Blueprint | Category | Name | Base data effects |
|---|---|---|---|
| `building_landmark_age1_casernes_centrales_fre_ha_01` | buildings | School of Cavalry | none |
| `building_landmark_age1_chamber_of_commerce_fre_ha_01` | buildings | Chamber of Commerce | none |
| `building_landmark_age2_guild_hall_fre_ha_01` | buildings | Guild Hall | none |
| `building_landmark_age2_la_chateau_rouge_fre_ha_01` | buildings | Red Palace | none |
| `building_landmark_age3_ecole_de_poudre_a_canon_fre_ha_01` | buildings | College of Artillery | none |
| `building_landmark_age3_le_grande_university_fre_ha_01` | buildings | Royal Institute | none |
| `building_wonder_age4_la_grande_cathedral_fre_ha_01` | buildings | Notre Dame | none |
| `jeanne_companion_keep_dummy_keep` | abilities | Jeanne's Companions | unknown |
| `jeanne_d_arc_aoe_damage_ability_fre_ha_01` | abilities | Holy Wrath | unknown |
| `jeanne_d_arc_buff_follower_aura_fre_ha_01` | abilities | Galvanize the Righteous | unknown |
| `jeanne_d_arc_buyback_1_fre_ha_01` | abilities | Return of the Saint | unknown |
| `jeanne_d_arc_buyback_2_fre_ha_01` | abilities | Return of the Saint | unknown |
| `jeanne_d_arc_buyback_3_fre_ha_01` | abilities | Return of the Saint | unknown |
| `jeanne_d_arc_buyback_4_fre_ha_01` | abilities | Return of the Saint | unknown |
| `jeanne_d_arc_construction_aura_fre_ha_01` | abilities | Construct the Kingdom | unknown |
| `jeanne_d_arc_divine_restoration_fre_ha_01` | abilities | Divine Restoration | unknown |
| `jeanne_d_arc_experience_gain_fre_ha_01` | abilities | Journey of a Hero | unknown |
| `jeanne_d_arc_honorable_heart_fre_ha_01` | abilities | Honorable Heart | unknown |
| `jeanne_d_arc_influence_building_fre_ha_01` | abilities | Consecrate | unknown |
| `jeanne_d_arc_inspired_ally_fre_ha_01` | abilities | Strength of Heaven | unknown |
| `jeanne_d_arc_journey_of_a_hero_commander_monarch_fre_ha_01` | technologies | Field Commander | none |
| `jeanne_d_arc_journey_of_a_hero_crossbow_companions_fre_ha_01` | technologies | Rider Companions | none |
| `jeanne_d_arc_journey_of_a_hero_gunpowder_monarch_fre_ha_01` | technologies | Gunpowder Monarch | none |
| `jeanne_d_arc_journey_of_a_hero_manatarms_companions_fre_ha_01` | technologies | Champion Companions | none |
| `jeanne_d_arc_journey_of_a_hero_womanatarms_fre_ha_01` | technologies | Path of the Warrior | none |
| `jeanne_d_arc_rallying_call_crossbows_fre_ha_01` | abilities | Riders, Ready! | unknown |
| `jeanne_d_arc_rallying_call_manatarms_fre_ha_01` | abilities | To Arms, Men! | unknown |
| `jeanne_d_arc_ranged_attack_fre_ha_01` | technologies | Path of the Archer | none |
| `jeanne_d_arc_ranged_damage_ability_fre_ha_01` | abilities | Divine Arrow | unknown |
| `jeanne_d_arc_talented_builder_fre_ha_01` | abilities | Talented Builder | unknown |
| `jeanne_d_arc_valorous_inspiration_fre_ha_01` | abilities | Valorous Inspiration | unknown |
| `upgrade_landmark_enlistment_incentives_fre_ha_01` | technologies | Ordinance Company | none |

## Veterancy

Every `veterancy` entry becomes an `on_upgrade` hook (`load_plugins`) that re-reads every blueprint of the upgrade's owner for a few ticks. Code: [recorder.scar:1244](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1244), [recorder.scar:1263](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1263).

| Blueprint | Category | Name | Entry |
|---|---|---|---|
| `upgrade_unit_archer_3` | upgrades | Upgrade to Veteran | [jeanne_darc.scar:29](../../../../../gamemod/aoe4ai2/assets/scar/civs/jeanne_darc.scar#L29) |
| `upgrade_unit_archer_4` | upgrades | Upgrade to Elite | [jeanne_darc.scar:30](../../../../../gamemod/aoe4ai2/assets/scar/civs/jeanne_darc.scar#L30) |
| `upgrade_unit_crossbowman_4_fre` | upgrades | Upgrade to Elite | [jeanne_darc.scar:31](../../../../../gamemod/aoe4ai2/assets/scar/civs/jeanne_darc.scar#L31) |
| `upgrade_unit_horseman_3` | upgrades | Upgrade to Veteran | [jeanne_darc.scar:32](../../../../../gamemod/aoe4ai2/assets/scar/civs/jeanne_darc.scar#L32) |
| `upgrade_unit_horseman_4` | upgrades | Upgrade to Elite | [jeanne_darc.scar:33](../../../../../gamemod/aoe4ai2/assets/scar/civs/jeanne_darc.scar#L33) |
| `upgrade_unit_knight_3_fre` | upgrades | Upgrade to Veteran | [jeanne_darc.scar:34](../../../../../gamemod/aoe4ai2/assets/scar/civs/jeanne_darc.scar#L34) |
| `upgrade_unit_knight_4_fre` | upgrades | Upgrade to Elite | [jeanne_darc.scar:35](../../../../../gamemod/aoe4ai2/assets/scar/civs/jeanne_darc.scar#L35) |
| `upgrade_unit_manatarms_4` | upgrades | Upgrade to Elite | [jeanne_darc.scar:36](../../../../../gamemod/aoe4ai2/assets/scar/civs/jeanne_darc.scar#L36) |
| `upgrade_unit_spearman_2` | upgrades | Upgrade to Hardened | [jeanne_darc.scar:37](../../../../../gamemod/aoe4ai2/assets/scar/civs/jeanne_darc.scar#L37) |
| `upgrade_unit_spearman_3` | upgrades | Upgrade to Veteran | [jeanne_darc.scar:38](../../../../../gamemod/aoe4ai2/assets/scar/civs/jeanne_darc.scar#L38) |
| `upgrade_unit_spearman_4` | upgrades | Upgrade to Elite | [jeanne_darc.scar:39](../../../../../gamemod/aoe4ai2/assets/scar/civs/jeanne_darc.scar#L39) |

## Core: units

Every player's squads are read in full every tick. Code: [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889).

| Blueprint | Category | Name |
|---|---|---|
| `unit_archer_2_fre_ha_01` | units | Archer |
| `unit_archer_3_fre_ha_01` | units | Veteran Archer |
| `unit_archer_4_fre_ha_01` | units | Elite Archer |
| `unit_bombard_4_fre_ha_01` | units | Bombard |
| `unit_cannon_4_fre_ha_01` | units | Cannon |
| `unit_cannon_4_royal_fre_ha_01` | units | Royal Cannon |
| `unit_crossbowman_3_fre_ha_01` | units | Arbalétrier |
| `unit_crossbowman_4_fre_ha_01` | units | Elite Arbalétrier |
| `unit_culverin_4_fre_ha_01` | units | Culverin |
| `unit_culverin_4_royal_fre_ha_01` | units | Royal Culverin |
| `unit_handcannon_4_fre_ha_01` | units | Handcannoneer |
| `unit_horseman_2_fre_ha_01` | units | Horseman |
| `unit_horseman_3_fre_ha_01` | units | Veteran Horseman |
| `unit_horseman_4_fre_ha_01` | units | Elite Horseman |
| `unit_jeanne_d_arc_1_fre_ha_01` | units | Jeanne d'Arc - Peasant |
| `unit_jeanne_d_arc_2_archer_fre_ha_01` | units | Jeanne d'Arc - Hunter |
| `unit_jeanne_d_arc_2_womanatarms_fre_ha_01` | units | Jeanne d'Arc - Woman-at-Arms |
| `unit_jeanne_d_arc_3_melee_knight_fre_ha_01` | units | Jeanne d'Arc - Knight |
| `unit_jeanne_d_arc_3_ranged_knight_fre_ha_01` | units | Jeanne d'Arc - Mounted Archer |
| `unit_jeanne_d_arc_4_melee_monarch_fre_ha_01` | units | Jeanne d'Arc - Blast Cannon |
| `unit_jeanne_d_arc_4_ranged_monarch_fre_ha_01` | units | Jeanne d'Arc - Markswoman |
| `unit_king_1_fre_ha_01` | units | King |
| `unit_knight_2_fre_ha_01` | units | Royal Knight |
| `unit_knight_3_fre_ha_01` | units | Veteran Royal Knight |
| `unit_knight_4_fre_ha_01` | units | Elite Royal Knight |
| `unit_manatarms_3_fre_ha_01` | units | Man-at-Arms |
| `unit_manatarms_4_fre_ha_01` | units | Elite Man-at-Arms |
| `unit_mangonel_3_fre_ha_01` | units | Mangonel |
| `unit_monk_3_fre_ha_01` | units | Monk |
| `unit_naval_combat_ship_2_fre` | units | War Cog |
| `unit_naval_combat_ship_2_fre_ha_01` | units | Hulk |
| `unit_naval_combat_warship_4_fre_ha_01` | units | Carrack |
| `unit_naval_fireship_3_fre_ha_01` | units | Demolition Ship |
| `unit_naval_fishing_boat_2_fre_ha_01` | units | Fishing Boat |
| `unit_naval_galleass_4_fre_ha_01` | units | Galleass |
| `unit_naval_scout_2_fre_ha_01` | units | Scout Ship |
| `unit_naval_trade_ship_3_fre_ha_01` | units | Trade Ship |
| `unit_naval_transport_ship_2_fre_ha_01` | units | Transport Ship |
| `unit_naval_war_galley_3_fre_ha_01` | units | Galley |
| `unit_rally_horseman_3_fre_ha_01` | units | Jeanne's Rider |
| `unit_rally_horseman_4_fre_ha_01` | units | Jeanne's Elite Rider |
| `unit_rally_manatarms_3_fre_ha_01` | units | Jeanne's Champion |
| `unit_rally_manatarms_4_fre_ha_01` | units | Jeanne's Elite Champion |
| `unit_ribauldequin_4_fre_ha_01` | units | Ribauldequin |
| `unit_ribauldequin_4_royal_fre_ha_01` | units | Royal Ribauldequin |
| `unit_scout_1_fre_ha_01` | units | Scout |
| `unit_siege_tower_3_fre_ha_01` | units | Siege Tower |
| `unit_spearman_1_fre_ha_01` | units | Spearman |
| `unit_spearman_2_fre_ha_01` | units | Hardened Spearman |
| `unit_spearman_3_fre_ha_01` | units | Veteran Spearman |
| `unit_spearman_4_fre_ha_01` | units | Elite Spearman |
| `unit_springald_3_fre_ha_01` | units | Springald |
| `unit_trade_cart_fre_ha_01` | units | Trader |
| `unit_trebuchet_4_cw_fre_ha_01` | units | Counterweight Trebuchet |
| `unit_trebuchet_4_tr_fre_ha_01` | units | Traction Trebuchet |
| `unit_villager_1_fre_ha_01` | units | Villager |
| `unit_workshop_ram_3_fre_ha_01` | units | Battering Ram |

## Core: buildings

Every player's buildings are read in full every tick, and a finished construction re-reads its owner's blueprints. Landmarks and wonders are left to hooks. Code: [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300).

| Blueprint | Category | Name |
|---|---|---|
| `building_defense_keep_fre_ha_01` | buildings | Keep |
| `building_defense_outpost_fre_ha_01` | buildings | Outpost |
| `building_defense_palisade_fre_ha_01` | buildings | Palisade |
| `building_defense_palisade_gate_fre_ha_01` | buildings | Palisade Gate |
| `building_defense_tower_fre_ha_01` | buildings | Stone Wall Tower |
| `building_defense_wall_fre_ha_01` | buildings | Stone Wall |
| `building_defense_wall_gate_fre_ha_01` | buildings | Stone Wall Gate |
| `building_econ_food_control_fre_ha_01` | buildings | Mill |
| `building_econ_market_control_fre_ha_01` | buildings | Market |
| `building_econ_mining_camp_control_fre_ha_01` | buildings | Mining Camp |
| `building_econ_wood_control_fre_ha_01` | buildings | Lumber Camp |
| `building_house_control_fre_ha_01` | buildings | House |
| `building_resource_farm_fre_ha_01` | buildings | Farm |
| `building_tech_unit_infantry_control_fre_ha_01` | buildings | Blacksmith |
| `building_tech_university_control_fre_ha_01` | buildings | University |
| `building_town_center_capital_fre_ha_01` | buildings | Capital Town Center |
| `building_town_center_fre_ha_01` | buildings | Town Center |
| `building_unit_cavalry_control_fre_ha_01` | buildings | Stable |
| `building_unit_infantry_control_fre_ha_01` | buildings | Barracks |
| `building_unit_naval_fre_ha_01` | buildings | Dock |
| `building_unit_ranged_control_fre_ha_01` | buildings | Archery Range |
| `building_unit_religious_control_fre_ha_01` | buildings | Monastery |
| `building_unit_siege_control_fre_ha_01` | buildings | Siege Workshop |

## Core: abilities

Every ability event re-reads its executer's blueprint. Abilities with an effect base data can't name are left to plugins. Code: [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313).

| Blueprint | Category | Name |
|---|---|---|
| `cannon_swap_fre` | abilities | Artillery Shot |
| `deploy_pavise_fre` | abilities | Deploy Pavise |
| `jeanne_d_arc_rallying_call_archers_fre_ha_01` | abilities | Nock your arrows! |
| `jeanne_d_arc_rallying_call_cannon_fre_ha_01` | abilities | Bring down the walls! |
| `jeanne_d_arc_rallying_call_knights_fre_ha_01` | abilities | Forward, companions! |
| `jeanne_d_arc_rallying_call_spearmen_fre_ha_01` | abilities | Spears up! |
| `jeanne_d_arc_rallying_call_units_timer_fre_ha_01` | abilities | jeanne_d_arc_rallying_call_units_timer_fre_ha_01 |
| `lancer_charge_bonus_damage` | abilities | Royal Knight Charge Damage |
| `lancer_charge_melee_boost_fre` | abilities | Melee Boost |
| `market_passive_gold_generation_fre` | abilities | Merchant Guilds |
| `town_center_production_age1_fre` | abilities | Dark Age Town Center Production Speed |
| `town_center_production_age2_fre` | abilities | Feudal Age Town Center Production Speed |
| `town_center_production_age3_fre` | abilities | Castle Age Town Center Production Speed |

## Core: stat technologies

Base data names every effect, and each is a stat: hp (`hitpoints`) and resources (`goldGeneration`) are read every tick, the rest isn't recorded. Details are the effects. Code: [recorder.scar:629](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L629), [recorder.scar:1038](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1038).

| Blueprint | Category | Name | Details |
|---|---|---|---|
| `upgrade_blacksmith_keep_companion_upgrade_fre_ha_01` | technologies | Companion Equipment | hitpoints, meleeArmor, meleeAttack, rangedArmor, rangedAttack |
| `upgrade_cavalry_bloodline_fre` | technologies | Royal Bloodlines | hitpoints |
| `upgrade_cavalry_cantled_saddle_fre` | technologies | Cantled Saddles | meleeAttack |
| `upgrade_cavalry_chivalry_fre` | technologies | Chivalry | healingRate |
| `upgrade_landmark_cavalry_bloodline_fre` | technologies | Royal Bloodlines | hitpoints |
| `upgrade_landmark_cavalry_chivalry_fre` | technologies | Chivalry | healingRate |
| `upgrade_landmark_keep_companion_upgrade_fre_ha_01` | technologies | Companion Equipment | hitpoints, meleeArmor, meleeAttack, rangedArmor, rangedAttack |
| `upgrade_landmark_ranged_crossbow_stirrups_fre` | technologies | Crossbow Stirrups | attackSpeed |
| `upgrade_market_trickle_fre` | technologies | Merchant Guilds | goldGatherRate |
| `upgrade_naval_long_guns_fre` | technologies | Long Guns | rangedAttack |
| `upgrade_ranged_crossbow_drills_fre` | technologies | Gambesons | meleeArmor |
| `upgrade_ranged_crossbow_stirrups_fre` | technologies | Crossbow Stirrups | attackSpeed |
