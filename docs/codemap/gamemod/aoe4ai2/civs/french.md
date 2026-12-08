# French (`french`)

Written by the [civ audit](../../../scripts/civ-audit.md) from [`french.scar`](../../../../../gamemod/aoe4ai2/assets/scar/civs/french.scar) and base data; rerun it rather than editing this page. Slots: [civ_plugins.md](../civ_plugins.md).

Every blueprint base data gives this race and fewer than half the races, under the code that handles it: Unaccounted 10, Veterancy 11, Core: units 60, Core: buildings 23, Core: abilities 18, Core: stat technologies 10.

## Unaccounted

Nothing in the mod claims these: a plugin slot, a mechanic or a core rule must. Details are base data's effects.

| Blueprint | Category | Name | Base data effects |
|---|---|---|---|
| `building_landmark_age1_casernes_centrales_fre` | buildings | School of Cavalry | none |
| `building_landmark_age1_chamber_of_commerce_fre` | buildings | Chamber of Commerce | none |
| `building_landmark_age2_guild_hall_fre` | buildings | Guild Hall | none |
| `building_landmark_age2_la_chateau_rouge_fre` | buildings | Red Palace | none |
| `building_landmark_age3_ecole_de_poudre_a_canon_fre` | buildings | College of Artillery | none |
| `building_landmark_age3_le_grande_university_fre` | buildings | Royal Institute | none |
| `building_wonder_age4_la_grande_cathedral_fre` | buildings | Notre Dame | none |
| `general_heal_self` | abilities | Fortitude | attackSpeed, unknown |
| `upgrade_enlistment_incentives_fre` | technologies | Enlistment Incentives | unknown |
| `upgrade_landmark_enlistment_incentives_fre` | technologies | Enlistment Incentives | unknown |

## Veterancy

Every `veterancy` entry becomes an `on_upgrade` hook (`load_plugins`) that re-reads every blueprint of the upgrade's owner for a few ticks. Code: [recorder.scar:1244](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1244), [recorder.scar:1263](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1263).

| Blueprint | Category | Name | Entry |
|---|---|---|---|
| `upgrade_unit_archer_3` | upgrades | Upgrade to Veteran | [french.scar:26](../../../../../gamemod/aoe4ai2/assets/scar/civs/french.scar#L26) |
| `upgrade_unit_archer_4` | upgrades | Upgrade to Elite | [french.scar:27](../../../../../gamemod/aoe4ai2/assets/scar/civs/french.scar#L27) |
| `upgrade_unit_crossbowman_4_fre` | upgrades | Upgrade to Elite | [french.scar:28](../../../../../gamemod/aoe4ai2/assets/scar/civs/french.scar#L28) |
| `upgrade_unit_horseman_3` | upgrades | Upgrade to Veteran | [french.scar:29](../../../../../gamemod/aoe4ai2/assets/scar/civs/french.scar#L29) |
| `upgrade_unit_horseman_4` | upgrades | Upgrade to Elite | [french.scar:30](../../../../../gamemod/aoe4ai2/assets/scar/civs/french.scar#L30) |
| `upgrade_unit_knight_3_fre` | upgrades | Upgrade to Veteran | [french.scar:31](../../../../../gamemod/aoe4ai2/assets/scar/civs/french.scar#L31) |
| `upgrade_unit_knight_4_fre` | upgrades | Upgrade to Elite | [french.scar:32](../../../../../gamemod/aoe4ai2/assets/scar/civs/french.scar#L32) |
| `upgrade_unit_manatarms_4` | upgrades | Upgrade to Elite | [french.scar:33](../../../../../gamemod/aoe4ai2/assets/scar/civs/french.scar#L33) |
| `upgrade_unit_spearman_2` | upgrades | Upgrade to Hardened | [french.scar:34](../../../../../gamemod/aoe4ai2/assets/scar/civs/french.scar#L34) |
| `upgrade_unit_spearman_3` | upgrades | Upgrade to Veteran | [french.scar:35](../../../../../gamemod/aoe4ai2/assets/scar/civs/french.scar#L35) |
| `upgrade_unit_spearman_4` | upgrades | Upgrade to Elite | [french.scar:36](../../../../../gamemod/aoe4ai2/assets/scar/civs/french.scar#L36) |

## Core: units

Every player's squads are read in full every tick. Code: [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889).

| Blueprint | Category | Name |
|---|---|---|
| `unit_archer_2_fre` | units | Archer |
| `unit_archer_3_fre` | units | Veteran Archer |
| `unit_archer_4_fre` | units | Elite Archer |
| `unit_bombard_4_fre` | units | Bombard |
| `unit_boucicaut_cmp_fre` | units | Boucicaut |
| `unit_cannon_4_form_fre` | units | Cannon |
| `unit_cannon_4_royal_fre` | units | Royal Cannon |
| `unit_cannon_rouen_fre` | units | Proto-Cannon |
| `unit_caron_de_bosdegas_cmp_fre` | units | Caron de Bosdegas |
| `unit_charles_d_albret_cmp_fre` | units | Charles d'Albret |
| `unit_crossbowman_3_fre` | units | Arbalétrier |
| `unit_crossbowman_4_fre` | units | Elite Arbalétrier |
| `unit_culverin_4_fre` | units | Culverin |
| `unit_culverin_4_royal_fre` | units | Royal Culverin |
| `unit_duke_william_cmp_frc` | units | Duke William |
| `unit_edward_iii_cmp_fre` | units | Edward III Duke of Bar |
| `unit_geoffroy_du_blois_cmp_fre` | units | Geoffroy du Bois |
| `unit_guy_de_rochefort_cmp_fre` | units | Guy de Rochefort |
| `unit_handcannon_4_fre` | units | Handcannoneer |
| `unit_horseman_2_fre` | units | Horseman |
| `unit_horseman_3_fre` | units | Veteran Horseman |
| `unit_horseman_4_fre` | units | Elite Horseman |
| `unit_jean_de_beaumanoir_cmp_fre` | units | Jean de Beaumanoir |
| `unit_joan_of_arc_cmp_fre` | units | Jeanne d'Arc |
| `unit_john_i_cmp_fre` | units | John I Duke of Alencon |
| `unit_king_1_fre` | units | King |
| `unit_king_louis_cmp_fre` | units | King Louis |
| `unit_knight_2_fre` | units | Royal Knight |
| `unit_knight_3_fre` | units | Veteran Royal Knight |
| `unit_knight_4_fre` | units | Elite Royal Knight |
| `unit_manatarms_3_fre` | units | Man-at-Arms |
| `unit_manatarms_4_fre` | units | Elite Man-at-Arms |
| `unit_mangonel_3_fre` | units | Mangonel |
| `unit_monk_3_fre` | units | Monk |
| `unit_naval_combat_ship_2_fre` | units | War Cog |
| `unit_naval_combat_warship_4_fre` | units | Carrack |
| `unit_naval_fireship_3_fre` | units | Demolition Ship |
| `unit_naval_fishing_boat_2_fre` | units | Fishing Boat |
| `unit_naval_galleass_4_fre` | units | Galleass |
| `unit_naval_scout_2_fre` | units | Scout Ship |
| `unit_naval_trade_ship_3_fre` | units | Trade Ship |
| `unit_naval_transport_ship_2_fre` | units | Transport Ship |
| `unit_naval_wargalley_med_3_fre` | units | Galley |
| `unit_olivier_arrel_cmp_fre` | units | Olivier Arrel |
| `unit_ribauldequin_4_form_fre` | units | Ribauldequin |
| `unit_ribauldequin_4_royal_fre` | units | Royal Ribauldequin |
| `unit_scout_1_fre` | units | Scout |
| `unit_shield_villager_cmp_fre` | units | Militia |
| `unit_siege_tower_3_fre` | units | Siege Tower |
| `unit_spearman_1_fre` | units | Spearman |
| `unit_spearman_2_fre` | units | Hardened Spearman |
| `unit_spearman_3_fre` | units | Veteran Spearman |
| `unit_spearman_4_fre` | units | Elite Spearman |
| `unit_springald_3_fre` | units | Springald |
| `unit_trade_cart_fre` | units | Trader |
| `unit_trebuchet_4_cw_fre` | units | Counterweight Trebuchet |
| `unit_trebuchet_4_tr_fre` | units | Traction Trebuchet |
| `unit_villager_1_fre` | units | Villager |
| `unit_workshop_ram_3_fre` | units | Battering Ram |
| `unit_yves_charruel_cmp_fre` | units | Yves Charruel |

## Core: buildings

Every player's buildings are read in full every tick, and a finished construction re-reads its owner's blueprints. Landmarks and wonders are left to hooks. Code: [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300).

| Blueprint | Category | Name |
|---|---|---|
| `building_defense_keep_fre` | buildings | Keep |
| `building_defense_outpost_fre` | buildings | Outpost |
| `building_defense_palisade_fre` | buildings | Palisade |
| `building_defense_palisade_gate_fre` | buildings | Palisade Gate |
| `building_defense_tower_fre` | buildings | Stone Wall Tower |
| `building_defense_wall_fre` | buildings | Stone Wall |
| `building_defense_wall_gate_fre` | buildings | Stone Wall Gate |
| `building_econ_food_control_fre` | buildings | Mill |
| `building_econ_market_control_fre` | buildings | Market |
| `building_econ_mining_camp_control_fre` | buildings | Mining Camp |
| `building_econ_wood_control_fre` | buildings | Lumber Camp |
| `building_house_control_fre` | buildings | House |
| `building_resource_farm_fre` | buildings | Farm |
| `building_tech_unit_infantry_control_fre` | buildings | Blacksmith |
| `building_tech_university_control_fre` | buildings | University |
| `building_town_center_capital_fre` | buildings | Capital Town Center |
| `building_town_center_fre` | buildings | Town Center |
| `building_unit_cavalry_control_fre` | buildings | Stable |
| `building_unit_infantry_control_fre` | buildings | Barracks |
| `building_unit_naval_fre` | buildings | Dock |
| `building_unit_ranged_control_fre` | buildings | Archery Range |
| `building_unit_religious_control_fre` | buildings | Monastery |
| `building_unit_siege_control_fre` | buildings | Siege Workshop |

## Core: abilities

Every ability event re-reads its executer's blueprint. Abilities with an effect base data can't name are left to plugins. Code: [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313).

| Blueprint | Category | Name |
|---|---|---|
| `cannon_swap_fre` | abilities | Artillery Shot |
| `deploy_pavise_fre` | abilities | Deploy Pavise |
| `general_aura_combat` | abilities | Conqueror |
| `keep_influence_fre` | abilities | Royal Institute Influence |
| `lancer_charge_bonus_damage` | abilities | Royal Knight Charge Damage |
| `lancer_charge_bonus_fre` | abilities | lancer_charge_bonus_fre |
| `lancer_charge_melee_boost_fre` | abilities | Melee Boost |
| `leader_attack_speed_activated_lowcd` | abilities | Attack Speed |
| `leader_decay_armor_activated_lowcd` | abilities | Armor |
| `leader_healing_activated` | abilities | Healing |
| `leader_move_speed_activated_lowcd` | abilities | Movement |
| `leader_reduce_armor_activated_lowcd` | abilities | Sunder |
| `market_passive_gold_generation_fre` | abilities | Merchant Guilds |
| `town_center_production_age1_fre` | abilities | Dark Age Town Center Production Speed |
| `town_center_production_age2_fre` | abilities | Feudal Age Town Center Production Speed |
| `town_center_production_age3_fre` | abilities | Castle Age Town Center Production Speed |
| `trade_resource_modifiers_fre` | abilities | trade_resource_modifiers_fre |
| `villager_faster_with_resources_fre` | abilities | villager_faster_with_resources_fre |

## Core: stat technologies

Base data names every effect, and each is a stat: hp (`hitpoints`) and resources (`goldGeneration`) are read every tick, the rest isn't recorded. Details are the effects. Code: [recorder.scar:629](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L629), [recorder.scar:1038](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1038).

| Blueprint | Category | Name | Details |
|---|---|---|---|
| `upgrade_cavalry_bloodline_fre` | technologies | Royal Bloodlines | hitpoints |
| `upgrade_cavalry_cantled_saddle_fre` | technologies | Cantled Saddles | meleeAttack |
| `upgrade_cavalry_chivalry_fre` | technologies | Chivalry | healingRate |
| `upgrade_landmark_cavalry_bloodline_fre` | technologies | Royal Bloodlines | hitpoints |
| `upgrade_landmark_cavalry_chivalry_fre` | technologies | Chivalry | healingRate |
| `upgrade_landmark_ranged_crossbow_stirrups_fre` | technologies | Crossbow Stirrups | attackSpeed |
| `upgrade_market_trickle_fre` | technologies | Merchant Guilds | goldGatherRate |
| `upgrade_naval_long_guns_fre` | technologies | Long Guns | rangedAttack |
| `upgrade_ranged_crossbow_drills_fre` | technologies | Gambesons | meleeArmor |
| `upgrade_ranged_crossbow_stirrups_fre` | technologies | Crossbow Stirrups | attackSpeed |
