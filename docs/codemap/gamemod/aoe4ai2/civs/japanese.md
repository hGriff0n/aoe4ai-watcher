# Japanese (`japanese`)

Written by the [civ audit](../../../scripts/civ-audit.md) from [`japanese.scar`](../../../../../gamemod/aoe4ai2/assets/scar/civs/japanese.scar) and base data; rerun it rather than editing this page. Slots: [civ_plugins.md](../civ_plugins.md).

Every blueprint base data gives this race and fewer than half the races, under the code that handles it: Unaccounted 20, Veterancy 16, Nothing to record 2, Core: units 58, Core: buildings 22, Core: abilities 9, Core: stat technologies 21.

## Unaccounted

Nothing in the mod claims these: a plugin slot, a mechanic or a core rule must. Details are base data's effects.

| Blueprint | Category | Name | Base data effects |
|---|---|---|---|
| `building_landmark_age1_shinobi_jpn` | buildings | Koka Township | none |
| `building_landmark_age1_storehouse_jpn` | buildings | Kura Storehouse | none |
| `building_landmark_age2_buddhist_jpn` | buildings | Temple of Equality | none |
| `building_landmark_age2_shinto_jpn` | buildings | Floating Gate | none |
| `building_landmark_age3_ozutsu_jpn` | buildings | Tanegashima Gunsmith | none |
| `building_landmark_age3_treasure_jpn` | buildings | Castle of the Crow | none |
| `building_wonder_age4_nikko_toshogu_jpn` | buildings | Tokugawa Shrine | none |
| `monk_debuff_target_jpn` | abilities | Sohei's Sutra | unknown |
| `monk_shinto_deposit_sacred_object_jpn` | abilities | Place Yorishiro | unknown |
| `samurai_shield_jpn` | abilities | Deflective Armor | unknown |
| `shinobi_blink_jpn` | abilities | Shunshin | unknown |
| `shinobi_sabotage_jpn` | abilities | Sabotage | unknown |
| `shinobi_spy_jpn` | abilities | Spy | unknown |
| `treasure_landmark_target_jpn` | abilities | Treasure Caravans | unknown |
| `upgrade_econ_resource_gold_harvest_rate_3_kura_jpn` | technologies | Shaft Mining | none |
| `upgrade_econ_resource_wood_fell_rate_1_jpn` | technologies | Forestry | unknown |
| `upgrade_shrine_bunrei_jpn` | technologies | Bunrei | unknown |
| `upgrade_temple_fivemountain_jpn` | technologies | Five Mountain Ministries | unknown |
| `upgrade_temple_nehan_jpn` | technologies | Nehan | unknown |
| `upgrade_unit_town_center_wheelbarrow_1_jpn` | technologies | Tawara | none |

## Veterancy

Every `veterancy` entry becomes an `on_upgrade` hook (`load_plugins`) that re-reads every blueprint of the upgrade's owner for a few ticks. Code: [recorder.scar:1244](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1244), [recorder.scar:1263](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1263).

| Blueprint | Category | Name | Entry |
|---|---|---|---|
| `upgrade_unit_archer_3_jpn` | upgrades | Upgrade to Veteran | [japanese.scar:23](../../../../../gamemod/aoe4ai2/assets/scar/civs/japanese.scar#L23) |
| `upgrade_unit_archer_4_jpn` | upgrades | Upgrade to Elite | [japanese.scar:24](../../../../../gamemod/aoe4ai2/assets/scar/civs/japanese.scar#L24) |
| `upgrade_unit_horsearcher_4_jpn` | upgrades | Upgrade to Elite | [japanese.scar:25](../../../../../gamemod/aoe4ai2/assets/scar/civs/japanese.scar#L25) |
| `upgrade_unit_horseman_3` | upgrades | Upgrade to Veteran | [japanese.scar:26](../../../../../gamemod/aoe4ai2/assets/scar/civs/japanese.scar#L26) |
| `upgrade_unit_horseman_4` | upgrades | Upgrade to Elite | [japanese.scar:27](../../../../../gamemod/aoe4ai2/assets/scar/civs/japanese.scar#L27) |
| `upgrade_unit_knight_4_jpn` | upgrades | Upgrade to Elite | [japanese.scar:28](../../../../../gamemod/aoe4ai2/assets/scar/civs/japanese.scar#L28) |
| `upgrade_unit_manatarms_2_jpn` | upgrades | Upgrade to Hardened | [japanese.scar:29](../../../../../gamemod/aoe4ai2/assets/scar/civs/japanese.scar#L29) |
| `upgrade_unit_manatarms_3_jpn` | upgrades | Upgrade to Veteran | [japanese.scar:30](../../../../../gamemod/aoe4ai2/assets/scar/civs/japanese.scar#L30) |
| `upgrade_unit_manatarms_4_jpn` | upgrades | Upgrade to Elite | [japanese.scar:31](../../../../../gamemod/aoe4ai2/assets/scar/civs/japanese.scar#L31) |
| `upgrade_unit_onna_bugeisha_3_jpn` | upgrades | Upgrade to Veteran | [japanese.scar:32](../../../../../gamemod/aoe4ai2/assets/scar/civs/japanese.scar#L32) |
| `upgrade_unit_onna_bugeisha_4_jpn` | upgrades | Upgrade to Elite | [japanese.scar:33](../../../../../gamemod/aoe4ai2/assets/scar/civs/japanese.scar#L33) |
| `upgrade_unit_shinobi_3` | technologies | Castle Age Shinobi | [japanese.scar:34](../../../../../gamemod/aoe4ai2/assets/scar/civs/japanese.scar#L34) |
| `upgrade_unit_shinobi_4` | technologies | Imperial Age Shinobi | [japanese.scar:35](../../../../../gamemod/aoe4ai2/assets/scar/civs/japanese.scar#L35) |
| `upgrade_unit_spearman_2` | upgrades | Upgrade to Hardened | [japanese.scar:36](../../../../../gamemod/aoe4ai2/assets/scar/civs/japanese.scar#L36) |
| `upgrade_unit_spearman_3` | upgrades | Upgrade to Veteran | [japanese.scar:37](../../../../../gamemod/aoe4ai2/assets/scar/civs/japanese.scar#L37) |
| `upgrade_unit_spearman_4` | upgrades | Upgrade to Elite | [japanese.scar:38](../../../../../gamemod/aoe4ai2/assets/scar/civs/japanese.scar#L38) |

## Nothing to record

Listed in `none_needed`, each with why; the recorder doesn't report them as unknown civ content (`check_known`). Code: [recorder.scar:1253](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1253).

| Blueprint | Category | Name | Details | Entry |
|---|---|---|---|---|
| `upgrade_unit_town_center_wheelbarrow_2_jpn` | technologies | Takezaiku | Takezaiku: a technology, not a unit upgrade | [japanese.scar:42](../../../../../gamemod/aoe4ai2/assets/scar/civs/japanese.scar#L42) |
| `upgrade_unit_town_center_wheelbarrow_3_jpn` | technologies | Fudasashi | Fudasashi: a technology, not a unit upgrade | [japanese.scar:43](../../../../../gamemod/aoe4ai2/assets/scar/civs/japanese.scar#L43) |

## Core: units

Every player's squads are read in full every tick. Code: [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889).

| Blueprint | Category | Name |
|---|---|---|
| `unit_archer_2_jpn` | units | Yumi Ashigaru |
| `unit_archer_3_jpn` | units | Veteran Yumi Ashigaru |
| `unit_archer_4_jpn` | units | Elite Yumi Ashigaru |
| `unit_banner_samurai_cavalry_2_jpn` | units | Uma Bannerman |
| `unit_banner_samurai_cavalry_3_jpn` | units | Uma Bannerman |
| `unit_banner_samurai_cavalry_4_jpn` | units | Uma Bannerman |
| `unit_banner_samurai_melee_2_jpn` | units | Katana Bannerman |
| `unit_banner_samurai_melee_3_jpn` | units | Katana Bannerman |
| `unit_banner_samurai_melee_4_jpn` | units | Katana Bannerman |
| `unit_banner_samurai_range_2_jpn` | units | Yumi Bannerman |
| `unit_banner_samurai_range_3_jpn` | units | Yumi Bannerman |
| `unit_banner_samurai_range_4_jpn` | units | Yumi Bannerman |
| `unit_bombard_4_jpn` | units | Bombard |
| `unit_cannon_4_jpn` | units | Cannon |
| `unit_culverin_4_jpn` | units | Culverin |
| `unit_handcannon_4_jpn` | units | Handcannon Ashigaru |
| `unit_horsearcher_3_jpn` | units | Onna-Musha |
| `unit_horsearcher_4_jpn` | units | Elite Onna-Musha |
| `unit_horseman_2_jpn` | units | Horseman |
| `unit_horseman_3_jpn` | units | Veteran Horseman |
| `unit_horseman_4_jpn` | units | Elite Horseman |
| `unit_king_1_jpn` | units | King |
| `unit_knight_3_jpn` | units | Mounted Samurai |
| `unit_knight_4_jpn` | units | Elite Mounted Samurai |
| `unit_mangonel_3_jpn` | units | Mangonel |
| `unit_monk_buddhist_3_jpn` | units | Buddhist Monk |
| `unit_monk_shinto_3_jpn` | units | Shinto Priest |
| `unit_naval_combat_ship_2_jpn` | units | War Junk |
| `unit_naval_combat_warship_4_jpn` | units | Atakebune |
| `unit_naval_fireship_3_jpn` | units | Explosive Junk |
| `unit_naval_fishing_boat_2_jpn_free` | units | Fishing Boat |
| `unit_naval_trade_ship_3_jpn` | units | Trade Ship |
| `unit_naval_transport_ship_2_jpn` | units | Transport Ship |
| `unit_naval_war_galley_3_jpn` | units | Junk |
| `unit_onna_bugeisha_2_jpn` | units | Onna-Bugeisha |
| `unit_onna_bugeisha_3_jpn` | units | Veteran Onna-Bugeisha |
| `unit_onna_bugeisha_4_jpn` | units | Elite Onna-Bugeisha |
| `unit_ozutsu_4_jpn` | units | Ozutsu |
| `unit_ribauldequin_4_jpn` | units | Ribauldequin |
| `unit_samurai_1_jpn` | units | Samurai |
| `unit_samurai_2_jpn` | units | Hardened Samurai |
| `unit_samurai_3_jpn` | units | Veteran Samurai |
| `unit_samurai_4_jpn` | units | Elite Samurai |
| `unit_scout_1_jpn` | units | Scout |
| `unit_shinobi_2_jpn` | units | Shinobi |
| `unit_siege_tower_3_jpn` | units | Siege Tower |
| `unit_spearman_1_jpn` | units | Spearman |
| `unit_spearman_2_jpn` | units | Hardened Spearman |
| `unit_spearman_3_jpn` | units | Veteran Spearman |
| `unit_spearman_4_jpn` | units | Elite Spearman |
| `unit_springald_3_jpn` | units | Springald |
| `unit_trade_cart_jpn` | units | Trader |
| `unit_trade_post_builder_jpn` | units | Trade Post Builder |
| `unit_treasure_caravan_ship_jpn` | units | Treasure Caravan |
| `unit_trebuchet_4_cw_jpn` | units | Counterweight Trebuchet |
| `unit_trebuchet_4_tr_jpn` | units | Traction Trebuchet |
| `unit_villager_1_jpn` | units | Villager |
| `unit_workshop_ram_3_jpn` | units | Battering Ram |

## Core: buildings

Every player's buildings are read in full every tick, and a finished construction re-reads its owner's blueprints. Landmarks and wonders are left to hooks. Code: [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300).

| Blueprint | Category | Name |
|---|---|---|
| `building_defense_keep_jpn` | buildings | Castle |
| `building_defense_outpost_jpn` | buildings | Outpost |
| `building_defense_palisade_gate_jpn` | buildings | Palisade Gate |
| `building_defense_palisade_jpn` | buildings | Palisade |
| `building_defense_tower_jpn` | buildings | Stone Wall Tower |
| `building_defense_wall_gate_jpn` | buildings | Stone Wall Gate |
| `building_defense_wall_jpn` | buildings | Stone Wall |
| `building_econ_market_jpn` | buildings | Market |
| `building_econ_mining_camp_jpn` | buildings | Forge |
| `building_econ_wood_jpn` | buildings | Lumber Camp |
| `building_house_jpn` | buildings | Farmhouse |
| `building_resource_farm_jpn` | buildings | Farm |
| `building_tech_university_jpn` | buildings | University |
| `building_town_center_capital_jpn` | buildings | Capital Town Center |
| `building_town_center_jpn` | buildings | Town Center |
| `building_unit_cavalry_jpn` | buildings | Stable |
| `building_unit_infantry_jpn` | buildings | Barracks |
| `building_unit_naval_jpn` | buildings | Dock |
| `building_unit_ranged_jpn` | buildings | Archery Range |
| `building_unit_religious_buddhist_jpn` | buildings | Buddhist Temple |
| `building_unit_religious_shinto_jpn` | buildings | Shinto Shrine |
| `building_unit_siege_jpn` | buildings | Siege Workshop |

## Core: abilities

Every ability event re-reads its executer's blueprint. Abilities with an effect base data can't name are left to plugins. Code: [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313).

| Blueprint | Category | Name |
|---|---|---|
| `bannerman_aura_cavalry_jpn` | abilities | Uma Bannerman Aura |
| `bannerman_aura_melee_jpn` | abilities | Katana Bannerman Aura |
| `bannerman_aura_range_jpn` | abilities | Yumi Bannerman Aura |
| `buddhist_conversion` | abilities | Buddhist Conversion |
| `build_trade_post_jpn` | abilities | Build Trade Post |
| `kaburya_arrow_jpn` | abilities | Kabura-ya |
| `monk_debuff_target_jpn_five_mountain_version` | abilities | Five Mountain Ministries |
| `nehan_conversion` | abilities | Nehan Conversion |
| `shinobi_climb_wall_jpn` | abilities | Climb Wall |

## Core: stat technologies

Base data names every effect, and each is a stat: hp (`hitpoints`) and resources (`goldGeneration`) are read every tick, the rest isn't recorded. Details are the effects. Code: [recorder.scar:629](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L629), [recorder.scar:1038](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1038).

| Blueprint | Category | Name | Details |
|---|---|---|---|
| `upgrade_capital_tier_1_jpn` | technologies | Daimyo Manor | farmGatherRate, hitpoints |
| `upgrade_capital_tier_2_jpn` | technologies | Daimyo Palace | farmGatherRate, fireArmor, hitpoints |
| `upgrade_capital_tier_3_jpn` | technologies | Shogunate Castle | as above |
| `upgrade_copper_plating_jpn` | technologies | Copper Plating | fireArmor, rangedArmor |
| `upgrade_econ_resource_gold_harvest_rate_2_kura_jpn` | technologies | Specialized Pick | goldGatherRate, stoneGatherRate |
| `upgrade_econ_resource_gold_harvest_rate_4_kura_jpn` | technologies | Cupellation | as above |
| `upgrade_econ_resource_wood_harvest_rate_2_jpn` | technologies | Double Broadax | woodGatherRate |
| `upgrade_econ_resource_wood_harvest_rate_3_jpn` | technologies | Lumber Preservation | as above |
| `upgrade_econ_resource_wood_harvest_rate_4_jpn` | technologies | Crosscut Saw | as above |
| `upgrade_elite_army_tactics_jpn` | technologies | Oda Tactics | fireAttack, hitpoints, meleeAttack |
| `upgrade_kaburya_arrow_jpn` | technologies | Kabura-ya Whistling Arrow | moveSpeed |
| `upgrade_long_spear_jpn` | technologies | Nagae Yari | maxRange, meleeAttack |
| `upgrade_marudo_armor_jpn` | technologies | Do-maru Armor | moveSpeed |
| `upgrade_melee_damage_i_jpn` | technologies | Tatara | meleeAttack |
| `upgrade_melee_damage_ii_jpn` | technologies | Hizukuri | as above |
| `upgrade_melee_damage_iii_jpn` | technologies | Kobuse-gitae | as above |
| `upgrade_melee_damage_iv_jpn` | technologies | Yaki-ire | as above |
| `upgrade_odachi_jpn` | technologies | Odachi | as above |
| `upgrade_shrine_gion_jpn` | technologies | Gion Festival | lineOfSight |
| `upgrade_shrine_rituals_jpn` | technologies | Shinto Rituals | healingRate, hitpoints, moveSpeed |
| `upgrade_temple_zen_jpn` | technologies | Zen | goldGeneration |
