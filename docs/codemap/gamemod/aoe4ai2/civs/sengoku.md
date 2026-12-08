# Sengoku (`japanese_ha_sen`)

Written by the [civ audit](../../../scripts/civ-audit.md) from [`sengoku.scar`](../../../../../gamemod/aoe4ai2/assets/scar/civs/sengoku.scar) and base data; rerun it rather than editing this page. Slots: [civ_plugins.md](../civ_plugins.md).

## Traits

| Blueprint pattern | Traits | Item keys |
|---|---|---|
| `^unit_yatai` | - | `yatai_berry_count`, `yatai_boar_count`, `yatai_current_generation_rate`, `yatai_deer_count`, `yatai_farm_count`, `yatai_fish_count`, `yatai_sheep_count` |

## Nothing to record (`none_needed`)

| Blueprint | Why |
|---|---|
| `upgrade_unit_town_center_wheelbarrow_2_jpn` | Takezaiku: a technology, not a unit upgrade |
| `upgrade_unit_town_center_wheelbarrow_3_jpn` | Fudasashi: a technology, not a unit upgrade |

## Veterancy

14 upgrades re-read their owner's blueprints: `upgrade_unit_archer_3_jpn`, `upgrade_unit_archer_4_jpn`, `upgrade_unit_handcannon_4_jpn_ha_sen`, `upgrade_unit_horseman_3_jpn_ha_sen`, `upgrade_unit_horseman_4_jpn_ha_sen`, `upgrade_unit_kanabo_3_jpn_ha_sen`, `upgrade_unit_kanabo_4_jpn_ha_sen`, `upgrade_unit_knight_4_jpn`, `upgrade_unit_manatarms_2_jpn`, `upgrade_unit_manatarms_3_jpn`, `upgrade_unit_manatarms_4_jpn`, `upgrade_unit_spearman_2`, `upgrade_unit_spearman_3`, `upgrade_unit_spearman_4`.

## Ledger

Every blueprint base data gives this race and fewer than half the races, and what handles it: UNACCOUNTED 19, core 149, key ok 7, none_needed 2. `core` is the recorder's own rule for the category; the rules and verdicts are in [civ-audit.md](../../../scripts/civ-audit.md).

## Blueprints

| Verdict | Category | Blueprint | Name | Handled by | How | Code |
|---|---|---|---|---|---|---|
| UNACCOUNTED | abilities | `samurai_shield_jpn_ha_sen` | Deflective Armor | - | base data effects: unknown | - |
| UNACCOUNTED | buildings | `building_landmark_age1_ryokan_jpn_ha_sen` | Ryokan | - | base data effects: none | - |
| UNACCOUNTED | buildings | `building_landmark_age1_shinobi_jpn_ha_sen` | Koka Township | - | base data effects: none | - |
| UNACCOUNTED | buildings | `building_landmark_age2_brewery_jpn_ha_sen` | Sake Brewery | - | base data effects: none | - |
| UNACCOUNTED | buildings | `building_landmark_age2_buddhist_jpn_ha_sen` | Temple of Equality | - | base data effects: none | - |
| UNACCOUNTED | buildings | `building_landmark_age3_crow_jpn_ha_sen` | Castle of the Crow | - | base data effects: none | - |
| UNACCOUNTED | buildings | `building_landmark_age3_statue_jpn_ha_sen` | Sword Hunt Statue | - | base data effects: none | - |
| UNACCOUNTED | buildings | `building_wonder_age4_nikko_toshogu_jpn_ha_sen` | Tokugawa Shrine | - | base data effects: none | - |
| UNACCOUNTED | technologies | `upgrade_econ_resource_gold_harvest_rate_3_jpn` | Shaft Mining | - | base data effects: none | - |
| UNACCOUNTED | technologies | `upgrade_econ_resource_wood_fell_rate_1_jpn` | Forestry | - | base data effects: unknown | - |
| UNACCOUNTED | technologies | `upgrade_mounted_samurai_odachi_jpn_ha_sen` | Mounted Samurai Odachi | - | base data effects: none | - |
| UNACCOUNTED | technologies | `upgrade_ozutsu_unlock_jpn_ha_sen` | Ozutsu Unlock | - | base data effects: none | - |
| UNACCOUNTED | technologies | `upgrade_samurai_bow_jpn_ha_sen` | Samurai Bow | - | base data effects: none | - |
| UNACCOUNTED | technologies | `upgrade_spearman_horseman_range_jpn_ha_sen` | Lightweight Blades | - | base data effects: none | - |
| UNACCOUNTED | technologies | `upgrade_tanegashima_pavise_jpn_ha_sen` | Tanegashima Tate | - | base data effects: none | - |
| UNACCOUNTED | technologies | `upgrade_temple_monk_move_speed_jpn_ha_sen` | Mountain Top Training | - | base data effects: none | - |
| UNACCOUNTED | technologies | `upgrade_unit_town_center_wheelbarrow_1_jpn` | Tawara | - | base data effects: none | - |
| UNACCOUNTED | technologies | `upgrade_yari_improved_damage_jpn_ha_sen` | Improved Yari | - | base data effects: none | - |
| UNACCOUNTED | technologies | `upgrade_yumi_damage_jpn_ha_sen` | Higoyumi | - | base data effects: none | - |
| ok | abilities | `add_to_matsuri_jpn_ha_sen` | (translation not found) (undefined) | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `brewery_buff_codex_dummy_jpn_ha_sen` | Brewery Buff | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `brewery_rice_mat_manager_jpn_ha_sen` | Brewery Delivery | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `buddhist_conversion` | Buddhist Conversion | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `clan_level_hojo_0_jpn_ha_sen` | No Clan Hojo Estates | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `clan_level_hojo_1_jpn_ha_sen` | clan_level_hojo_1_jpn_ha_sen | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `clan_level_hojo_2_jpn_ha_sen` | clan_level_hojo_2_jpn_ha_sen | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `clan_level_hojo_3_jpn_ha_sen` | clan_level_hojo_3_jpn_ha_sen | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `clan_level_oda_0_jpn_ha_sen` | No Clan Oda Estates | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `clan_level_oda_1_jpn_ha_sen` | clan_level_oda_1_jpn_ha_sen | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `clan_level_oda_2_jpn_ha_sen` | clan_level_oda_2_jpn_ha_sen | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `clan_level_oda_3_jpn_ha_sen` | clan_level_oda_3_jpn_ha_sen | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `clan_level_takeda_0_jpn_ha_sen` | No Clan Takeda Estates | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `clan_level_takeda_1_jpn_ha_sen` | clan_level_takeda_1_jpn_ha_sen | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `clan_level_takeda_2_jpn_ha_sen` | (translation not found) (undefined) | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `clan_level_takeda_3_jpn_ha_sen` | clan_level_takeda_3_jpn_ha_sen | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `crow_castle_siege_aura_jpn_ha_sen` | Castle of the Crow Aura | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `daimyo_aura_jpn_ha_sen` | Daimyo Aura | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `daimyo_estate_hojo_levies_jpn_ha_sen` | daimyo_estate_hojo_levies_jpn_ha_sen | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `daimyo_estate_influence_jpn_ha_sen` | Daimyo Estate Influence | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `daimyo_estate_oda_levies_jpn_ha_sen` | daimyo_estate_oda_levies_jpn_ha_sen | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `daimyo_estate_takeda_levies_jpn_ha_sen` | daimyo_estate_takeda_levies_jpn_ha_sen | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `dummy_clan_level_hojo_1` | dummy_clan_level_hojo_1 | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `dummy_clan_level_hojo_2` | dummy_clan_level_hojo_2 | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `dummy_clan_level_hojo_3` | dummy_clan_level_hojo_3 | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `dummy_clan_level_oda_1` | dummy_clan_level_oda_1 | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `dummy_clan_level_oda_2` | dummy_clan_level_oda_2 | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `dummy_clan_level_oda_3` | dummy_clan_level_oda_3 | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `dummy_clan_level_takeda_1` | dummy_clan_level_takeda_1 | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `dummy_clan_level_takeda_2` | dummy_clan_level_takeda_2 | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `dummy_clan_level_takeda_3` | dummy_clan_level_takeda_3 | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `equality_temple_aura_jpn_ha_sen` | Equality Temple Gold Generation | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `equality_temple_ikko_ikki_cost_reduction_jpn_ha_sen` | equality_temple_ikko_ikki_cost_reduction_jpn_ha_sen | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `matsuri_aura_no_bonus_jpn_ha_sen` | Matsuri Aura | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `matsuri_call_yatai_jpn_ha_sen` | Redirect Yatai | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `matsuri_call_yatai_toggle_off_jpn_ha_sen` | matsuri_call_yatai_toggle_off_jpn_ha_sen | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `matsuri_sake_aura_jpn_ha_sen` | matsuri_sake_aura_jpn_ha_sen | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `nehan_conversion` | Nehan Conversion | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `player_daimyo_level_bonuses_jpn_ha_sen` | player_daimyo_level_bonuses_jpn_ha_sen | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `ryokan_aura_jpn_ha_sen` | Ryokan Healing | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `samurai_bow_jpn_ha_sen` | samurai_bow_jpn_ha_sen | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `shinobi_attack_count_jpn_ha_sen` | Torinoko Grenades | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `shinobi_spy_jpn_ha_sen` | Shinobi Scout | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `spawn_shinobi_ambush_jpn_ha_sen` | Shinobi Ambush | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `sword_hunt_bonus_jpn_ha_sen` | sword_hunt_bonus_jpn_ha_sen | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `tanegashima_tate_ability_jpn_ha_sen` | tanegashima_tate_ability_jpn_ha_sen | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `toggle_retainer_production_jpn_ha_sen` | Change Retainer Production | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `unpack_building_matsuri_jpn_ha_sen` | Unpack into Matsuri | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `yari_horse_training_jpn_ha_sen` | Yari Horse Training | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `yatai_latern_state_jpn_ha_sen` | yatai_latern_state_jpn_ha_sen | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `yatai_preservation_aura_jpn_ha_sen` | Yatai Gathering | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `yatai_set_matsuri_target_jpn_ha_sen` | Set Home Matsuri | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | buildings | `building_defense_keep_crow_discount_jpn_ha_sen` | Castle | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_defense_outpost_jpn_ha_sen` | Outpost | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_defense_palisade_gate_jpn_ha_sen` | Palisade Gate | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_defense_palisade_jpn_ha_sen` | Palisade | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_defense_tower_jpn_ha_sen` | Stone Wall Tower | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_defense_wall_gate_jpn_ha_sen` | Stone Wall Gate | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_defense_wall_jpn_ha_sen` | Stone Wall | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_econ_matsuri_jpn_ha_sen` | Matsuri | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_econ_mining_camp_jpn_ha_sen` | Forge | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_econ_wood_jpn_ha_sen` | Lumber Camp | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_house_jpn_ha_sen` | Farmhouse | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_resource_farm_jpn_ha_sen` | Farm | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_tech_university_jpn_ha_sen` | University | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_town_center_capital_jpn_ha_sen` | Capital Town Center | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_town_center_jpn_ha_sen` | Town Center | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_unit_cavalry_jpn_ha_sen` | Stable | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_unit_daimyo_estate_hojo_jpn_ha_sen` | Hojo Clan Daimyo Estate | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_unit_daimyo_estate_oda_jpn_ha_sen` | Oda Clan Daimyo Estate | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_unit_daimyo_estate_takeda_jpn_ha_sen` | Takeda Clan Daimyo Estate | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_unit_infantry_jpn_ha_sen` | Barracks | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_unit_naval_jpn_ha_sen` | Dock | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_unit_ranged_jpn_ha_sen` | Archery Range | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_unit_religious_buddhist_jpn_ha_sen` | Buddhist Temple | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_unit_siege_jpn_ha_sen` | Siege Workshop | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | technologies | `upgrade_copper_plating_jpn` | Copper Plating | core | stats only, none recorded | - |
| ok | technologies | `upgrade_econ_resource_gold_harvest_rate_2_jpn` | Specialized Pick | core | stats only, none recorded | - |
| ok | technologies | `upgrade_econ_resource_gold_harvest_rate_4_jpn` | Cupellation | core | stats only, none recorded | - |
| ok | technologies | `upgrade_econ_resource_wood_harvest_rate_2_jpn` | Double Broadax | core | stats only, none recorded | - |
| ok | technologies | `upgrade_econ_resource_wood_harvest_rate_3_jpn` | Lumber Preservation | core | stats only, none recorded | - |
| ok | technologies | `upgrade_econ_resource_wood_harvest_rate_4_jpn` | Crosscut Saw | core | stats only, none recorded | - |
| ok | technologies | `upgrade_elite_army_tactics_jpn` | Oda Tactics | core | stats only; hp read every tick | [recorder.scar:629](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L629) |
| ok | technologies | `upgrade_infantry_ranged_armor_jpn_ha_sen` | Cross Folded Armor | core | stats only, none recorded | - |
| ok | technologies | `upgrade_melee_damage_i_jpn` | Tatara | core | stats only, none recorded | - |
| ok | technologies | `upgrade_melee_damage_ii_jpn` | Hizukuri | core | stats only, none recorded | - |
| ok | technologies | `upgrade_melee_damage_iii_jpn` | Kobuse-gitae | core | stats only, none recorded | - |
| ok | technologies | `upgrade_melee_damage_iv_jpn` | Yaki-ire | core | stats only, none recorded | - |
| ok | technologies | `upgrade_temple_monk_healing_jpn_ha_sen` | Kampo Medicine | core | stats only, none recorded | - |
| ok | technologies | `upgrade_temple_monk_health_attack_jpn_ha_sen` | Nenbutsu | core | stats only; hp read every tick | [recorder.scar:629](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L629) |
| ok | technologies | `upgrade_unit_town_center_wheelbarrow_2_jpn` | Takezaiku | none_needed | Takezaiku: a technology, not a unit upgrade | [sengoku.scar:47](../../../../../gamemod/aoe4ai2/assets/scar/civs/sengoku.scar#L47) |
| ok | technologies | `upgrade_unit_town_center_wheelbarrow_3_jpn` | Fudasashi | none_needed | Fudasashi: a technology, not a unit upgrade | [sengoku.scar:48](../../../../../gamemod/aoe4ai2/assets/scar/civs/sengoku.scar#L48) |
| ok | technologies | `upgrade_yari_horse_training_jpn_ha_sen` | Horse Training | core | stats only; hp read every tick | [recorder.scar:629](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L629) |
| ok | technologies | `upgrade_yatai_farm_gather_jpn_ha_sen` | Yatai Farm Gather | core | stats only; hp read every tick | [recorder.scar:629](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L629) |
| ok | units | `unit_archer_2_jpn_ha_sen` | Yumi Ashigaru | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_archer_3_jpn_ha_sen` | Veteran Yumi Ashigaru | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_archer_4_jpn_ha_sen` | Elite Yumi Ashigaru | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_archer_levy_jpn_ha_sen` | Yumi Ashigaru Levy | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_bombard_4_jpn_ha_sen` | Bombard | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_daimyo_2_jpn_ha_sen` | Daimyo | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_daimyo_3_jpn_ha_sen` | Daimyo | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_daimyo_4_jpn_ha_sen` | Daimyo | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_handcannon_3_jpn_ha_sen` | Tanegashima Ashigaru | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_handcannon_4_jpn_ha_sen` | Elite Tanegashima Ashigaru | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_handcannon_levy_jpn_ha_sen` | Tanegashima Ashigaru Levy | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_horseman_2_jpn_ha_sen` | Yari Cavalry | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_horseman_3_jpn_ha_sen` | Veteran Yari Cavalry | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_horseman_4_jpn_ha_sen` | Elite Yari Cavalry | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_horseman_levy_jpn_ha_sen` | Yari Cavalry Levy | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_kanabo_2_jpn_ha_sen` | Kanabo Samurai | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_kanabo_3_jpn_ha_sen` | Veteran Kanabo Samurai | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_kanabo_4_jpn_ha_sen` | Elite Kanabo Samurai | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_king_1_jpn_ha_sen` | King | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_knight_3_jpn_ha_sen` | Mounted Samurai | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_knight_4_jpn_ha_sen` | Elite Mounted Samurai | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_knight_levy_jpn_ha_sen` | Mounted Samurai Levy | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_mangonel_3_jpn_ha_sen` | Mangonel | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_monk_ikko_3_jpn_ha_sen` | Ikko-ikki Monk | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_naval_combat_ship_2_jpn_ha_sen` | War Junk | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_naval_combat_warship_4_jpn_ha_sen` | Atakebune | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_naval_fireship_3_jpn_ha_sen` | Explosive Junk | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_naval_fishing_boat_2_jpn_ha_sen` | Fishing Boat | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_naval_trade_ship_3_jpn_ha_sen` | Trade Ship | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_naval_transport_ship_2_jpn_ha_sen` | Transport Ship | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_naval_war_galley_3_jpn_ha_sen` | Junk | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_ozutsu_3_jpn_ha_sen` | Early Ozutsu | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_ozutsu_4_jpn_ha_sen` | Ozutsu | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_ozutsu_codex_3_jpn_ha_sen` | Early Ozutsu (Oda Unlock) | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_ozutsu_codex_4_jpn_ha_sen` | Ozutsu (Oda Unlock) | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_ribauldequin_4_jpn_ha_sen` | Ribauldequin | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_sake_carrier_jpn_ha_sen` | Brewery Transporter | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_samurai_1_jpn_ha_sen` | Naginata Samurai | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_samurai_2_jpn_ha_sen` | Hardened Naginata Samurai | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_samurai_3_jpn_ha_sen` | Veteran Naginata Samurai | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_samurai_4_jpn_ha_sen` | Elite Naginata Samurai | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_samurai_levy_jpn_ha_sen` | Naginata Samurai Levy | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_scout_1_jpn_ha_sen` | Scout | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_shinobi_2_jpn_ha_sen` | Shinobi | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_siege_tower_3_jpn_ha_sen` | Siege Tower | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_spearman_1_jpn_ha_sen` | Spearman | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_spearman_2_jpn_ha_sen` | Hardened Spearman | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_spearman_3_jpn_ha_sen` | Veteran Spearman | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_spearman_4_jpn_ha_sen` | Elite Spearman | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_spearman_levy_jpn_ha_sen` | Spearman Levy | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_springald_3_jpn_ha_sen` | Springald | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_trade_cart_jpn_ha_sen` | Trader | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_trebuchet_4_cw_jpn_ha_sen` | Counterweight Trebuchet | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_villager_1_jpn_ha_sen` | Villager | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_workshop_ram_3_jpn_ha_sen` | Battering Ram | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_yatai_1_jpn_ha_sen` | Yatai | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_yatai_food_ship_jpn_ha_sen` | Yatai Food Trader | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |

## State-model keys

| Verdict | Key | Bound by | Read by | Code |
|---|---|---|---|---|
| ok | `yatai_berry_count` | Leader.Int | trait `^unit_yatai` | [sengoku.scar:23](../../../../../gamemod/aoe4ai2/assets/scar/civs/sengoku.scar#L23) |
| ok | `yatai_boar_count` | Leader.Int | trait `^unit_yatai` | [sengoku.scar:23](../../../../../gamemod/aoe4ai2/assets/scar/civs/sengoku.scar#L23) |
| ok | `yatai_current_generation_rate` | Leader.Float | trait `^unit_yatai` | [sengoku.scar:25](../../../../../gamemod/aoe4ai2/assets/scar/civs/sengoku.scar#L25) |
| ok | `yatai_deer_count` | Leader.Int | trait `^unit_yatai` | [sengoku.scar:23](../../../../../gamemod/aoe4ai2/assets/scar/civs/sengoku.scar#L23) |
| ok | `yatai_farm_count` | Leader.Int | trait `^unit_yatai` | [sengoku.scar:24](../../../../../gamemod/aoe4ai2/assets/scar/civs/sengoku.scar#L24) |
| ok | `yatai_fish_count` | Leader.Int | trait `^unit_yatai` | [sengoku.scar:24](../../../../../gamemod/aoe4ai2/assets/scar/civs/sengoku.scar#L24) |
| ok | `yatai_sheep_count` | Leader.Int | trait `^unit_yatai` | [sengoku.scar:24](../../../../../gamemod/aoe4ai2/assets/scar/civs/sengoku.scar#L24) |
