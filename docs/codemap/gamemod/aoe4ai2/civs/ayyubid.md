# Ayyubid (`abbasid_ha_01`)

Written by the [civ audit](../../../scripts/civ-audit.md) from [`ayyubid.scar`](../../../../../gamemod/aoe4ai2/assets/scar/civs/ayyubid.scar) and base data; rerun it rather than editing this page. Slots: [civ_plugins.md](../civ_plugins.md).

## Hooks

| Event | Blueprint | Hook | Why |
|---|---|---|---|
| on_built | `building_econ_food_control_abb_ha_01` | recheck berry | adds 100 food to the berry bushes near it when built |
| on_upgrade | `upgrade_add_economy_wing_castle_a_abb_ha_01` | recheck berry | Economic wings: the wing taken at any age-up offers a choice between options, one of which adds food to orchards, the berry bushes under a mill's influence not yet gathered out. Each wing has one blueprint per age it is taken in (dark: the Feudal age-up, feudal: Castle, castle: Imperial, imperial: the bonus wing) and per option (a, b). Every economic wing re-reads every bush, a superset that can't miss the orchard option, whichever blueprint it is. |
| on_upgrade | `upgrade_add_economy_wing_castle_b_abb_ha_01` | recheck berry | as above |
| on_upgrade | `upgrade_add_economy_wing_dark_a_abb_ha_01` | recheck berry | as above |
| on_upgrade | `upgrade_add_economy_wing_dark_b_abb_ha_01` | recheck berry | as above |
| on_upgrade | `upgrade_add_economy_wing_feudal_a_abb_ha_01` | recheck berry | as above |
| on_upgrade | `upgrade_add_economy_wing_feudal_b_abb_ha_01` | recheck berry | as above |
| on_upgrade | `upgrade_add_economy_wing_imperial_a_abb_ha_01` | recheck berry | as above |
| on_upgrade | `upgrade_add_economy_wing_imperial_b_abb_ha_01` | recheck berry | as above |

## Nothing to record (`none_needed`)

| Blueprint | Why |
|---|---|
| `upgrade_unit_religious_tithe_barn_4_abb` | Tithe Barns: a technology, not a unit upgrade |

## Veterancy

12 upgrades re-read their owner's blueprints: `upgrade_unit_archer_3`, `upgrade_unit_archer_4`, `upgrade_unit_camel_lancer_4_abb_ha_01`, `upgrade_unit_crossbowman_4`, `upgrade_unit_horseman_3`, `upgrade_unit_horseman_4`, `upgrade_unit_mamluk_3_abb_ha_01`, `upgrade_unit_mamluk_4_abb_ha_01`, `upgrade_unit_manatarms_4_abb`, `upgrade_unit_spearman_2`, `upgrade_unit_spearman_3`, `upgrade_unit_spearman_4`.

## Ledger

Every blueprint base data gives this race and fewer than half the races, and what handles it: UNACCOUNTED 41, core 105, key UNACCOUNTED 1, none_needed 1, on_built 1, on_upgrade 8. `core` is the recorder's own rule for the category; the rules and verdicts are in [civ-audit.md](../../../scripts/civ-audit.md).

## Blueprints

| Verdict | Category | Blueprint | Name | Handled by | How | Code |
|---|---|---|---|---|---|---|
| UNACCOUNTED | abilities | `camel_knight_charge_damage` | Tactical Charge | - | base data effects: unknown | - |
| UNACCOUNTED | abilities | `camel_trader_buff_abb` | Atabeg Supervision | - | base data effects: unknown | - |
| UNACCOUNTED | abilities | `ghulam_attack_abb` | Quick Strike | - | base data effects: unknown | - |
| UNACCOUNTED | abilities | `golden_age_tier_1_ha_01` | Golden Age Tier 1 | - | base data effects: unknown | - |
| UNACCOUNTED | abilities | `golden_age_tier_2_ha_01` | Golden Age Tier 2 | - | base data effects: unknown | - |
| UNACCOUNTED | abilities | `golden_age_tier_3_ha_01` | Golden Age Tier 3 | - | base data effects: unknown | - |
| UNACCOUNTED | abilities | `golden_age_tier_4_ha_01` | Golden Age Tier 4 | - | base data effects: unknown | - |
| UNACCOUNTED | abilities | `golden_age_tier_5_ha_01` | Golden Age Tier 5 | - | base data effects: unknown | - |
| UNACCOUNTED | abilities | `mamluk_swap_to_bow_weapon` | Desert Raider Bow | - | base data effects: unknown | - |
| UNACCOUNTED | abilities | `mamluk_swap_to_sword_weapon` | Desert Raider Blade | - | base data effects: unknown | - |
| UNACCOUNTED | abilities | `mamluke_anti_cavalry_aura_abb` | Camel Unease | - | base data effects: unknown | - |
| UNACCOUNTED | abilities | `mangonel_swap_to_incendiary_weapon` | Swap Weapon (Incendiary) | - | base data effects: unknown | - |
| UNACCOUNTED | abilities | `mangonel_swap_to_kinetic_weapon` | Swap Weapon (Kinetic) | - | base data effects: unknown | - |
| UNACCOUNTED | abilities | `monk_aoe_heal` | Mass Heal | - | base data effects: unknown | - |
| UNACCOUNTED | buildings | `building_wonder_age4_great_mosque_control_abb_ha_01` | Prayer Hall of Uqba | - | base data effects: none | - |
| UNACCOUNTED | technologies | `upgrade_add_culture_wing_castle_a_abb_ha_01` | Advancement
(Imperial Culture Wing) | - | base data effects: none | - |
| UNACCOUNTED | technologies | `upgrade_add_culture_wing_castle_b_abb_ha_01` | Logistics
(Imperial Culture Wing) | - | base data effects: none | - |
| UNACCOUNTED | technologies | `upgrade_add_culture_wing_dark_a_abb_ha_01` | Advancement
(Feudal Culture Wing) | - | base data effects: none | - |
| UNACCOUNTED | technologies | `upgrade_add_culture_wing_dark_b_abb_ha_01` | Logistics
(Feudal Culture Wing) | - | base data effects: none | - |
| UNACCOUNTED | technologies | `upgrade_add_culture_wing_feudal_a_abb_ha_01` | Advancement
(Castle Culture Wing) | - | base data effects: none | - |
| UNACCOUNTED | technologies | `upgrade_add_culture_wing_feudal_b_abb_ha_01` | Logistics
(Castle Culture Wing) | - | base data effects: none | - |
| UNACCOUNTED | technologies | `upgrade_add_culture_wing_imperial_a_abb_ha_01` | Advancement
(Bonus Culture Wing) | - | base data effects: none | - |
| UNACCOUNTED | technologies | `upgrade_add_culture_wing_imperial_b_abb_ha_01` | Logistics
(Bonus Culture Wing) | - | base data effects: none | - |
| UNACCOUNTED | technologies | `upgrade_add_military_wing_castle_a_abb_ha_01` | Reinforcement
(Imperial Military Wing) | - | base data effects: none | - |
| UNACCOUNTED | technologies | `upgrade_add_military_wing_castle_b_abb_ha_01` | Master Smiths
(Imperial Military Wing) | - | base data effects: none | - |
| UNACCOUNTED | technologies | `upgrade_add_military_wing_dark_a_abb_ha_01` | Reinforcement
(Feudal Military Wing) | - | base data effects: none | - |
| UNACCOUNTED | technologies | `upgrade_add_military_wing_dark_b_abb_ha_01` | Master Smiths
(Feudal Military Wing) | - | base data effects: none | - |
| UNACCOUNTED | technologies | `upgrade_add_military_wing_feudal_a_abb_ha_01` | Reinforcement
(Castle Military Wing) | - | base data effects: none | - |
| UNACCOUNTED | technologies | `upgrade_add_military_wing_feudal_b_abb_ha_01` | Master Smiths
(Castle Military Wing) | - | base data effects: none | - |
| UNACCOUNTED | technologies | `upgrade_add_military_wing_imperial_a_abb_ha_01` | Reinforcement
(Bonus Military Wing) | - | base data effects: none | - |
| UNACCOUNTED | technologies | `upgrade_add_military_wing_imperial_b_abb_ha_01` | Master Smiths
(Bonus Military Wing) | - | base data effects: none | - |
| UNACCOUNTED | technologies | `upgrade_add_trade_wing_castle_a_abb_ha_01` | Bazaar
(Imperial Trade Wing) | - | base data effects: none | - |
| UNACCOUNTED | technologies | `upgrade_add_trade_wing_castle_b_abb_ha_01` | Advisors
(Imperial Trade Wing) | - | base data effects: none | - |
| UNACCOUNTED | technologies | `upgrade_add_trade_wing_dark_a_abb_ha_01` | Bazaar
(Feudal Trade Wing) | - | base data effects: none | - |
| UNACCOUNTED | technologies | `upgrade_add_trade_wing_dark_b_abb_ha_01` | Advisors
(Feudal Trade Wing) | - | base data effects: none | - |
| UNACCOUNTED | technologies | `upgrade_add_trade_wing_feudal_a_abb_ha_01` | Bazaar
(Castle Trade Wing) | - | base data effects: none | - |
| UNACCOUNTED | technologies | `upgrade_add_trade_wing_feudal_b_abb_ha_01` | Advisors
(Castle Trade Wing) | - | base data effects: none | - |
| UNACCOUNTED | technologies | `upgrade_add_trade_wing_imperial_a_abb_ha_01` | Bazaar
(Bonus Trade Wing) | - | base data effects: none | - |
| UNACCOUNTED | technologies | `upgrade_add_trade_wing_imperial_b_abb_ha_01` | Advisors
(Bonus Trade Wing) | - | base data effects: none | - |
| UNACCOUNTED | technologies | `upgrade_mil_infantry_support_abb_ha_01` | Infantry Support | - | base data effects: none | - |
| UNACCOUNTED | technologies | `upgrade_siege_carpentry_abb_ha_01` | Siege Carpentry | - | base data effects: none | - |
| ok | abilities | `cambulance_speed_aura_abb_ha_01` | Field Support | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `how_influence_abb` | House of Wisdom Influence | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `infantry_support_aura_abb_ha_01` | Infantry Support | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `mass_heal_passive_abb_ha_01` | Passive Mass Heal | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `naval_hold_unload` | Unload Garrison | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `siege_carpentry_abb_ha_01` | Structural Reinforcements | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `trade_cart_transform_to_villager_abb_ha_01` | Villager | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `trade_wing_manager_abb_ha_01` | trade_wing_manager_abb_ha_01 | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `trade_wing_trader_food_2_abb_ha` | Buy Food | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `trade_wing_trader_food_3_abb_ha` | Buy Food | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `trade_wing_trader_food_4_abb_ha` | Buy Food | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `trade_wing_trader_skirmisher_2_abb_ha` | Hire Bedouin Skirmisher | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `trade_wing_trader_skirmisher_3_abb_ha` | Hire Bedouin Skirmisher | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `trade_wing_trader_skirmisher_4_abb_ha` | Hire Bedouin Skirmisher | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `trade_wing_trader_stone_2_abb_ha` | Buy Stone | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `trade_wing_trader_stone_3_abb_ha` | Buy Stone | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `trade_wing_trader_stone_4_abb_ha` | Buy Stone | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `trade_wing_trader_swordmaster_2_abb_ha` | Hire Bedouin Swordsman | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `trade_wing_trader_swordmaster_3_abb_ha` | Hire Bedouin Swordsman | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `trade_wing_trader_swordmaster_4_abb_ha` | Hire Bedouin Swordsman | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `trade_wing_trader_trader_2_abb_ha` | Hire Trader | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `trade_wing_trader_trader_3_abb_ha` | Hire Trader | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `trade_wing_trader_trader_4_abb_ha` | Hire Trader | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `trade_wing_trader_villager_2_abb_ha` | Hire Villager | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `trade_wing_trader_villager_3_abb_ha` | Hire Villager | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `trade_wing_trader_villager_4_abb_ha` | Hire Villager | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `trade_wing_trader_wood_2_abb_ha` | Buy Wood | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `trade_wing_trader_wood_3_abb_ha` | Buy Wood | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `trade_wing_trader_wood_4_abb_ha` | Buy Wood | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | abilities | `villager_transform_to_trade_cart_abb_ha_01` | Trader | core | re-reads its executer | [recorder.scar:1313](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1313) |
| ok | buildings | `building_defense_keep_control_abb_ha_01` | Keep | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_defense_outpost_control_abb_ha_01` | Outpost | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_defense_palisade_abb_ha_01` | Palisade | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_defense_palisade_gate_abb_ha_01` | Palisade Gate | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_defense_tower_abb_ha_01` | Stone Wall Tower | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_defense_wall_abb_ha_01` | Stone Wall | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_defense_wall_gate_abb_ha_01` | Stone Wall Gate | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_econ_food_control_abb_ha_01` | Mill | on_built | hook: recheck berry | [ayyubid.scar:23](../../../../../gamemod/aoe4ai2/assets/scar/civs/ayyubid.scar#L23) |
| ok | buildings | `building_econ_market_control_abb_ha_01` | Market | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_econ_mining_camp_control_abb_ha_01` | Mining Camp | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_econ_wood_control_abb_ha_01` | Lumber Camp | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_house_control_abb_ha_01` | House | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_house_of_wisdom_control_abb_ha_01` | House of Wisdom | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_resource_farm_control_abb_ha_01` | Farm | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_tech_unit_infantry_control_abb_ha_01` | Blacksmith | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_tech_university_control_abb_ha_01` | Madrasa | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_town_center_abb_ha_01` | Town Center | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_town_center_capital_abb_ha_01` | Capital Town Center | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_unit_cavalry_control_abb_ha_01` | Stable | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_unit_infantry_control_abb_ha_01` | Barracks | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_unit_naval_abb_ha_01` | Dock | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_unit_ranged_control_abb_ha_01` | Archery Range | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_unit_religious_control_abb_ha_01` | Mosque | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | buildings | `building_unit_siege_control_abb_ha_01` | Siege Workshop | core | polled as its owner's building; its construction re-reads the owner | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889), [recorder.scar:1300](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L1300) |
| ok | technologies | `upgrade_add_economy_wing_castle_a_abb_ha_01` | Growth
(Imperial Economic Wing) | on_upgrade | hook: recheck berry | [ayyubid.scar:35](../../../../../gamemod/aoe4ai2/assets/scar/civs/ayyubid.scar#L35) |
| ok | technologies | `upgrade_add_economy_wing_castle_b_abb_ha_01` | Industry
(Imperial Economic Wing) | on_upgrade | hook: recheck berry | [ayyubid.scar:36](../../../../../gamemod/aoe4ai2/assets/scar/civs/ayyubid.scar#L36) |
| ok | technologies | `upgrade_add_economy_wing_dark_a_abb_ha_01` | Growth
(Feudal Economic Wing) | on_upgrade | hook: recheck berry | [ayyubid.scar:31](../../../../../gamemod/aoe4ai2/assets/scar/civs/ayyubid.scar#L31) |
| ok | technologies | `upgrade_add_economy_wing_dark_b_abb_ha_01` | Industry
(Feudal Economic Wing) | on_upgrade | hook: recheck berry | [ayyubid.scar:32](../../../../../gamemod/aoe4ai2/assets/scar/civs/ayyubid.scar#L32) |
| ok | technologies | `upgrade_add_economy_wing_feudal_a_abb_ha_01` | Growth
(Castle Economic Wing) | on_upgrade | hook: recheck berry | [ayyubid.scar:33](../../../../../gamemod/aoe4ai2/assets/scar/civs/ayyubid.scar#L33) |
| ok | technologies | `upgrade_add_economy_wing_feudal_b_abb_ha_01` | Industry
(Castle Economic Wing) | on_upgrade | hook: recheck berry | [ayyubid.scar:34](../../../../../gamemod/aoe4ai2/assets/scar/civs/ayyubid.scar#L34) |
| ok | technologies | `upgrade_add_economy_wing_imperial_a_abb_ha_01` | Growth
(Bonus Economic Wing) | on_upgrade | hook: recheck berry | [ayyubid.scar:37](../../../../../gamemod/aoe4ai2/assets/scar/civs/ayyubid.scar#L37) |
| ok | technologies | `upgrade_add_economy_wing_imperial_b_abb_ha_01` | Industry
(Bonus Economic Wing) | on_upgrade | hook: recheck berry | [ayyubid.scar:38](../../../../../gamemod/aoe4ai2/assets/scar/civs/ayyubid.scar#L38) |
| ok | technologies | `upgrade_camel_archer_comp_bow_abb` | Phalanx | core | stats only, none recorded | - |
| ok | technologies | `upgrade_infantry_kill_bonus_abb_ha_01` | Sultan's Mamluks | core | stats only, none recorded | - |
| ok | technologies | `upgrade_naval_teak_masts_abb` | Teak Masts | core | stats only; hp read every tick | [recorder.scar:629](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L629) |
| ok | technologies | `upgrade_scout_los_increase_abb_ha_01` | Spyglass | core | stats only, none recorded | - |
| ok | technologies | `upgrade_unit_religious_tithe_barn_4_abb` | Tithe Barns | none_needed | Tithe Barns: a technology, not a unit upgrade | [ayyubid.scar:57](../../../../../gamemod/aoe4ai2/assets/scar/civs/ayyubid.scar#L57) |
| ok | units | `unit_archer_2_abb_ha_01` | Archer | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_archer_3_abb_ha_01` | Veteran Archer | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_archer_4_abb_ha_01` | Elite Archer | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_bombard_4_abb_ha_01` | Bombard | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_camel_rider_3_abb_ha_01` | Camel Rider | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_camel_rider_4_abb_ha_01` | Elite Camel Rider | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_cannon_4_abb_ha_01` | Cannon | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_crossbowman_3_abb_ha_01` | Crossbowman | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_crossbowman_4_abb_ha_01` | Elite Crossbowman | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_culverin_4_abb_ha_01` | Culverin | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_handcannon_4_abb_ha_01` | Handcannoneer | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_horseman_2_abb_ha_01` | Horseman | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_horseman_3_abb_ha_01` | Veteran Horseman | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_horseman_4_abb_ha_01` | Elite Horseman | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_javelin_2_abb_ha_01` | Bedouin Skirmisher | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_king_1_abb_ha_01` | King | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_knight_3_abb_ha_01` | Camel Lancer | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_knight_4_abb_ha_01` | Elite Camel Lancer | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_mamluk_2_abb_ha_01` | Desert Raider | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_mamluk_3_abb_ha_01` | Veteran Desert Raider | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_mamluk_4_abb_ha_01` | Elite Desert Raider | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_manatarms_3_abb_ha_01` | Ghulam | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_manatarms_4_abb_ha_01` | Elite Ghulam | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_mangonel_3_abb_ha_01` | Manjaniq | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_monk_3_cambulance_abb_ha_01` | Dervish | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_naval_combat_ship_2_abb_ha_01` | Baghlah | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_naval_combat_warship_4_abb_ha_01` | Xebec | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_naval_dhow_2_abb_ha_01` | Dhow | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_naval_fireship_3_abb_ha_01` | Explosive Dhow | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_naval_fishing_boat_2_abb_ha_01` | Fishing Boat | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_naval_scout_2_abb_ha_01` | Scout Ship | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_naval_trade_ship_3_abb_ha_01` | Trade Ship | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_naval_transport_ship_2_abb_ha_01` | Transport Ship | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_pirate_abb_ha_01` | Bedouin Swordsman | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_ram_tower_3_abb_ha_01` | Tower of the Sultan | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_ribauldequin_4_abb_ha_01` | Ribauldequin | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_scout_1_abb_ha_01` | Scout | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_spearman_1_abb_ha_01` | Spearman | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_spearman_2_abb_ha_01` | Hardened Spearman | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_spearman_3_abb_ha_01` | Veteran Spearman | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_spearman_4_abb_ha_01` | Elite Spearman | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_springald_3_abb_ha_01` | Springald | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_trade_camel_abb_ha_01` | Atabeg | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_trade_cart_abb_ha_01` | Trade Caravan | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_trebuchet_4_cw_abb_ha_01` | Counterweight Trebuchet | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_trebuchet_4_tr_abb_ha_01` | Traction Trebuchet | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_villager_1_abb_ha_01` | Villager | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |
| ok | units | `unit_workshop_ram_3_abb_ha_01` | Battering Ram | core | polled as its owner's squad | [recorder.scar:889](../../../../../gamemod/aoe4ai2/assets/scar/recorder.scar#L889) |

## State-model keys

| Verdict | Key | Bound by | Read by | Code |
|---|---|---|---|---|
| UNACCOUNTED | `golden_age_level_abb` | LocalPlayer.Float | - | - |
