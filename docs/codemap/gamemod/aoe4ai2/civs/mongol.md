# Mongol (`mongol`)

Written by the [civ audit](../../../scripts/civ-audit.md) from [`mongol.scar`](../../../../../gamemod/aoe4ai2/assets/scar/civs/mongol.scar) and base data; rerun it rather than editing this page. Slots: [civ_plugins.md](../civ_plugins.md).

Every blueprint base data gives this race and fewer than half the races, under the code that handles it: Unaccounted 30, Veterancy 14, Nothing to record 5, Core: units 67, Core: buildings 14, Core: abilities 33, Core: stat technologies 47.

## Unaccounted

Nothing in the mod claims these: a plugin slot, a mechanic or a core rule must. Details are base data's effects.

| Blueprint | Category | Name | Base data effects |
|---|---|---|---|
| `building_wonder_age1_deer_stones_mon` | buildings | Deer Stones | none |
| `building_wonder_age1_kurultai_mon` | buildings | Kurultai | none |
| `building_wonder_age2_karakorum_mon` | buildings | The Silver Tree | none |
| `building_wonder_age2_khara_khoto_mon` | buildings | Steppe Redoubt | none |
| `building_wonder_age3_khanbaliq_mon` | buildings | Khaganate Palace | none |
| `building_wonder_age3_stupa_mon` | buildings | The White Stupa | none |
| `building_wonder_age4_final_wonder_mon` | buildings | Monument of the Great Khan | none |
| `upgrade_econ_resource_gold_harvest_rate_3_improved_mon` | technologies | Shaft Mining (Improved) | none |
| `upgrade_econ_resource_gold_harvest_rate_3_mon` | technologies | Shaft Mining | none |
| `upgrade_econ_resource_wood_fell_rate_1_improved_mon` | technologies | Forestry (Improved) | unknown |
| `upgrade_econ_resource_wood_fell_rate_1_mon` | technologies | Forestry | unknown |
| `upgrade_improved_siege_engineers_mon` | technologies | Siege Engineering (Improved) | unknown |
| `upgrade_khan_signal_arrow_improved_mon` | technologies | Whistling Arrows (Improved) | unknown |
| `upgrade_khan_signal_arrow_mon` | technologies | Whistling Arrows | unknown |
| `upgrade_naval_piracy_mon` | technologies | Piracy | unknown |
| `upgrade_ortoo_all_units_mon` | technologies | Yam Network | unknown |
| `upgrade_outpost_arrowslits_mon` | technologies | Arrowslits | unknown |
| `upgrade_outpost_cannon_mon` | technologies | Cannon Emplacement | unknown |
| `upgrade_outpost_springald_mon` | technologies | Springald Emplacement | unknown |
| `upgrade_raid_bounty_improved_mon` | technologies | Raid Bounty (Improved) | unknown |
| `upgrade_raid_bounty_mon` | technologies | Raid Bounty | unknown |
| `upgrade_raid_stone_bounty_improved_mon` | technologies | Stone Bounty (Improved) | unknown |
| `upgrade_raid_stone_bounty_mon` | technologies | Stone Bounty | unknown |
| `upgrade_ranged_archer_silkstring_mon` | technologies | Silk Bowstrings | none |
| `upgrade_ranged_leadshot_mon` | technologies | Serpentine Powder | none |
| `upgrade_religious_monastery_ovoo_mon` | technologies | Monastic Shrines | unknown |
| `upgrade_trader_silkroad_stone_improved_mon` | technologies | Stone Commerce (Improved) | unknown |
| `upgrade_trader_silkroad_stone_mon` | technologies | Stone Commerce | unknown |
| `upgrade_unit_town_center_faster_packing_1_improved_mon` | upgrades | Superior Mobility (Improved) | none |
| `upgrade_unit_town_center_faster_packing_1_mon` | technologies | Superior Mobility | none |

## Veterancy

Every `veterancy` entry becomes an `on_upgrade` hook (`load_plugins`) that re-reads every blueprint of the upgrade's owner for a few ticks. Code: [recorder.scar:1244](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1244), [recorder.scar:1263](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1263).

| Blueprint | Category | Name | Entry |
|---|---|---|---|
| `upgrade_unit_archer_3_mon` | upgrades | Upgrade to Veteran | [mongol.scar:32](../../../../../gamemod/aoe4ai2/assets/scar/civs/mongol.scar#L32) |
| `upgrade_unit_archer_4_mon` | upgrades | Upgrade to Elite | [mongol.scar:33](../../../../../gamemod/aoe4ai2/assets/scar/civs/mongol.scar#L33) |
| `upgrade_unit_crossbowman_4_mon` | upgrades | Upgrade to Elite | [mongol.scar:34](../../../../../gamemod/aoe4ai2/assets/scar/civs/mongol.scar#L34) |
| `upgrade_unit_horsearcher_3_mon` | upgrades | Upgrade to Veteran | [mongol.scar:35](../../../../../gamemod/aoe4ai2/assets/scar/civs/mongol.scar#L35) |
| `upgrade_unit_horsearcher_4_mon` | upgrades | Upgrade to Elite | [mongol.scar:36](../../../../../gamemod/aoe4ai2/assets/scar/civs/mongol.scar#L36) |
| `upgrade_unit_horseman_2_mon` | upgrades | Upgrade to Horseman | [mongol.scar:37](../../../../../gamemod/aoe4ai2/assets/scar/civs/mongol.scar#L37) |
| `upgrade_unit_horseman_3_mon` | upgrades | Upgrade to Veteran | [mongol.scar:38](../../../../../gamemod/aoe4ai2/assets/scar/civs/mongol.scar#L38) |
| `upgrade_unit_horseman_4_mon` | upgrades | Upgrade to Elite | [mongol.scar:39](../../../../../gamemod/aoe4ai2/assets/scar/civs/mongol.scar#L39) |
| `upgrade_unit_knight_3_mon` | upgrades | Upgrade to Veteran | [mongol.scar:40](../../../../../gamemod/aoe4ai2/assets/scar/civs/mongol.scar#L40) |
| `upgrade_unit_knight_4_mon` | upgrades | Upgrade to Elite | [mongol.scar:41](../../../../../gamemod/aoe4ai2/assets/scar/civs/mongol.scar#L41) |
| `upgrade_unit_manatarms_4_mon` | upgrades | Upgrade to Elite | [mongol.scar:42](../../../../../gamemod/aoe4ai2/assets/scar/civs/mongol.scar#L42) |
| `upgrade_unit_spearman_2_mon` | upgrades | Upgrade to Hardened | [mongol.scar:43](../../../../../gamemod/aoe4ai2/assets/scar/civs/mongol.scar#L43) |
| `upgrade_unit_spearman_3_mon` | upgrades | Upgrade to Veteran | [mongol.scar:44](../../../../../gamemod/aoe4ai2/assets/scar/civs/mongol.scar#L44) |
| `upgrade_unit_spearman_4_mon` | upgrades | Upgrade to Elite | [mongol.scar:45](../../../../../gamemod/aoe4ai2/assets/scar/civs/mongol.scar#L45) |

## Nothing to record

Listed in `none_needed`, each with why; the recorder doesn't report them as unknown civ content (`check_known`). Code: [recorder.scar:1253](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1253).

| Blueprint | Category | Name | Details | Entry |
|---|---|---|---|---|
| `upgrade_unit_religious_herbal_medicine_4_improved_mon` | technologies | Herbal Medicine (Improved) | Herbal Medicine (Improved): a technology, not a unit upgrade | [mongol.scar:49](../../../../../gamemod/aoe4ai2/assets/scar/civs/mongol.scar#L49) |
| `upgrade_unit_religious_piety_4_improved_mon` | technologies | Piety (Improved) | Piety (Improved): a technology, not a unit upgrade | [mongol.scar:50](../../../../../gamemod/aoe4ai2/assets/scar/civs/mongol.scar#L50) |
| `upgrade_unit_religious_piety_4_mon` | technologies | Piety | Piety: a technology, not a unit upgrade | [mongol.scar:51](../../../../../gamemod/aoe4ai2/assets/scar/civs/mongol.scar#L51) |
| `upgrade_unit_religious_tithe_barn_4_improved_mon` | technologies | Tithe Barns (Improved) | Tithe Barns (Improved): a technology, not a unit upgrade | [mongol.scar:52](../../../../../gamemod/aoe4ai2/assets/scar/civs/mongol.scar#L52) |
| `upgrade_unit_religious_tithe_barn_4_mon` | technologies | Tithe Barns | Tithe Barns: a technology, not a unit upgrade | [mongol.scar:53](../../../../../gamemod/aoe4ai2/assets/scar/civs/mongol.scar#L53) |

## Core: units

Every player's squads are read in full every tick. Code: [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889).

| Blueprint | Category | Name |
|---|---|---|
| `unit_archer_2_mon` | units | Archer |
| `unit_archer_3_mon` | units | Veteran Archer |
| `unit_archer_4_mon` | units | Elite Archer |
| `unit_baidar_cmp_mon` | units | Baidar |
| `unit_batu_khan_cmp_mon` | units | Batu Khan |
| `unit_bombard_4_mon` | units | Bombard |
| `unit_cannon_4_mon` | units | Cannon |
| `unit_crossbowman_3_mon` | units | Crossbowman |
| `unit_crossbowman_4_mon` | units | Elite Crossbowman |
| `unit_culverin_4_mon` | units | Culverin |
| `unit_genghis_khan_cmp_mon` | units | Genghis Khan |
| `unit_great_trebuchet_cmp_mon` | units | Huihui Pao |
| `unit_handcannon_4_mon` | units | Handcannoneer |
| `unit_horsearcher_2_mon` | units | Mangudai |
| `unit_horsearcher_3_mon` | units | Veteran Mangudai |
| `unit_horsearcher_4_mon` | units | Elite Mangudai |
| `unit_horseman_1_mon` | units | Early Horseman |
| `unit_horseman_2_mon` | units | Horseman |
| `unit_horseman_3_mon` | units | Veteran Horseman |
| `unit_horseman_4_mon` | units | Elite Horseman |
| `unit_ismail_cmp_mon` | units | Ismail |
| `unit_kadan_cmp_mon` | units | Kadan |
| `unit_khan_1_mon` | units | Khan |
| `unit_khan_2_mon` | units | Hardened Khan |
| `unit_khan_3_mon` | units | Veteran Khan |
| `unit_khan_4_mon` | units | Elite Khan |
| `unit_khan_hunter_deer_2_mon` | units | Khan's Hunter |
| `unit_khan_hunter_deer_3_mon` | units | Veteran Khan's Hunter |
| `unit_khan_hunter_deer_4_mon` | units | Elite Khan's Hunter |
| `unit_king_1_mon` | units | King |
| `unit_kitbuqa_cmp_mon` | units | Kitbuqa |
| `unit_knight_2_mon` | units | Keshik |
| `unit_knight_3_cmp_mon` | units | Lancer |
| `unit_knight_3_mon` | units | Veteran Keshik |
| `unit_knight_4_mon` | units | Elite Keshik |
| `unit_liu_zheng_cmp_mon` | units | Liu Zheng |
| `unit_manatarms_3_mon` | units | Man-at-Arms |
| `unit_manatarms_4_mon` | units | Elite Man-at-Arms |
| `unit_mangonel_3_mon` | units | Mangonel |
| `unit_militia_cmp_mon` | units | Militia |
| `unit_mongke_khan_cmp_mon` | units | Mongke Khan |
| `unit_monk_3_mon` | units | Shaman |
| `unit_naval_combat_ship_2_mon` | units | War Junk |
| `unit_naval_combat_warship_4_mon` | units | Baochuan |
| `unit_naval_fireship_3_mon` | units | Explosive Junk |
| `unit_naval_fishing_boat_2_mon` | units | Fishing Boat |
| `unit_naval_light_junk_2_mon` | units | Light Junk |
| `unit_naval_scout_2_mon` | units | Scout Ship |
| `unit_naval_trade_ship_3_mon` | units | Trade Ship |
| `unit_naval_transport_ship_2_mon` | units | Transport Ship |
| `unit_orda_khan_cmp_mon` | units | Orda Khan |
| `unit_ram_cru` | units | Battering Ram |
| `unit_ribauldequin_4_mon` | units | Ribauldequin |
| `unit_scout_female_mon` | units | Scout |
| `unit_siege_tower_3_mon` | units | Siege Tower |
| `unit_spearman_1_mon` | units | Spearman |
| `unit_spearman_2_mon` | units | Hardened Spearman |
| `unit_spearman_3_mon` | units | Veteran Spearman |
| `unit_spearman_4_mon` | units | Elite Spearman |
| `unit_springald_3_mon` | units | Springald |
| `unit_subutai_1_cmp_mon` | units | General Subutai |
| `unit_subutai_3_cmp_mon` | units | General Subutai |
| `unit_trade_cart_mon` | units | Trader |
| `unit_trebuchet_4_cw_mon` | units | Counterweight Trebuchet |
| `unit_trebuchet_4_tr_field_construct_mon` | units | Traction Trebuchet |
| `unit_trebuchet_4_tr_mon` | units | Traction Trebuchet |
| `unit_villager_1_mon` | units | Villager |

## Core: buildings

Every player's buildings are read in full every tick, and a finished construction re-reads its owner's blueprints. Landmarks and wonders are left to hooks. Code: [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300).

| Blueprint | Category | Name |
|---|---|---|
| `building_defense_outpost_mon` | buildings | Outpost |
| `building_econ_market_mon` | buildings | Market |
| `building_house_mon` | buildings | Ger |
| `building_pasture_mon` | buildings | Pasture |
| `building_stone_deposit_ovoo_mon` | buildings | Ovoo |
| `building_tech_unit_infantry_mon` | buildings | Blacksmith |
| `building_town_center_capital_mon` | buildings | Capital Town Center |
| `building_town_center_mon` | buildings | Town Center |
| `building_unit_cavalry_mon` | buildings | Stable |
| `building_unit_infantry_mon` | buildings | Barracks |
| `building_unit_naval_mon` | buildings | Dock |
| `building_unit_ranged_mon` | buildings | Archery Range |
| `building_unit_religious_mon` | buildings | Prayer Tent |
| `building_unit_siege_mon` | buildings | Siege Workshop |

## Core: abilities

Every ability event re-reads its executer's blueprint. Abilities with an effect base data can't name are left to plugins. Code: [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313).

| Blueprint | Category | Name |
|---|---|---|
| `buff_spec_monastery_ovoo_bonus_mon` | abilities | (translation not found) (11166891) |
| `deploy_campfire_eng` | abilities | Setup Camp |
| `dummy_wonder_relics_buff_0_mon` | abilities | dummy_wonder_relics_buff_0_mon |
| `dummy_wonder_relics_buff_1_mon` | abilities | dummy_wonder_relics_buff_1_mon |
| `dummy_wonder_relics_buff_2_mon` | abilities | dummy_wonder_relics_buff_2_mon |
| `dummy_wonder_relics_buff_3_mon` | abilities | dummy_wonder_relics_buff_3_mon |
| `khan_drop_off_all_at_entity` | abilities | khan_drop_off_all_at_entity |
| `khan_drop_off_herd_at_entity` | abilities | Herd Sheep to Building |
| `khan_hunter_deer_range_aura_mon` | abilities | Khan's Hunter Range Aura |
| `khan_signal_arrow_range_mon` | abilities | khan_signal_arrow_range_mon |
| `kurultai_healing_aura_mon` | abilities | Kurultai Aura |
| `kurultai_khan_aura_mon` | abilities | kurultai_khan_aura_mon |
| `lancer_healing_mon` | abilities | Keshik Healing |
| `leader_construction_activated` | abilities | Construction |
| `leader_falcon_sight` | abilities | Imperial Falcon |
| `leader_improved_armor_maneuver_arrow` | abilities | Charge Arrow |
| `leader_improved_incendiary_attack_speed_arrow` | abilities | Raiding Arrow |
| `leader_production_mon_activated` | abilities | Production |
| `mangudai_movement_manager` | abilities | mangudai_movement_manager |
| `market_silk_road_passive_ui_mon` | abilities | Silk Road |
| `ortoo_outpost_speed_aura_mon` | abilities | Yam |
| `outpost_speed_improved_mon` | abilities | Yam Network (Improved) |
| `ovoo_influence_mon` | abilities | Ovoo Influence |
| `pack_landmark_mon` | abilities | Pack Up |
| `pasture_sheep_spawn` | abilities | Sheep Breeding |
| `saints_blessing_mon` | abilities | Saint's Blessing |
| `scout_falcon_sight_mon` | abilities | Scouting Falcon |
| `subutai_attack_speed_signal_arrow_mon` | abilities | Attack Speed Arrow |
| `subutai_defensive_signal_arrow_mon` | abilities | Defense Arrow |
| `subutai_maneuver_signal_arrow_mon` | abilities | Maneuver Arrow |
| `unpack_building_wonder_age3_stupa_mon` | abilities | Unpack |
| `villager_cannot_mine_stone_mon` | abilities | villager_cannot_mine_stone_mon |
| `wonder_relics_buff_mon` | abilities | Collection of Relics |

## Core: stat technologies

Base data names every effect, and each is a stat: hp (`hitpoints`) and resources (`goldGeneration`) are read every tick, the rest isn't recorded. Details are the effects. Code: [recorder.scar:629](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L629), [recorder.scar:1038](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1038).

| Blueprint | Category | Name | Details |
|---|---|---|---|
| `upgrade_econ_resource_food_harvest_rate_2_improved_mon` | technologies | Horticulture (Improved) | foodGatherRate |
| `upgrade_econ_resource_food_harvest_rate_3_improved_mon` | technologies | Fertilization (Improved) | as above |
| `upgrade_econ_resource_food_harvest_rate_4_improved_mon` | technologies | Precision Cross-Breeding (Improved) | as above |
| `upgrade_econ_resource_gold_harvest_rate_2_improved_mon` | technologies | Specialized Pick (Improved) | goldGatherRate, stoneGatherRate |
| `upgrade_econ_resource_gold_harvest_rate_2_mon` | technologies | Specialized Pick | as above |
| `upgrade_econ_resource_gold_harvest_rate_4_improved_mon` | technologies | Cupellation (Improved) | as above |
| `upgrade_econ_resource_gold_harvest_rate_4_mon` | technologies | Cupellation | as above |
| `upgrade_econ_resource_wood_harvest_rate_2_improved_mon` | technologies | Double Broadax (Improved) | woodGatherRate |
| `upgrade_econ_resource_wood_harvest_rate_3_improved_mon` | technologies | Lumber Preservation (Improved) | as above |
| `upgrade_econ_resource_wood_harvest_rate_4_improved_mon` | technologies | Crosscut Saw (Improved) | as above |
| `upgrade_econ_villager_hunting_gear_1_improved_mon` | technologies | Survival Techniques (Improved) | huntGatherRate |
| `upgrade_econ_villager_hunting_gear_1_mon` | technologies | Survival Techniques | as above |
| `upgrade_lancer_healing_improved_mon` | technologies | Steppe Lancers (Improved) | attackSpeed, healingRate |
| `upgrade_lancer_healing_mon` | technologies | Steppe Lancers | as above |
| `upgrade_manatarms_elite_army_tactics_improved_mon` | technologies | Elite Army Tactics (Improved) | hitpoints, meleeAttack |
| `upgrade_manatarms_elite_army_tactics_mon` | technologies | Elite Army Tactics | as above |
| `upgrade_mangudai_weapon_damage_improved_mon` | technologies | Siha Bow Limbs (Improved) | rangedAttack |
| `upgrade_mangudai_weapon_damage_mon` | technologies | Siha Bow Limbs | as above |
| `upgrade_melee_armor_iii_mon` | technologies | Master Smiths | meleeArmor |
| `upgrade_melee_damage_iii_mon` | technologies | Damascus Steel | meleeAttack |
| `upgrade_ortoo_all_units_improved_mon` | technologies | Yam Network (Improved) | healingRate |
| `upgrade_outpost_stone_mon` | technologies | Pax Mongolica | fireArmor, hitpoints |
| `upgrade_ram_scaling_improved_mon` | technologies | Lightweight Beams (Improved) | attackSpeed, buildTime |
| `upgrade_ram_scaling_mon` | technologies | Lightweight Beams | as above |
| `upgrade_ranged_armor_iii_mon` | technologies | Angled Surfaces | rangedArmor |
| `upgrade_ranged_damage_iii_mon` | technologies | Platecutter Point | rangedAttack |
| `upgrade_ranged_incendiary_mon` | technologies | Incendiary Arrows | as above |
| `upgrade_scout_forester_improved_mon` | technologies | Professional Scouts (Improved) | huntCarryCapacity, rangedAttack |
| `upgrade_scout_forester_mon` | technologies | Professional Scouts | as above |
| `upgrade_siege_adjustable_crossbar_mon` | technologies | Adjustable Crossbars | attackSpeed |
| `upgrade_siege_chemistry_mon` | technologies | Chemistry | rangedAttack, siegeAttack |
| `upgrade_siege_mathematics_improved_mon` | technologies | Geometry (Improved) | rangedAttack |
| `upgrade_siege_mathematics_mon` | technologies | Geometry | siegeAttack |
| `upgrade_siege_roller_trigger_improved_mon` | technologies | Roller Shutter Triggers (Improved) | attackSpeed, maxRange |
| `upgrade_siege_roller_trigger_mon` | technologies | Roller Shutter Triggers | as above |
| `upgrade_siege_weapon_speed_improved_mon` | technologies | Greased Axles (Improved) | moveSpeed |
| `upgrade_siege_weapon_speed_mon` | technologies | Greased Axles | as above |
| `upgrade_siege_works_improved_mon` | technologies | Siege Works (Improved) | hitpoints, rangedArmor |
| `upgrade_siege_works_mon` | technologies | Siege Works | as above |
| `upgrade_tech_military_academy_improved_mon` | technologies | Military Academy (Improved) | buildTime |
| `upgrade_tech_university_biology_improved_mon` | technologies | Biology (Improved) | hitpoints |
| `upgrade_tech_university_biology_mon` | technologies | Biology | as above |
| `upgrade_unit_town_center_wheelbarrow_1_mon` | technologies | Wheelbarrow | carryCapacity, moveSpeed |
| `upgrade_unit_wheelbarrow_1_improved_mon` | technologies | Wheelbarrow (Improved) | carryCapacity |
| `upgrade_villager_health_improved_mon` | technologies | Textiles (Improved) | hitpoints |
| `upgrade_weapon_fire_damage_improved_mon` | technologies | Additional Torches (Improved) | fireAttack |
| `upgrade_weapon_fire_damage_mon` | technologies | Additional Torches | as above |
