# Rus (`rus`)

Written by the [civ audit](../../../scripts/civ-audit.md) from [`rus.scar`](../../../../../gamemod/aoe4ai2/assets/scar/civs/rus.scar) and base data; rerun it rather than editing this page. Slots: [civ_plugins.md](../civ_plugins.md).

Every blueprint base data gives this race and fewer than half the races, under the code that handles it: Unaccounted 12, Hooks: spawners 1, Veterancy 12, Core: units 50, Core: buildings 23, Core: abilities 14, Core: stat technologies 12.

## Unaccounted

Nothing in the mod claims these: a plugin slot, a mechanic or a core rule must. Details are base data's effects.

| Blueprint | Category | Name | Base data effects |
|---|---|---|---|
| `building_landmark_age1_golden_gate_vladimir_control_rus` | buildings | The Golden Gate | none |
| `building_landmark_age1_novgorod_kremlin_control_rus` | buildings | Kremlin | none |
| `building_landmark_age2_trinity_lavra_control_rus` | buildings | Abbey of the Trinity | none |
| `building_landmark_age3_kremlin_armoury_rus` | buildings | High Armory | none |
| `building_landmark_age3_spassakaya_tower_control_rus` | buildings | Spasskaya Tower | none |
| `building_wonder_age4_saint_basils_cathedral_control_rus` | buildings | Cathedral of the Tsar | none |
| `general_heal_self` | abilities | Fortitude | attackSpeed, unknown |
| `upgrade_naval_adaptable_hulls_rus` | technologies | Adaptable Hulls | unknown |
| `upgrade_naval_mounted_guns` | technologies | Mounted Guns | none |
| `upgrade_saints_blessing_buff_effect_rus` | technologies | Fervor | meleeAttack, rangedAttack, unknown |
| `upgrade_saints_blessing_duration_rus` | technologies | Divine Light | unknown |
| `upgrade_wooden_castle_arrowslits_rus` | technologies | Arrowslits | unknown |

## Hooks: spawners

A landmark that spawns world-owned nodes no spawn event reports (2026-12-02): the ground within k.radius is searched at its pulses, every k.every s, for node blueprints containing k.match, adding the ones not yet polled, until k.want are found (nil: while it stands). Code: [civ.scar:148](../../../../../gamemod/aoe4ai2/assets/scar/civs/civ.scar#L148).

| Blueprint | Category | Name | Details | Entry |
|---|---|---|---|---|
| `building_landmark_age2_muscovy_trade_company_control_rus` | buildings | High Trade House | on_built `every=60, match=deer, radius=30`: High Trade House: a huntable deer every 60 s | [rus.scar:30](../../../../../gamemod/aoe4ai2/assets/scar/civs/rus.scar#L30) |

## Veterancy

Every `veterancy` entry becomes an `on_upgrade` hook (`load_plugins`) that re-reads every blueprint of the upgrade's owner for a few ticks. Code: [recorder.scar:1244](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1244), [recorder.scar:1263](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1263).

| Blueprint | Category | Name | Entry |
|---|---|---|---|
| `upgrade_unit_archer_3` | upgrades | Upgrade to Veteran | [rus.scar:34](../../../../../gamemod/aoe4ai2/assets/scar/civs/rus.scar#L34) |
| `upgrade_unit_archer_4` | upgrades | Upgrade to Elite | [rus.scar:35](../../../../../gamemod/aoe4ai2/assets/scar/civs/rus.scar#L35) |
| `upgrade_unit_crossbowman_4` | upgrades | Upgrade to Elite | [rus.scar:36](../../../../../gamemod/aoe4ai2/assets/scar/civs/rus.scar#L36) |
| `upgrade_unit_horsearcher_4_rus` | upgrades | Upgrade to Elite | [rus.scar:37](../../../../../gamemod/aoe4ai2/assets/scar/civs/rus.scar#L37) |
| `upgrade_unit_horseman_3` | upgrades | Upgrade to Veteran | [rus.scar:38](../../../../../gamemod/aoe4ai2/assets/scar/civs/rus.scar#L38) |
| `upgrade_unit_horseman_4` | upgrades | Upgrade to Elite | [rus.scar:39](../../../../../gamemod/aoe4ai2/assets/scar/civs/rus.scar#L39) |
| `upgrade_unit_knight_3_rus` | upgrades | Upgrade to Knight | [rus.scar:40](../../../../../gamemod/aoe4ai2/assets/scar/civs/rus.scar#L40) |
| `upgrade_unit_knight_4_rus` | upgrades | Upgrade to Elite | [rus.scar:41](../../../../../gamemod/aoe4ai2/assets/scar/civs/rus.scar#L41) |
| `upgrade_unit_manatarms_4` | upgrades | Upgrade to Elite | [rus.scar:42](../../../../../gamemod/aoe4ai2/assets/scar/civs/rus.scar#L42) |
| `upgrade_unit_spearman_2` | upgrades | Upgrade to Hardened | [rus.scar:43](../../../../../gamemod/aoe4ai2/assets/scar/civs/rus.scar#L43) |
| `upgrade_unit_spearman_3` | upgrades | Upgrade to Veteran | [rus.scar:44](../../../../../gamemod/aoe4ai2/assets/scar/civs/rus.scar#L44) |
| `upgrade_unit_spearman_4` | upgrades | Upgrade to Elite | [rus.scar:45](../../../../../gamemod/aoe4ai2/assets/scar/civs/rus.scar#L45) |

## Core: units

Every player's squads are read in full every tick. Code: [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889).

| Blueprint | Category | Name |
|---|---|---|
| `unit_archer_2_rus` | units | Archer |
| `unit_archer_3_rus` | units | Veteran Archer |
| `unit_archer_4_rus` | units | Elite Archer |
| `unit_bombard_4_rus` | units | Bombard |
| `unit_cannon_4_rus` | units | Cannon |
| `unit_crossbowman_3_rus` | units | Crossbowman |
| `unit_crossbowman_4_rus` | units | Elite Crossbowman |
| `unit_culverin_4_rus` | units | Culverin |
| `unit_gulyay_gorod_3_rus` | units | Gulyay-Gorod |
| `unit_handcannon_4_rus` | units | Streltsy |
| `unit_horsearcher_3_rus` | units | Horse Archer |
| `unit_horsearcher_4_rus` | units | Elite Horse Archer |
| `unit_horseman_2_rus` | units | Horseman |
| `unit_horseman_3_rus` | units | Veteran Horseman |
| `unit_horseman_4_rus` | units | Elite Horseman |
| `unit_ivan_the_great_cmp_rus` | units | Ivan III |
| `unit_ivan_the_terrible_cmp_rus` | units | Ivan IV |
| `unit_king_1_rus` | units | King |
| `unit_knight_2_rus` | units | Early Knight |
| `unit_knight_3_rus` | units | Knight |
| `unit_knight_4_rus` | units | Elite Knight |
| `unit_manatarms_3_rus` | units | Man-at-Arms |
| `unit_manatarms_4_rus` | units | Elite Man-at-Arms |
| `unit_mangonel_3_rus` | units | Mangonel |
| `unit_militia_2_kremlin_levy_all_codex_dummy_rus` | units | Levy All Militia |
| `unit_militia_2_kremlin_levy_codex_dummy_rus` | units | Levy Militia |
| `unit_militia_2_rus` | units | Militia |
| `unit_militia_gunner_3_rus` | units | Militia Handcannoneer |
| `unit_monk_3_rus` | units | Warrior Monk |
| `unit_naval_combat_ship_2_rus` | units | Lodya Attack Ship |
| `unit_naval_fireship_3_rus` | units | Lodya Demolition Ship |
| `unit_naval_fishing_boat_2_rus` | units | Lodya Fishing Boat |
| `unit_naval_scout_2_rus` | units | Lodya Scout Ship |
| `unit_naval_trade_ship_3_rus` | units | Lodya Trade Ship |
| `unit_naval_transport_ship_2_rus` | units | Lodya Transport Ship |
| `unit_naval_war_galley_3_rus` | units | Lodya Galley |
| `unit_prince_dmitri_cmp_rus` | units | Prince Dmitry |
| `unit_ribauldequin_4_rus` | units | Ribauldequin |
| `unit_scout_1_rus` | units | Scout |
| `unit_siege_tower_3_rus` | units | Siege Tower |
| `unit_spearman_1_rus` | units | Spearman |
| `unit_spearman_2_rus` | units | Hardened Spearman |
| `unit_spearman_3_rus` | units | Veteran Spearman |
| `unit_spearman_4_rus` | units | Elite Spearman |
| `unit_springald_3_rus` | units | Springald |
| `unit_trade_cart_rus` | units | Trader |
| `unit_trebuchet_4_cw_rus` | units | Counterweight Trebuchet |
| `unit_trebuchet_4_tr_rus` | units | Traction Trebuchet |
| `unit_villager_1_rus` | units | Villager |
| `unit_workshop_ram_3_rus` | units | Battering Ram |

## Core: buildings

Every player's buildings are read in full every tick, and a finished construction re-reads its owner's blueprints. Landmarks and wonders are left to hooks. Code: [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300).

| Blueprint | Category | Name |
|---|---|---|
| `building_defense_keep_control_rus` | buildings | Keep |
| `building_defense_palisade_gate_rus` | buildings | Fortified Palisade Gate |
| `building_defense_palisade_rus` | buildings | Fortified Palisade Wall |
| `building_defense_tower_rus` | buildings | Stone Wall Tower |
| `building_defense_wall_gate_rus` | buildings | Stone Wall Gate |
| `building_defense_wall_rus` | buildings | Stone Wall |
| `building_defense_wooden_fort_rus` | buildings | Wooden Fortress |
| `building_econ_market_control_rus` | buildings | Market |
| `building_econ_mining_camp_control_rus` | buildings | Mining Camp |
| `building_econ_wood_control_rus` | buildings | Lumber Camp |
| `building_house_control_rus` | buildings | House |
| `building_hunting_cabin_rus` | buildings | Hunting Cabin |
| `building_resource_farm_control_rus` | buildings | Farm |
| `building_tech_unit_infantry_control_rus` | buildings | Blacksmith |
| `building_tech_university_control_rus` | buildings | University |
| `building_town_center_capital_rus` | buildings | Capital Town Center |
| `building_town_center_rus` | buildings | Town Center |
| `building_unit_cavalry_control_rus` | buildings | Stable |
| `building_unit_infantry_control_rus` | buildings | Barracks |
| `building_unit_naval_rus` | buildings | Dock |
| `building_unit_ranged_control_rus` | buildings | Archery Range |
| `building_unit_religious_control_rus` | buildings | Monastery |
| `building_unit_siege_control_rus` | buildings | Siege Workshop |

## Core: abilities

Every ability event re-reads its executer's blueprint. Abilities with an effect base data can't name are left to plugins. Code: [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313).

| Blueprint | Category | Name |
|---|---|---|
| `golden_gate_trade_rate_rus` | abilities | golden_gate_trade_rate_rus |
| `gulyay_gorod_ranged_damage_reduction_rus` | abilities | Arrow Shelter |
| `high_armory_production_aura_rus` | abilities | High Armory Production Bonus |
| `horse_archer_mounted_training_gallop_rus` | abilities | Gallop |
| `hunter_gather_rus` | abilities | Hunting Bounty |
| `leader_gunpowder_attack_speed_activated` | abilities | Gunpowder Reload Speed |
| `leader_healing_activated` | abilities | Healing |
| `leader_production_activated` | abilities | Production |
| `master_hunter_rus` | abilities | Hunter's Boon |
| `militia_timer` | abilities | militia_timer |
| `saints_blessing_rus` | abilities | Saint's Blessing |
| `streltsy_double_time_ability_rus` | abilities | Double Time |
| `streltsy_static_deployment_ability_rus` | abilities | Static Deployment |
| `transport_hold_upgrade_hold_disable_rus` | abilities | transport_hold_upgrade_hold_disable_rus |

## Core: stat technologies

Base data names every effect, and each is a stat: hp (`hitpoints`) and resources (`goldGeneration`) are read every tick, the rest isn't recorded. Details are the effects. Code: [recorder.scar:629](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L629), [recorder.scar:1038](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1038).

| Blueprint | Category | Name | Details |
|---|---|---|---|
| `upgrade_cavalry_hp_rus` | technologies | Boyar's Fortitude | hitpoints |
| `upgrade_cavalry_melee_damage_rus` | technologies | Knight Poleaxes | meleeAttack |
| `upgrade_horse_archer_mounted_training_rus` | technologies | Mounted Training | maxRange |
| `upgrade_militia_3` | technologies | Castle Age Militia | fireAttack, hitpoints, meleeAttack |
| `upgrade_militia_4` | technologies | Imperial Age Militia | as above |
| `upgrade_saints_veneration_rus` | technologies | Saint's Veneration | hitpoints |
| `upgrade_siege_crew_training_rus` | technologies | Siege Crew Training | attackSpeed |
| `upgrade_siege_fined_tuned_guns_rus` | technologies | Fine Tuned Guns | siegeAttack |
| `upgrade_siege_improvements_rus` | technologies | Wandering Town | healingRate, siegeAttack |
| `upgrade_springald_range_rus` | technologies | Banded Arms | maxRange |
| `upgrade_wooden_castle_turret_rus` | technologies | Castle Turret | rangedAttack |
| `upgrade_wooden_castle_watch_rus` | technologies | Castle Watch | lineOfSight |
