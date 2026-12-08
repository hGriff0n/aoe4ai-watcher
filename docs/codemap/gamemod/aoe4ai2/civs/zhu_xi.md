# Zhu Xi (`chinese_ha_01`)

Written by the [civ audit](../../../scripts/civ-audit.md) from [`zhu_xi.scar`](../../../../../gamemod/aoe4ai2/assets/scar/civs/zhu_xi.scar) and base data; rerun it rather than editing this page. Slots: [civ_plugins.md](../civ_plugins.md).

Every blueprint base data gives this race and fewer than half the races, under the code that handles it: Unaccounted 23, Hooks: boosters 2, Veterancy 12, Core: units 53, Core: buildings 26, Core: abilities 15, Core: stat technologies 7.

## Unaccounted

Nothing in the mod claims these: a plugin slot, a mechanic or a core rule must. Details are base data's effects.

| Blueprint | Category | Name | Base data effects |
|---|---|---|---|
| `building_landmark_age1_prefecture_chi_ha_01` | buildings | Jiangnan Tower | none |
| `building_landmark_age2_shaolin_temple_control_chi_ha_01` | buildings | Shaolin Monastery | none |
| `building_landmark_age2_white_deer_grotto_control_chi_ha_01` | buildings | Mount Lu Academy | none |
| `building_landmark_age3_library_chi_ha_01` | buildings | Zhu Xi's Library | none |
| `building_landmark_age3_temple_of_the_sun_control_chi_ha_01` | buildings | Temple of the Sun | none |
| `building_wonder_age4_forbidden_control_chi_ha_01` | buildings | Enclave of the Emperor | none |
| `official_supervise_building_target_chi` | abilities | Supervise | unknown |
| `shaolin_monk_passive_heal_self` | abilities | Ascetic Recovery | unknown |
| `shaolin_monk_ranged_damage_reduction` | abilities | Body of Iron | unknown |
| `toggle_temple_of_the_sun_range_chi_ha_01` | abilities | Divine Defense | maxRange, unknown |
| `toggle_temple_of_the_sun_regen_chi_ha_01` | abilities | Divine Vitality | healingRate, unknown |
| `toggle_temple_of_the_sun_speed_chi_ha_01` | abilities | Divine Haste | moveSpeed, unknown |
| `upgrade_dali_horses_chi_ha_01` | technologies | Dali Horses | none |
| `upgrade_gunpowder_damage_chi_ha_01` | technologies | Hard Cased Bombs | none |
| `upgrade_library_flaming_charge` | technologies | Roar of the Dragon | unknown |
| `upgrade_library_siege_works` | technologies | Cloud of Terror | none |
| `upgrade_library_unfailing_grit` | technologies | Dynastic Protectors | unknown |
| `upgrade_official_limit` | technologies | Imperial Red Seals | none |
| `upgrade_official_movement_speed` | technologies | Single Whip Reform | none |
| `upgrade_official_supervise` | technologies | Regional Inspection | none |
| `upgrade_official_supervise_defensive` | technologies | Military Affairs Bureau | none |
| `upgrade_outpost_handcannonslits_chi` | technologies | Handcannon Slits | unknown |
| `upgrade_repeater_damage_chi_ha_01` | technologies | Bolt Magazines | none |

## Hooks: boosters

A landmark that adds to the nodes and trees within k.radius every k.every s, k.count times. They don't move, so they're found once, with their amounts; each pulse reads them within a second. A node still at its first amount at the second pulse is out of reach: dropped. Not at the first, which matches that amount too if the first boost landed before it was read. Code: [civ.scar:166](../../../../../gamemod/aoe4ai2/assets/scar/civs/civ.scar#L166).

| Blueprint | Category | Name | Details | Entry |
|---|---|---|---|---|
| `building_landmark_age1_meditation_gardens_control_chi_ha_01` | buildings | Meditation Gardens | on_built `count=12, every=30, radius=40`: adds to the gold, stone, berries and trees within 8 tiles on a 30 s cadence, 12 times, through its aura ability. radius: 8 tiles of 4 units plus the landmark's half-width; too wide is pruned | [zhu_xi.scar:31](../../../../../gamemod/aoe4ai2/assets/scar/civs/zhu_xi.scar#L31) |
| `meditation_gardens_resource_generation` | abilities | Bounty of Solitude | covered by the on_built hook of `building_landmark_age1_meditation_gardens_control_chi_ha_01` | [zhu_xi.scar:31](../../../../../gamemod/aoe4ai2/assets/scar/civs/zhu_xi.scar#L31) |

## Veterancy

Every `veterancy` entry becomes an `on_upgrade` hook (`load_plugins`) that re-reads every blueprint of the upgrade's owner for a few ticks. Code: [recorder.scar:1244](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1244), [recorder.scar:1263](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1263).

| Blueprint | Category | Name | Entry |
|---|---|---|---|
| `upgrade_unit_crossbowman_4` | upgrades | Upgrade to Elite | [zhu_xi.scar:36](../../../../../gamemod/aoe4ai2/assets/scar/civs/zhu_xi.scar#L36) |
| `upgrade_unit_grenadier_4_chi_ha_01` | upgrades | Upgrade to Grenadiers | [zhu_xi.scar:37](../../../../../gamemod/aoe4ai2/assets/scar/civs/zhu_xi.scar#L37) |
| `upgrade_unit_horseman_3` | upgrades | Upgrade to Veteran | [zhu_xi.scar:38](../../../../../gamemod/aoe4ai2/assets/scar/civs/zhu_xi.scar#L38) |
| `upgrade_unit_horseman_4` | upgrades | Upgrade to Elite | [zhu_xi.scar:39](../../../../../gamemod/aoe4ai2/assets/scar/civs/zhu_xi.scar#L39) |
| `upgrade_unit_knight_4` | upgrades | Upgrade to Elite | [zhu_xi.scar:40](../../../../../gamemod/aoe4ai2/assets/scar/civs/zhu_xi.scar#L40) |
| `upgrade_unit_manatarms_3_chi_ha_01` | upgrades | Upgrade to Palace Guards | [zhu_xi.scar:41](../../../../../gamemod/aoe4ai2/assets/scar/civs/zhu_xi.scar#L41) |
| `upgrade_unit_manatarms_4_chi_ha_01` | upgrades | Upgrade to Elite | [zhu_xi.scar:42](../../../../../gamemod/aoe4ai2/assets/scar/civs/zhu_xi.scar#L42) |
| `upgrade_unit_repeater_crossbow_3_chi_ha_01` | upgrades | Upgrade to Veteran | [zhu_xi.scar:43](../../../../../gamemod/aoe4ai2/assets/scar/civs/zhu_xi.scar#L43) |
| `upgrade_unit_repeater_crossbow_4_chi_ha_01` | upgrades | Upgrade to Elite | [zhu_xi.scar:44](../../../../../gamemod/aoe4ai2/assets/scar/civs/zhu_xi.scar#L44) |
| `upgrade_unit_spearman_2` | upgrades | Upgrade to Hardened | [zhu_xi.scar:45](../../../../../gamemod/aoe4ai2/assets/scar/civs/zhu_xi.scar#L45) |
| `upgrade_unit_spearman_3` | upgrades | Upgrade to Veteran | [zhu_xi.scar:46](../../../../../gamemod/aoe4ai2/assets/scar/civs/zhu_xi.scar#L46) |
| `upgrade_unit_spearman_4` | upgrades | Upgrade to Elite | [zhu_xi.scar:47](../../../../../gamemod/aoe4ai2/assets/scar/civs/zhu_xi.scar#L47) |

## Core: units

Every player's squads are read in full every tick. Code: [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889).

| Blueprint | Category | Name |
|---|---|---|
| `unit_archer_3_chi_ha_01` | units | Veteran Archer |
| `unit_archer_4_chi_ha_01` | units | Elite Archer |
| `unit_bombard_4_chi_ha_01` | units | Bombard |
| `unit_cannon_4_chi_ha_01` | units | Cannon |
| `unit_crossbowman_3_chi_ha_01` | units | Crossbowman |
| `unit_crossbowman_4_chi_ha_01` | units | Elite Crossbowman |
| `unit_culverin_4_chi_ha_01` | units | Culverin |
| `unit_firelancer_2_chi_ha_01` | units | Early Fire Lancer |
| `unit_firelancer_3_chi_ha_01` | units | Fire Lancer |
| `unit_firelancer_4_chi_ha_01` | units | Elite Fire Lancer |
| `unit_grenadier_2_chi_ha_01` | units | Archer |
| `unit_grenadier_3_chi_ha_01` | units | Early Grenadier |
| `unit_grenadier_4_chi_ha_01` | units | Grenadier |
| `unit_handcannon_4_chi_ha_01` | units | Handcannoneer |
| `unit_horseman_2_chi_ha_01` | units | Horseman |
| `unit_horseman_3_chi_ha_01` | units | Veteran Horseman |
| `unit_horseman_4_chi_ha_01` | units | Elite Horseman |
| `unit_king_1_chi_ha_01` | units | King |
| `unit_knight_3_chi_ha_01` | units | Lancer |
| `unit_knight_4_chi_ha_01` | units | Elite Lancer |
| `unit_manatarms_2_chi_ha_01` | units | Early Palace Guard |
| `unit_manatarms_3_chi_ha_01` | units | Palace Guard |
| `unit_manatarms_4_chi_ha_01` | units | Elite Palace Guard |
| `unit_mangonel_3_chi_ha_01` | units | Mangonel |
| `unit_ming_guard_chi_ha_01` | units | Imperial Guard |
| `unit_monk_3_chi_ha_01` | units | Monk |
| `unit_monk_shaolin_3_chi_ha_01` | units | Shaolin Monk |
| `unit_naval_combat_ship_2_chi_ha_01` | units | War Junk |
| `unit_naval_combat_warship_4_chi_ha_01` | units | Baochuan |
| `unit_naval_fireship_3_chi_ha_01` | units | Explosive Junk |
| `unit_naval_fishing_boat_2_chi_ha_01` | units | Fishing Boat |
| `unit_naval_scout_2_chi_ha_01` | units | Scout Ship |
| `unit_naval_trade_ship_3_chi_ha_01` | units | Trade Ship |
| `unit_naval_transport_ship_2_chi_ha_01` | units | Transport Ship |
| `unit_naval_war_galley_3_chi_ha_01` | units | Junk |
| `unit_nest_of_bees_4_chi_ha_01` | units | Nest of Bees |
| `unit_official_1_chi_ha_01` | units | Imperial Official |
| `unit_repeater_crossbowman_2_chi_ha_01` | units | Zhuge Nu |
| `unit_repeater_crossbowman_3_chi_ha_01` | units | Veteran Zhuge Nu |
| `unit_repeater_crossbowman_4_chi_ha_01` | units | Elite Zhuge Nu |
| `unit_scout_1_chi` | units | Scout |
| `unit_siege_tower_3_chi_ha_01` | units | Siege Tower |
| `unit_spearman_1_chi_ha_01` | units | Spearman |
| `unit_spearman_2_chi_ha_01` | units | Hardened Spearman |
| `unit_spearman_3_chi_ha_01` | units | Veteran Spearman |
| `unit_spearman_4_chi_ha_01` | units | Elite Spearman |
| `unit_springald_3_chi_ha_01` | units | Springald |
| `unit_trade_cart_chi_ha_01` | units | Trader |
| `unit_trebuchet_4_cw_chi_ha_01` | units | Counterweight Trebuchet |
| `unit_trebuchet_4_tr_chi_ha_01` | units | Traction Trebuchet |
| `unit_villager_1_chi_ha_01` | units | Villager |
| `unit_workshop_ram_3_chi_ha_01` | units | Battering Ram |
| `unit_yuan_guard_4_chi_ha_01` | units | Yuan Raider |

## Core: buildings

Every player's buildings are read in full every tick, and a finished construction re-reads its owner's blueprints. Landmarks and wonders are left to hooks. Code: [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300).

| Blueprint | Category | Name |
|---|---|---|
| `building_defense_keep_chi_ha_01` | buildings | Keep |
| `building_defense_outpost_chi_ha_01` | buildings | Outpost |
| `building_defense_palisade_chi_ha_01` | buildings | Palisade |
| `building_defense_palisade_gate_chi_ha_01` | buildings | Palisade Gate |
| `building_defense_tower_chi_ha_01` | buildings | Stone Wall Tower |
| `building_defense_wall_chi_ha_01` | buildings | Stone Wall |
| `building_defense_wall_gate_chi_ha_01` | buildings | Stone Wall Gate |
| `building_dynasty_granary_control_chi_ha_01` | buildings | Granary |
| `building_dynasty_pagoda_control_chi_ha_01` | buildings | Pagoda |
| `building_dynasty_village_control_chi_ha_01` | buildings | Village |
| `building_econ_food_control_chi_ha_01` | buildings | Mill |
| `building_econ_market_control_chi_ha_01` | buildings | Market |
| `building_econ_mining_camp_control_chi_ha_01` | buildings | Mining Camp |
| `building_econ_wood_control_chi_ha_01` | buildings | Lumber Camp |
| `building_house_control_chi_ha_01` | buildings | House |
| `building_resource_farm_chi_ha_01` | buildings | Farm |
| `building_tech_unit_infantry_control_chi_ha_01` | buildings | Blacksmith |
| `building_tech_university_control_chi_ha_01` | buildings | University |
| `building_town_center_capital_chi_ha_01` | buildings | Capital Town Center |
| `building_town_center_chi_ha_01` | buildings | Town Center |
| `building_unit_cavalry_control_chi_ha_01` | buildings | Stable |
| `building_unit_infantry_control_chi_ha_01` | buildings | Barracks |
| `building_unit_naval_chi_ha_01` | buildings | Dock |
| `building_unit_ranged_control_chi_ha_01` | buildings | Archery Range |
| `building_unit_religious_control_chi_ha_01` | buildings | Monastery |
| `building_unit_siege_control_chi_ha_01` | buildings | Siege Workshop |

## Core: abilities

Every ability event re-reads its executer's blueprint. Abilities with an effect base data can't name are left to plugins. Code: [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313).

| Blueprint | Category | Name |
|---|---|---|
| `meditation_gardens_depletion_bonus` | abilities | meditation_gardens_depletion_bonus |
| `official_auto_collect_tax_chi` | abilities | official_auto_collect_tax_chi |
| `official_auto_collect_tax_toggle_chi` | abilities | Automatic Tax Collection (Off) |
| `official_collect_tax_target_auto_chi` | abilities | Collect Tax |
| `official_drop_off_tax_target_chi` | abilities | Return Tax |
| `shaolin_monk_passive_relic_gold` | abilities | Relic Gold Generation |
| `swap_to_ming_dynasty` | abilities | Ming Dynasty |
| `swap_to_song_dynasty` | abilities | Song Dynasty |
| `swap_to_tang_dynasty` | abilities | Tang Dynasty |
| `swap_to_yuan_dynasty` | abilities | Yuan Dynasty |
| `toggle_jiangnan_spear` | abilities | Provincial Levy |
| `toggle_jiangnan_xbow` | abilities | Ranged Specialists |
| `toggle_jiangnan_yuan` | abilities | Imperial Retinue |
| `toggle_jiangnan_zhuge` | abilities | City Guard |
| `toggle_temple_of_the_sun_damage_chi_ha_01` | abilities | Divine Charge |

## Core: stat technologies

Base data names every effect, and each is a stat: hp (`hitpoints`) and resources (`goldGeneration`) are read every tick, the rest isn't recorded. Details are the effects. Code: [recorder.scar:629](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L629), [recorder.scar:1038](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1038).

| Blueprint | Category | Name | Details |
|---|---|---|---|
| `upgrade_gunpowder_cost_chi` | technologies | Additional Barrels | burst |
| `upgrade_library_crossbow_upgrade` | technologies | 10000 Bolts | fireAttack, meleeAttack, rangedAttack, siegeAttack |
| `upgrade_library_improved_officials` | technologies | Advanced Administration | carryCapacity, hitpoints |
| `upgrade_naval_explosive_techniques_chi` | technologies | Thunderclap Bombs | siegeAttack |
| `upgrade_ranged_incendiary_chi_ha_01` | technologies | Incendiary Arrows | rangedAttack |
| `upgrade_scout_los_increase_chi` | technologies | Spyglass | lineOfSight |
| `upgrade_siege_chemistry_chi_ha_01` | technologies | Chemistry | rangedAttack, siegeAttack |
