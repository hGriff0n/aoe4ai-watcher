# Jeanne d'Arc (`french_ha_01`)

Written by the [civ audit](../../../scripts/civ-audit.md) from [`jeanne_darc.scar`](../../../../../gamemod/aoe4ai2/assets/scar/civs/jeanne_darc.scar) and base data; rerun it rather than editing this page. Slots: [civ_plugins.md](../civ_plugins.md).

## Player keys

| Key | Kind |
|---|---|
| `jeanne_d_arc_total_experience` | float |

## Traits

| Blueprint pattern | Traits | Item keys |
|---|---|---|
| `guild_hall` | - | `guild_hall_resource_bank_fre`, `guild_hall_resource_type_fre` |

## Veterancy

11 upgrades re-read their owner's blueprints: `upgrade_unit_archer_3`, `upgrade_unit_archer_4`, `upgrade_unit_crossbowman_4_fre`, `upgrade_unit_horseman_3`, `upgrade_unit_horseman_4`, `upgrade_unit_knight_3_fre`, `upgrade_unit_knight_4_fre`, `upgrade_unit_manatarms_4`, `upgrade_unit_spearman_2`, `upgrade_unit_spearman_3`, `upgrade_unit_spearman_4`.

## Ledger

Every blueprint base data gives this race and fewer than half the races, and what handles it: UNACCOUNTED 32, core 105, key ok 3. `core` is the recorder's own rule for the category; the rules and verdicts are in [civ-audit.md](../../../scripts/civ-audit.md).

## Blueprints

| Verdict | Category | Blueprint | Name | Handled by | How | Code |
|---|---|---|---|---|---|---|
| UNACCOUNTED | abilities | `jeanne_companion_keep_dummy_keep` | Jeanne's Companions | - | base data effects: unknown | - |
| UNACCOUNTED | abilities | `jeanne_d_arc_aoe_damage_ability_fre_ha_01` | Holy Wrath | - | base data effects: unknown | - |
| UNACCOUNTED | abilities | `jeanne_d_arc_buff_follower_aura_fre_ha_01` | Galvanize the Righteous | - | base data effects: unknown | - |
| UNACCOUNTED | abilities | `jeanne_d_arc_buyback_1_fre_ha_01` | Return of the Saint | - | base data effects: unknown | - |
| UNACCOUNTED | abilities | `jeanne_d_arc_buyback_2_fre_ha_01` | Return of the Saint | - | base data effects: unknown | - |
| UNACCOUNTED | abilities | `jeanne_d_arc_buyback_3_fre_ha_01` | Return of the Saint | - | base data effects: unknown | - |
| UNACCOUNTED | abilities | `jeanne_d_arc_buyback_4_fre_ha_01` | Return of the Saint | - | base data effects: unknown | - |
| UNACCOUNTED | abilities | `jeanne_d_arc_construction_aura_fre_ha_01` | Construct the Kingdom | - | base data effects: unknown | - |
| UNACCOUNTED | abilities | `jeanne_d_arc_divine_restoration_fre_ha_01` | Divine Restoration | - | base data effects: unknown | - |
| UNACCOUNTED | abilities | `jeanne_d_arc_experience_gain_fre_ha_01` | Journey of a Hero | - | base data effects: unknown | - |
| UNACCOUNTED | abilities | `jeanne_d_arc_honorable_heart_fre_ha_01` | Honorable Heart | - | base data effects: unknown | - |
| UNACCOUNTED | abilities | `jeanne_d_arc_influence_building_fre_ha_01` | Consecrate | - | base data effects: unknown | - |
| UNACCOUNTED | abilities | `jeanne_d_arc_inspired_ally_fre_ha_01` | Strength of Heaven | - | base data effects: unknown | - |
| UNACCOUNTED | abilities | `jeanne_d_arc_rallying_call_crossbows_fre_ha_01` | Riders, Ready! | - | base data effects: unknown | - |
| UNACCOUNTED | abilities | `jeanne_d_arc_rallying_call_manatarms_fre_ha_01` | To Arms, Men! | - | base data effects: unknown | - |
| UNACCOUNTED | abilities | `jeanne_d_arc_ranged_damage_ability_fre_ha_01` | Divine Arrow | - | base data effects: unknown | - |
| UNACCOUNTED | abilities | `jeanne_d_arc_talented_builder_fre_ha_01` | Talented Builder | - | base data effects: unknown | - |
| UNACCOUNTED | abilities | `jeanne_d_arc_valorous_inspiration_fre_ha_01` | Valorous Inspiration | - | base data effects: unknown | - |
| UNACCOUNTED | buildings | `building_landmark_age1_casernes_centrales_fre_ha_01` | School of Cavalry | - | base data effects: none | - |
| UNACCOUNTED | buildings | `building_landmark_age1_chamber_of_commerce_fre_ha_01` | Chamber of Commerce | - | base data effects: none | - |
| UNACCOUNTED | buildings | `building_landmark_age2_guild_hall_fre_ha_01` | Guild Hall | - | base data effects: none | - |
| UNACCOUNTED | buildings | `building_landmark_age2_la_chateau_rouge_fre_ha_01` | Red Palace | - | base data effects: none | - |
| UNACCOUNTED | buildings | `building_landmark_age3_ecole_de_poudre_a_canon_fre_ha_01` | College of Artillery | - | base data effects: none | - |
| UNACCOUNTED | buildings | `building_landmark_age3_le_grande_university_fre_ha_01` | Royal Institute | - | base data effects: none | - |
| UNACCOUNTED | buildings | `building_wonder_age4_la_grande_cathedral_fre_ha_01` | Notre Dame | - | base data effects: none | - |
| UNACCOUNTED | technologies | `jeanne_d_arc_journey_of_a_hero_commander_monarch_fre_ha_01` | Field Commander | - | base data effects: none | - |
| UNACCOUNTED | technologies | `jeanne_d_arc_journey_of_a_hero_crossbow_companions_fre_ha_01` | Rider Companions | - | base data effects: none | - |
| UNACCOUNTED | technologies | `jeanne_d_arc_journey_of_a_hero_gunpowder_monarch_fre_ha_01` | Gunpowder Monarch | - | base data effects: none | - |
| UNACCOUNTED | technologies | `jeanne_d_arc_journey_of_a_hero_manatarms_companions_fre_ha_01` | Champion Companions | - | base data effects: none | - |
| UNACCOUNTED | technologies | `jeanne_d_arc_journey_of_a_hero_womanatarms_fre_ha_01` | Path of the Warrior | - | base data effects: none | - |
| UNACCOUNTED | technologies | `jeanne_d_arc_ranged_attack_fre_ha_01` | Path of the Archer | - | base data effects: none | - |
| UNACCOUNTED | technologies | `upgrade_landmark_enlistment_incentives_fre_ha_01` | Ordinance Company | - | base data effects: none | - |
| ok | abilities | `cannon_swap_fre` | Artillery Shot | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `deploy_pavise_fre` | Deploy Pavise | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `jeanne_d_arc_rallying_call_archers_fre_ha_01` | Nock your arrows! | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `jeanne_d_arc_rallying_call_cannon_fre_ha_01` | Bring down the walls! | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `jeanne_d_arc_rallying_call_knights_fre_ha_01` | Forward, companions! | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `jeanne_d_arc_rallying_call_spearmen_fre_ha_01` | Spears up! | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `jeanne_d_arc_rallying_call_units_timer_fre_ha_01` | jeanne_d_arc_rallying_call_units_timer_fre_ha_01 | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `lancer_charge_bonus_damage` | Royal Knight Charge Damage | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `lancer_charge_melee_boost_fre` | Melee Boost | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `market_passive_gold_generation_fre` | Merchant Guilds | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `town_center_production_age1_fre` | Dark Age Town Center Production Speed | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `town_center_production_age2_fre` | Feudal Age Town Center Production Speed | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `town_center_production_age3_fre` | Castle Age Town Center Production Speed | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | buildings | `building_defense_keep_fre_ha_01` | Keep | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_defense_outpost_fre_ha_01` | Outpost | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_defense_palisade_fre_ha_01` | Palisade | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_defense_palisade_gate_fre_ha_01` | Palisade Gate | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_defense_tower_fre_ha_01` | Stone Wall Tower | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_defense_wall_fre_ha_01` | Stone Wall | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_defense_wall_gate_fre_ha_01` | Stone Wall Gate | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_econ_food_control_fre_ha_01` | Mill | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_econ_market_control_fre_ha_01` | Market | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_econ_mining_camp_control_fre_ha_01` | Mining Camp | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_econ_wood_control_fre_ha_01` | Lumber Camp | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_house_control_fre_ha_01` | House | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_resource_farm_fre_ha_01` | Farm | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_tech_unit_infantry_control_fre_ha_01` | Blacksmith | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_tech_university_control_fre_ha_01` | University | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_town_center_capital_fre_ha_01` | Capital Town Center | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_town_center_fre_ha_01` | Town Center | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_unit_cavalry_control_fre_ha_01` | Stable | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_unit_infantry_control_fre_ha_01` | Barracks | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_unit_naval_fre_ha_01` | Dock | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_unit_ranged_control_fre_ha_01` | Archery Range | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_unit_religious_control_fre_ha_01` | Monastery | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_unit_siege_control_fre_ha_01` | Siege Workshop | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | technologies | `upgrade_blacksmith_keep_companion_upgrade_fre_ha_01` | Companion Equipment | core | stats only; hp read every tick | [recorder.scar:629](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L629) |
| ok | technologies | `upgrade_cavalry_bloodline_fre` | Royal Bloodlines | core | stats only; hp read every tick | [recorder.scar:629](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L629) |
| ok | technologies | `upgrade_cavalry_cantled_saddle_fre` | Cantled Saddles | core | stats only, none recorded | - |
| ok | technologies | `upgrade_cavalry_chivalry_fre` | Chivalry | core | stats only, none recorded | - |
| ok | technologies | `upgrade_landmark_cavalry_bloodline_fre` | Royal Bloodlines | core | stats only; hp read every tick | [recorder.scar:629](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L629) |
| ok | technologies | `upgrade_landmark_cavalry_chivalry_fre` | Chivalry | core | stats only, none recorded | - |
| ok | technologies | `upgrade_landmark_keep_companion_upgrade_fre_ha_01` | Companion Equipment | core | stats only; hp read every tick | [recorder.scar:629](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L629) |
| ok | technologies | `upgrade_landmark_ranged_crossbow_stirrups_fre` | Crossbow Stirrups | core | stats only, none recorded | - |
| ok | technologies | `upgrade_market_trickle_fre` | Merchant Guilds | core | stats only, none recorded | - |
| ok | technologies | `upgrade_naval_long_guns_fre` | Long Guns | core | stats only, none recorded | - |
| ok | technologies | `upgrade_ranged_crossbow_drills_fre` | Gambesons | core | stats only, none recorded | - |
| ok | technologies | `upgrade_ranged_crossbow_stirrups_fre` | Crossbow Stirrups | core | stats only, none recorded | - |
| ok | units | `unit_archer_2_fre_ha_01` | Archer | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_archer_3_fre_ha_01` | Veteran Archer | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_archer_4_fre_ha_01` | Elite Archer | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_bombard_4_fre_ha_01` | Bombard | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_cannon_4_fre_ha_01` | Cannon | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_cannon_4_royal_fre_ha_01` | Royal Cannon | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_crossbowman_3_fre_ha_01` | Arbalétrier | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_crossbowman_4_fre_ha_01` | Elite Arbalétrier | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_culverin_4_fre_ha_01` | Culverin | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_culverin_4_royal_fre_ha_01` | Royal Culverin | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_handcannon_4_fre_ha_01` | Handcannoneer | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_horseman_2_fre_ha_01` | Horseman | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_horseman_3_fre_ha_01` | Veteran Horseman | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_horseman_4_fre_ha_01` | Elite Horseman | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_jeanne_d_arc_1_fre_ha_01` | Jeanne d'Arc - Peasant | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_jeanne_d_arc_2_archer_fre_ha_01` | Jeanne d'Arc - Hunter | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_jeanne_d_arc_2_womanatarms_fre_ha_01` | Jeanne d'Arc - Woman-at-Arms | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_jeanne_d_arc_3_melee_knight_fre_ha_01` | Jeanne d'Arc - Knight | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_jeanne_d_arc_3_ranged_knight_fre_ha_01` | Jeanne d'Arc - Mounted Archer | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_jeanne_d_arc_4_melee_monarch_fre_ha_01` | Jeanne d'Arc - Blast Cannon | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_jeanne_d_arc_4_ranged_monarch_fre_ha_01` | Jeanne d'Arc - Markswoman | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_king_1_fre_ha_01` | King | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_knight_2_fre_ha_01` | Royal Knight | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_knight_3_fre_ha_01` | Veteran Royal Knight | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_knight_4_fre_ha_01` | Elite Royal Knight | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_manatarms_3_fre_ha_01` | Man-at-Arms | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_manatarms_4_fre_ha_01` | Elite Man-at-Arms | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_mangonel_3_fre_ha_01` | Mangonel | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_monk_3_fre_ha_01` | Monk | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_naval_combat_ship_2_fre` | War Cog | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_naval_combat_ship_2_fre_ha_01` | Hulk | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_naval_combat_warship_4_fre_ha_01` | Carrack | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_naval_fireship_3_fre_ha_01` | Demolition Ship | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_naval_fishing_boat_2_fre_ha_01` | Fishing Boat | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_naval_galleass_4_fre_ha_01` | Galleass | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_naval_scout_2_fre_ha_01` | Scout Ship | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_naval_trade_ship_3_fre_ha_01` | Trade Ship | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_naval_transport_ship_2_fre_ha_01` | Transport Ship | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_naval_war_galley_3_fre_ha_01` | Galley | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_rally_horseman_3_fre_ha_01` | Jeanne's Rider | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_rally_horseman_4_fre_ha_01` | Jeanne's Elite Rider | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_rally_manatarms_3_fre_ha_01` | Jeanne's Champion | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_rally_manatarms_4_fre_ha_01` | Jeanne's Elite Champion | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_ribauldequin_4_fre_ha_01` | Ribauldequin | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_ribauldequin_4_royal_fre_ha_01` | Royal Ribauldequin | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_scout_1_fre_ha_01` | Scout | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_siege_tower_3_fre_ha_01` | Siege Tower | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_spearman_1_fre_ha_01` | Spearman | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_spearman_2_fre_ha_01` | Hardened Spearman | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_spearman_3_fre_ha_01` | Veteran Spearman | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_spearman_4_fre_ha_01` | Elite Spearman | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_springald_3_fre_ha_01` | Springald | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_trade_cart_fre_ha_01` | Trader | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_trebuchet_4_cw_fre_ha_01` | Counterweight Trebuchet | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_trebuchet_4_tr_fre_ha_01` | Traction Trebuchet | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_villager_1_fre_ha_01` | Villager | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_workshop_ram_3_fre_ha_01` | Battering Ram | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |

## State-model keys

| Verdict | Key | Bound by | Read by | Code |
|---|---|---|---|---|
| ok | `guild_hall_resource_bank_fre` | FrenchGuildHallEntity.Float | trait `guild_hall` | [jeanne_darc.scar:25](../../../../../gamemod/aoe4ai2/assets/scar/civs/jeanne_darc.scar#L25) |
| ok | `guild_hall_resource_type_fre` | FrenchGuildHallEntity.Float | trait `guild_hall` | [jeanne_darc.scar:25](../../../../../gamemod/aoe4ai2/assets/scar/civs/jeanne_darc.scar#L25) |
| ok | `jeanne_d_arc_total_experience` | plugin only | player_keys | [jeanne_darc.scar:23](../../../../../gamemod/aoe4ai2/assets/scar/civs/jeanne_darc.scar#L23) |
