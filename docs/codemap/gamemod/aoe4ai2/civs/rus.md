# Rus (`rus`)

Written by the [civ audit](../../../scripts/civ-audit.md) from [`rus.scar`](../../../../../gamemod/aoe4ai2/assets/scar/civs/rus.scar) and base data; rerun it rather than editing this page. Slots: [civ_plugins.md](../civ_plugins.md).

Every blueprint base data gives this race and fewer than half the races, and every state-model key of it, mapped to what handles it in the mod: UNACCOUNTED 12, core 99, on_built 1, player_keys 4, veterancy 12. `core` is the recorder's own rule for the category; the rules are in [civ-audit.md](../../../scripts/civ-audit.md).

| Blueprint or key | Category | Name | Handled by | How | Code |
|---|---|---|---|---|---|
| `general_heal_self` | abilities | Fortitude | UNACCOUNTED | base data effects: attackSpeed, unknown | - |
| `building_landmark_age1_golden_gate_vladimir_control_rus` | buildings | The Golden Gate | UNACCOUNTED | base data effects: none | - |
| `building_landmark_age1_novgorod_kremlin_control_rus` | buildings | Kremlin | UNACCOUNTED | base data effects: none | - |
| `building_landmark_age2_trinity_lavra_control_rus` | buildings | Abbey of the Trinity | UNACCOUNTED | base data effects: none | - |
| `building_landmark_age3_kremlin_armoury_rus` | buildings | High Armory | UNACCOUNTED | base data effects: none | - |
| `building_landmark_age3_spassakaya_tower_control_rus` | buildings | Spasskaya Tower | UNACCOUNTED | base data effects: none | - |
| `building_wonder_age4_saint_basils_cathedral_control_rus` | buildings | Cathedral of the Tsar | UNACCOUNTED | base data effects: none | - |
| `upgrade_naval_adaptable_hulls_rus` | technologies | Adaptable Hulls | UNACCOUNTED | base data effects: unknown | - |
| `upgrade_naval_mounted_guns` | technologies | Mounted Guns | UNACCOUNTED | base data effects: none | - |
| `upgrade_saints_blessing_buff_effect_rus` | technologies | Fervor | UNACCOUNTED | base data effects: meleeAttack, rangedAttack, unknown | - |
| `upgrade_saints_blessing_duration_rus` | technologies | Divine Light | UNACCOUNTED | base data effects: unknown | - |
| `upgrade_wooden_castle_arrowslits_rus` | technologies | Arrowslits | UNACCOUNTED | base data effects: unknown | - |
| `golden_gate_trade_rate_rus` | abilities | golden_gate_trade_rate_rus | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| `gulyay_gorod_ranged_damage_reduction_rus` | abilities | Arrow Shelter | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| `high_armory_production_aura_rus` | abilities | High Armory Production Bonus | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| `horse_archer_mounted_training_gallop_rus` | abilities | Gallop | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| `hunter_gather_rus` | abilities | Hunting Bounty | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| `leader_gunpowder_attack_speed_activated` | abilities | Gunpowder Reload Speed | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| `leader_healing_activated` | abilities | Healing | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| `leader_production_activated` | abilities | Production | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| `master_hunter_rus` | abilities | Hunter's Boon | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| `militia_timer` | abilities | militia_timer | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| `saints_blessing_rus` | abilities | Saint's Blessing | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| `streltsy_double_time_ability_rus` | abilities | Double Time | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| `streltsy_static_deployment_ability_rus` | abilities | Static Deployment | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| `transport_hold_upgrade_hold_disable_rus` | abilities | transport_hold_upgrade_hold_disable_rus | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| `building_defense_keep_control_rus` | buildings | Keep | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_defense_palisade_gate_rus` | buildings | Fortified Palisade Gate | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_defense_palisade_rus` | buildings | Fortified Palisade Wall | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_defense_tower_rus` | buildings | Stone Wall Tower | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_defense_wall_gate_rus` | buildings | Stone Wall Gate | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_defense_wall_rus` | buildings | Stone Wall | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_defense_wooden_fort_rus` | buildings | Wooden Fortress | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_econ_market_control_rus` | buildings | Market | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_econ_mining_camp_control_rus` | buildings | Mining Camp | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_econ_wood_control_rus` | buildings | Lumber Camp | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_house_control_rus` | buildings | House | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_hunting_cabin_rus` | buildings | Hunting Cabin | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_landmark_age2_muscovy_trade_company_control_rus` | buildings | High Trade House | on_built | spawner: High Trade House: a huntable deer every 60 s | [rus.scar:30](../../../../../gamemod/aoe4ai2/assets/scar/civs/rus.scar#L30) |
| `building_resource_farm_control_rus` | buildings | Farm | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_tech_unit_infantry_control_rus` | buildings | Blacksmith | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_tech_university_control_rus` | buildings | University | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_town_center_capital_rus` | buildings | Capital Town Center | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_town_center_rus` | buildings | Town Center | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_unit_cavalry_control_rus` | buildings | Stable | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_unit_infantry_control_rus` | buildings | Barracks | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_unit_naval_rus` | buildings | Dock | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_unit_ranged_control_rus` | buildings | Archery Range | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_unit_religious_control_rus` | buildings | Monastery | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_unit_siege_control_rus` | buildings | Siege Workshop | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `master_hunter_bounty_level_1_rus` | state-model key | LocalPlayer.Float | player_keys | read every tick | [rus.scar:24](../../../../../gamemod/aoe4ai2/assets/scar/civs/rus.scar#L24) |
| `master_hunter_bounty_level_2_rus` | state-model key | LocalPlayer.Float | player_keys | read every tick | [rus.scar:25](../../../../../gamemod/aoe4ai2/assets/scar/civs/rus.scar#L25) |
| `master_hunter_bounty_level_3_rus` | state-model key | LocalPlayer.Float | player_keys | read every tick | [rus.scar:26](../../../../../gamemod/aoe4ai2/assets/scar/civs/rus.scar#L26) |
| `master_hunter_bounty_total_rus` | state-model key | LocalPlayer.Float | player_keys | read every tick | [rus.scar:22](../../../../../gamemod/aoe4ai2/assets/scar/civs/rus.scar#L22) |
| `upgrade_cavalry_hp_rus` | technologies | Boyar's Fortitude | core | stats only; hp read every tick | [recorder.scar:629](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L629) |
| `upgrade_cavalry_melee_damage_rus` | technologies | Knight Poleaxes | core | stats only, none recorded | - |
| `upgrade_horse_archer_mounted_training_rus` | technologies | Mounted Training | core | stats only, none recorded | - |
| `upgrade_militia_3` | technologies | Castle Age Militia | core | stats only; hp read every tick | [recorder.scar:629](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L629) |
| `upgrade_militia_4` | technologies | Imperial Age Militia | core | stats only; hp read every tick | [recorder.scar:629](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L629) |
| `upgrade_saints_veneration_rus` | technologies | Saint's Veneration | core | stats only; hp read every tick | [recorder.scar:629](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L629) |
| `upgrade_siege_crew_training_rus` | technologies | Siege Crew Training | core | stats only, none recorded | - |
| `upgrade_siege_fined_tuned_guns_rus` | technologies | Fine Tuned Guns | core | stats only, none recorded | - |
| `upgrade_siege_improvements_rus` | technologies | Wandering Town | core | stats only, none recorded | - |
| `upgrade_springald_range_rus` | technologies | Banded Arms | core | stats only, none recorded | - |
| `upgrade_wooden_castle_turret_rus` | technologies | Castle Turret | core | stats only, none recorded | - |
| `upgrade_wooden_castle_watch_rus` | technologies | Castle Watch | core | stats only, none recorded | - |
| `unit_archer_2_rus` | units | Archer | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_archer_3_rus` | units | Veteran Archer | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_archer_4_rus` | units | Elite Archer | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_bombard_4_rus` | units | Bombard | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_cannon_4_rus` | units | Cannon | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_crossbowman_3_rus` | units | Crossbowman | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_crossbowman_4_rus` | units | Elite Crossbowman | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_culverin_4_rus` | units | Culverin | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_gulyay_gorod_3_rus` | units | Gulyay-Gorod | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_handcannon_4_rus` | units | Streltsy | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_horsearcher_3_rus` | units | Horse Archer | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_horsearcher_4_rus` | units | Elite Horse Archer | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_horseman_2_rus` | units | Horseman | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_horseman_3_rus` | units | Veteran Horseman | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_horseman_4_rus` | units | Elite Horseman | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_ivan_the_great_cmp_rus` | units | Ivan III | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_ivan_the_terrible_cmp_rus` | units | Ivan IV | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_king_1_rus` | units | King | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_knight_2_rus` | units | Early Knight | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_knight_3_rus` | units | Knight | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_knight_4_rus` | units | Elite Knight | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_manatarms_3_rus` | units | Man-at-Arms | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_manatarms_4_rus` | units | Elite Man-at-Arms | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_mangonel_3_rus` | units | Mangonel | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_militia_2_kremlin_levy_all_codex_dummy_rus` | units | Levy All Militia | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_militia_2_kremlin_levy_codex_dummy_rus` | units | Levy Militia | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_militia_2_rus` | units | Militia | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_militia_gunner_3_rus` | units | Militia Handcannoneer | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_monk_3_rus` | units | Warrior Monk | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_naval_combat_ship_2_rus` | units | Lodya Attack Ship | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_naval_fireship_3_rus` | units | Lodya Demolition Ship | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_naval_fishing_boat_2_rus` | units | Lodya Fishing Boat | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_naval_scout_2_rus` | units | Lodya Scout Ship | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_naval_trade_ship_3_rus` | units | Lodya Trade Ship | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_naval_transport_ship_2_rus` | units | Lodya Transport Ship | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_naval_war_galley_3_rus` | units | Lodya Galley | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_prince_dmitri_cmp_rus` | units | Prince Dmitry | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_ribauldequin_4_rus` | units | Ribauldequin | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_scout_1_rus` | units | Scout | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_siege_tower_3_rus` | units | Siege Tower | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_spearman_1_rus` | units | Spearman | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_spearman_2_rus` | units | Hardened Spearman | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_spearman_3_rus` | units | Veteran Spearman | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_spearman_4_rus` | units | Elite Spearman | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_springald_3_rus` | units | Springald | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_trade_cart_rus` | units | Trader | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_trebuchet_4_cw_rus` | units | Counterweight Trebuchet | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_trebuchet_4_tr_rus` | units | Traction Trebuchet | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_villager_1_rus` | units | Villager | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_workshop_ram_3_rus` | units | Battering Ram | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `upgrade_unit_archer_3` | upgrades |  | veterancy | re-reads its owner's blueprints | [rus.scar:34](../../../../../gamemod/aoe4ai2/assets/scar/civs/rus.scar#L34) |
| `upgrade_unit_archer_4` | upgrades |  | veterancy | re-reads its owner's blueprints | [rus.scar:35](../../../../../gamemod/aoe4ai2/assets/scar/civs/rus.scar#L35) |
| `upgrade_unit_crossbowman_4` | upgrades |  | veterancy | re-reads its owner's blueprints | [rus.scar:36](../../../../../gamemod/aoe4ai2/assets/scar/civs/rus.scar#L36) |
| `upgrade_unit_horsearcher_4_rus` | upgrades |  | veterancy | re-reads its owner's blueprints | [rus.scar:37](../../../../../gamemod/aoe4ai2/assets/scar/civs/rus.scar#L37) |
| `upgrade_unit_horseman_3` | upgrades |  | veterancy | re-reads its owner's blueprints | [rus.scar:38](../../../../../gamemod/aoe4ai2/assets/scar/civs/rus.scar#L38) |
| `upgrade_unit_horseman_4` | upgrades |  | veterancy | re-reads its owner's blueprints | [rus.scar:39](../../../../../gamemod/aoe4ai2/assets/scar/civs/rus.scar#L39) |
| `upgrade_unit_knight_3_rus` | upgrades |  | veterancy | re-reads its owner's blueprints | [rus.scar:40](../../../../../gamemod/aoe4ai2/assets/scar/civs/rus.scar#L40) |
| `upgrade_unit_knight_4_rus` | upgrades |  | veterancy | re-reads its owner's blueprints | [rus.scar:41](../../../../../gamemod/aoe4ai2/assets/scar/civs/rus.scar#L41) |
| `upgrade_unit_manatarms_4` | upgrades |  | veterancy | re-reads its owner's blueprints | [rus.scar:42](../../../../../gamemod/aoe4ai2/assets/scar/civs/rus.scar#L42) |
| `upgrade_unit_spearman_2` | upgrades |  | veterancy | re-reads its owner's blueprints | [rus.scar:43](../../../../../gamemod/aoe4ai2/assets/scar/civs/rus.scar#L43) |
| `upgrade_unit_spearman_3` | upgrades |  | veterancy | re-reads its owner's blueprints | [rus.scar:44](../../../../../gamemod/aoe4ai2/assets/scar/civs/rus.scar#L44) |
| `upgrade_unit_spearman_4` | upgrades |  | veterancy | re-reads its owner's blueprints | [rus.scar:45](../../../../../gamemod/aoe4ai2/assets/scar/civs/rus.scar#L45) |
