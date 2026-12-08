# Golden Horde (`mongol_ha_gol`)

Written by the [civ audit](../../../scripts/civ-audit.md) from [`golden_horde.scar`](../../../../../gamemod/aoe4ai2/assets/scar/civs/golden_horde.scar) and base data; rerun it rather than editing this page. Slots: [civ_plugins.md](../civ_plugins.md).

## Veterancy

13 upgrades re-read their owner's blueprints: `upgrade_unit_archer_3_mon`, `upgrade_unit_archer_4_mon`, `upgrade_unit_crossbowman_4_mon`, `upgrade_unit_horseman_2_mon`, `upgrade_unit_horseman_3_mon`, `upgrade_unit_horseman_4_mon`, `upgrade_unit_kipchak_4_mon_ha_gol`, `upgrade_unit_knight_3_mon`, `upgrade_unit_knight_4_mon`, `upgrade_unit_manatarms_4_mon`, `upgrade_unit_spearman_2_mon`, `upgrade_unit_spearman_3_mon`, `upgrade_unit_spearman_4_mon`.

## Ledger

Every blueprint base data gives this race and fewer than half the races, and what handles it: UNACCOUNTED 29, core 132, key UNACCOUNTED 6. `core` is the recorder's own rule for the category; the rules and verdicts are in [civ-audit.md](../../../scripts/civ-audit.md).

## Blueprints

| Verdict | Category | Blueprint | Name | Handled by | How | Code |
|---|---|---|---|---|---|---|
| UNACCOUNTED | buildings | `building_landmark_golden_tent_mon_ha_gol` | Golden Tent | - | base data effects: none | - |
| UNACCOUNTED | buildings | `building_wonder_age4_final_wonder_mon_ha_gol` | Monument of the Great Khan | - | base data effects: none | - |
| UNACCOUNTED | technologies | `upgrade_econ_ovoo_stone_rate_3_mon_ha_gol` | Ovoo Offering | - | base data effects: none | - |
| UNACCOUNTED | technologies | `upgrade_econ_ovoo_stone_rate_4_mon_ha_gol` | Ovoo Ceremony | - | base data effects: none | - |
| UNACCOUNTED | technologies | `upgrade_econ_pasture_harvest_rate_2_mon_ha_gol` | Rotation Grazing | - | base data effects: none | - |
| UNACCOUNTED | technologies | `upgrade_econ_pasture_harvest_rate_3_mon_ha_gol` | Over Grazing | - | base data effects: none | - |
| UNACCOUNTED | technologies | `upgrade_econ_resource_gold_harvest_rate_3_mon` | Shaft Mining | - | base data effects: none | - |
| UNACCOUNTED | technologies | `upgrade_econ_resource_wood_fell_rate_1_mon` | Forestry | - | base data effects: unknown | - |
| UNACCOUNTED | technologies | `upgrade_edict_kharash_mon_ha_gol` | Unlock Kharash Edict | - | base data effects: none | - |
| UNACCOUNTED | technologies | `upgrade_edict_stockyard_mon_ha_gol` | Unlock Stockyard Edict | - | base data effects: none | - |
| UNACCOUNTED | technologies | `upgrade_lancer_healing_mon_ha_gol` | Sarai Lancers | - | base data effects: none | - |
| UNACCOUNTED | technologies | `upgrade_military_production_speed_mon_ha_gol` | Increased Supplies | - | base data effects: none | - |
| UNACCOUNTED | technologies | `upgrade_naval_piracy_mon` | Piracy | - | base data effects: unknown | - |
| UNACCOUNTED | technologies | `upgrade_outpost_arrowslits_mon` | Arrowslits | - | base data effects: unknown | - |
| UNACCOUNTED | technologies | `upgrade_outpost_cannon_mon` | Cannon Emplacement | - | base data effects: unknown | - |
| UNACCOUNTED | technologies | `upgrade_outpost_springald_mon` | Springald Emplacement | - | base data effects: unknown | - |
| UNACCOUNTED | technologies | `upgrade_ovoo_tithe_barns_mon_ha_gol` | Ovoo Tithe | - | base data effects: none | - |
| UNACCOUNTED | technologies | `upgrade_ranged_archer_silkstring_mon_ha_gol` | Silk Bowstrings | - | base data effects: none | - |
| UNACCOUNTED | technologies | `upgrade_ranged_leadshot_mon_ha_gol` | Serpentine Powder | - | base data effects: none | - |
| UNACCOUNTED | technologies | `upgrade_reinforcements_archery_range_mon_ha_gol` | Archery Range Reinforcements | - | base data effects: none | - |
| UNACCOUNTED | technologies | `upgrade_reinforcements_barracks_mon_ha_gol` | Barracks Reinforcements | - | base data effects: none | - |
| UNACCOUNTED | technologies | `upgrade_reinforcements_stables_mon_ha_gol` | Stables Reinforcements | - | base data effects: none | - |
| UNACCOUNTED | technologies | `upgrade_tent_castle_1_tribute_mon_ha_gol` | Stone Armies | - | base data effects: none | - |
| UNACCOUNTED | technologies | `upgrade_tent_castle_2_batch_production_mon_ha_gol` | Yam Network Trade | - | base data effects: none | - |
| UNACCOUNTED | technologies | `upgrade_tent_dark_2_cart_mon_ha_gol` | Building Carts | - | base data effects: none | - |
| UNACCOUNTED | technologies | `upgrade_tent_feudal_1_pasture_mon_ha_gol` | Muscovy Yasak | - | base data effects: none | - |
| UNACCOUNTED | technologies | `upgrade_tent_feudal_2_relics_mon_ha_gol` | Relic Ovoos | - | base data effects: none | - |
| UNACCOUNTED | technologies | `upgrade_trader_silkroad_stone_mon` | Stone Commerce | - | base data effects: unknown | - |
| UNACCOUNTED | technologies | `upgrade_transport_breachhead_mon_ha_gol` | Beachhead | - | base data effects: none | - |
| ok | abilities | `age_up_castle_mon_ha_gol` | Advance to the Castle Age (III) | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `age_up_feudal_mon_ha_gol` | Advance to the Feudal Age (II) | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `age_up_imperial_mon_ha_gol` | Advance to the Imperial Age (IV) | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `beachhead_ram_hold_unload` | Unload Garrison | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `breachhead_carrier_mon_ha_gol` | Beachhead | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `call_rus_tributes_mon_ha_gol` | Call Rus Tributes | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `convert_relic_to_ovoo_mon_ha_gol` | Sacrifice Relic for Ovoo | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `disable_breachhead_carrier_mon_ha_gol` | Disable Beachhead | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `golden_horde_rally_mon_ha_gol` | Golden Horde Rally | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `golden_tent_castle_mon_ha_gol` | Age III Upgrades | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `golden_tent_feudal_mon_ha_gol` | Age II Upgrades | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `golden_tent_imperial_mon_ha_gol` | Age IV Upgrades | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `golden_tent_rus_resources_mon_ha_gol` | golden_tent_rus_resources_mon_ha_gol | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `golden_tent_rus_tribute_manager_mon_ha_gol` | golden_tent_rus_tribute_manager_mon_ha_gol | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `golden_tent_trade_network_mon_ha_gol` | Yam Network Trade | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `horseman_rally_mon_ha_gol` | Horseman Ovoo Rally | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `khan_combat_aura_mon_ha_gol` | Khan Warcry | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `khan_debuff_arrow_mon_ha_gol` | Debuff Arrow | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `kharash_armor_aura_mon_ha_gol` | Kharash Bonus Armor | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `market_silk_road_passive_ui_mon` | Silk Road | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `outpost_armor_aura_mon_ha_gol` | Defensive Aura Edict | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `outpost_edict_display_only_mon_ha_gol` | outpost_edict_display_only_mon_ha_gol | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `outpost_glorious_charge_mon_ha_gol` | Glorious Charge | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `scout_falcon_sight_mon` | Scouting Falcon | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `stockyard_gold_edict_mon_ha_gol` | stockyard_gold_edict_mon_ha_gol | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `toggle_khan_edict_1_mon_ha_gol` | Production Speed Edict | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `toggle_khan_edict_2_mon_ha_gol` | Defensive Aura Edict | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `toggle_khan_edict_3_mon_ha_gol` | Speed Aura Edict | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `toggle_khan_edict_4_mon_ha_gol` | Kharash Edict | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `toggle_khan_edict_5_mon_ha_gol` | Stockyard Edict | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `unpack_building_tech_unit_infantry_mon_ha_gol` | Unpack Blacksmith | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `unpack_building_unit_cavalry_mon_ha_gol` | Unpack Stables | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `unpack_building_unit_infantry_mon_ha_gol` | Unpack Barracks | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `unpack_building_unit_naval_mon_ha_gol` | Unpack Dock | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `unpack_building_unit_ranged_mon_ha_gol` | Unpack Archery Range | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `unpack_building_unit_religious_mon_ha_gol` | Unpack Prayer Tent | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `unpack_building_unit_siege_mon_ha_gol` | Unpack Siege Workshop | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `villager_cannot_mine_stone_mon` | villager_cannot_mine_stone_mon | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | buildings | `building_carts_mon_ha_gol` | building_carts_mon_ha_gol | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_defense_palisade_gate_mon_ha_gol` | Palisade Gate | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_defense_palisade_mon_ha_gol` | Palisade | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_econ_market_mon_ha_gol` | Market | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_fortified_outpost_mon_ha_gol` | Fortified Outpost | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_house_mon_ha_gol` | Ger | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_relic_ovoo_mon_ha_gol` | Relic Ovoo | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_resource_pasture_mon_ha_gol` | Stockyard | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_stone_deposit_ovoo_mon_ha_gol` | Ovoo | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_tech_unit_infantry_mon_ha_gol` | Blacksmith | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_town_center_capital_mon_ha_gol` | Capital Town Center | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_town_center_mon_ha_gol` | Town Center | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_unit_cavalry_mon_ha_gol` | Stable | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_unit_infantry_mon_ha_gol` | Barracks | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_unit_naval_mon_ha_gol` | Dock | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_unit_ranged_mon_ha_gol` | Archery Range | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_unit_religious_mon_ha_gol` | Prayer Tent | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_unit_siege_mon_ha_gol` | Siege Workshop | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | technologies | `upgrade_bodyguard_durability_mon_ha_gol` | Padded Armor | core | stats only; hp read every tick | [recorder.scar:629](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L629) |
| ok | technologies | `upgrade_defensive_improvement_mon_ha_gol` | Earthen Core Walls | core | stats only; hp read every tick | [recorder.scar:629](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L629) |
| ok | technologies | `upgrade_econ_resource_gold_harvest_rate_2_mon` | Specialized Pick | core | stats only, none recorded | - |
| ok | technologies | `upgrade_econ_resource_gold_harvest_rate_4_mon` | Cupellation | core | stats only, none recorded | - |
| ok | technologies | `upgrade_econ_resource_wood_harvest_rate_2_mon_ha_gol` | Double Broadax | core | stats only, none recorded | - |
| ok | technologies | `upgrade_econ_resource_wood_harvest_rate_3_mon_ha_gol` | Lumber Preservation | core | stats only, none recorded | - |
| ok | technologies | `upgrade_econ_resource_wood_harvest_rate_4_mon_ha_gol` | Crosscut Saw | core | stats only, none recorded | - |
| ok | technologies | `upgrade_econ_villager_hunting_gear_1_mon` | Survival Techniques | core | stats only, none recorded | - |
| ok | technologies | `upgrade_khan_debuff_arrow_mon_ha_gol` | Khan Debuff Arrow | core | stats only, none recorded | - |
| ok | technologies | `upgrade_kharash_improvement_mon_ha_gol` | Battlefield Salvage | core | stats only; hp read every tick | [recorder.scar:629](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L629) |
| ok | technologies | `upgrade_manatarms_elite_army_tactics_mon_ha_gol` | Elite Army Tactics | core | stats only; hp read every tick | [recorder.scar:629](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L629) |
| ok | technologies | `upgrade_mangudai_triple_shot_mon_ha_gol` | Triple Shot | core | stats only, none recorded | - |
| ok | technologies | `upgrade_outpost_glorious_charge_mon_ha_gol` | Glorious Charge | core | stats only; hp read every tick | [recorder.scar:629](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L629) |
| ok | technologies | `upgrade_ranged_incendiary_mon_ha_gol` | Incendiary Arrows | core | stats only, none recorded | - |
| ok | technologies | `upgrade_scout_forester_mon` | Professional Scouts | core | stats only, none recorded | - |
| ok | technologies | `upgrade_siege_chemistry_mon_ha_gol` | Chemistry | core | stats only, none recorded | - |
| ok | technologies | `upgrade_siege_works_mon_ha_gol` | Siege Works | core | stats only; hp read every tick | [recorder.scar:629](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L629) |
| ok | technologies | `upgrade_tech_university_architecture_4_mon_ha_gol` | Court Architects | core | stats only; hp read every tick | [recorder.scar:629](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L629) |
| ok | technologies | `upgrade_tech_university_biology_mon_ha_gol` | Biology | core | stats only; hp read every tick | [recorder.scar:629](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L629) |
| ok | technologies | `upgrade_tent_dark_1_khan_mon_ha_gol` | Khan and Torguuds | core | stats only; hp read every tick | [recorder.scar:629](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L629) |
| ok | technologies | `upgrade_unit_town_center_wheelbarrow_1_mon` | Wheelbarrow | core | stats only, none recorded | - |
| ok | units | `unit_archer_2_mon_ha_gol` | Archer | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_archer_3_mon_ha_gol` | Veteran Archer | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_archer_4_mon_ha_gol` | Elite Archer | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_bodyguard_2_mon_ha_gol` | Torguud | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_bodyguard_3_mon_ha_gol` | Veteran Torguud | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_bodyguard_4_mon_ha_gol` | Elite Torguud | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_bombard_4_mon_ha_gol` | Bombard | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_crossbowman_3_mon_ha_gol` | Crossbowman | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_crossbowman_4_mon_ha_gol` | Elite Crossbowman | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_handcannon_4_mon_ha_gol` | Handcannoneer | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_horsearcher_2_mon_ha_gol` | Mangudai | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_horsearcher_3_mon_ha_gol` | Veteran Mangudai | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_horsearcher_4_mon_ha_gol` | Elite Mangudai | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_horsearcher_rally_mon_ha_gol` | (translation not found) (undefined) | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_horseman_2_mon_ha_gol` | Horseman | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_horseman_3_mon_ha_gol` | Veteran Horseman | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_horseman_4_mon_ha_gol` | Elite Horseman | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_horseman_rally_mon_ha_gol` | Early Horseman | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_khan_2_mon_ha_gol` | Batu Khan | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_khan_3_mon_ha_gol` | Batu Khan | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_khan_4_mon_ha_gol` | Batu Khan | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_king_1_mon_ha_gol` | King | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_manatarms_3_mon_ha_gol` | Man-at-Arms | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_manatarms_4_mon_ha_gol` | Elite Man-at-Arms | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_manatarms_rally_mon_ha_gol` | Man-at-Arms | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_mangonel_3_mon_ha_gol` | Mangonel | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_monk_3_mon_ha_gol` | Shaman | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_naval_combat_ship_2_mon_ha_gol` | War Junk | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_naval_combat_warship_4_mon_ha_gol` | Baochuan | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_naval_fireship_3_mon_ha_gol` | Explosive Junk | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_naval_fishing_boat_2_mon_ha_gol` | Fishing Boat | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_naval_light_junk_2_mon_ha_gol` | Light Junk | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_naval_scout_2_mon_ha_gol` | Scout Ship | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_naval_trade_ship_3_mon_ha_gol` | Trade Ship | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_naval_transport_ship_2_mon_ha_gol` | Transport Ship | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_rus_tribute_3_mon_ha_gol` | Rus Tribute | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_rus_tribute_4_mon_ha_gol` | Rus Tribute | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_scout_1_stables_mon_ha_gol` | Scout | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_siege_tower_3_mon_ha_gol` | Siege Tower | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_spearman_1_mon_ha_gol` | Spearman | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_spearman_2_mon_ha_gol` | Hardened Spearman | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_spearman_3_mon_ha_gol` | Veteran Spearman | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_spearman_4_mon_ha_gol` | Elite Spearman | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_springald_3_mon_ha_gol` | Springald | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_stone_horsearcher_3_mon_ha_gol` | Kipchak Archer | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_stone_horsearcher_4_mon_ha_gol` | Elite Kipchak Archer | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_stone_kharash_2_mon_ha_gol` | Kharash | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_stone_knight_2_mon_ha_gol` | Keshik | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_stone_knight_3_mon_ha_gol` | Veteran Keshik | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_stone_knight_4_mon_ha_gol` | Elite Keshik | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_stone_trebuchet_4_tr_mon_ha_gol` | Traction Trebuchet | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_trade_cart_mon_ha_gol` | Trader | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_trebuchet_4_tr_field_construct_mon_ha_gol` | Traction Trebuchet | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_villager_1_mon_ha_gol` | Villager | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_workshop_ram_breach_3_mon_ha_gol` | Battering Ram | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |

## State-model keys

| Verdict | Key | Bound by | Read by | Code |
|---|---|---|---|---|
| UNACCOUNTED | `khan_active_spawner_mon` | EntityTarget training/mongoltrainingconditions.scar:187 | - | - |
| UNACCOUNTED | `khan_mon` | PlayerTarget training/mongoltrainingconditions.scar:187 | - | - |
| UNACCOUNTED | `silk_road_requirement_tier_1_mon` | Owner.Int | - | - |
| UNACCOUNTED | `silk_road_requirement_tier_2_mon` | Owner.Int | - | - |
| UNACCOUNTED | `silk_road_requirement_tier_3_mon` | Owner.Int | - | - |
| UNACCOUNTED | `silk_road_tier_1_food_bonus_mon` | Owner.Float | - | - |
