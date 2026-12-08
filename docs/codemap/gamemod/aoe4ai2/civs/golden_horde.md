# Golden Horde (`mongol_ha_gol`)

Written by the [civ audit](../../../scripts/civ-audit.md) from [`golden_horde.scar`](../../../../../gamemod/aoe4ai2/assets/scar/civs/golden_horde.scar) and base data; rerun it rather than editing this page. Slots: [civ_plugins.md](../civ_plugins.md).

Every blueprint base data gives this race and fewer than half the races, and every state-model key of it, mapped to what handles it in the mod: UNACCOUNTED 35, core 132, veterancy 13. `core` is the recorder's own rule for the category; the rules are in [civ-audit.md](../../../scripts/civ-audit.md).

| Blueprint or key | Category | Name | Handled by | How | Code |
|---|---|---|---|---|---|
| `building_landmark_golden_tent_mon_ha_gol` | buildings | Golden Tent | UNACCOUNTED | base data effects: none | - |
| `building_wonder_age4_final_wonder_mon_ha_gol` | buildings | Monument of the Great Khan | UNACCOUNTED | base data effects: none | - |
| `khan_active_spawner_mon` | state-model key | EntityTarget training/mongoltrainingconditions.scar:187 | UNACCOUNTED | - | - |
| `khan_mon` | state-model key | PlayerTarget training/mongoltrainingconditions.scar:187 | UNACCOUNTED | - | - |
| `silk_road_requirement_tier_1_mon` | state-model key | Owner.Int | UNACCOUNTED | - | - |
| `silk_road_requirement_tier_2_mon` | state-model key | Owner.Int | UNACCOUNTED | - | - |
| `silk_road_requirement_tier_3_mon` | state-model key | Owner.Int | UNACCOUNTED | - | - |
| `silk_road_tier_1_food_bonus_mon` | state-model key | Owner.Float | UNACCOUNTED | - | - |
| `upgrade_econ_ovoo_stone_rate_3_mon_ha_gol` | technologies | Ovoo Offering | UNACCOUNTED | base data effects: none | - |
| `upgrade_econ_ovoo_stone_rate_4_mon_ha_gol` | technologies | Ovoo Ceremony | UNACCOUNTED | base data effects: none | - |
| `upgrade_econ_pasture_harvest_rate_2_mon_ha_gol` | technologies | Rotation Grazing | UNACCOUNTED | base data effects: none | - |
| `upgrade_econ_pasture_harvest_rate_3_mon_ha_gol` | technologies | Over Grazing | UNACCOUNTED | base data effects: none | - |
| `upgrade_econ_resource_gold_harvest_rate_3_mon` | technologies | Shaft Mining | UNACCOUNTED | base data effects: none | - |
| `upgrade_econ_resource_wood_fell_rate_1_mon` | technologies | Forestry | UNACCOUNTED | base data effects: unknown | - |
| `upgrade_edict_kharash_mon_ha_gol` | technologies | Unlock Kharash Edict | UNACCOUNTED | base data effects: none | - |
| `upgrade_edict_stockyard_mon_ha_gol` | technologies | Unlock Stockyard Edict | UNACCOUNTED | base data effects: none | - |
| `upgrade_lancer_healing_mon_ha_gol` | technologies | Sarai Lancers | UNACCOUNTED | base data effects: none | - |
| `upgrade_military_production_speed_mon_ha_gol` | technologies | Increased Supplies | UNACCOUNTED | base data effects: none | - |
| `upgrade_naval_piracy_mon` | technologies | Piracy | UNACCOUNTED | base data effects: unknown | - |
| `upgrade_outpost_arrowslits_mon` | technologies | Arrowslits | UNACCOUNTED | base data effects: unknown | - |
| `upgrade_outpost_cannon_mon` | technologies | Cannon Emplacement | UNACCOUNTED | base data effects: unknown | - |
| `upgrade_outpost_springald_mon` | technologies | Springald Emplacement | UNACCOUNTED | base data effects: unknown | - |
| `upgrade_ovoo_tithe_barns_mon_ha_gol` | technologies | Ovoo Tithe | UNACCOUNTED | base data effects: none | - |
| `upgrade_ranged_archer_silkstring_mon_ha_gol` | technologies | Silk Bowstrings | UNACCOUNTED | base data effects: none | - |
| `upgrade_ranged_leadshot_mon_ha_gol` | technologies | Serpentine Powder | UNACCOUNTED | base data effects: none | - |
| `upgrade_reinforcements_archery_range_mon_ha_gol` | technologies | Archery Range Reinforcements | UNACCOUNTED | base data effects: none | - |
| `upgrade_reinforcements_barracks_mon_ha_gol` | technologies | Barracks Reinforcements | UNACCOUNTED | base data effects: none | - |
| `upgrade_reinforcements_stables_mon_ha_gol` | technologies | Stables Reinforcements | UNACCOUNTED | base data effects: none | - |
| `upgrade_tent_castle_1_tribute_mon_ha_gol` | technologies | Stone Armies | UNACCOUNTED | base data effects: none | - |
| `upgrade_tent_castle_2_batch_production_mon_ha_gol` | technologies | Yam Network Trade | UNACCOUNTED | base data effects: none | - |
| `upgrade_tent_dark_2_cart_mon_ha_gol` | technologies | Building Carts | UNACCOUNTED | base data effects: none | - |
| `upgrade_tent_feudal_1_pasture_mon_ha_gol` | technologies | Muscovy Yasak | UNACCOUNTED | base data effects: none | - |
| `upgrade_tent_feudal_2_relics_mon_ha_gol` | technologies | Relic Ovoos | UNACCOUNTED | base data effects: none | - |
| `upgrade_trader_silkroad_stone_mon` | technologies | Stone Commerce | UNACCOUNTED | base data effects: unknown | - |
| `upgrade_transport_breachhead_mon_ha_gol` | technologies | Beachhead | UNACCOUNTED | base data effects: none | - |
| `age_up_castle_mon_ha_gol` | abilities | Advance to the Castle Age (III) | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| `age_up_feudal_mon_ha_gol` | abilities | Advance to the Feudal Age (II) | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| `age_up_imperial_mon_ha_gol` | abilities | Advance to the Imperial Age (IV) | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| `beachhead_ram_hold_unload` | abilities | Unload Garrison | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| `breachhead_carrier_mon_ha_gol` | abilities | Beachhead | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| `call_rus_tributes_mon_ha_gol` | abilities | Call Rus Tributes | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| `convert_relic_to_ovoo_mon_ha_gol` | abilities | Sacrifice Relic for Ovoo | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| `disable_breachhead_carrier_mon_ha_gol` | abilities | Disable Beachhead | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| `golden_horde_rally_mon_ha_gol` | abilities | Golden Horde Rally | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| `golden_tent_castle_mon_ha_gol` | abilities | Age III Upgrades | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| `golden_tent_feudal_mon_ha_gol` | abilities | Age II Upgrades | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| `golden_tent_imperial_mon_ha_gol` | abilities | Age IV Upgrades | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| `golden_tent_rus_resources_mon_ha_gol` | abilities | golden_tent_rus_resources_mon_ha_gol | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| `golden_tent_rus_tribute_manager_mon_ha_gol` | abilities | golden_tent_rus_tribute_manager_mon_ha_gol | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| `golden_tent_trade_network_mon_ha_gol` | abilities | Yam Network Trade | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| `horseman_rally_mon_ha_gol` | abilities | Horseman Ovoo Rally | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| `khan_combat_aura_mon_ha_gol` | abilities | Khan Warcry | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| `khan_debuff_arrow_mon_ha_gol` | abilities | Debuff Arrow | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| `kharash_armor_aura_mon_ha_gol` | abilities | Kharash Bonus Armor | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| `market_silk_road_passive_ui_mon` | abilities | Silk Road | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| `outpost_armor_aura_mon_ha_gol` | abilities | Defensive Aura Edict | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| `outpost_edict_display_only_mon_ha_gol` | abilities | outpost_edict_display_only_mon_ha_gol | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| `outpost_glorious_charge_mon_ha_gol` | abilities | Glorious Charge | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| `scout_falcon_sight_mon` | abilities | Scouting Falcon | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| `stockyard_gold_edict_mon_ha_gol` | abilities | stockyard_gold_edict_mon_ha_gol | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| `toggle_khan_edict_1_mon_ha_gol` | abilities | Production Speed Edict | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| `toggle_khan_edict_2_mon_ha_gol` | abilities | Defensive Aura Edict | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| `toggle_khan_edict_3_mon_ha_gol` | abilities | Speed Aura Edict | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| `toggle_khan_edict_4_mon_ha_gol` | abilities | Kharash Edict | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| `toggle_khan_edict_5_mon_ha_gol` | abilities | Stockyard Edict | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| `unpack_building_tech_unit_infantry_mon_ha_gol` | abilities | Unpack Blacksmith | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| `unpack_building_unit_cavalry_mon_ha_gol` | abilities | Unpack Stables | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| `unpack_building_unit_infantry_mon_ha_gol` | abilities | Unpack Barracks | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| `unpack_building_unit_naval_mon_ha_gol` | abilities | Unpack Dock | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| `unpack_building_unit_ranged_mon_ha_gol` | abilities | Unpack Archery Range | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| `unpack_building_unit_religious_mon_ha_gol` | abilities | Unpack Prayer Tent | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| `unpack_building_unit_siege_mon_ha_gol` | abilities | Unpack Siege Workshop | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| `villager_cannot_mine_stone_mon` | abilities | villager_cannot_mine_stone_mon | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| `building_carts_mon_ha_gol` | buildings | building_carts_mon_ha_gol | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_defense_palisade_gate_mon_ha_gol` | buildings | Palisade Gate | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_defense_palisade_mon_ha_gol` | buildings | Palisade | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_econ_market_mon_ha_gol` | buildings | Market | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_fortified_outpost_mon_ha_gol` | buildings | Fortified Outpost | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_house_mon_ha_gol` | buildings | Ger | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_relic_ovoo_mon_ha_gol` | buildings | Relic Ovoo | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_resource_pasture_mon_ha_gol` | buildings | Stockyard | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_stone_deposit_ovoo_mon_ha_gol` | buildings | Ovoo | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_tech_unit_infantry_mon_ha_gol` | buildings | Blacksmith | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_town_center_capital_mon_ha_gol` | buildings | Capital Town Center | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_town_center_mon_ha_gol` | buildings | Town Center | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_unit_cavalry_mon_ha_gol` | buildings | Stable | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_unit_infantry_mon_ha_gol` | buildings | Barracks | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_unit_naval_mon_ha_gol` | buildings | Dock | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_unit_ranged_mon_ha_gol` | buildings | Archery Range | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_unit_religious_mon_ha_gol` | buildings | Prayer Tent | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_unit_siege_mon_ha_gol` | buildings | Siege Workshop | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `upgrade_bodyguard_durability_mon_ha_gol` | technologies | Padded Armor | core | stats only; hp read every tick | [recorder.scar:629](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L629) |
| `upgrade_defensive_improvement_mon_ha_gol` | technologies | Earthen Core Walls | core | stats only; hp read every tick | [recorder.scar:629](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L629) |
| `upgrade_econ_resource_gold_harvest_rate_2_mon` | technologies | Specialized Pick | core | stats only, none recorded | - |
| `upgrade_econ_resource_gold_harvest_rate_4_mon` | technologies | Cupellation | core | stats only, none recorded | - |
| `upgrade_econ_resource_wood_harvest_rate_2_mon_ha_gol` | technologies | Double Broadax | core | stats only, none recorded | - |
| `upgrade_econ_resource_wood_harvest_rate_3_mon_ha_gol` | technologies | Lumber Preservation | core | stats only, none recorded | - |
| `upgrade_econ_resource_wood_harvest_rate_4_mon_ha_gol` | technologies | Crosscut Saw | core | stats only, none recorded | - |
| `upgrade_econ_villager_hunting_gear_1_mon` | technologies | Survival Techniques | core | stats only, none recorded | - |
| `upgrade_khan_debuff_arrow_mon_ha_gol` | technologies | Khan Debuff Arrow | core | stats only, none recorded | - |
| `upgrade_kharash_improvement_mon_ha_gol` | technologies | Battlefield Salvage | core | stats only; hp read every tick | [recorder.scar:629](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L629) |
| `upgrade_manatarms_elite_army_tactics_mon_ha_gol` | technologies | Elite Army Tactics | core | stats only; hp read every tick | [recorder.scar:629](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L629) |
| `upgrade_mangudai_triple_shot_mon_ha_gol` | technologies | Triple Shot | core | stats only, none recorded | - |
| `upgrade_outpost_glorious_charge_mon_ha_gol` | technologies | Glorious Charge | core | stats only; hp read every tick | [recorder.scar:629](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L629) |
| `upgrade_ranged_incendiary_mon_ha_gol` | technologies | Incendiary Arrows | core | stats only, none recorded | - |
| `upgrade_scout_forester_mon` | technologies | Professional Scouts | core | stats only, none recorded | - |
| `upgrade_siege_chemistry_mon_ha_gol` | technologies | Chemistry | core | stats only, none recorded | - |
| `upgrade_siege_works_mon_ha_gol` | technologies | Siege Works | core | stats only; hp read every tick | [recorder.scar:629](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L629) |
| `upgrade_tech_university_architecture_4_mon_ha_gol` | technologies | Court Architects | core | stats only; hp read every tick | [recorder.scar:629](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L629) |
| `upgrade_tech_university_biology_mon_ha_gol` | technologies | Biology | core | stats only; hp read every tick | [recorder.scar:629](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L629) |
| `upgrade_tent_dark_1_khan_mon_ha_gol` | technologies | Khan and Torguuds | core | stats only; hp read every tick | [recorder.scar:629](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L629) |
| `upgrade_unit_town_center_wheelbarrow_1_mon` | technologies | Wheelbarrow | core | stats only, none recorded | - |
| `unit_archer_2_mon_ha_gol` | units | Archer | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_archer_3_mon_ha_gol` | units | Veteran Archer | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_archer_4_mon_ha_gol` | units | Elite Archer | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_bodyguard_2_mon_ha_gol` | units | Torguud | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_bodyguard_3_mon_ha_gol` | units | Veteran Torguud | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_bodyguard_4_mon_ha_gol` | units | Elite Torguud | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_bombard_4_mon_ha_gol` | units | Bombard | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_crossbowman_3_mon_ha_gol` | units | Crossbowman | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_crossbowman_4_mon_ha_gol` | units | Elite Crossbowman | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_handcannon_4_mon_ha_gol` | units | Handcannoneer | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_horsearcher_2_mon_ha_gol` | units | Mangudai | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_horsearcher_3_mon_ha_gol` | units | Veteran Mangudai | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_horsearcher_4_mon_ha_gol` | units | Elite Mangudai | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_horsearcher_rally_mon_ha_gol` | units | (translation not found) (undefined) | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_horseman_2_mon_ha_gol` | units | Horseman | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_horseman_3_mon_ha_gol` | units | Veteran Horseman | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_horseman_4_mon_ha_gol` | units | Elite Horseman | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_horseman_rally_mon_ha_gol` | units | Early Horseman | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_khan_2_mon_ha_gol` | units | Batu Khan | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_khan_3_mon_ha_gol` | units | Batu Khan | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_khan_4_mon_ha_gol` | units | Batu Khan | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_king_1_mon_ha_gol` | units | King | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_manatarms_3_mon_ha_gol` | units | Man-at-Arms | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_manatarms_4_mon_ha_gol` | units | Elite Man-at-Arms | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_manatarms_rally_mon_ha_gol` | units | Man-at-Arms | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_mangonel_3_mon_ha_gol` | units | Mangonel | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_monk_3_mon_ha_gol` | units | Shaman | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_naval_combat_ship_2_mon_ha_gol` | units | War Junk | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_naval_combat_warship_4_mon_ha_gol` | units | Baochuan | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_naval_fireship_3_mon_ha_gol` | units | Explosive Junk | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_naval_fishing_boat_2_mon_ha_gol` | units | Fishing Boat | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_naval_light_junk_2_mon_ha_gol` | units | Light Junk | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_naval_scout_2_mon_ha_gol` | units | Scout Ship | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_naval_trade_ship_3_mon_ha_gol` | units | Trade Ship | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_naval_transport_ship_2_mon_ha_gol` | units | Transport Ship | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_rus_tribute_3_mon_ha_gol` | units | Rus Tribute | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_rus_tribute_4_mon_ha_gol` | units | Rus Tribute | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_scout_1_stables_mon_ha_gol` | units | Scout | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_siege_tower_3_mon_ha_gol` | units | Siege Tower | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_spearman_1_mon_ha_gol` | units | Spearman | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_spearman_2_mon_ha_gol` | units | Hardened Spearman | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_spearman_3_mon_ha_gol` | units | Veteran Spearman | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_spearman_4_mon_ha_gol` | units | Elite Spearman | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_springald_3_mon_ha_gol` | units | Springald | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_stone_horsearcher_3_mon_ha_gol` | units | Kipchak Archer | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_stone_horsearcher_4_mon_ha_gol` | units | Elite Kipchak Archer | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_stone_kharash_2_mon_ha_gol` | units | Kharash | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_stone_knight_2_mon_ha_gol` | units | Keshik | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_stone_knight_3_mon_ha_gol` | units | Veteran Keshik | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_stone_knight_4_mon_ha_gol` | units | Elite Keshik | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_stone_trebuchet_4_tr_mon_ha_gol` | units | Traction Trebuchet | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_trade_cart_mon_ha_gol` | units | Trader | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_trebuchet_4_tr_field_construct_mon_ha_gol` | units | Traction Trebuchet | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_villager_1_mon_ha_gol` | units | Villager | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_workshop_ram_breach_3_mon_ha_gol` | units | Battering Ram | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `upgrade_unit_archer_3_mon` | upgrades |  | veterancy | re-reads its owner's blueprints | [golden_horde.scar:23](../../../../../gamemod/aoe4ai2/assets/scar/civs/golden_horde.scar#L23) |
| `upgrade_unit_archer_4_mon` | upgrades |  | veterancy | re-reads its owner's blueprints | [golden_horde.scar:24](../../../../../gamemod/aoe4ai2/assets/scar/civs/golden_horde.scar#L24) |
| `upgrade_unit_crossbowman_4_mon` | upgrades |  | veterancy | re-reads its owner's blueprints | [golden_horde.scar:25](../../../../../gamemod/aoe4ai2/assets/scar/civs/golden_horde.scar#L25) |
| `upgrade_unit_horseman_2_mon` | upgrades |  | veterancy | re-reads its owner's blueprints | [golden_horde.scar:26](../../../../../gamemod/aoe4ai2/assets/scar/civs/golden_horde.scar#L26) |
| `upgrade_unit_horseman_3_mon` | upgrades |  | veterancy | re-reads its owner's blueprints | [golden_horde.scar:27](../../../../../gamemod/aoe4ai2/assets/scar/civs/golden_horde.scar#L27) |
| `upgrade_unit_horseman_4_mon` | upgrades |  | veterancy | re-reads its owner's blueprints | [golden_horde.scar:28](../../../../../gamemod/aoe4ai2/assets/scar/civs/golden_horde.scar#L28) |
| `upgrade_unit_kipchak_4_mon_ha_gol` | upgrades |  | veterancy | re-reads its owner's blueprints | [golden_horde.scar:29](../../../../../gamemod/aoe4ai2/assets/scar/civs/golden_horde.scar#L29) |
| `upgrade_unit_knight_3_mon` | upgrades |  | veterancy | re-reads its owner's blueprints | [golden_horde.scar:30](../../../../../gamemod/aoe4ai2/assets/scar/civs/golden_horde.scar#L30) |
| `upgrade_unit_knight_4_mon` | upgrades |  | veterancy | re-reads its owner's blueprints | [golden_horde.scar:31](../../../../../gamemod/aoe4ai2/assets/scar/civs/golden_horde.scar#L31) |
| `upgrade_unit_manatarms_4_mon` | upgrades |  | veterancy | re-reads its owner's blueprints | [golden_horde.scar:32](../../../../../gamemod/aoe4ai2/assets/scar/civs/golden_horde.scar#L32) |
| `upgrade_unit_spearman_2_mon` | upgrades |  | veterancy | re-reads its owner's blueprints | [golden_horde.scar:33](../../../../../gamemod/aoe4ai2/assets/scar/civs/golden_horde.scar#L33) |
| `upgrade_unit_spearman_3_mon` | upgrades |  | veterancy | re-reads its owner's blueprints | [golden_horde.scar:34](../../../../../gamemod/aoe4ai2/assets/scar/civs/golden_horde.scar#L34) |
| `upgrade_unit_spearman_4_mon` | upgrades |  | veterancy | re-reads its owner's blueprints | [golden_horde.scar:35](../../../../../gamemod/aoe4ai2/assets/scar/civs/golden_horde.scar#L35) |
