# Golden Horde (`mongol_ha_gol`)

Written by the [civ audit](../../../scripts/civ-audit.md) from [`golden_horde.scar`](../../../../../gamemod/aoe4ai2/assets/scar/civs/golden_horde.scar) and base data; rerun it rather than editing this page. Slots: [civ_plugins.md](../civ_plugins.md).

Every blueprint base data gives this race and fewer than half the races, under the code that handles it: Unaccounted 29, Veterancy 13, Core: units 55, Core: buildings 18, Core: abilities 38, Core: stat technologies 21.

## Unaccounted

Nothing in the mod claims these: a plugin slot, a mechanic or a core rule must. Details are base data's effects.

| Blueprint | Category | Name | Base data effects |
|---|---|---|---|
| `building_landmark_golden_tent_mon_ha_gol` | buildings | Golden Tent | none |
| `building_wonder_age4_final_wonder_mon_ha_gol` | buildings | Monument of the Great Khan | none |
| `upgrade_econ_ovoo_stone_rate_3_mon_ha_gol` | technologies | Ovoo Offering | none |
| `upgrade_econ_ovoo_stone_rate_4_mon_ha_gol` | technologies | Ovoo Ceremony | none |
| `upgrade_econ_pasture_harvest_rate_2_mon_ha_gol` | technologies | Rotation Grazing | none |
| `upgrade_econ_pasture_harvest_rate_3_mon_ha_gol` | technologies | Over Grazing | none |
| `upgrade_econ_resource_gold_harvest_rate_3_mon` | technologies | Shaft Mining | none |
| `upgrade_econ_resource_wood_fell_rate_1_mon` | technologies | Forestry | unknown |
| `upgrade_edict_kharash_mon_ha_gol` | technologies | Unlock Kharash Edict | none |
| `upgrade_edict_stockyard_mon_ha_gol` | technologies | Unlock Stockyard Edict | none |
| `upgrade_lancer_healing_mon_ha_gol` | technologies | Sarai Lancers | none |
| `upgrade_military_production_speed_mon_ha_gol` | technologies | Increased Supplies | none |
| `upgrade_naval_piracy_mon` | technologies | Piracy | unknown |
| `upgrade_outpost_arrowslits_mon` | technologies | Arrowslits | unknown |
| `upgrade_outpost_cannon_mon` | technologies | Cannon Emplacement | unknown |
| `upgrade_outpost_springald_mon` | technologies | Springald Emplacement | unknown |
| `upgrade_ovoo_tithe_barns_mon_ha_gol` | technologies | Ovoo Tithe | none |
| `upgrade_ranged_archer_silkstring_mon_ha_gol` | technologies | Silk Bowstrings | none |
| `upgrade_ranged_leadshot_mon_ha_gol` | technologies | Serpentine Powder | none |
| `upgrade_reinforcements_archery_range_mon_ha_gol` | technologies | Archery Range Reinforcements | none |
| `upgrade_reinforcements_barracks_mon_ha_gol` | technologies | Barracks Reinforcements | none |
| `upgrade_reinforcements_stables_mon_ha_gol` | technologies | Stables Reinforcements | none |
| `upgrade_tent_castle_1_tribute_mon_ha_gol` | technologies | Stone Armies | none |
| `upgrade_tent_castle_2_batch_production_mon_ha_gol` | technologies | Yam Network Trade | none |
| `upgrade_tent_dark_2_cart_mon_ha_gol` | technologies | Building Carts | none |
| `upgrade_tent_feudal_1_pasture_mon_ha_gol` | technologies | Muscovy Yasak | none |
| `upgrade_tent_feudal_2_relics_mon_ha_gol` | technologies | Relic Ovoos | none |
| `upgrade_trader_silkroad_stone_mon` | technologies | Stone Commerce | unknown |
| `upgrade_transport_breachhead_mon_ha_gol` | technologies | Beachhead | none |

## Veterancy

Every `veterancy` entry becomes an `on_upgrade` hook (`load_plugins`) that re-reads every blueprint of the upgrade's owner for a few ticks. Code: [recorder.scar:1244](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1244), [recorder.scar:1263](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1263).

| Blueprint | Category | Name | Entry |
|---|---|---|---|
| `upgrade_unit_archer_3_mon` | upgrades | Upgrade to Veteran | [golden_horde.scar:23](../../../../../gamemod/aoe4ai2/assets/scar/civs/golden_horde.scar#L23) |
| `upgrade_unit_archer_4_mon` | upgrades | Upgrade to Elite | [golden_horde.scar:24](../../../../../gamemod/aoe4ai2/assets/scar/civs/golden_horde.scar#L24) |
| `upgrade_unit_crossbowman_4_mon` | upgrades | Upgrade to Elite | [golden_horde.scar:25](../../../../../gamemod/aoe4ai2/assets/scar/civs/golden_horde.scar#L25) |
| `upgrade_unit_horseman_2_mon` | upgrades | Upgrade to Horseman | [golden_horde.scar:26](../../../../../gamemod/aoe4ai2/assets/scar/civs/golden_horde.scar#L26) |
| `upgrade_unit_horseman_3_mon` | upgrades | Upgrade to Veteran | [golden_horde.scar:27](../../../../../gamemod/aoe4ai2/assets/scar/civs/golden_horde.scar#L27) |
| `upgrade_unit_horseman_4_mon` | upgrades | Upgrade to Elite | [golden_horde.scar:28](../../../../../gamemod/aoe4ai2/assets/scar/civs/golden_horde.scar#L28) |
| `upgrade_unit_kipchak_4_mon_ha_gol` | upgrades | Upgrade to Elite | [golden_horde.scar:29](../../../../../gamemod/aoe4ai2/assets/scar/civs/golden_horde.scar#L29) |
| `upgrade_unit_knight_3_mon` | upgrades | Upgrade to Veteran | [golden_horde.scar:30](../../../../../gamemod/aoe4ai2/assets/scar/civs/golden_horde.scar#L30) |
| `upgrade_unit_knight_4_mon` | upgrades | Upgrade to Elite | [golden_horde.scar:31](../../../../../gamemod/aoe4ai2/assets/scar/civs/golden_horde.scar#L31) |
| `upgrade_unit_manatarms_4_mon` | upgrades | Upgrade to Elite | [golden_horde.scar:32](../../../../../gamemod/aoe4ai2/assets/scar/civs/golden_horde.scar#L32) |
| `upgrade_unit_spearman_2_mon` | upgrades | Upgrade to Hardened | [golden_horde.scar:33](../../../../../gamemod/aoe4ai2/assets/scar/civs/golden_horde.scar#L33) |
| `upgrade_unit_spearman_3_mon` | upgrades | Upgrade to Veteran | [golden_horde.scar:34](../../../../../gamemod/aoe4ai2/assets/scar/civs/golden_horde.scar#L34) |
| `upgrade_unit_spearman_4_mon` | upgrades | Upgrade to Elite | [golden_horde.scar:35](../../../../../gamemod/aoe4ai2/assets/scar/civs/golden_horde.scar#L35) |

## Core: units

Every player's squads are read in full every tick. Code: [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889).

| Blueprint | Category | Name |
|---|---|---|
| `unit_archer_2_mon_ha_gol` | units | Archer |
| `unit_archer_3_mon_ha_gol` | units | Veteran Archer |
| `unit_archer_4_mon_ha_gol` | units | Elite Archer |
| `unit_bodyguard_2_mon_ha_gol` | units | Torguud |
| `unit_bodyguard_3_mon_ha_gol` | units | Veteran Torguud |
| `unit_bodyguard_4_mon_ha_gol` | units | Elite Torguud |
| `unit_bombard_4_mon_ha_gol` | units | Bombard |
| `unit_crossbowman_3_mon_ha_gol` | units | Crossbowman |
| `unit_crossbowman_4_mon_ha_gol` | units | Elite Crossbowman |
| `unit_handcannon_4_mon_ha_gol` | units | Handcannoneer |
| `unit_horsearcher_2_mon_ha_gol` | units | Mangudai |
| `unit_horsearcher_3_mon_ha_gol` | units | Veteran Mangudai |
| `unit_horsearcher_4_mon_ha_gol` | units | Elite Mangudai |
| `unit_horsearcher_rally_mon_ha_gol` | units | (translation not found) (undefined) |
| `unit_horseman_2_mon_ha_gol` | units | Horseman |
| `unit_horseman_3_mon_ha_gol` | units | Veteran Horseman |
| `unit_horseman_4_mon_ha_gol` | units | Elite Horseman |
| `unit_horseman_rally_mon_ha_gol` | units | Early Horseman |
| `unit_khan_2_mon_ha_gol` | units | Batu Khan |
| `unit_khan_3_mon_ha_gol` | units | Batu Khan |
| `unit_khan_4_mon_ha_gol` | units | Batu Khan |
| `unit_king_1_mon_ha_gol` | units | King |
| `unit_manatarms_3_mon_ha_gol` | units | Man-at-Arms |
| `unit_manatarms_4_mon_ha_gol` | units | Elite Man-at-Arms |
| `unit_manatarms_rally_mon_ha_gol` | units | Man-at-Arms |
| `unit_mangonel_3_mon_ha_gol` | units | Mangonel |
| `unit_monk_3_mon_ha_gol` | units | Shaman |
| `unit_naval_combat_ship_2_mon_ha_gol` | units | War Junk |
| `unit_naval_combat_warship_4_mon_ha_gol` | units | Baochuan |
| `unit_naval_fireship_3_mon_ha_gol` | units | Explosive Junk |
| `unit_naval_fishing_boat_2_mon_ha_gol` | units | Fishing Boat |
| `unit_naval_light_junk_2_mon_ha_gol` | units | Light Junk |
| `unit_naval_scout_2_mon_ha_gol` | units | Scout Ship |
| `unit_naval_trade_ship_3_mon_ha_gol` | units | Trade Ship |
| `unit_naval_transport_ship_2_mon_ha_gol` | units | Transport Ship |
| `unit_rus_tribute_3_mon_ha_gol` | units | Rus Tribute |
| `unit_rus_tribute_4_mon_ha_gol` | units | Rus Tribute |
| `unit_scout_1_stables_mon_ha_gol` | units | Scout |
| `unit_siege_tower_3_mon_ha_gol` | units | Siege Tower |
| `unit_spearman_1_mon_ha_gol` | units | Spearman |
| `unit_spearman_2_mon_ha_gol` | units | Hardened Spearman |
| `unit_spearman_3_mon_ha_gol` | units | Veteran Spearman |
| `unit_spearman_4_mon_ha_gol` | units | Elite Spearman |
| `unit_springald_3_mon_ha_gol` | units | Springald |
| `unit_stone_horsearcher_3_mon_ha_gol` | units | Kipchak Archer |
| `unit_stone_horsearcher_4_mon_ha_gol` | units | Elite Kipchak Archer |
| `unit_stone_kharash_2_mon_ha_gol` | units | Kharash |
| `unit_stone_knight_2_mon_ha_gol` | units | Keshik |
| `unit_stone_knight_3_mon_ha_gol` | units | Veteran Keshik |
| `unit_stone_knight_4_mon_ha_gol` | units | Elite Keshik |
| `unit_stone_trebuchet_4_tr_mon_ha_gol` | units | Traction Trebuchet |
| `unit_trade_cart_mon_ha_gol` | units | Trader |
| `unit_trebuchet_4_tr_field_construct_mon_ha_gol` | units | Traction Trebuchet |
| `unit_villager_1_mon_ha_gol` | units | Villager |
| `unit_workshop_ram_breach_3_mon_ha_gol` | units | Battering Ram |

## Core: buildings

Every player's buildings are read in full every tick, and a finished construction re-reads its owner's blueprints. Landmarks and wonders are left to hooks. Code: [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300).

| Blueprint | Category | Name |
|---|---|---|
| `building_carts_mon_ha_gol` | buildings | building_carts_mon_ha_gol |
| `building_defense_palisade_gate_mon_ha_gol` | buildings | Palisade Gate |
| `building_defense_palisade_mon_ha_gol` | buildings | Palisade |
| `building_econ_market_mon_ha_gol` | buildings | Market |
| `building_fortified_outpost_mon_ha_gol` | buildings | Fortified Outpost |
| `building_house_mon_ha_gol` | buildings | Ger |
| `building_relic_ovoo_mon_ha_gol` | buildings | Relic Ovoo |
| `building_resource_pasture_mon_ha_gol` | buildings | Stockyard |
| `building_stone_deposit_ovoo_mon_ha_gol` | buildings | Ovoo |
| `building_tech_unit_infantry_mon_ha_gol` | buildings | Blacksmith |
| `building_town_center_capital_mon_ha_gol` | buildings | Capital Town Center |
| `building_town_center_mon_ha_gol` | buildings | Town Center |
| `building_unit_cavalry_mon_ha_gol` | buildings | Stable |
| `building_unit_infantry_mon_ha_gol` | buildings | Barracks |
| `building_unit_naval_mon_ha_gol` | buildings | Dock |
| `building_unit_ranged_mon_ha_gol` | buildings | Archery Range |
| `building_unit_religious_mon_ha_gol` | buildings | Prayer Tent |
| `building_unit_siege_mon_ha_gol` | buildings | Siege Workshop |

## Core: abilities

Every ability event re-reads its executer's blueprint. Abilities with an effect base data can't name are left to plugins. Code: [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313).

| Blueprint | Category | Name |
|---|---|---|
| `age_up_castle_mon_ha_gol` | abilities | Advance to the Castle Age (III) |
| `age_up_feudal_mon_ha_gol` | abilities | Advance to the Feudal Age (II) |
| `age_up_imperial_mon_ha_gol` | abilities | Advance to the Imperial Age (IV) |
| `beachhead_ram_hold_unload` | abilities | Unload Garrison |
| `breachhead_carrier_mon_ha_gol` | abilities | Beachhead |
| `call_rus_tributes_mon_ha_gol` | abilities | Call Rus Tributes |
| `convert_relic_to_ovoo_mon_ha_gol` | abilities | Sacrifice Relic for Ovoo |
| `disable_breachhead_carrier_mon_ha_gol` | abilities | Disable Beachhead |
| `golden_horde_rally_mon_ha_gol` | abilities | Golden Horde Rally |
| `golden_tent_castle_mon_ha_gol` | abilities | Age III Upgrades |
| `golden_tent_feudal_mon_ha_gol` | abilities | Age II Upgrades |
| `golden_tent_imperial_mon_ha_gol` | abilities | Age IV Upgrades |
| `golden_tent_rus_resources_mon_ha_gol` | abilities | golden_tent_rus_resources_mon_ha_gol |
| `golden_tent_rus_tribute_manager_mon_ha_gol` | abilities | golden_tent_rus_tribute_manager_mon_ha_gol |
| `golden_tent_trade_network_mon_ha_gol` | abilities | Yam Network Trade |
| `horseman_rally_mon_ha_gol` | abilities | Horseman Ovoo Rally |
| `khan_combat_aura_mon_ha_gol` | abilities | Khan Warcry |
| `khan_debuff_arrow_mon_ha_gol` | abilities | Debuff Arrow |
| `kharash_armor_aura_mon_ha_gol` | abilities | Kharash Bonus Armor |
| `market_silk_road_passive_ui_mon` | abilities | Silk Road |
| `outpost_armor_aura_mon_ha_gol` | abilities | Defensive Aura Edict |
| `outpost_edict_display_only_mon_ha_gol` | abilities | outpost_edict_display_only_mon_ha_gol |
| `outpost_glorious_charge_mon_ha_gol` | abilities | Glorious Charge |
| `scout_falcon_sight_mon` | abilities | Scouting Falcon |
| `stockyard_gold_edict_mon_ha_gol` | abilities | stockyard_gold_edict_mon_ha_gol |
| `toggle_khan_edict_1_mon_ha_gol` | abilities | Production Speed Edict |
| `toggle_khan_edict_2_mon_ha_gol` | abilities | Defensive Aura Edict |
| `toggle_khan_edict_3_mon_ha_gol` | abilities | Speed Aura Edict |
| `toggle_khan_edict_4_mon_ha_gol` | abilities | Kharash Edict |
| `toggle_khan_edict_5_mon_ha_gol` | abilities | Stockyard Edict |
| `unpack_building_tech_unit_infantry_mon_ha_gol` | abilities | Unpack Blacksmith |
| `unpack_building_unit_cavalry_mon_ha_gol` | abilities | Unpack Stables |
| `unpack_building_unit_infantry_mon_ha_gol` | abilities | Unpack Barracks |
| `unpack_building_unit_naval_mon_ha_gol` | abilities | Unpack Dock |
| `unpack_building_unit_ranged_mon_ha_gol` | abilities | Unpack Archery Range |
| `unpack_building_unit_religious_mon_ha_gol` | abilities | Unpack Prayer Tent |
| `unpack_building_unit_siege_mon_ha_gol` | abilities | Unpack Siege Workshop |
| `villager_cannot_mine_stone_mon` | abilities | villager_cannot_mine_stone_mon |

## Core: stat technologies

Base data names every effect, and each is a stat: hp (`hitpoints`) and resources (`goldGeneration`) are read every tick, the rest isn't recorded. Details are the effects. Code: [recorder.scar:629](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L629), [recorder.scar:1038](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1038).

| Blueprint | Category | Name | Details |
|---|---|---|---|
| `upgrade_bodyguard_durability_mon_ha_gol` | technologies | Padded Armor | hitpoints |
| `upgrade_defensive_improvement_mon_ha_gol` | technologies | Earthen Core Walls | fireArmor, hitpoints |
| `upgrade_econ_resource_gold_harvest_rate_2_mon` | technologies | Specialized Pick | goldGatherRate, stoneGatherRate |
| `upgrade_econ_resource_gold_harvest_rate_4_mon` | technologies | Cupellation | as above |
| `upgrade_econ_resource_wood_harvest_rate_2_mon_ha_gol` | technologies | Double Broadax | woodGatherRate |
| `upgrade_econ_resource_wood_harvest_rate_3_mon_ha_gol` | technologies | Lumber Preservation | as above |
| `upgrade_econ_resource_wood_harvest_rate_4_mon_ha_gol` | technologies | Crosscut Saw | as above |
| `upgrade_econ_villager_hunting_gear_1_mon` | technologies | Survival Techniques | huntGatherRate |
| `upgrade_khan_debuff_arrow_mon_ha_gol` | technologies | Khan Debuff Arrow | fireAttack, meleeAttack, rangedAttack, siegeAttack |
| `upgrade_kharash_improvement_mon_ha_gol` | technologies | Battlefield Salvage | hitpoints, meleeArmor, rangedArmor |
| `upgrade_manatarms_elite_army_tactics_mon_ha_gol` | technologies | Elite Army Tactics | hitpoints, meleeAttack |
| `upgrade_mangudai_triple_shot_mon_ha_gol` | technologies | Triple Shot | fireAttack, meleeAttack, rangedAttack, siegeAttack |
| `upgrade_outpost_glorious_charge_mon_ha_gol` | technologies | Glorious Charge | hitpoints |
| `upgrade_ranged_incendiary_mon_ha_gol` | technologies | Incendiary Arrows | rangedAttack |
| `upgrade_scout_forester_mon` | technologies | Professional Scouts | huntCarryCapacity, rangedAttack |
| `upgrade_siege_chemistry_mon_ha_gol` | technologies | Chemistry | rangedAttack, siegeAttack |
| `upgrade_siege_works_mon_ha_gol` | technologies | Siege Works | hitpoints, rangedArmor |
| `upgrade_tech_university_architecture_4_mon_ha_gol` | technologies | Court Architects | hitpoints |
| `upgrade_tech_university_biology_mon_ha_gol` | technologies | Biology | as above |
| `upgrade_tent_dark_1_khan_mon_ha_gol` | technologies | Khan and Torguuds | as above |
| `upgrade_unit_town_center_wheelbarrow_1_mon` | technologies | Wheelbarrow | carryCapacity, moveSpeed |
