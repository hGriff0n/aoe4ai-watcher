# Tughlaq (`sultanate_ha_tug`)

Written by the [civ audit](../../../scripts/civ-audit.md) from [`tughlaq.scar`](../../../../../gamemod/aoe4ai2/assets/scar/civs/tughlaq.scar) and base data; rerun it rather than editing this page. Slots: [civ_plugins.md](../civ_plugins.md).

Every blueprint base data gives this race and fewer than half the races, under the code that handles it: Unaccounted 18, Veterancy 11, Nothing to record 4, Core: units 49, Core: buildings 21, Core: abilities 18, Core: stat technologies 37.

## Unaccounted

Nothing in the mod claims these: a plugin slot, a mechanic or a core rule must. Details are base data's effects.

| Blueprint | Category | Name | Base data effects |
|---|---|---|---|
| `building_landmark_age1_qutub_minar_control_sul_ha_tug` | buildings | Tower of Victory | none |
| `building_landmark_age1_quwwat_ul_islam_control_sul_ha_tug` | buildings | Dome of the Faith | none |
| `building_landmark_age2_khiji_mosque_control_sul_ha_tug` | buildings | House of Learning | none |
| `building_landmark_age2_siri_fort_control_sul_ha_tug` | buildings | Compound of the Defender | none |
| `building_landmark_age3_bijay_mandal_palace_control_sul_ha_tug` | buildings | Palace of the Sultan | none |
| `building_landmark_age3_madrasa_e_firoz_sul_ha_tug` | buildings | Hisar Academy | none |
| `building_wonder_age4_agra_fort_control_sul_ha_tug` | buildings | Great Palace of Agra | none |
| `upgrade_elephant_building_damage_sul_ha_tug` | technologies | Collateral Damage | none |
| `upgrade_elephant_caretakers_sul_ha_tug` | technologies | Elephant Caretakers | none |
| `upgrade_fort_support_sul_ha_tug` | technologies | Tughlaqabad Fort Overwatch | none |
| `upgrade_improved_infantry_charge_sul_ha_tug` | technologies | Khanda Drills | none |
| `upgrade_keep_cannon_sul_ha_tug` | technologies | Cannon Emplacement | unknown |
| `upgrade_keep_curse_of_the_fort` | technologies | Curse of Auliya | none |
| `upgrade_keep_springald_sul_ha_tug` | technologies | Springald Emplacement | unknown |
| `upgrade_landmark_mahouts_sul_ha_tug` | technologies | Mahouts | none |
| `upgrade_ranged_archer_silkstring_sul_ha_tug` | technologies | Silk Bowstrings | none |
| `upgrade_ranged_leadshot_sul_ha_tug` | technologies | Serpentine Powder | none |
| `upgrade_siege_engineers_sul_ha_tug` | technologies | Siege Engineering | unknown |

## Veterancy

Every `veterancy` entry becomes an `on_upgrade` hook (`load_plugins`) that re-reads every blueprint of the upgrade's owner for a few ticks. Code: [recorder.scar:1244](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1244), [recorder.scar:1263](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1263).

| Blueprint | Category | Name | Entry |
|---|---|---|---|
| `upgrade_unit_archer_3_sul_ha_tug` | upgrades | Upgrade to Veteran | [tughlaq.scar:23](../../../../../gamemod/aoe4ai2/assets/scar/civs/tughlaq.scar#L23) |
| `upgrade_unit_archer_4_sul_ha_tug` | upgrades | Upgrade to Elite | [tughlaq.scar:24](../../../../../gamemod/aoe4ai2/assets/scar/civs/tughlaq.scar#L24) |
| `upgrade_unit_crossbowman_4_sul_ha_tug` | upgrades | Upgrade to Elite | [tughlaq.scar:25](../../../../../gamemod/aoe4ai2/assets/scar/civs/tughlaq.scar#L25) |
| `upgrade_unit_healer_elephant_4_sul_ha_tug` | technologies | Upgrade to Elite | [tughlaq.scar:26](../../../../../gamemod/aoe4ai2/assets/scar/civs/tughlaq.scar#L26) |
| `upgrade_unit_knight_4_sul_ha_tug` | upgrades | Upgrade to Elite | [tughlaq.scar:27](../../../../../gamemod/aoe4ai2/assets/scar/civs/tughlaq.scar#L27) |
| `upgrade_unit_manatarms_4_sul_ha_tug` | upgrades | Upgrade to Elite | [tughlaq.scar:28](../../../../../gamemod/aoe4ai2/assets/scar/civs/tughlaq.scar#L28) |
| `upgrade_unit_spearman_2_sul_ha_tug` | upgrades | Upgrade to Hardened | [tughlaq.scar:29](../../../../../gamemod/aoe4ai2/assets/scar/civs/tughlaq.scar#L29) |
| `upgrade_unit_spearman_3_sul_ha_tug` | upgrades | Upgrade to Veteran | [tughlaq.scar:30](../../../../../gamemod/aoe4ai2/assets/scar/civs/tughlaq.scar#L30) |
| `upgrade_unit_spearman_4_sul_ha_tug` | upgrades | Upgrade to Elite | [tughlaq.scar:31](../../../../../gamemod/aoe4ai2/assets/scar/civs/tughlaq.scar#L31) |
| `upgrade_unit_war_elephant_raider_3_sul_ha_tug` | upgrades | Upgrade to Veteran | [tughlaq.scar:32](../../../../../gamemod/aoe4ai2/assets/scar/civs/tughlaq.scar#L32) |
| `upgrade_unit_war_elephant_raider_4_sul_ha_tug` | upgrades | Upgrade to Elite | [tughlaq.scar:33](../../../../../gamemod/aoe4ai2/assets/scar/civs/tughlaq.scar#L33) |

## Nothing to record

Listed in `none_needed`, each with why; the recorder doesn't report them as unknown civ content (`check_known`). Code: [recorder.scar:1253](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1253).

| Blueprint | Category | Name | Details | Entry |
|---|---|---|---|---|
| `upgrade_unit_religious_herbal_medicine_4_sul_ha_tug` | technologies | Herbal Medicine | Herbal Medicine: a technology, not a unit upgrade | [tughlaq.scar:37](../../../../../gamemod/aoe4ai2/assets/scar/civs/tughlaq.scar#L37) |
| `upgrade_unit_religious_piety_4_sul_ha_tug` | technologies | Piety | Piety: a technology, not a unit upgrade | [tughlaq.scar:38](../../../../../gamemod/aoe4ai2/assets/scar/civs/tughlaq.scar#L38) |
| `upgrade_unit_religious_tithe_barn_4_sul_ha_tug` | technologies | Tithe Barns | Tithe Barns: a technology, not a unit upgrade | [tughlaq.scar:39](../../../../../gamemod/aoe4ai2/assets/scar/civs/tughlaq.scar#L39) |
| `upgrade_unit_war_elephant_ballista_4_sul_ha_tug` | technologies | Reinforced Arm Ballista | Reinforced Arm Ballista: a technology, not a unit upgrade | [tughlaq.scar:40](../../../../../gamemod/aoe4ai2/assets/scar/civs/tughlaq.scar#L40) |

## Core: units

Every player's squads are read in full every tick. Code: [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889).

| Blueprint | Category | Name |
|---|---|---|
| `unit_amir_warrior_sul_ha_tug` | units | Amir Warrior |
| `unit_archer_2_sul_ha_tug` | units | Archer |
| `unit_archer_3_sul_ha_tug` | units | Veteran Archer |
| `unit_archer_4_sul_ha_tug` | units | Elite Archer |
| `unit_bombard_4_sul_ha_tug` | units | Bombard |
| `unit_crossbowman_3_sul_ha_tug` | units | Crossbowman |
| `unit_crossbowman_4_sul_ha_tug` | units | Elite Crossbowman |
| `unit_culverin_4_sul_ha_tug` | units | Culverin |
| `unit_handcannon_4_sul_ha_tug` | units | Handcannoneer |
| `unit_horseman_2_sul_ha_tug` | units | Ghazi Raider |
| `unit_horseman_3_sul_ha_tug` | units | Veteran Ghazi Raider |
| `unit_horseman_4_sul_ha_tug` | units | Elite Ghazi Raider |
| `unit_king_1_sul_ha_tug` | units | King |
| `unit_knight_3_sul_ha_tug` | units | Lancer |
| `unit_knight_4_sul_ha_tug` | units | Elite Lancer |
| `unit_manatarms_3_sul_ha_tug` | units | Man-at-Arms |
| `unit_manatarms_4_sul_ha_tug` | units | Elite Man-at-Arms |
| `unit_mangonel_3_sul_ha_tug` | units | Mangonel |
| `unit_monk_2_sul_ha_tug` | units | Imam |
| `unit_naval_combat_ship_2_sul_ha_tug` | units | Baghlah |
| `unit_naval_combat_warship_4_sul_ha_tug` | units | Xebec |
| `unit_naval_dhow_2_sul_ha_tug` | units | Dhow |
| `unit_naval_fireship_3_sul_ha_tug` | units | Explosive Dhow |
| `unit_naval_fishing_boat_2_sul_ha_tug` | units | Fishing Boat |
| `unit_naval_scout_2_sul_ha_tug` | units | Scout Ship |
| `unit_naval_trade_ship_3_sul_ha_tug` | units | Trade Ship |
| `unit_naval_transport_ship_2_sul_ha_tug` | units | Transport Ship |
| `unit_ribauldequin_4_sul_ha_tug` | units | Ribauldequin |
| `unit_scout_1_sul_ha_tug` | units | Scout |
| `unit_siege_tower_3_sul_ha_tug` | units | Siege Tower |
| `unit_spearman_1_sul_ha_tug` | units | Spearman |
| `unit_spearman_2_sul_ha_tug` | units | Hardened Spearman |
| `unit_spearman_3_sul_ha_tug` | units | Veteran Spearman |
| `unit_spearman_4_sul_ha_tug` | units | Elite Spearman |
| `unit_springald_3_sul_ha_tug` | units | Springald |
| `unit_trade_cart_sul_ha_tug` | units | Trader |
| `unit_trebuchet_4_cw_sul_ha_tug` | units | Counterweight Trebuchet |
| `unit_villager_1_sul_ha_tug` | units | Villager |
| `unit_war_elephant_3_sul_ha_tug` | units | War Elephant |
| `unit_war_elephant_ballista_3_sul_ha_tug` | units | Ballista Elephant |
| `unit_war_elephant_ballista_4_sul_ha_tug` | units | Elite Ballista Elephant |
| `unit_war_elephant_raider_2_sul_ha_tug` | units | Raider Elephant |
| `unit_war_elephant_raider_3_sul_ha_tug` | units | Veteran Raider Elephant |
| `unit_war_elephant_raider_4_sul_ha_tug` | units | Elite Raider Elephant |
| `unit_war_elephant_tower2_4_sul_ha_tug` | units | Sultan's Elite Tower Elephant |
| `unit_war_elephant_tower_healer_3_sul_ha_tug` | units | Healer Elephant |
| `unit_war_elephant_tower_healer_4_sul_ha_tug` | units | Elite Healer Elephant |
| `unit_worker_elephant_2_sul_ha_tug` | units | Worker Elephant |
| `unit_workshop_ram_3_sul_ha_tug` | units | Battering Ram |

## Core: buildings

Every player's buildings are read in full every tick, and a finished construction re-reads its owner's blueprints. Landmarks and wonders are left to hooks. Code: [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300).

| Blueprint | Category | Name |
|---|---|---|
| `building_defense_keep_control_sul_ha_tug` | buildings | Tughlaqabad Fort |
| `building_defense_outpost_control_sul_ha_tug` | buildings | Outpost |
| `building_defense_palisade_gate_sul_ha_tug` | buildings | Palisade Gate |
| `building_defense_palisade_sul_ha_tug` | buildings | Palisade |
| `building_defense_tower_sul_ha_tug` | buildings | Stone Wall Tower |
| `building_defense_wall_gate_sul_ha_tug` | buildings | Stone Wall Gate |
| `building_defense_wall_sul_ha_tug` | buildings | Stone Wall |
| `building_dummy_worker_elephant_sul_ha_tug` | buildings | Worker Elephant |
| `building_econ_market_control_sul_ha_tug` | buildings | Market |
| `building_house_control_sul_ha_tug` | buildings | House |
| `building_resource_farm_control_sul_ha_tug` | buildings | Farm |
| `building_tech_unit_infantry_control_sul_ha_tug` | buildings | Blacksmith |
| `building_tech_university_control_sul_ha_tug` | buildings | Madrasa |
| `building_town_center_capital_sul_ha_tug` | buildings | Capital Town Center |
| `building_town_center_sul_ha_tug` | buildings | Town Center |
| `building_unit_cavalry_control_sul_ha_tug` | buildings | Stable |
| `building_unit_infantry_control_sul_ha_tug` | buildings | Barracks |
| `building_unit_naval_sul_ha_tug` | buildings | Dock |
| `building_unit_ranged_control_sul_ha_tug` | buildings | Archery Range |
| `building_unit_religious_control_sul_ha_tug` | buildings | Mosque |
| `building_unit_siege_control_sul_ha_tug` | buildings | Siege Workshop |

## Core: abilities

Every ability event re-reads its executer's blueprint. Abilities with an effect base data can't name are left to plugins. Code: [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313).

| Blueprint | Category | Name |
|---|---|---|
| `amir_passive_sul_ha_tug` | abilities | Tughlaqabad Protector |
| `appoint_governor_code_dummy_sul_ha_tug` | abilities | Appoint a Governor |
| `cant_pickup_relic_sul` | abilities | (translation not found) (undefined) |
| `elephant_healer_aoe_sul_ha_tug` | abilities | Elephant Formations |
| `elephant_trample_sul_ha_tug` | abilities | Trample |
| `elephant_wisdom_aoe_heal_sul_ha_tug` | abilities | Elephant Wisdom |
| `fort_dock_aura_sul_ha_tug` | abilities | Tughlaqabad Fort Overwatch |
| `governor_ajmer_passive_tug` | abilities | Ajmer Benefactor |
| `governor_bhakkar_passive_tug` | abilities | Bhakkar Benefactor |
| `governor_jalor_passive_tug` | abilities | Jalor Benefactor |
| `governor_multan_passive_tug` | abilities | Multan Benefactor |
| `governor_sehwan_passive_tug` | abilities | Sehwan Benefactor |
| `governor_uch_passive_tug` | abilities | Uch Benefactor |
| `infantry_block_stone_wall_construction_sul` | abilities | infantry_block_stone_wall_construction_sul |
| `rider_monk_heal_target` | abilities | Heal |
| `siege_supplies_sul_ha_tug` | abilities | Field Repair Site |
| `worker_elephant_production_sul_ha_tug` | abilities | Worker Elephant |
| `worker_elephant_resource_gathering_passive_sul_ha_tug` | abilities | Elephant Economics |

## Core: stat technologies

Base data names every effect, and each is a stat: hp (`hitpoints`) and resources (`goldGeneration`) are read every tick, the rest isn't recorded. Details are the effects. Code: [recorder.scar:629](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L629), [recorder.scar:1038](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1038).

| Blueprint | Category | Name | Details |
|---|---|---|---|
| `upgrade_age3_war_elephant_elite_sul_ha_tug` | technologies | Armored Beasts | hitpoints, rangedArmor |
| `upgrade_econ_drift_nets_sul_ha_tug` | technologies | Drift Nets | carryCapacity, foodGatherRate, moveSpeed |
| `upgrade_econ_extended_lines_sul_ha_tug` | technologies | Extended Lines | carryCapacity, foodGatherRate |
| `upgrade_improved_spearman_sul_ha_tug` | technologies | Neza Training | fireAttack, meleeAttack, rangedAttack, siegeAttack |
| `upgrade_manatarms_elite_army_tactics_sul_ha_tug` | technologies | Elite Army Tactics | hitpoints, meleeAttack |
| `upgrade_melee_armor_i_sul_ha_tug` | technologies | Fitted Leatherwork | meleeArmor |
| `upgrade_melee_armor_ii_sul_ha_tug` | technologies | Insulated Helm | as above |
| `upgrade_melee_armor_iii_sul_ha_tug` | technologies | Master Smiths | as above |
| `upgrade_melee_damage_i_sul_ha_tug` | technologies | Bloomery | meleeAttack |
| `upgrade_melee_damage_ii_sul_ha_tug` | technologies | Decarbonization | as above |
| `upgrade_melee_damage_iii_sul_ha_tug` | technologies | Damascus Steel | as above |
| `upgrade_naval_armored_hull_sul_ha_tug` | technologies | Armored Hull | hitpoints, rangedArmor |
| `upgrade_naval_explosives_sul_ha_tug` | technologies | Explosives | fireAttack |
| `upgrade_naval_extra_hammocks_sul_ha_tug` | technologies | Extra Hammocks | rangedAttack |
| `upgrade_naval_heated_shot_sul_ha_tug` | technologies | Heated Shot | as above |
| `upgrade_naval_incendiaries_sul_ha_tug` | technologies | Incendiaries | maxRange |
| `upgrade_naval_shipwrights_sul_ha_tug` | technologies | Shipwrights | hitpoints, rangedArmor |
| `upgrade_naval_springald_ship_upgrade_1_sul_ha_tug` | technologies | Springald Crews | attackSpeed, maxRange |
| `upgrade_naval_swivel_cannon_sul_ha_tug` | technologies | Swivel Cannon | rangedAttack |
| `upgrade_ram_scaling_sul_ha_tug` | technologies | Lightweight Beams | attackSpeed, buildTime |
| `upgrade_ranged_armor_i_sul_ha_tug` | technologies | Iron Undermesh | rangedArmor |
| `upgrade_ranged_armor_ii_sul_ha_tug` | technologies | Wedge Rivets | as above |
| `upgrade_ranged_armor_iii_sul_ha_tug` | technologies | Angled Surfaces | as above |
| `upgrade_ranged_damage_i_sul_ha_tug` | technologies | Steeled Arrow | rangedAttack |
| `upgrade_ranged_damage_ii_sul_ha_tug` | technologies | Balanced Projectiles | as above |
| `upgrade_ranged_damage_iii_sul_ha_tug` | technologies | Platecutter Point | as above |
| `upgrade_ranged_incendiary_sul_ha_tug` | technologies | Incendiary Arrows | as above |
| `upgrade_scout_los_increase_sul_ha_tug` | technologies | Spyglass | lineOfSight |
| `upgrade_siege_adjustable_crossbar_sul_ha_tug` | technologies | Adjustable Crossbars | attackSpeed |
| `upgrade_siege_chemistry_sul_ha_tug` | technologies | Chemistry | rangedAttack, siegeAttack |
| `upgrade_siege_mathematics_sul_ha_tug` | technologies | Geometry | siegeAttack |
| `upgrade_siege_weapon_speed_sul_ha_tug` | technologies | Greased Axles | moveSpeed |
| `upgrade_siege_works_sul_ha_tug` | technologies | Siege Works | hitpoints, rangedArmor |
| `upgrade_tech_military_academy_sul_ha_tug` | technologies | Military Academy | buildTime |
| `upgrade_tech_university_architecture_4_sul_ha_tug` | technologies | Court Architects | hitpoints |
| `upgrade_tech_university_biology_sul_ha_tug` | technologies | Biology | as above |
| `upgrade_villager_health_sul_ha_tug` | technologies | Textiles | as above |
