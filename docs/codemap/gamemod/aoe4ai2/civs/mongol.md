# Mongol (`mongol`)

Written by the [civ audit](../../../scripts/civ-audit.md) from [`mongol.scar`](../../../../../gamemod/aoe4ai2/assets/scar/civs/mongol.scar) and base data; rerun it rather than editing this page. Slots: [civ_plugins.md](../civ_plugins.md).

## Player keys

| Key | Kind |
|---|---|
| `khan_active_spawner_mon` | entity |
| `khan_mon` | player |
| `silk_road_requirement_tier_1_mon` | int |
| `silk_road_requirement_tier_2_mon` | int |
| `silk_road_requirement_tier_3_mon` | int |
| `silk_road_tier_1_food_bonus_mon` | float |

## Nothing to record (`none_needed`)

| Blueprint | Why |
|---|---|
| `upgrade_unit_religious_herbal_medicine_4_improved_mon` | Herbal Medicine (Improved): a technology, not a unit upgrade |
| `upgrade_unit_religious_piety_4_improved_mon` | Piety (Improved): a technology, not a unit upgrade |
| `upgrade_unit_religious_piety_4_mon` | Piety: a technology, not a unit upgrade |
| `upgrade_unit_religious_tithe_barn_4_improved_mon` | Tithe Barns (Improved): a technology, not a unit upgrade |
| `upgrade_unit_religious_tithe_barn_4_mon` | Tithe Barns: a technology, not a unit upgrade |

## Veterancy

14 upgrades re-read their owner's blueprints: `upgrade_unit_archer_3_mon`, `upgrade_unit_archer_4_mon`, `upgrade_unit_crossbowman_4_mon`, `upgrade_unit_horsearcher_3_mon`, `upgrade_unit_horsearcher_4_mon`, `upgrade_unit_horseman_2_mon`, `upgrade_unit_horseman_3_mon`, `upgrade_unit_horseman_4_mon`, `upgrade_unit_knight_3_mon`, `upgrade_unit_knight_4_mon`, `upgrade_unit_manatarms_4_mon`, `upgrade_unit_spearman_2_mon`, `upgrade_unit_spearman_3_mon`, `upgrade_unit_spearman_4_mon`.

## Ledger

Every blueprint base data gives this race and fewer than half the races, and what handles it: UNACCOUNTED 30, core 161, key ok 6, none_needed 5. `core` is the recorder's own rule for the category; the rules and verdicts are in [civ-audit.md](../../../scripts/civ-audit.md).

## Blueprints

| Verdict | Category | Blueprint | Name | Handled by | How | Code |
|---|---|---|---|---|---|---|
| UNACCOUNTED | buildings | `building_wonder_age1_deer_stones_mon` | Deer Stones | - | base data effects: none | - |
| UNACCOUNTED | buildings | `building_wonder_age1_kurultai_mon` | Kurultai | - | base data effects: none | - |
| UNACCOUNTED | buildings | `building_wonder_age2_karakorum_mon` | The Silver Tree | - | base data effects: none | - |
| UNACCOUNTED | buildings | `building_wonder_age2_khara_khoto_mon` | Steppe Redoubt | - | base data effects: none | - |
| UNACCOUNTED | buildings | `building_wonder_age3_khanbaliq_mon` | Khaganate Palace | - | base data effects: none | - |
| UNACCOUNTED | buildings | `building_wonder_age3_stupa_mon` | The White Stupa | - | base data effects: none | - |
| UNACCOUNTED | buildings | `building_wonder_age4_final_wonder_mon` | Monument of the Great Khan | - | base data effects: none | - |
| UNACCOUNTED | technologies | `upgrade_econ_resource_gold_harvest_rate_3_improved_mon` | Shaft Mining (Improved) | - | base data effects: none | - |
| UNACCOUNTED | technologies | `upgrade_econ_resource_gold_harvest_rate_3_mon` | Shaft Mining | - | base data effects: none | - |
| UNACCOUNTED | technologies | `upgrade_econ_resource_wood_fell_rate_1_improved_mon` | Forestry (Improved) | - | base data effects: unknown | - |
| UNACCOUNTED | technologies | `upgrade_econ_resource_wood_fell_rate_1_mon` | Forestry | - | base data effects: unknown | - |
| UNACCOUNTED | technologies | `upgrade_improved_siege_engineers_mon` | Siege Engineering (Improved) | - | base data effects: unknown | - |
| UNACCOUNTED | technologies | `upgrade_khan_signal_arrow_improved_mon` | Whistling Arrows (Improved) | - | base data effects: unknown | - |
| UNACCOUNTED | technologies | `upgrade_khan_signal_arrow_mon` | Whistling Arrows | - | base data effects: unknown | - |
| UNACCOUNTED | technologies | `upgrade_naval_piracy_mon` | Piracy | - | base data effects: unknown | - |
| UNACCOUNTED | technologies | `upgrade_ortoo_all_units_mon` | Yam Network | - | base data effects: unknown | - |
| UNACCOUNTED | technologies | `upgrade_outpost_arrowslits_mon` | Arrowslits | - | base data effects: unknown | - |
| UNACCOUNTED | technologies | `upgrade_outpost_cannon_mon` | Cannon Emplacement | - | base data effects: unknown | - |
| UNACCOUNTED | technologies | `upgrade_outpost_springald_mon` | Springald Emplacement | - | base data effects: unknown | - |
| UNACCOUNTED | technologies | `upgrade_raid_bounty_improved_mon` | Raid Bounty (Improved) | - | base data effects: unknown | - |
| UNACCOUNTED | technologies | `upgrade_raid_bounty_mon` | Raid Bounty | - | base data effects: unknown | - |
| UNACCOUNTED | technologies | `upgrade_raid_stone_bounty_improved_mon` | Stone Bounty (Improved) | - | base data effects: unknown | - |
| UNACCOUNTED | technologies | `upgrade_raid_stone_bounty_mon` | Stone Bounty | - | base data effects: unknown | - |
| UNACCOUNTED | technologies | `upgrade_ranged_archer_silkstring_mon` | Silk Bowstrings | - | base data effects: none | - |
| UNACCOUNTED | technologies | `upgrade_ranged_leadshot_mon` | Serpentine Powder | - | base data effects: none | - |
| UNACCOUNTED | technologies | `upgrade_religious_monastery_ovoo_mon` | Monastic Shrines | - | base data effects: unknown | - |
| UNACCOUNTED | technologies | `upgrade_trader_silkroad_stone_improved_mon` | Stone Commerce (Improved) | - | base data effects: unknown | - |
| UNACCOUNTED | technologies | `upgrade_trader_silkroad_stone_mon` | Stone Commerce | - | base data effects: unknown | - |
| UNACCOUNTED | technologies | `upgrade_unit_town_center_faster_packing_1_mon` | Superior Mobility | - | base data effects: none | - |
| UNACCOUNTED | upgrades | `upgrade_unit_town_center_faster_packing_1_improved_mon` | Superior Mobility (Improved) | - | base data effects: none | - |
| ok | abilities | `buff_spec_monastery_ovoo_bonus_mon` | (translation not found) (11166891) | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `deploy_campfire_eng` | Setup Camp | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `dummy_wonder_relics_buff_0_mon` | dummy_wonder_relics_buff_0_mon | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `dummy_wonder_relics_buff_1_mon` | dummy_wonder_relics_buff_1_mon | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `dummy_wonder_relics_buff_2_mon` | dummy_wonder_relics_buff_2_mon | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `dummy_wonder_relics_buff_3_mon` | dummy_wonder_relics_buff_3_mon | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `khan_drop_off_all_at_entity` | khan_drop_off_all_at_entity | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `khan_drop_off_herd_at_entity` | Herd Sheep to Building | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `khan_hunter_deer_range_aura_mon` | Khan's Hunter Range Aura | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `khan_signal_arrow_range_mon` | khan_signal_arrow_range_mon | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `kurultai_healing_aura_mon` | Kurultai Aura | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `kurultai_khan_aura_mon` | kurultai_khan_aura_mon | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `lancer_healing_mon` | Keshik Healing | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `leader_construction_activated` | Construction | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `leader_falcon_sight` | Imperial Falcon | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `leader_improved_armor_maneuver_arrow` | Charge Arrow | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `leader_improved_incendiary_attack_speed_arrow` | Raiding Arrow | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `leader_production_mon_activated` | Production | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `mangudai_movement_manager` | mangudai_movement_manager | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `market_silk_road_passive_ui_mon` | Silk Road | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `ortoo_outpost_speed_aura_mon` | Yam | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `outpost_speed_improved_mon` | Yam Network (Improved) | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `ovoo_influence_mon` | Ovoo Influence | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `pack_landmark_mon` | Pack Up | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `pasture_sheep_spawn` | Sheep Breeding | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `saints_blessing_mon` | Saint's Blessing | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `scout_falcon_sight_mon` | Scouting Falcon | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `subutai_attack_speed_signal_arrow_mon` | Attack Speed Arrow | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `subutai_defensive_signal_arrow_mon` | Defense Arrow | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `subutai_maneuver_signal_arrow_mon` | Maneuver Arrow | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `unpack_building_wonder_age3_stupa_mon` | Unpack | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `villager_cannot_mine_stone_mon` | villager_cannot_mine_stone_mon | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `wonder_relics_buff_mon` | Collection of Relics | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | buildings | `building_defense_outpost_mon` | Outpost | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_econ_market_mon` | Market | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_house_mon` | Ger | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_pasture_mon` | Pasture | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_stone_deposit_ovoo_mon` | Ovoo | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_tech_unit_infantry_mon` | Blacksmith | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_town_center_capital_mon` | Capital Town Center | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_town_center_mon` | Town Center | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_unit_cavalry_mon` | Stable | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_unit_infantry_mon` | Barracks | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_unit_naval_mon` | Dock | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_unit_ranged_mon` | Archery Range | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_unit_religious_mon` | Prayer Tent | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_unit_siege_mon` | Siege Workshop | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | technologies | `upgrade_econ_resource_food_harvest_rate_2_improved_mon` | Horticulture (Improved) | core | stats only, none recorded | - |
| ok | technologies | `upgrade_econ_resource_food_harvest_rate_3_improved_mon` | Fertilization (Improved) | core | stats only, none recorded | - |
| ok | technologies | `upgrade_econ_resource_food_harvest_rate_4_improved_mon` | Precision Cross-Breeding (Improved) | core | stats only, none recorded | - |
| ok | technologies | `upgrade_econ_resource_gold_harvest_rate_2_improved_mon` | Specialized Pick (Improved) | core | stats only, none recorded | - |
| ok | technologies | `upgrade_econ_resource_gold_harvest_rate_2_mon` | Specialized Pick | core | stats only, none recorded | - |
| ok | technologies | `upgrade_econ_resource_gold_harvest_rate_4_improved_mon` | Cupellation (Improved) | core | stats only, none recorded | - |
| ok | technologies | `upgrade_econ_resource_gold_harvest_rate_4_mon` | Cupellation | core | stats only, none recorded | - |
| ok | technologies | `upgrade_econ_resource_wood_harvest_rate_2_improved_mon` | Double Broadax (Improved) | core | stats only, none recorded | - |
| ok | technologies | `upgrade_econ_resource_wood_harvest_rate_3_improved_mon` | Lumber Preservation (Improved) | core | stats only, none recorded | - |
| ok | technologies | `upgrade_econ_resource_wood_harvest_rate_4_improved_mon` | Crosscut Saw (Improved) | core | stats only, none recorded | - |
| ok | technologies | `upgrade_econ_villager_hunting_gear_1_improved_mon` | Survival Techniques (Improved) | core | stats only, none recorded | - |
| ok | technologies | `upgrade_econ_villager_hunting_gear_1_mon` | Survival Techniques | core | stats only, none recorded | - |
| ok | technologies | `upgrade_lancer_healing_improved_mon` | Steppe Lancers (Improved) | core | stats only, none recorded | - |
| ok | technologies | `upgrade_lancer_healing_mon` | Steppe Lancers | core | stats only, none recorded | - |
| ok | technologies | `upgrade_manatarms_elite_army_tactics_improved_mon` | Elite Army Tactics (Improved) | core | stats only; hp read every tick | [recorder.scar:629](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L629) |
| ok | technologies | `upgrade_manatarms_elite_army_tactics_mon` | Elite Army Tactics | core | stats only; hp read every tick | [recorder.scar:629](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L629) |
| ok | technologies | `upgrade_mangudai_weapon_damage_improved_mon` | Siha Bow Limbs (Improved) | core | stats only, none recorded | - |
| ok | technologies | `upgrade_mangudai_weapon_damage_mon` | Siha Bow Limbs | core | stats only, none recorded | - |
| ok | technologies | `upgrade_melee_armor_iii_mon` | Master Smiths | core | stats only, none recorded | - |
| ok | technologies | `upgrade_melee_damage_iii_mon` | Damascus Steel | core | stats only, none recorded | - |
| ok | technologies | `upgrade_ortoo_all_units_improved_mon` | Yam Network (Improved) | core | stats only, none recorded | - |
| ok | technologies | `upgrade_outpost_stone_mon` | Pax Mongolica | core | stats only; hp read every tick | [recorder.scar:629](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L629) |
| ok | technologies | `upgrade_ram_scaling_improved_mon` | Lightweight Beams (Improved) | core | stats only, none recorded | - |
| ok | technologies | `upgrade_ram_scaling_mon` | Lightweight Beams | core | stats only, none recorded | - |
| ok | technologies | `upgrade_ranged_armor_iii_mon` | Angled Surfaces | core | stats only, none recorded | - |
| ok | technologies | `upgrade_ranged_damage_iii_mon` | Platecutter Point | core | stats only, none recorded | - |
| ok | technologies | `upgrade_ranged_incendiary_mon` | Incendiary Arrows | core | stats only, none recorded | - |
| ok | technologies | `upgrade_scout_forester_improved_mon` | Professional Scouts (Improved) | core | stats only, none recorded | - |
| ok | technologies | `upgrade_scout_forester_mon` | Professional Scouts | core | stats only, none recorded | - |
| ok | technologies | `upgrade_siege_adjustable_crossbar_mon` | Adjustable Crossbars | core | stats only, none recorded | - |
| ok | technologies | `upgrade_siege_chemistry_mon` | Chemistry | core | stats only, none recorded | - |
| ok | technologies | `upgrade_siege_mathematics_improved_mon` | Geometry (Improved) | core | stats only, none recorded | - |
| ok | technologies | `upgrade_siege_mathematics_mon` | Geometry | core | stats only, none recorded | - |
| ok | technologies | `upgrade_siege_roller_trigger_improved_mon` | Roller Shutter Triggers (Improved) | core | stats only, none recorded | - |
| ok | technologies | `upgrade_siege_roller_trigger_mon` | Roller Shutter Triggers | core | stats only, none recorded | - |
| ok | technologies | `upgrade_siege_weapon_speed_improved_mon` | Greased Axles (Improved) | core | stats only, none recorded | - |
| ok | technologies | `upgrade_siege_weapon_speed_mon` | Greased Axles | core | stats only, none recorded | - |
| ok | technologies | `upgrade_siege_works_improved_mon` | Siege Works (Improved) | core | stats only; hp read every tick | [recorder.scar:629](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L629) |
| ok | technologies | `upgrade_siege_works_mon` | Siege Works | core | stats only; hp read every tick | [recorder.scar:629](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L629) |
| ok | technologies | `upgrade_tech_military_academy_improved_mon` | Military Academy (Improved) | core | stats only, none recorded | - |
| ok | technologies | `upgrade_tech_university_biology_improved_mon` | Biology (Improved) | core | stats only; hp read every tick | [recorder.scar:629](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L629) |
| ok | technologies | `upgrade_tech_university_biology_mon` | Biology | core | stats only; hp read every tick | [recorder.scar:629](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L629) |
| ok | technologies | `upgrade_unit_religious_herbal_medicine_4_improved_mon` | Herbal Medicine (Improved) | none_needed | Herbal Medicine (Improved): a technology, not a unit upgrade | [mongol.scar:49](../../../../../gamemod/aoe4ai2/assets/scar/civs/mongol.scar#L49) |
| ok | technologies | `upgrade_unit_religious_piety_4_improved_mon` | Piety (Improved) | none_needed | Piety (Improved): a technology, not a unit upgrade | [mongol.scar:50](../../../../../gamemod/aoe4ai2/assets/scar/civs/mongol.scar#L50) |
| ok | technologies | `upgrade_unit_religious_piety_4_mon` | Piety | none_needed | Piety: a technology, not a unit upgrade | [mongol.scar:51](../../../../../gamemod/aoe4ai2/assets/scar/civs/mongol.scar#L51) |
| ok | technologies | `upgrade_unit_religious_tithe_barn_4_improved_mon` | Tithe Barns (Improved) | none_needed | Tithe Barns (Improved): a technology, not a unit upgrade | [mongol.scar:52](../../../../../gamemod/aoe4ai2/assets/scar/civs/mongol.scar#L52) |
| ok | technologies | `upgrade_unit_religious_tithe_barn_4_mon` | Tithe Barns | none_needed | Tithe Barns: a technology, not a unit upgrade | [mongol.scar:53](../../../../../gamemod/aoe4ai2/assets/scar/civs/mongol.scar#L53) |
| ok | technologies | `upgrade_unit_town_center_wheelbarrow_1_mon` | Wheelbarrow | core | stats only, none recorded | - |
| ok | technologies | `upgrade_unit_wheelbarrow_1_improved_mon` | Wheelbarrow (Improved) | core | stats only, none recorded | - |
| ok | technologies | `upgrade_villager_health_improved_mon` | Textiles (Improved) | core | stats only; hp read every tick | [recorder.scar:629](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L629) |
| ok | technologies | `upgrade_weapon_fire_damage_improved_mon` | Additional Torches (Improved) | core | stats only, none recorded | - |
| ok | technologies | `upgrade_weapon_fire_damage_mon` | Additional Torches | core | stats only, none recorded | - |
| ok | units | `unit_archer_2_mon` | Archer | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_archer_3_mon` | Veteran Archer | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_archer_4_mon` | Elite Archer | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_baidar_cmp_mon` | Baidar | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_batu_khan_cmp_mon` | Batu Khan | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_bombard_4_mon` | Bombard | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_cannon_4_mon` | Cannon | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_crossbowman_3_mon` | Crossbowman | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_crossbowman_4_mon` | Elite Crossbowman | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_culverin_4_mon` | Culverin | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_genghis_khan_cmp_mon` | Genghis Khan | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_great_trebuchet_cmp_mon` | Huihui Pao | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_handcannon_4_mon` | Handcannoneer | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_horsearcher_2_mon` | Mangudai | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_horsearcher_3_mon` | Veteran Mangudai | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_horsearcher_4_mon` | Elite Mangudai | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_horseman_1_mon` | Early Horseman | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_horseman_2_mon` | Horseman | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_horseman_3_mon` | Veteran Horseman | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_horseman_4_mon` | Elite Horseman | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_ismail_cmp_mon` | Ismail | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_kadan_cmp_mon` | Kadan | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_khan_1_mon` | Khan | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_khan_2_mon` | Hardened Khan | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_khan_3_mon` | Veteran Khan | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_khan_4_mon` | Elite Khan | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_khan_hunter_deer_2_mon` | Khan's Hunter | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_khan_hunter_deer_3_mon` | Veteran Khan's Hunter | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_khan_hunter_deer_4_mon` | Elite Khan's Hunter | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_king_1_mon` | King | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_kitbuqa_cmp_mon` | Kitbuqa | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_knight_2_mon` | Keshik | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_knight_3_cmp_mon` | Lancer | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_knight_3_mon` | Veteran Keshik | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_knight_4_mon` | Elite Keshik | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_liu_zheng_cmp_mon` | Liu Zheng | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_manatarms_3_mon` | Man-at-Arms | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_manatarms_4_mon` | Elite Man-at-Arms | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_mangonel_3_mon` | Mangonel | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_militia_cmp_mon` | Militia | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_mongke_khan_cmp_mon` | Mongke Khan | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_monk_3_mon` | Shaman | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_naval_combat_ship_2_mon` | War Junk | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_naval_combat_warship_4_mon` | Baochuan | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_naval_fireship_3_mon` | Explosive Junk | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_naval_fishing_boat_2_mon` | Fishing Boat | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_naval_light_junk_2_mon` | Light Junk | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_naval_scout_2_mon` | Scout Ship | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_naval_trade_ship_3_mon` | Trade Ship | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_naval_transport_ship_2_mon` | Transport Ship | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_orda_khan_cmp_mon` | Orda Khan | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_ram_cru` | Battering Ram | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_ribauldequin_4_mon` | Ribauldequin | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_scout_female_mon` | Scout | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_siege_tower_3_mon` | Siege Tower | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_spearman_1_mon` | Spearman | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_spearman_2_mon` | Hardened Spearman | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_spearman_3_mon` | Veteran Spearman | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_spearman_4_mon` | Elite Spearman | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_springald_3_mon` | Springald | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_subutai_1_cmp_mon` | General Subutai | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_subutai_3_cmp_mon` | General Subutai | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_trade_cart_mon` | Trader | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_trebuchet_4_cw_mon` | Counterweight Trebuchet | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_trebuchet_4_tr_field_construct_mon` | Traction Trebuchet | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_trebuchet_4_tr_mon` | Traction Trebuchet | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_villager_1_mon` | Villager | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |

## State-model keys

| Verdict | Key | Bound by | Read by | Code |
|---|---|---|---|---|
| ok | `khan_active_spawner_mon` | EntityTarget training/mongoltrainingconditions.scar:187 | player_keys | [mongol.scar:28](../../../../../gamemod/aoe4ai2/assets/scar/civs/mongol.scar#L28) |
| ok | `khan_mon` | PlayerTarget training/mongoltrainingconditions.scar:187 | player_keys | [mongol.scar:27](../../../../../gamemod/aoe4ai2/assets/scar/civs/mongol.scar#L27) |
| ok | `silk_road_requirement_tier_1_mon` | Owner.Int | player_keys | [mongol.scar:23](../../../../../gamemod/aoe4ai2/assets/scar/civs/mongol.scar#L23) |
| ok | `silk_road_requirement_tier_2_mon` | Owner.Int | player_keys | [mongol.scar:24](../../../../../gamemod/aoe4ai2/assets/scar/civs/mongol.scar#L24) |
| ok | `silk_road_requirement_tier_3_mon` | Owner.Int | player_keys | [mongol.scar:25](../../../../../gamemod/aoe4ai2/assets/scar/civs/mongol.scar#L25) |
| ok | `silk_road_tier_1_food_bonus_mon` | Owner.Float | player_keys | [mongol.scar:22](../../../../../gamemod/aoe4ai2/assets/scar/civs/mongol.scar#L22) |
