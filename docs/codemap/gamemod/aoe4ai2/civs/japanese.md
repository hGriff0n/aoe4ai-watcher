# Japanese (`japanese`)

Written by the [civ audit](../../../scripts/civ-audit.md) from [`japanese.scar`](../../../../../gamemod/aoe4ai2/assets/scar/civs/japanese.scar) and base data; rerun it rather than editing this page. Slots: [civ_plugins.md](../civ_plugins.md).

Every blueprint base data gives this race and fewer than half the races, and every state-model key of it, mapped to what handles it in the mod: UNACCOUNTED 20, core 110, none_needed 2, veterancy 16. `core` is the recorder's own rule for the category; the rules are in [civ-audit.md](../../../scripts/civ-audit.md).

| Blueprint or key | Category | Name | Handled by | How | Code |
|---|---|---|---|---|---|
| `monk_debuff_target_jpn` | abilities | Sohei's Sutra | UNACCOUNTED | base data effects: unknown | - |
| `monk_shinto_deposit_sacred_object_jpn` | abilities | Place Yorishiro | UNACCOUNTED | base data effects: unknown | - |
| `samurai_shield_jpn` | abilities | Deflective Armor | UNACCOUNTED | base data effects: unknown | - |
| `shinobi_blink_jpn` | abilities | Shunshin | UNACCOUNTED | base data effects: unknown | - |
| `shinobi_sabotage_jpn` | abilities | Sabotage | UNACCOUNTED | base data effects: unknown | - |
| `shinobi_spy_jpn` | abilities | Spy | UNACCOUNTED | base data effects: unknown | - |
| `treasure_landmark_target_jpn` | abilities | Treasure Caravans | UNACCOUNTED | base data effects: unknown | - |
| `building_landmark_age1_shinobi_jpn` | buildings | Koka Township | UNACCOUNTED | base data effects: none | - |
| `building_landmark_age1_storehouse_jpn` | buildings | Kura Storehouse | UNACCOUNTED | base data effects: none | - |
| `building_landmark_age2_buddhist_jpn` | buildings | Temple of Equality | UNACCOUNTED | base data effects: none | - |
| `building_landmark_age2_shinto_jpn` | buildings | Floating Gate | UNACCOUNTED | base data effects: none | - |
| `building_landmark_age3_ozutsu_jpn` | buildings | Tanegashima Gunsmith | UNACCOUNTED | base data effects: none | - |
| `building_landmark_age3_treasure_jpn` | buildings | Castle of the Crow | UNACCOUNTED | base data effects: none | - |
| `building_wonder_age4_nikko_toshogu_jpn` | buildings | Tokugawa Shrine | UNACCOUNTED | base data effects: none | - |
| `upgrade_econ_resource_gold_harvest_rate_3_kura_jpn` | technologies | Shaft Mining | UNACCOUNTED | base data effects: none | - |
| `upgrade_econ_resource_wood_fell_rate_1_jpn` | technologies | Forestry | UNACCOUNTED | base data effects: unknown | - |
| `upgrade_shrine_bunrei_jpn` | technologies | Bunrei | UNACCOUNTED | base data effects: unknown | - |
| `upgrade_temple_fivemountain_jpn` | technologies | Five Mountain Ministries | UNACCOUNTED | base data effects: unknown | - |
| `upgrade_temple_nehan_jpn` | technologies | Nehan | UNACCOUNTED | base data effects: unknown | - |
| `upgrade_unit_town_center_wheelbarrow_1_jpn` | technologies | Tawara | UNACCOUNTED | base data effects: none | - |
| `bannerman_aura_cavalry_jpn` | abilities | Uma Bannerman Aura | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| `bannerman_aura_melee_jpn` | abilities | Katana Bannerman Aura | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| `bannerman_aura_range_jpn` | abilities | Yumi Bannerman Aura | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| `buddhist_conversion` | abilities | Buddhist Conversion | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| `build_trade_post_jpn` | abilities | Build Trade Post | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| `kaburya_arrow_jpn` | abilities | Kabura-ya | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| `monk_debuff_target_jpn_five_mountain_version` | abilities | Five Mountain Ministries | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| `nehan_conversion` | abilities | Nehan Conversion | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| `shinobi_climb_wall_jpn` | abilities | Climb Wall | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| `building_defense_keep_jpn` | buildings | Castle | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_defense_outpost_jpn` | buildings | Outpost | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_defense_palisade_gate_jpn` | buildings | Palisade Gate | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_defense_palisade_jpn` | buildings | Palisade | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_defense_tower_jpn` | buildings | Stone Wall Tower | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_defense_wall_gate_jpn` | buildings | Stone Wall Gate | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_defense_wall_jpn` | buildings | Stone Wall | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_econ_market_jpn` | buildings | Market | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_econ_mining_camp_jpn` | buildings | Forge | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_econ_wood_jpn` | buildings | Lumber Camp | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_house_jpn` | buildings | Farmhouse | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_resource_farm_jpn` | buildings | Farm | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_tech_university_jpn` | buildings | University | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_town_center_capital_jpn` | buildings | Capital Town Center | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_town_center_jpn` | buildings | Town Center | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_unit_cavalry_jpn` | buildings | Stable | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_unit_infantry_jpn` | buildings | Barracks | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_unit_naval_jpn` | buildings | Dock | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_unit_ranged_jpn` | buildings | Archery Range | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_unit_religious_buddhist_jpn` | buildings | Buddhist Temple | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_unit_religious_shinto_jpn` | buildings | Shinto Shrine | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `building_unit_siege_jpn` | buildings | Siege Workshop | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| `upgrade_capital_tier_1_jpn` | technologies | Daimyo Manor | core | stats only; hp read every tick | [recorder.scar:629](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L629) |
| `upgrade_capital_tier_2_jpn` | technologies | Daimyo Palace | core | stats only; hp read every tick | [recorder.scar:629](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L629) |
| `upgrade_capital_tier_3_jpn` | technologies | Shogunate Castle | core | stats only; hp read every tick | [recorder.scar:629](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L629) |
| `upgrade_copper_plating_jpn` | technologies | Copper Plating | core | stats only, none recorded | - |
| `upgrade_econ_resource_gold_harvest_rate_2_kura_jpn` | technologies | Specialized Pick | core | stats only, none recorded | - |
| `upgrade_econ_resource_gold_harvest_rate_4_kura_jpn` | technologies | Cupellation | core | stats only, none recorded | - |
| `upgrade_econ_resource_wood_harvest_rate_2_jpn` | technologies | Double Broadax | core | stats only, none recorded | - |
| `upgrade_econ_resource_wood_harvest_rate_3_jpn` | technologies | Lumber Preservation | core | stats only, none recorded | - |
| `upgrade_econ_resource_wood_harvest_rate_4_jpn` | technologies | Crosscut Saw | core | stats only, none recorded | - |
| `upgrade_elite_army_tactics_jpn` | technologies | Oda Tactics | core | stats only; hp read every tick | [recorder.scar:629](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L629) |
| `upgrade_kaburya_arrow_jpn` | technologies | Kabura-ya Whistling Arrow | core | stats only, none recorded | - |
| `upgrade_long_spear_jpn` | technologies | Nagae Yari | core | stats only, none recorded | - |
| `upgrade_marudo_armor_jpn` | technologies | Do-maru Armor | core | stats only, none recorded | - |
| `upgrade_melee_damage_i_jpn` | technologies | Tatara | core | stats only, none recorded | - |
| `upgrade_melee_damage_ii_jpn` | technologies | Hizukuri | core | stats only, none recorded | - |
| `upgrade_melee_damage_iii_jpn` | technologies | Kobuse-gitae | core | stats only, none recorded | - |
| `upgrade_melee_damage_iv_jpn` | technologies | Yaki-ire | core | stats only, none recorded | - |
| `upgrade_odachi_jpn` | technologies | Odachi | core | stats only, none recorded | - |
| `upgrade_shrine_gion_jpn` | technologies | Gion Festival | core | stats only, none recorded | - |
| `upgrade_shrine_rituals_jpn` | technologies | Shinto Rituals | core | stats only; hp read every tick | [recorder.scar:629](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L629) |
| `upgrade_temple_zen_jpn` | technologies | Zen | core | stats only; resources read every tick | [recorder.scar:1038](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1038) |
| `upgrade_unit_shinobi_3` | technologies |  | veterancy | re-reads its owner's blueprints | [japanese.scar:34](../../../../../gamemod/aoe4ai2/assets/scar/civs/japanese.scar#L34) |
| `upgrade_unit_shinobi_4` | technologies |  | veterancy | re-reads its owner's blueprints | [japanese.scar:35](../../../../../gamemod/aoe4ai2/assets/scar/civs/japanese.scar#L35) |
| `upgrade_unit_town_center_wheelbarrow_2_jpn` | technologies | Takezaiku | none_needed | Takezaiku: a technology, not a unit upgrade | [japanese.scar:42](../../../../../gamemod/aoe4ai2/assets/scar/civs/japanese.scar#L42) |
| `upgrade_unit_town_center_wheelbarrow_3_jpn` | technologies | Fudasashi | none_needed | Fudasashi: a technology, not a unit upgrade | [japanese.scar:43](../../../../../gamemod/aoe4ai2/assets/scar/civs/japanese.scar#L43) |
| `unit_archer_2_jpn` | units | Yumi Ashigaru | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_archer_3_jpn` | units | Veteran Yumi Ashigaru | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_archer_4_jpn` | units | Elite Yumi Ashigaru | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_banner_samurai_cavalry_2_jpn` | units | Uma Bannerman | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_banner_samurai_cavalry_3_jpn` | units | Uma Bannerman | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_banner_samurai_cavalry_4_jpn` | units | Uma Bannerman | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_banner_samurai_melee_2_jpn` | units | Katana Bannerman | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_banner_samurai_melee_3_jpn` | units | Katana Bannerman | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_banner_samurai_melee_4_jpn` | units | Katana Bannerman | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_banner_samurai_range_2_jpn` | units | Yumi Bannerman | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_banner_samurai_range_3_jpn` | units | Yumi Bannerman | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_banner_samurai_range_4_jpn` | units | Yumi Bannerman | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_bombard_4_jpn` | units | Bombard | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_cannon_4_jpn` | units | Cannon | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_culverin_4_jpn` | units | Culverin | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_handcannon_4_jpn` | units | Handcannon Ashigaru | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_horsearcher_3_jpn` | units | Onna-Musha | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_horsearcher_4_jpn` | units | Elite Onna-Musha | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_horseman_2_jpn` | units | Horseman | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_horseman_3_jpn` | units | Veteran Horseman | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_horseman_4_jpn` | units | Elite Horseman | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_king_1_jpn` | units | King | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_knight_3_jpn` | units | Mounted Samurai | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_knight_4_jpn` | units | Elite Mounted Samurai | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_mangonel_3_jpn` | units | Mangonel | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_monk_buddhist_3_jpn` | units | Buddhist Monk | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_monk_shinto_3_jpn` | units | Shinto Priest | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_naval_combat_ship_2_jpn` | units | War Junk | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_naval_combat_warship_4_jpn` | units | Atakebune | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_naval_fireship_3_jpn` | units | Explosive Junk | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_naval_fishing_boat_2_jpn_free` | units | Fishing Boat | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_naval_trade_ship_3_jpn` | units | Trade Ship | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_naval_transport_ship_2_jpn` | units | Transport Ship | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_naval_war_galley_3_jpn` | units | Junk | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_onna_bugeisha_2_jpn` | units | Onna-Bugeisha | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_onna_bugeisha_3_jpn` | units | Veteran Onna-Bugeisha | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_onna_bugeisha_4_jpn` | units | Elite Onna-Bugeisha | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_ozutsu_4_jpn` | units | Ozutsu | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_ribauldequin_4_jpn` | units | Ribauldequin | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_samurai_1_jpn` | units | Samurai | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_samurai_2_jpn` | units | Hardened Samurai | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_samurai_3_jpn` | units | Veteran Samurai | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_samurai_4_jpn` | units | Elite Samurai | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_scout_1_jpn` | units | Scout | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_shinobi_2_jpn` | units | Shinobi | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_siege_tower_3_jpn` | units | Siege Tower | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_spearman_1_jpn` | units | Spearman | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_spearman_2_jpn` | units | Hardened Spearman | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_spearman_3_jpn` | units | Veteran Spearman | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_spearman_4_jpn` | units | Elite Spearman | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_springald_3_jpn` | units | Springald | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_trade_cart_jpn` | units | Trader | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_trade_post_builder_jpn` | units | Trade Post Builder | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_treasure_caravan_ship_jpn` | units | Treasure Caravan | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_trebuchet_4_cw_jpn` | units | Counterweight Trebuchet | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_trebuchet_4_tr_jpn` | units | Traction Trebuchet | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_villager_1_jpn` | units | Villager | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `unit_workshop_ram_3_jpn` | units | Battering Ram | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| `upgrade_unit_archer_3_jpn` | upgrades |  | veterancy | re-reads its owner's blueprints | [japanese.scar:23](../../../../../gamemod/aoe4ai2/assets/scar/civs/japanese.scar#L23) |
| `upgrade_unit_archer_4_jpn` | upgrades |  | veterancy | re-reads its owner's blueprints | [japanese.scar:24](../../../../../gamemod/aoe4ai2/assets/scar/civs/japanese.scar#L24) |
| `upgrade_unit_horsearcher_4_jpn` | upgrades |  | veterancy | re-reads its owner's blueprints | [japanese.scar:25](../../../../../gamemod/aoe4ai2/assets/scar/civs/japanese.scar#L25) |
| `upgrade_unit_horseman_3` | upgrades |  | veterancy | re-reads its owner's blueprints | [japanese.scar:26](../../../../../gamemod/aoe4ai2/assets/scar/civs/japanese.scar#L26) |
| `upgrade_unit_horseman_4` | upgrades |  | veterancy | re-reads its owner's blueprints | [japanese.scar:27](../../../../../gamemod/aoe4ai2/assets/scar/civs/japanese.scar#L27) |
| `upgrade_unit_knight_4_jpn` | upgrades |  | veterancy | re-reads its owner's blueprints | [japanese.scar:28](../../../../../gamemod/aoe4ai2/assets/scar/civs/japanese.scar#L28) |
| `upgrade_unit_manatarms_2_jpn` | upgrades |  | veterancy | re-reads its owner's blueprints | [japanese.scar:29](../../../../../gamemod/aoe4ai2/assets/scar/civs/japanese.scar#L29) |
| `upgrade_unit_manatarms_3_jpn` | upgrades |  | veterancy | re-reads its owner's blueprints | [japanese.scar:30](../../../../../gamemod/aoe4ai2/assets/scar/civs/japanese.scar#L30) |
| `upgrade_unit_manatarms_4_jpn` | upgrades |  | veterancy | re-reads its owner's blueprints | [japanese.scar:31](../../../../../gamemod/aoe4ai2/assets/scar/civs/japanese.scar#L31) |
| `upgrade_unit_onna_bugeisha_3_jpn` | upgrades |  | veterancy | re-reads its owner's blueprints | [japanese.scar:32](../../../../../gamemod/aoe4ai2/assets/scar/civs/japanese.scar#L32) |
| `upgrade_unit_onna_bugeisha_4_jpn` | upgrades |  | veterancy | re-reads its owner's blueprints | [japanese.scar:33](../../../../../gamemod/aoe4ai2/assets/scar/civs/japanese.scar#L33) |
| `upgrade_unit_spearman_2` | upgrades |  | veterancy | re-reads its owner's blueprints | [japanese.scar:36](../../../../../gamemod/aoe4ai2/assets/scar/civs/japanese.scar#L36) |
| `upgrade_unit_spearman_3` | upgrades |  | veterancy | re-reads its owner's blueprints | [japanese.scar:37](../../../../../gamemod/aoe4ai2/assets/scar/civs/japanese.scar#L37) |
| `upgrade_unit_spearman_4` | upgrades |  | veterancy | re-reads its owner's blueprints | [japanese.scar:38](../../../../../gamemod/aoe4ai2/assets/scar/civs/japanese.scar#L38) |
