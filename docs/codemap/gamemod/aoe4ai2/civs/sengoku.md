# Sengoku (`japanese_ha_sen`)

Written by the [civ audit](../../../scripts/civ-audit.md) from [`sengoku.scar`](../../../../../gamemod/aoe4ai2/assets/scar/civs/sengoku.scar) and base data; rerun it rather than editing this page. Slots: [civ_plugins.md](../civ_plugins.md).

Every blueprint base data gives this race and fewer than half the races, under the code that handles it: Unaccounted 19, Veterancy 14, Nothing to record 2, Core: units 57, Core: buildings 24, Core: abilities 52, Core: stat technologies 16.

## Unaccounted

Nothing in the mod claims these: a plugin slot, a mechanic or a core rule must. Details are base data's effects.

| Blueprint | Category | Name | Base data effects |
|---|---|---|---|
| `building_landmark_age1_ryokan_jpn_ha_sen` | buildings | Ryokan | none |
| `building_landmark_age1_shinobi_jpn_ha_sen` | buildings | Koka Township | none |
| `building_landmark_age2_brewery_jpn_ha_sen` | buildings | Sake Brewery | none |
| `building_landmark_age2_buddhist_jpn_ha_sen` | buildings | Temple of Equality | none |
| `building_landmark_age3_crow_jpn_ha_sen` | buildings | Castle of the Crow | none |
| `building_landmark_age3_statue_jpn_ha_sen` | buildings | Sword Hunt Statue | none |
| `building_wonder_age4_nikko_toshogu_jpn_ha_sen` | buildings | Tokugawa Shrine | none |
| `samurai_shield_jpn_ha_sen` | abilities | Deflective Armor | unknown |
| `upgrade_econ_resource_gold_harvest_rate_3_jpn` | technologies | Shaft Mining | none |
| `upgrade_econ_resource_wood_fell_rate_1_jpn` | technologies | Forestry | unknown |
| `upgrade_mounted_samurai_odachi_jpn_ha_sen` | technologies | Mounted Samurai Odachi | none |
| `upgrade_ozutsu_unlock_jpn_ha_sen` | technologies | Ozutsu Unlock | none |
| `upgrade_samurai_bow_jpn_ha_sen` | technologies | Samurai Bow | none |
| `upgrade_spearman_horseman_range_jpn_ha_sen` | technologies | Lightweight Blades | none |
| `upgrade_tanegashima_pavise_jpn_ha_sen` | technologies | Tanegashima Tate | none |
| `upgrade_temple_monk_move_speed_jpn_ha_sen` | technologies | Mountain Top Training | none |
| `upgrade_unit_town_center_wheelbarrow_1_jpn` | technologies | Tawara | none |
| `upgrade_yari_improved_damage_jpn_ha_sen` | technologies | Improved Yari | none |
| `upgrade_yumi_damage_jpn_ha_sen` | technologies | Higoyumi | none |

## Veterancy

Every `veterancy` entry becomes an `on_upgrade` hook (`load_plugins`) that re-reads every blueprint of the upgrade's owner for a few ticks. Code: [recorder.scar:1244](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1244), [recorder.scar:1263](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1263).

| Blueprint | Category | Name | Entry |
|---|---|---|---|
| `upgrade_unit_archer_3_jpn` | upgrades | Upgrade to Veteran | [sengoku.scar:30](../../../../../gamemod/aoe4ai2/assets/scar/civs/sengoku.scar#L30) |
| `upgrade_unit_archer_4_jpn` | upgrades | Upgrade to Elite | [sengoku.scar:31](../../../../../gamemod/aoe4ai2/assets/scar/civs/sengoku.scar#L31) |
| `upgrade_unit_handcannon_4_jpn_ha_sen` | upgrades | Upgrade to Elite | [sengoku.scar:32](../../../../../gamemod/aoe4ai2/assets/scar/civs/sengoku.scar#L32) |
| `upgrade_unit_horseman_3_jpn_ha_sen` | upgrades | Upgrade to Veteran | [sengoku.scar:33](../../../../../gamemod/aoe4ai2/assets/scar/civs/sengoku.scar#L33) |
| `upgrade_unit_horseman_4_jpn_ha_sen` | upgrades | Upgrade to Elite | [sengoku.scar:34](../../../../../gamemod/aoe4ai2/assets/scar/civs/sengoku.scar#L34) |
| `upgrade_unit_kanabo_3_jpn_ha_sen` | upgrades | Upgrade to Veteran | [sengoku.scar:35](../../../../../gamemod/aoe4ai2/assets/scar/civs/sengoku.scar#L35) |
| `upgrade_unit_kanabo_4_jpn_ha_sen` | upgrades | Upgrade to Elite | [sengoku.scar:36](../../../../../gamemod/aoe4ai2/assets/scar/civs/sengoku.scar#L36) |
| `upgrade_unit_knight_4_jpn` | upgrades | Upgrade to Elite | [sengoku.scar:37](../../../../../gamemod/aoe4ai2/assets/scar/civs/sengoku.scar#L37) |
| `upgrade_unit_manatarms_2_jpn` | upgrades | Upgrade to Hardened | [sengoku.scar:38](../../../../../gamemod/aoe4ai2/assets/scar/civs/sengoku.scar#L38) |
| `upgrade_unit_manatarms_3_jpn` | upgrades | Upgrade to Veteran | [sengoku.scar:39](../../../../../gamemod/aoe4ai2/assets/scar/civs/sengoku.scar#L39) |
| `upgrade_unit_manatarms_4_jpn` | upgrades | Upgrade to Elite | [sengoku.scar:40](../../../../../gamemod/aoe4ai2/assets/scar/civs/sengoku.scar#L40) |
| `upgrade_unit_spearman_2` | upgrades | Upgrade to Hardened | [sengoku.scar:41](../../../../../gamemod/aoe4ai2/assets/scar/civs/sengoku.scar#L41) |
| `upgrade_unit_spearman_3` | upgrades | Upgrade to Veteran | [sengoku.scar:42](../../../../../gamemod/aoe4ai2/assets/scar/civs/sengoku.scar#L42) |
| `upgrade_unit_spearman_4` | upgrades | Upgrade to Elite | [sengoku.scar:43](../../../../../gamemod/aoe4ai2/assets/scar/civs/sengoku.scar#L43) |

## Nothing to record

Listed in `none_needed`, each with why; the recorder doesn't report them as unknown civ content (`check_known`). Code: [recorder.scar:1253](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1253).

| Blueprint | Category | Name | Details | Entry |
|---|---|---|---|---|
| `upgrade_unit_town_center_wheelbarrow_2_jpn` | technologies | Takezaiku | Takezaiku: a technology, not a unit upgrade | [sengoku.scar:47](../../../../../gamemod/aoe4ai2/assets/scar/civs/sengoku.scar#L47) |
| `upgrade_unit_town_center_wheelbarrow_3_jpn` | technologies | Fudasashi | Fudasashi: a technology, not a unit upgrade | [sengoku.scar:48](../../../../../gamemod/aoe4ai2/assets/scar/civs/sengoku.scar#L48) |

## Core: units

Every player's squads are read in full every tick. Code: [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889).

| Blueprint | Category | Name |
|---|---|---|
| `unit_archer_2_jpn_ha_sen` | units | Yumi Ashigaru |
| `unit_archer_3_jpn_ha_sen` | units | Veteran Yumi Ashigaru |
| `unit_archer_4_jpn_ha_sen` | units | Elite Yumi Ashigaru |
| `unit_archer_levy_jpn_ha_sen` | units | Yumi Ashigaru Levy |
| `unit_bombard_4_jpn_ha_sen` | units | Bombard |
| `unit_daimyo_2_jpn_ha_sen` | units | Daimyo |
| `unit_daimyo_3_jpn_ha_sen` | units | Daimyo |
| `unit_daimyo_4_jpn_ha_sen` | units | Daimyo |
| `unit_handcannon_3_jpn_ha_sen` | units | Tanegashima Ashigaru |
| `unit_handcannon_4_jpn_ha_sen` | units | Elite Tanegashima Ashigaru |
| `unit_handcannon_levy_jpn_ha_sen` | units | Tanegashima Ashigaru Levy |
| `unit_horseman_2_jpn_ha_sen` | units | Yari Cavalry |
| `unit_horseman_3_jpn_ha_sen` | units | Veteran Yari Cavalry |
| `unit_horseman_4_jpn_ha_sen` | units | Elite Yari Cavalry |
| `unit_horseman_levy_jpn_ha_sen` | units | Yari Cavalry Levy |
| `unit_kanabo_2_jpn_ha_sen` | units | Kanabo Samurai |
| `unit_kanabo_3_jpn_ha_sen` | units | Veteran Kanabo Samurai |
| `unit_kanabo_4_jpn_ha_sen` | units | Elite Kanabo Samurai |
| `unit_king_1_jpn_ha_sen` | units | King |
| `unit_knight_3_jpn_ha_sen` | units | Mounted Samurai |
| `unit_knight_4_jpn_ha_sen` | units | Elite Mounted Samurai |
| `unit_knight_levy_jpn_ha_sen` | units | Mounted Samurai Levy |
| `unit_mangonel_3_jpn_ha_sen` | units | Mangonel |
| `unit_monk_ikko_3_jpn_ha_sen` | units | Ikko-ikki Monk |
| `unit_naval_combat_ship_2_jpn_ha_sen` | units | War Junk |
| `unit_naval_combat_warship_4_jpn_ha_sen` | units | Atakebune |
| `unit_naval_fireship_3_jpn_ha_sen` | units | Explosive Junk |
| `unit_naval_fishing_boat_2_jpn_ha_sen` | units | Fishing Boat |
| `unit_naval_trade_ship_3_jpn_ha_sen` | units | Trade Ship |
| `unit_naval_transport_ship_2_jpn_ha_sen` | units | Transport Ship |
| `unit_naval_war_galley_3_jpn_ha_sen` | units | Junk |
| `unit_ozutsu_3_jpn_ha_sen` | units | Early Ozutsu |
| `unit_ozutsu_4_jpn_ha_sen` | units | Ozutsu |
| `unit_ozutsu_codex_3_jpn_ha_sen` | units | Early Ozutsu (Oda Unlock) |
| `unit_ozutsu_codex_4_jpn_ha_sen` | units | Ozutsu (Oda Unlock) |
| `unit_ribauldequin_4_jpn_ha_sen` | units | Ribauldequin |
| `unit_sake_carrier_jpn_ha_sen` | units | Brewery Transporter |
| `unit_samurai_1_jpn_ha_sen` | units | Naginata Samurai |
| `unit_samurai_2_jpn_ha_sen` | units | Hardened Naginata Samurai |
| `unit_samurai_3_jpn_ha_sen` | units | Veteran Naginata Samurai |
| `unit_samurai_4_jpn_ha_sen` | units | Elite Naginata Samurai |
| `unit_samurai_levy_jpn_ha_sen` | units | Naginata Samurai Levy |
| `unit_scout_1_jpn_ha_sen` | units | Scout |
| `unit_shinobi_2_jpn_ha_sen` | units | Shinobi |
| `unit_siege_tower_3_jpn_ha_sen` | units | Siege Tower |
| `unit_spearman_1_jpn_ha_sen` | units | Spearman |
| `unit_spearman_2_jpn_ha_sen` | units | Hardened Spearman |
| `unit_spearman_3_jpn_ha_sen` | units | Veteran Spearman |
| `unit_spearman_4_jpn_ha_sen` | units | Elite Spearman |
| `unit_spearman_levy_jpn_ha_sen` | units | Spearman Levy |
| `unit_springald_3_jpn_ha_sen` | units | Springald |
| `unit_trade_cart_jpn_ha_sen` | units | Trader |
| `unit_trebuchet_4_cw_jpn_ha_sen` | units | Counterweight Trebuchet |
| `unit_villager_1_jpn_ha_sen` | units | Villager |
| `unit_workshop_ram_3_jpn_ha_sen` | units | Battering Ram |
| `unit_yatai_1_jpn_ha_sen` | units | Yatai |
| `unit_yatai_food_ship_jpn_ha_sen` | units | Yatai Food Trader |

## Core: buildings

Every player's buildings are read in full every tick, and a finished construction re-reads its owner's blueprints. Landmarks and wonders are left to hooks. Code: [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300).

| Blueprint | Category | Name |
|---|---|---|
| `building_defense_keep_crow_discount_jpn_ha_sen` | buildings | Castle |
| `building_defense_outpost_jpn_ha_sen` | buildings | Outpost |
| `building_defense_palisade_gate_jpn_ha_sen` | buildings | Palisade Gate |
| `building_defense_palisade_jpn_ha_sen` | buildings | Palisade |
| `building_defense_tower_jpn_ha_sen` | buildings | Stone Wall Tower |
| `building_defense_wall_gate_jpn_ha_sen` | buildings | Stone Wall Gate |
| `building_defense_wall_jpn_ha_sen` | buildings | Stone Wall |
| `building_econ_matsuri_jpn_ha_sen` | buildings | Matsuri |
| `building_econ_mining_camp_jpn_ha_sen` | buildings | Forge |
| `building_econ_wood_jpn_ha_sen` | buildings | Lumber Camp |
| `building_house_jpn_ha_sen` | buildings | Farmhouse |
| `building_resource_farm_jpn_ha_sen` | buildings | Farm |
| `building_tech_university_jpn_ha_sen` | buildings | University |
| `building_town_center_capital_jpn_ha_sen` | buildings | Capital Town Center |
| `building_town_center_jpn_ha_sen` | buildings | Town Center |
| `building_unit_cavalry_jpn_ha_sen` | buildings | Stable |
| `building_unit_daimyo_estate_hojo_jpn_ha_sen` | buildings | Hojo Clan Daimyo Estate |
| `building_unit_daimyo_estate_oda_jpn_ha_sen` | buildings | Oda Clan Daimyo Estate |
| `building_unit_daimyo_estate_takeda_jpn_ha_sen` | buildings | Takeda Clan Daimyo Estate |
| `building_unit_infantry_jpn_ha_sen` | buildings | Barracks |
| `building_unit_naval_jpn_ha_sen` | buildings | Dock |
| `building_unit_ranged_jpn_ha_sen` | buildings | Archery Range |
| `building_unit_religious_buddhist_jpn_ha_sen` | buildings | Buddhist Temple |
| `building_unit_siege_jpn_ha_sen` | buildings | Siege Workshop |

## Core: abilities

Every ability event re-reads its executer's blueprint. Abilities with an effect base data can't name are left to plugins. Code: [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313).

| Blueprint | Category | Name |
|---|---|---|
| `add_to_matsuri_jpn_ha_sen` | abilities | (translation not found) (undefined) |
| `brewery_buff_codex_dummy_jpn_ha_sen` | abilities | Brewery Buff |
| `brewery_rice_mat_manager_jpn_ha_sen` | abilities | Brewery Delivery |
| `buddhist_conversion` | abilities | Buddhist Conversion |
| `clan_level_hojo_0_jpn_ha_sen` | abilities | No Clan Hojo Estates |
| `clan_level_hojo_1_jpn_ha_sen` | abilities | clan_level_hojo_1_jpn_ha_sen |
| `clan_level_hojo_2_jpn_ha_sen` | abilities | clan_level_hojo_2_jpn_ha_sen |
| `clan_level_hojo_3_jpn_ha_sen` | abilities | clan_level_hojo_3_jpn_ha_sen |
| `clan_level_oda_0_jpn_ha_sen` | abilities | No Clan Oda Estates |
| `clan_level_oda_1_jpn_ha_sen` | abilities | clan_level_oda_1_jpn_ha_sen |
| `clan_level_oda_2_jpn_ha_sen` | abilities | clan_level_oda_2_jpn_ha_sen |
| `clan_level_oda_3_jpn_ha_sen` | abilities | clan_level_oda_3_jpn_ha_sen |
| `clan_level_takeda_0_jpn_ha_sen` | abilities | No Clan Takeda Estates |
| `clan_level_takeda_1_jpn_ha_sen` | abilities | clan_level_takeda_1_jpn_ha_sen |
| `clan_level_takeda_2_jpn_ha_sen` | abilities | (translation not found) (undefined) |
| `clan_level_takeda_3_jpn_ha_sen` | abilities | clan_level_takeda_3_jpn_ha_sen |
| `crow_castle_siege_aura_jpn_ha_sen` | abilities | Castle of the Crow Aura |
| `daimyo_aura_jpn_ha_sen` | abilities | Daimyo Aura |
| `daimyo_estate_hojo_levies_jpn_ha_sen` | abilities | daimyo_estate_hojo_levies_jpn_ha_sen |
| `daimyo_estate_influence_jpn_ha_sen` | abilities | Daimyo Estate Influence |
| `daimyo_estate_oda_levies_jpn_ha_sen` | abilities | daimyo_estate_oda_levies_jpn_ha_sen |
| `daimyo_estate_takeda_levies_jpn_ha_sen` | abilities | daimyo_estate_takeda_levies_jpn_ha_sen |
| `dummy_clan_level_hojo_1` | abilities | dummy_clan_level_hojo_1 |
| `dummy_clan_level_hojo_2` | abilities | dummy_clan_level_hojo_2 |
| `dummy_clan_level_hojo_3` | abilities | dummy_clan_level_hojo_3 |
| `dummy_clan_level_oda_1` | abilities | dummy_clan_level_oda_1 |
| `dummy_clan_level_oda_2` | abilities | dummy_clan_level_oda_2 |
| `dummy_clan_level_oda_3` | abilities | dummy_clan_level_oda_3 |
| `dummy_clan_level_takeda_1` | abilities | dummy_clan_level_takeda_1 |
| `dummy_clan_level_takeda_2` | abilities | dummy_clan_level_takeda_2 |
| `dummy_clan_level_takeda_3` | abilities | dummy_clan_level_takeda_3 |
| `equality_temple_aura_jpn_ha_sen` | abilities | Equality Temple Gold Generation |
| `equality_temple_ikko_ikki_cost_reduction_jpn_ha_sen` | abilities | equality_temple_ikko_ikki_cost_reduction_jpn_ha_sen |
| `matsuri_aura_no_bonus_jpn_ha_sen` | abilities | Matsuri Aura |
| `matsuri_call_yatai_jpn_ha_sen` | abilities | Redirect Yatai |
| `matsuri_call_yatai_toggle_off_jpn_ha_sen` | abilities | matsuri_call_yatai_toggle_off_jpn_ha_sen |
| `matsuri_sake_aura_jpn_ha_sen` | abilities | matsuri_sake_aura_jpn_ha_sen |
| `nehan_conversion` | abilities | Nehan Conversion |
| `player_daimyo_level_bonuses_jpn_ha_sen` | abilities | player_daimyo_level_bonuses_jpn_ha_sen |
| `ryokan_aura_jpn_ha_sen` | abilities | Ryokan Healing |
| `samurai_bow_jpn_ha_sen` | abilities | samurai_bow_jpn_ha_sen |
| `shinobi_attack_count_jpn_ha_sen` | abilities | Torinoko Grenades |
| `shinobi_spy_jpn_ha_sen` | abilities | Shinobi Scout |
| `spawn_shinobi_ambush_jpn_ha_sen` | abilities | Shinobi Ambush |
| `sword_hunt_bonus_jpn_ha_sen` | abilities | sword_hunt_bonus_jpn_ha_sen |
| `tanegashima_tate_ability_jpn_ha_sen` | abilities | tanegashima_tate_ability_jpn_ha_sen |
| `toggle_retainer_production_jpn_ha_sen` | abilities | Change Retainer Production |
| `unpack_building_matsuri_jpn_ha_sen` | abilities | Unpack into Matsuri |
| `yari_horse_training_jpn_ha_sen` | abilities | Yari Horse Training |
| `yatai_latern_state_jpn_ha_sen` | abilities | yatai_latern_state_jpn_ha_sen |
| `yatai_preservation_aura_jpn_ha_sen` | abilities | Yatai Gathering |
| `yatai_set_matsuri_target_jpn_ha_sen` | abilities | Set Home Matsuri |

## Core: stat technologies

Base data names every effect, and each is a stat: hp (`hitpoints`) and resources (`goldGeneration`) are read every tick, the rest isn't recorded. Details are the effects. Code: [recorder.scar:629](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L629), [recorder.scar:1038](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1038).

| Blueprint | Category | Name | Details |
|---|---|---|---|
| `upgrade_copper_plating_jpn` | technologies | Copper Plating | fireArmor, rangedArmor |
| `upgrade_econ_resource_gold_harvest_rate_2_jpn` | technologies | Specialized Pick | goldGatherRate, stoneGatherRate |
| `upgrade_econ_resource_gold_harvest_rate_4_jpn` | technologies | Cupellation | as above |
| `upgrade_econ_resource_wood_harvest_rate_2_jpn` | technologies | Double Broadax | woodGatherRate |
| `upgrade_econ_resource_wood_harvest_rate_3_jpn` | technologies | Lumber Preservation | as above |
| `upgrade_econ_resource_wood_harvest_rate_4_jpn` | technologies | Crosscut Saw | as above |
| `upgrade_elite_army_tactics_jpn` | technologies | Oda Tactics | fireAttack, hitpoints, meleeAttack |
| `upgrade_infantry_ranged_armor_jpn_ha_sen` | technologies | Cross Folded Armor | rangedArmor |
| `upgrade_melee_damage_i_jpn` | technologies | Tatara | meleeAttack |
| `upgrade_melee_damage_ii_jpn` | technologies | Hizukuri | as above |
| `upgrade_melee_damage_iii_jpn` | technologies | Kobuse-gitae | as above |
| `upgrade_melee_damage_iv_jpn` | technologies | Yaki-ire | as above |
| `upgrade_temple_monk_healing_jpn_ha_sen` | technologies | Kampo Medicine | fireAttack, meleeAttack, rangedAttack, siegeAttack |
| `upgrade_temple_monk_health_attack_jpn_ha_sen` | technologies | Nenbutsu | hitpoints, meleeAttack |
| `upgrade_yari_horse_training_jpn_ha_sen` | technologies | Horse Training | hitpoints |
| `upgrade_yatai_farm_gather_jpn_ha_sen` | technologies | Yatai Farm Gather | hitpoints, meleeAttack |
