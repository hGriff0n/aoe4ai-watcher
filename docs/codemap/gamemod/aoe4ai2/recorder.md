# Recorder

`gamemod/aoe4ai2/assets/scar/recorder.scar` records a game: `lobby.json` during loading, then one tick file (`tick_NNN.json`) per 0.125 s of game time holding what changed in the game state since the previous tick. Errors go to their own files ([Errors](#errors)), and the map's terrain is written once ([terrain.md](terrain.md)). Building and reloading are in [building.md](../../../building.md#mod).

The tick files hold the full game state, through fog: folded together they give the whole game, with each item's `visible` saying which players see it ([Visibility](#visibility)). Narrowing it to one player's view is the reader's job. `selected`, `on_screen` and `view` are the local player's only.

`schemas/tick.schema.json` is the JSON Schema of these files (`$defs` `lobby`, `tick` and `terrain`), the contract between the recorder and the gameshim's `TickFileReader`. The recorder's mod tests and the package's test recorder files check every file against it, so a change to the output fails the tests until the schema and this page are updated with it.

Every ID the recorder writes is a string, as a JSON object key is: player, squad and entity IDs in keys, in values such as `owner` and `gather_target`, and in event payloads.

## Output location

`Misc_WriteFile` only writes under `scratch:` (`Documents/My Games/Age of Empires IV/Scratch/`) and returns 0 bytes without raising on any other path, so a bad path loses data silently.

On init (`AoE4AI_OnInit`) the recorder increments the counter `Scratch/aoe4ai/last_game.txt` and writes the game's files to `Scratch/aoe4ai/game_NNNN/` under the new number, starting with `{}` placeholders for `lobby.json` and [`terrain.json`](terrain.md). `AoE4AI_GetGameDir()` returns that folder's `scratch:` path, for other modules such as [agent_wait.md](agent_wait.md). If writing the counter or the `lobby.json` placeholder returns 0 bytes, the scarlog shows `[AOE4AI] no writable scratch path; recorder disabled`; nothing is recorded and `AoE4AI_GetGameDir()` returns nil. On success `AoE4AI_Start` shows `[AOE4AI] recording to <dir>, <n> events subscribed, ring <ring>`, `<ring>` being the ring size in use ([Settings](#settings)).

Deleting the counter restarts numbering at `0001` and overwrites old games. The Watcher reads the counter before this init to name and create the game's folder, so the recorder's counter rule and the init's timing are a contract with it ([watcher.md](../../aoe4ai/watcher.md#agent-processes)). `TickFileReader` skips older files in a reused folder ([gameshim.md](../../aoe4ai/gameshim.md#tickfilereader)).

If building `lobby.json` raises, it keeps its `{}` placeholder and the message goes to `errors_lobby.json` ([Errors](#errors)). A field that fails to read is omitted.

### Settings

`AoE4AI_Start` reads its settings from the text datastore `aoe4ai_recorder` (`Game_LoadTextDataStore`, then `Game_RetrieveTableData`), the file `Documents/My Games/Age of Empires IV/Users/<profile>/datastore/aoe4ai_recorder.rlt`. It is read at every game's start, so a change applies from the next game. The scarlog shows the switches in use as `[AOE4AI] enable_tick_export=<bool> process_command_scripts=<bool>`.

| Field | Type | Meaning |
|---|---|---|
| `ring` | integer | The ring size, a whole number from 0 ([`tick_NNN.json`](#tick_nnnjson)). When the file, the field or a valid value is missing, the recorder uses `_RING_DEFAULT` (256) and logs `[AOE4AI] no ring in datastore aoe4ai_recorder; using 256`. The Watcher writes it on startup (`python -m aoe4ai --ring-size`, [watcher.md](../../aoe4ai/watcher.md#recorder-settings)), and the `aoe4ai` package's `config.RING_SIZE` default must match `_RING_DEFAULT` |
| `enable_tick_export` | boolean | `false` stops the tick, errors and terrain files, for when another reader supplies the game state. On unless `false`. The Watcher writes it on startup, `false` with `--disable-tick-export` |
| `process_command_scripts` | boolean | `false` stops the [command scripts](commands.md): `cmd_<seq>_<seat>.scar` files are left in the game folder unrun and no `executed_script` is sent. On unless `false`. The Watcher writes it on startup, `false` with `--disable-command-scripts` |

With `enable_tick_export` off, `AoE4AI_Start` writes no tick from its `AoE4AI_Step` rule and returns before loading the civ plugins or subscribing events, so no pulse rule starts, the scarlog has no `recording to` line, and `AoE4AI_OnGameOver` writes no last tick. `AoE4AI_OnInit` still runs, so the game folder, `last_game.txt`, `lobby.json` and `AoE4AI_GetGameDir()` work as usual, and with them the agent wait ([agent_wait.md](agent_wait.md)). With `process_command_scripts` on, `AoE4AI_Step` still runs the command scripts ([commands.md](commands.md#scripts)).

## `lobby.json`

Written by `AoE4AI_OnInit`, so the agent can start planning during loading. The players' fields arrive with tick 1.

The map name is not recorded: We have not found a SCAR method for getting it (`getmapname` is documented but absent from the actual environment). For a generated map the game logs it ([session logs](../../../game-files.md#session-logs)); take the last `layout` line before `lobby.json` appears. The mod can't read the log itself, since `Misc_ReadFile` is confined to `scratch:`.

| Field | Type | Meaning |
|---|---|---|
| `local_player` | string | Player ID of the human at this machine: whose selection, screen and camera are recorded, and the only key of `selected` and `on_screen` ([Entity fields](#entity-fields)) |
| `seats` | object | Seat number (`"1"` to `"n"`, the player's `World_GetPlayerAt` number) → player ID, the key of a tick's `players`, for every player, agent seat or not: `{"1": "1003", "2": "1005"}`. Must use the same lookup as `commands.scar` uses for a script's `P` ([commands.md](commands.md#scripts)), or an Agent sees one player's view and commands another |
| `map.width`, `map.length` | number | Map size in world units, the bounds for item positions. `view` positions can fall outside them |

## `tick_NNN.json`

Ticks are numbered from 1. Tick `n` goes to `tick_<n % ring>.json`, zero-padded to at least three digits, where `ring` is the [ring size](#settings): with the default 256 (32 s of game time), tick 256 overwrites `tick_000.json` and tick 257 `tick_001.json`. With ring 0 there is no ring: tick `n` goes to `tick_<n>.json` (`tick_257.json`) and is never overwritten. The overwrite is the only rotation; the recorder never reads or deletes tick files, so with a ring a game folder holds at most `ring` tick files, `lobby.json` and the errors files. A reader identifies a tick by its `tick` field, never by the file name, and must read each ring file before the recorder laps it. Polling starts in `AoE4AI_Start`; nothing before game start is recorded. Polling stops at `AoE4AI_OnGameOver`, the delegate `Core_OnGameOver` calls when the win condition declares a victory: that call writes one last tick (the defeat and anything else since the previous tick), and no tick follows. The game runs on for some seconds after, until its `GAME OVER` log line, which the Watcher turns into `game_over` `match_end` ([watcher.md](../../aoe4ai/watcher.md#signals)); none of that is recorded. Game time is `tick` × 0.125 s.

Each file is a [JSON merge patch](https://www.rfc-editor.org/rfc/rfc7396) onto the state built from all previous tick files, starting from `{}`. Apply the ticks in `tick` order to get the current game state. Tick 1 holds every polled item and every player; trees arrive at their first sighting ([Trees](#trees)). After that, only fields that changed are sent (see [Diff rules](#diff-rules)): a unit that moves sends `{"position": {"x": ..}}` under its ID and nothing else. The exception is a player's `explored` rows, which are [sent again](terrain.md#explored-ground) unchanged. A tick where nothing changed is `{"tick": n}`, so every tick still writes a file.

| Field | Type | Meaning |
|---|---|---|
| `tick` | integer | Sequence number; a missing number means a write was lost, and its changes are resent in the next file |
| `players` | object | Player ID → changed [player fields](#player-fields). Absent when no player changed |
| `entities` | object | Squad, building, resource node and tree ID → changed [entity fields](#entity-fields), or `null` once gone. Absent when none changed. See [Visibility](#visibility) and [What is polled](#what-is-polled) |
| `view` | object | What the player is looking at; see [View](#view). Absent when unchanged |
| `events` | object | `GE_*` name → payloads received since the last written tick. Not a merge patch: each entry is delivered once. Absent when none. See [Events](#events) |
| `executed_script` | string array | Names of the [command scripts](commands.md) run since the last written tick, `cmd_<seq>_<seat>`, at most one per seat per tick. The Agent's `CommandScriptWriter` deletes its scripts up to each name's `seq`. Not a merge patch: each name is delivered once. Absent when none |

### Errors

A tick's errors are a string array (`$defs/errors`) in `errors_NNNNNN.json`, named by the tick's number zero-padded to six digits (not its ring slot), written just before its tick file and only when there are any. `errors_lobby.json` holds the message when building `lobby.json` raised.

- **A command script's errors** are prefixed with its name ([commands.md](commands.md#errors)); they go to the tick that ran it.
- **A raise during the poll** gives its message, and that tick has no `players`, `view` or polled `entities`: their changes are sent in a later tick.
- **An unknown currency:** a `Player_GetResources` key no civ plugin lists gives `unknown currency <name>`, once per game. Add it to a plugin's `currencies` ([civ_plugins.md](civ_plugins.md)) and the schema's `allResources` to record it.
- **Unknown civ content:** a `GE_ConstructionComplete` of a blueprint containing `landmark` or `wonder` with no `on_built` hook gives `unknown landmark <bp>`, and a `GE_UpgradeComplete` of an upgrade shaped like veterancy (`upgrade_unit_<unit>_<tier 2-5>`, with or without a suffix) with no `on_upgrade` hook or `veterancy` entry gives `unknown upgrade <bp>`. Only the plugins of the races in the game count, and a blueprint one of them lists in `none_needed` or `parts`, claims in `mechanics`, or matches with a `traits` rule that has `keys` and a pattern with no wildcard (one naming its blueprints, such as `prefecture_chi_ha_01`) isn't reported. Each is reported once per game, in the errors of the tick after the event. It marks civ content no plugin covers yet, new in a patch or not audited; see [civ_plugins.md](civ_plugins.md#adding-a-civ-mechanic).

### Diff rules

The recorder keeps the state it has sent (`sent`), builds the current state in the same layout each tick, and writes the patch between them (`_Changed`). Once the write lands it applies the patch to `sent` (`_Commit`). An item's current-state tables are reused and emptied at its next read (`parts`), and every item not read this tick shares one table (`unchanged`), so `_Commit` copies values into `sent` and nothing may keep a reference to them across ticks.

- **A key missing from the current state** was not read, such as a wild animal's fields between its reads or a read that raised. Nothing is sent and the reader keeps its value.
- **`_NULL`** means none, such as `garrison` when the squad isn't garrisoned. It is sent as `null` once, when the reader holds a value, so the reader deletes the key. A table the reader doesn't hold yet is sent without its `_NULL` keys: a squad first seen ungarrisoned has no `garrison` key.
- **`_Complete(t)`** marks a table that lists every key it has, so a key the reader holds that `t` lacks is sent as `null`. `members`, `rally`, `contents`, `carried_resources`, `order` and `capture` use it: a dead member is removed, and a rally that loses its `target` removes it.
- **`_List(t)`** marks an array, sent whole when it differs, since a merge patch can't change part of one; `queue`, `pending_orders` and `unit_orders` use it. `sent` holds it as text (`_ListText`), so the values must be strings without a comma, or orders `{type, target, position}`.
- **`_STEP`**: a number under the key `x`, `y` or `z` (anywhere: positions, `camera_center`, `rally.position`) is sent once it is `_POS_STEP` (0.5) or more from the last sent value; `zoom`, `orbit` and `view_angle` at `_VIEW_STEP` (0.1). The value is rounded to 0.1 (`_PRECISION`), not to the step, so slow drift adds up and the reader sees where the item is to 0.1. Any other value is sent when it differs at all, so a number sent often is rounded first (resources and `hp` to 1).

`_Json()` writes an empty Lua table as `{}`, and an empty `_List` as `[]`.

### Player fields

Each tick reads every field of every player.

| Field | Type | Meaning |
|---|---|---|
| `name` | string | Display name. Join to the players in the game's log through [`seats`](#lobbyjson) ([watcher.md](../../aoe4ai/watcher.md#sessionstate)) |
| `race` | string | Civilization name |
| `team` | integer | Team number; equal values are allies, who share sight and one value in each item's `visible` |
| `alive` | boolean | Whether the player is still in the game |
| `age` | integer | Current age, from 1 |
| `population.current` | integer | Personnel population (`CT_Personnel`) |
| `population.max` | integer | Current population cap from houses and town centres (`Player_GetCurrentPopulationCap`, `CT_Personnel`). `RT_Popcap` reads 0 in game |
| `resources.food`, `wood`, `gold`, `stone` | integer | Stockpiles, rounded to 1 |
| `resources.merc_byz` | integer | Olive oil for the Byzantines, silver for the Macedonians |
| `resources.command` | integer | Ottoman vizier points waiting to be spent: 1 while a point waits, 0 once spent |
| `resources.action`, `militia_hre` | integer | Read from `Player_GetResources`; meaning unknown |
| `resources.progress_bars` | object | The player's civ's [state-model keys](#player-keys) by key |
| `explored` | object | The ground the player's team has ever seen, `{"12": "0011110…"}`: a row number to one digit per cell, 1 explored and 0 not. Rows and columns are ordered as `terrain.json`'s, in cells of its `explored_cell` (8 m). A missing row has nothing explored in it. Rows are also sent again unchanged. See [Explored ground](terrain.md#explored-ground) |

### Entity fields

`visible`, `selected` and `on_screen` are per-player maps keyed by player ID. `visible` has a key for every player; `selected` and `on_screen` only the local player's (`lobby.json` `local_player`).

| Field | Kinds | Type | Meaning |
|---|---|---|---|
| `owner` | squad, building, holy site | string | Owning player ID. `null` or absent for a [holy site](#holy-sites) the world owns; absent for other resource nodes and trees |
| `blueprint` | all | string | Blueprint name. See [Blueprint re-reads](#blueprint-re-reads) for when a change is sent |
| `position` | all | `{x, z}` | Ground position; see `_STEP` in [Diff rules](#diff-rules). Height is not recorded. A garrisoned squad sits at its building's centre. A building doesn't move, so its position is read only when its blueprint is ([Blueprint re-reads](#blueprint-re-reads)) |
| `hp` | squad, building, node | `{current, max}` | Health, rounded to 1; summed over members for a squad |
| `visible` | all | `{<player>: boolean}` | Whether the player can see the item; teammates always share a value ([Visibility](#visibility)). A tree's key turns `true` at that team's first sighting and stays `true`: trees don't move, and the fog still shows them |
| `selected` | squad, building, node | `{<player>: boolean}` | Whether the item is in the local player's selection. The whole selection is read once a tick (`Misc_GetSelectedSquads`/`Misc_GetSelectedEntities`); absent when it can't be read |
| `on_screen` | squad, building, node | `{<player>: boolean}` | Whether the item is on the local player's screen (`Misc_IsSquadOnScreen`/`Misc_IsEntityOnScreen`) |
| `resource` | squad, node, tree, farm | `{current, max}` | Resource left to gather from the item, not what a gatherer carries (`carried_resources`) (`Entity_GetRemainingResourceDepositAmount`, on a squad's first member), rounded to 1; 0 for a squad that isn't a deposit. A farm is a building with the `farm` [trait](#blueprint-traits); its food is read as a node's is (see [Resource nodes](#resource-nodes)). A herded sheep stays a squad at 0 HP as a carcass, and this is its food. `max` is the largest amount read, since no API gives a deposit's starting amount and a live sheep may read 0 first. A deposit usually only shrinks, but some gain under certain conditions: a farm refills as it is worked, Abbasid, Ayyubid and Sultanate mills and the Ayyubid economic wings add to berry bushes, and the Ottoman Twin Minaret Medrese regrows its bushes. `current` then rises, and `max` with it when it passes the largest amount read. The [civ plugins](civ_plugins.md)' [hooks](#civ-plugin-hooks) have the recorder re-read those. A herded animal's (a `gaia_` squad) is read every tick. Any other squad's never changes from its first read, so it is read only when its blueprint is ([Blueprint re-reads](#blueprint-re-reads)). A node's and a tree's only at the times in [Resource nodes](#resource-nodes) and [Trees](#trees) |
| `garrison` | squad | string | ID of the building (`Squad_IsInHoldEntity`) or squad, such as a ram or a ship (`Squad_IsInHoldSquad`), the squad is garrisoned in. Absent when it isn't |
| `contents` | squad, building | `{<id>: true}` | IDs, as in `entities`, of what is inside or carried: the squads whose `garrison` names this item (`_FillContents`), and the relic or carcass a unit carries, a node with no `garrison` ([Orders and loads](#orders-and-loads)). One that leaves is sent as `null`; absent when there is nothing. Look a key up rather than assume its kind |
| `queue` | building | string array | Blueprint names of the units and upgrades in the production queue, the one in production first. Sent whole when it changes; absent when empty. Up to 1 s late. See [Production queues](#production-queues) |
| `held_item` | squad | integer | Slot items carried (`Squad_GetSlotItemCount`). A relic or a carcass isn't one: it is in `contents` |
| `carried_resources` | squad | `{<resource>: integer}` | What a gatherer carries, such as `{"wood": 5}`, rounded to 1; absent when it carries none. See [Orders and loads](#orders-and-loads) |
| `order` | squad | `{type, target, position}` | What the unit does now, whoever ordered it. `type` is `idle`, `move`, `attack_move`, `attack`, `gather`, `drop_off`, `build`, `garrison` (walking to a building to go in) or `ability`; `target` is the ID of what it works on or walks to, and `position` where it walks when that is no item. `null` when not known, or inside something. See [Orders and loads](#orders-and-loads) |
| `pending_orders` | squad | array of `{type, target or position}` | The orders command scripts gave the unit that it hasn't got to, in turn, sent whole when they change. `[]` is none; `null` or absent is not known, such as after a player's order. See [Pending orders](#pending-orders) |
| `gather_target` | squad | string | ID of the node, tree or carcass the squad's first member is gathering (`Entity_GetStateTreeTargeting_EntityTarget`, slot `COMMITTED_RESOURCE_DEPOSIT`). Absent when the slot is empty. It follows a villager onto the next tree with no new order, and is absent while the villager walks to a drop-off |
| `state_model` | squad, building, node | `{<key>: number or string}` | The [item keys](#item-keys) of the item's blueprint. A key that can't be read is absent |
| `members` | squad | `{<entity>: true}` | Member entity IDs; a dead member is sent as `null`. Only the first member (`Squad_GetFirstEntity`) is listed, plus a packed building's own entity; most squads have one member. See [Open questions](#open-questions) |
| `rally` | building | `{position, target}` | Where the building's units go: a position `{x, z}`, and the target's ID while the order's squad or entity exists. The first point only, when more are shifted behind it. Absent when there is none. See [Rally points](#rally-points) |
| `unit_orders` | building | as `pending_orders` | The orders a command script set for each unit the building produces. Only recorded: no unit gets them. Absent when there are none. See [Unit orders](#unit-orders) |
| `capture` | holy site | `{<player>: number}` | How far each player's capture is, such as `{"1006": 0.5}`. Absent when nobody is capturing. See [Holy sites](#holy-sites) |

`garrison`, `gather_target`, the targets of `rally`, `order`, `pending_orders` and `unit_orders`, and the [target keys](#civ-state) of a state model give an entity that belongs to a player's squad, such as a herded sheep's carcass or a packed building, by its squad ID: the key it has under `entities` (`item_id`). A world-owned animal or carcass (deer, boar, wild sheep) is a node, given by its entity ID. Which one applies goes by the squad's owner (`World_OwnsSquad`), not the entity's: a herded sheep's carcass entity is world-owned while its squad is the player's (game_0035).

### View

Polled every tick. These are local-only reads, so they must not feed anything synchronized between machines.

| Field | Source | Meaning |
|---|---|---|
| `camera_center` | `Misc_GetScreenCenterPosition` | `{x, y, z}`, the ground point at the centre of the screen |
| `zoom` | `Camera_GetZoomDist` | Camera distance |
| `orbit` | `Camera_GetOrbit` | Camera rotation around `camera_center` |
| `view_angle` | `Camera_GetDeclination` | Camera tilt |

### Visibility

Squads and buildings of every player, and the polled resource nodes, are read in full each tick, in sight or not, except a building's [`queue`](#production-queues); wild animals every 2 s and carcasses as in [Resource nodes](#resource-nodes). Trees have their own pass ([Trees](#trees)).

At start the recorder groups the players by `Player_GetTeam` into `teams`, each with one player (`rep`) whose sight stands for the team, since allies share sight. Each read fills `visible` for every team: `true` for the owner's team, otherwise `Player_CanSeeSquad`/`Player_CanSeeEntity` on the team's `rep`, written under every teammate's key (`_FillVisible`). A node has no owner, so every team is checked. The grouping isn't written out; a reader rebuilds it from `players[p].team`.

An item first polled sends all its fields. An item gone from the game, in sight or not, is `null` under its ID from that tick, e.g. `"1000005164": null`, and the reader deletes its held state for that ID. `null` only means the item left the polled list; it does not give a cause.

A garrisoned squad stays on the polled list: it sends `garrison` and its position, not `null`.

### What is polled

Each player's `Player_GetSquads` squads are reported as squads. Each entity in `Player_GetEntities` is sorted:

- **In a squad** (`Entity_GetSquad`), such as a packed Mongol building: reported as that squad, under its squad ID, and listed in its `members`. Unpacking ends that squad (`null`) and the building appears under its own ID.
- **Visual or marker:** not a building (`Entity_IsBuilding`) and at 0 HP, such as viz entities, scout falcons and dummies. Not reported. Carcasses and trees are world entities, so this rule doesn't reach them.
- **Anything else:** reported as a building.

World entities are read once, at game start, into the resource nodes and the trees.

### Blueprint traits

What the recorder knows of a blueprint comes from its name: `_TRAITS` is a list of {Lua pattern, traits} rules, and `_BpTraits` merges the traits of every rule the name matches, then caches the result per blueprint. The civ plugins of the races in the game add their own rules ([civ_plugins.md](civ_plugins.md)), loaded in `AoE4AI_Start` before any blueprint's traits are read, so a rule can't be added later in the game.

| Trait | Rule | Effect |
|---|---|---|
| `node` | Starts with `resource_`, `gaia_`, `relic`, `holy_site` or `building_trade_post`, and doesn't contain `dummy` (a minimap marker) | A world entity with it is a [resource node](#resource-nodes) |
| `site` | Starts with `holy_site` | A node whose `owner` and `capture` are read ([Holy sites](#holy-sites)) |
| `gaia` | Starts with `gaia_` | A wild or herded animal, or its carcass: its blueprint is read at every read ([Blueprint re-reads](#blueprint-re-reads)) |
| `animal` | Starts with `gaia_huntable` or `gaia_herdable`, and doesn't contain `corpse` | A live wild animal, read on its own tick |
| `corpse` | Contains `corpse` | A killed animal's carcass |
| `tree` | Not a `node`, and contains none of `dummy`, `dynamic_spawn_marker`, `trade_post`, `deposit`, `_viz` | A world entity at game start with it is a [tree](#trees) |
| `farm` | Contains `farm` | A building whose food is read as a node's is, such as a farm or a Byzantine olive grove (`building_resource_farm_byz`) |
| `refills` | Contains `farm`; the Ottoman plugin adds `cifte_orchard` | A deposit that gains food while nobody gathers it, re-read until full |
| `berry` | Contains `berry` or `orchard` | A bush that mills and some technologies add food to |
| `keys` | Plugins only | The [item keys](#item-keys) read on the item |

Trees share no blueprint prefix, so another map's decoration or markers can show up as trees; add a rule with `not_tree` for the name.

### Resource nodes

Resource nodes are the world entities at game start with the `node` trait, plus those added later as below. A captured animal stops being a node (`null`) and appears as its new owner's squad.

A node spawned after game start, such as a Cifte Minareli Medrese orchard or a High Trade House deer, isn't among those at game start. When a squad's `gather_target` names an entity that isn't polled, is world-owned or isn't in a squad (a wild animal is a world-owned squad's member), and has a node blueprint, the recorder adds it to the polled nodes, so it appears from the next tick. Such a node can belong to a player rather than the world, so a node stays polled while it is world-owned or has no squad. One that no squad gathers is never added, except what a landmark's [spawner hook](#civ-plugin-hooks) finds: no spawn event fires for those.

#### Deferred reads

A read the recorder puts off goes on a timing wheel: `_Schedule(id, delay)` reads the item `delay` ticks from now, or keeps the earlier time when it is already due sooner, so an ID waits for one read at most. At the start of each tick, before the poll, `_DueReads` reads that tick's set: a tree's wood, a wild animal's or carcass's whole node, a building's [`queue`](#production-queues), or another node's or farm's `resource`. What it reads is sent in that tick's file. The wheel has `_WHEEL` (32) slots, so every delay must stay below 32 ticks.

Every node except a wild animal or carcass is read each tick, but its `resource` only:

- at its first poll;
- within a second (`_REFRESH_TICKS`, 8 ticks) of some squad, any player's, having it as its `gather_target` or carrying it. Each tick schedules every gather target 8 ticks ahead, so a node gathered all along is read once a second. Gathered farms and trees ([Trees](#trees)) are read the same way;
- 8 ticks after a read that found a `refills` deposit below its `max`, until a read finds it full again, whether or not anyone gathers it. Farms and olive groves refill as they are worked; a Twin Minaret Medrese orchard regrows to full on a 120 s cycle, gathered out or not, keeping its ID. A farm reads 0 while it is built, so its `GE_ConstructionComplete` schedules it too;
- when a civ plugin's hook asks for it, such as after a berry mill is built or at a Meditation Gardens pulse ([Civ plugin hooks](#civ-plugin-hooks)).

A wild animal (`animal` trait), such as a deer, boar, wolf or unclaimed sheep, is read, sight check included, at its first sight, then once every `_ANIMAL_TICKS` (16 ticks, 2 s), on the ticks where its ID mod 16 equals `tick` mod 16 (`_OwnDelay`). On other ticks nothing is sent for it and the reader keeps its fields, so a move, sighting or loss of sight shows up to 2 s late. Whether it is still there is part of that read, so a removal also shows up to 2 s late. A captured animal is dropped as a node as soon as it shows up as its new owner's squad's first member.

A killed animal stays a node under its ID, as a carcass to gather: once a read finds it at 0 hp or with a `corpse` blueprint, it is read each tick until its blueprint is a corpse's, and from then on only within a second of a squad gathering it, which also sends it as gone once gathered out. It is otherwise never read again, so its `visible` and `on_screen` stay as they were at that read.

#### Holy sites

A node with the `site` trait also sends `owner` and `capture`, read at its first poll and then once a second on its own tick by ID (`_SiteFields`). `capture` holds a player only while `Player_GetStrategicPointCaptureProgress` is strictly between 0 and 1, since it stays at 1 for the owner.

#### Pulses

A civ plugin's hook can act on a landmark's pulses (`_PulseAdd`, the hooks' [`api.pulse`](#civ-plugin-hooks)), each on its own cadence. Counted by `World_GetGameTime` from the hook's call at the landmark's `GE_ConstructionComplete`, the first pulse is 0.5 s after it (`_PULSE_FIRST`) and the later ones 0.375 s (`_PULSE_OFFSET`) past each cadence mark: on a 30 s cadence 30.375 s, 60.375 s and so on. These timings were measured on a Meditation Gardens.

The `AoE4AI_Pulses` rule runs every tick after that tick's poll and acts on the first tick at or after each pulse. A pulse's reads are scheduled on the wheel and a node it adds is polled from the next tick, so what it finds is sent in a later tick. The first `_PulseAdd` starts the rule. A landmark's pulses stop after their count, when the hook says it is done, or once the landmark is gone (`Entity_IsValid`); the rule removes itself once no pulses are left, and `AoE4AI_OnGameOver` removes it too.

### Trees

Any world entity at game start with the `tree` [trait](#blueprint-traits) counts as a tree.

There are too many trees to check every tick, so the trees some team hasn't seen yet are checked in 8 slices (`_TREE_SLICES`), one pass per second, with `Player_CanSeeEntity` on each team's `rep` for only the teams that haven't seen that tree (`_SightTree`, which keeps the teams that have in `tree_vis`). A tree leaves the pass once every team has seen it, or once it is felled or gone.

- **First sighting by any team, or first gather by any squad, whichever comes first:** sent in full with `blueprint`, `position`, `resource` and `visible` for every player: `true` for the teams that see it then, `false` for the rest.
- **A later team's first sighting:** `{"visible": {"<its players>": true}}`.

A reported tree is re-read only on the [wheel](#deferred-reads): within a second of a squad gathering it, or when a plugin's hook asks; any change in `resource.current` is sent. A tree that is no longer valid or spawned, or whose `resource` is 0, is sent as `null`, whoever chopped it: a chopped-out tree can stay spawned. A felled tree isn't reported again even if a squad keeps targeting it. A tree not yet reported isn't read by the wheel.

Trees are never polled and never enter `sent`, so the diff rules don't apply to them.

### Blueprint re-reads

A squad or entity can change blueprint in place, keeping its ID (veterancy, wall to gate, Mongol unpacking, Jeanne d'Arc's levels). `blueprint` is cached and read again only:

- when the item is first read,
- for every item of the upgrading player, for 4 ticks (`_REREAD_TICKS`) after a `GE_UpgradeComplete` for a veterancy upgrade: one in the `veterancy` list of a civ plugin of the races in the game ([civ_plugins.md](civ_plugins.md)), whichever player researched it. The player is the event's `executer`, or the owner of the building or squad it names; with none found, every item is re-read and the scarlog shows `[AOE4AI] no owner for <upgrade>; re-reading every blueprint`. Other upgrades re-read nothing: no other upgrade is known to change a blueprint (a Chinese dynasty doesn't, and a tech that raises `hp` keeps the blueprint),
- for every item of the constructing player, for 4 ticks after a `GE_ConstructionComplete`: its `player` field (`_ExecuterOwner`; the event has no `executer`); with no player, every item is re-read and the scarlog shows `[AOE4AI] no owner for GE_ConstructionComplete; re-reading every blueprint`. The event fires, naming the new blueprint on the same entity ID, when a wall is converted to a gate and when a Mongol building unpacks. Packing fires none: the building moves into a squad, and is reported as that squad ([What is polled](#what-is-polled)),
- for an ability's executer, and its squad when the executer is an entity, for 4 ticks after `GE_AbilityExecuted`. Jeanne's levels 2 and 4 fire only this.

A `gaia_` item (a wild or herded animal, or its carcass) reads its blueprint whenever it is read, since an animal turns into a corpse with no event. A killed wild animal is read each tick until its blueprint is a corpse's ([Resource nodes](#resource-nodes)).

The triggers come from the event listeners, before the spam rules, so these three events must stay in `_EVENTS`, as must `GE_EntityCommandIssued` for `rally` and `GE_SquadCommandIssued` for `pending_orders`. A change with none of these triggers is not sent. A building's `position` and a non-`gaia_` squad's `resource` are read on the same triggers.

### Civ state

Some civs keep bars, counters and flags in a state model, on the player or on their buildings and units, not in `Player_GetResources`. The keys read come from the [civ plugins](civ_plugins.md): `player_keys` on players, and `keys` [traits](#blueprint-traits) on items. Each key has a kind, which picks the getter (`_STATE_MODEL`) and how the value is sent:

| Kind | Getter | Sent as |
|---|---|---|
| `float`, `int` | `*_GetStateModelFloat`/`Int` | The number, rounded to 1 in `resources.progress_bars` and to 0.01 (`_ITEM_STEP`) on items, since item values such as `UI_Progress` are fractions |
| `bool` | `*_GetStateModelBool` | 1 or 0 |
| `player`, `entity`, `squad` | `*_GetStateModelPlayerTarget`/`EntityTarget`/`SquadTarget` | The target's ID as a string, the key the state reports it under: a packed building's entity is given by its squad ([Entity fields](#entity-fields)) |

The engine has no string getter, so a string key can't be added. A key that can't be read (the getter raises or returns nil) is omitted. Keys come from the official HUD (`hudresources.xaml`) or official SCAR; the [civ audit](../../scripts/civ-audit.md) checks recorded games against the plugins.

#### Player keys

At a player's first read the recorder merges the `player_keys` of every plugin for that player's race, `common.scar`'s included, and reads those keys each tick, sent in that player's `resources.progress_bars` by the state-model key. A race variant (`abbasid_ha_01`, `chinese_ha_01` and the rest) has its own plugin and shares no keys with its base civ's.

| Race | Key | Kind | Meaning |
|---|---|---|---|
| every race | `total_keep_count` | int | Keeps the player has. Seen for HRE and Templar; which other races set it is unconfirmed |
| `abbasid` | `golden_age_level_abb` | float | Golden Age tier |
| `chinese` | `current_dynasty_chi` | float | The dynasty in effect |
| `chinese` | `age1_wonders_built_chi` | float | Age I wonders built |
| `chinese` | `district_spec_permanent_dynasty_bonuses_chi` | bool | Permanent dynasty bonuses from district specialization |
| `chinese` | `dynasty_1_was_completed_chi` … `dynasty_3_` | bool | Whether that dynasty was completed |
| `french_ha_01` | `jeanne_d_arc_total_experience` | float | Jeanne d'Arc's experience |
| `hre` | `black_rider_count` | int | Black Riders the player has |
| `jin_dynasty` | `emissary_count_jin` | int | Emissaries the player has |
| `jin_dynasty` | `mengan_mouke_active_count_jin`, `total_mengan_mouke_emplacement_count_jin` | int | Mengan Mouke active, and emplacements built |
| `jin_dynasty` | `total_horse_count_jin` | int | Horses the player has |
| `jin_dynasty` | `mountain_gate_constructed_jin` | bool | Whether the Mountain Gate is built |
| `jin_dynasty` | `mountain_gate_karma_activation` | bool | Mountain Gate karma activation |
| `jin_dynasty` | `mountain_gate_karma_count`, `mountain_gate_karma_cap` | float | Mountain Gate karma and its cap; compare the two for how full it is |
| `lancaster` | `total_manor_count_lan` | int | Manors the player has |
| `mongol` | `silk_road_tier_1_food_bonus_mon` | float | Silk Road tier 1 food bonus |
| `mongol` | `silk_road_requirement_tier_1_mon` … `_tier_3_mon` | int | Silk Road requirement for each tier |
| `mongol` | `khan_mon` | player | The Khan; official SCAR reads it to detect his death. Which ID the player-target getter gives is unconfirmed |
| `mongol` | `khan_active_spawner_mon` | entity | The town center the Khan respawns from, by its key under `entities` |
| `ottoman` | `imperial_council_exp_ott` | float | Progress toward the next vizier point |
| `ottoman` | `imperial_council_level_ott` | float | Imperial Council level |
| `rus` | `master_hunter_bounty_total_rus` | float | Hunting bounty |
| `rus` | `master_hunter_bounty_level_1_rus` … `_level_3_rus` | float | The bounty each level needs; the levels reached are those at or below `master_hunter_bounty_total_rus` |
| `sultanate` | `scholar_count_sul`, `scholar_availability_level_sul` | int | Scholars the player has, and the scholar availability level |
| `sultanate` | `buildings_researching_sul` | int | Buildings researching |
| `sultanate` | `khilji_mosque_tier_2_sul` | bool | Whether the Khilji mosque has reached tier 2 |

A bar's maximum isn't read unless listed. A point a bar has earned and not yet spent is a resource, so it arrives with the other `Player_GetResources` keys: the Ottoman vizier point is `command`, 1 while a point waits and 0 once spent. The vizier picked is a `GE_UpgradeComplete` whose `executer` is the player, such as `upgrade_imperial_mehter_drums_ott`.

Currencies are not per race: every player's `Player_GetResources` holds every civ's, so the recorder sends every plugin's `currencies` for every player, whatever the races in the game.

#### Item keys

A plugin's `traits` rule with `keys`, {Lua pattern on the blueprint name, {keys = key → kind}}, gives the keys an item reads when its `blueprint` matches; the keys of every matching rule are read, each sent under the item's `state_model`, such as `entities["123"].state_model.cistern_network_level_byz`, and diffed like any other field. A squad reads on its first member entity, the HUD's `Leader`; an entity reads on itself. Only the plugins of the races in the game add rules, but a rule applies to every polled item it matches, whatever its owner's race. Patterns come from base-data blueprint names; those marked inferred are guesses from base data about which blueprint carries the key.

| Races | Pattern | Key | Kind | Meaning |
|---|---|---|---|---|
| every race | `^building_` | `Relic_Count` | float | Relics garrisoned in the building |
| every race | `^building_` | `UI_Progress` | float | Fill of the building's HUD progress bar, 0 to 1 |
| every race | `^building_` | `show_self_repairing_ui` | float | Nonzero while the HUD shows the building repairing itself |
| every race | `^building_` | `entity_state_gather_stone` | bool | Whether the HUD shows the building gathering stone |
| every race | `^building_` | `healing_count` | int | Above 0 while the building heals nearby units (the HUD's heal buff). Units that heal aren't read |
| `byzantine`, `byzantine_ha_mac` | `cistern` | `cistern_network_level_byz` | int | Cistern network level |
| `byzantine_ha_mac` | `varangian_warcamp` | `varangian_warcamp_spawning`, `_spawning_timer`, `_unit_index` | bool, float, int | Whether the Varangian warcamp is spawning, its timer, and the unit it spawns |
| `french`, `french_ha_01` | `guild_hall` | `guild_hall_resource_bank_fre`, `guild_hall_resource_type_fre` | float | The guild hall's banked amount and the resource it banks |
| `chinese_ha_01` | `prefecture_chi_ha_01` | `jiangnan_tower_unit_index` | int | The index the HUD switches a Jiangnan tower's display on, read on the Zhu Xi prefecture landmark (inferred) |
| `malian` | `outpost_mal`, `landmarka_mal` | `tolls_max` | float | Toll cap of a Malian toll outpost; the HUD shows the tolls panel only when it is set (inferred) |
| `chinese`, `chinese_ha_01` | `^unit_official` | `additional_carry_gold_amount` | float | Tax gold the official carries |
| `chinese`, `chinese_ha_01` | `^building_.*_chi` | `additional_carry_gold_amount` | float | Tax gold the Chinese building holds (official `chinesetrainingconditions.scar` reads it on buildings) |
| `japanese_ha_sen` | `^unit_yatai` | `yatai_berry_count` … `yatai_sheep_count` (berry, boar, deer, farm, fish, sheep) | int | Food sources counted around the yatai |
| `japanese_ha_sen` | `^unit_yatai` | `yatai_current_generation_rate` | float | The yatai's current generation rate |

### Civ plugin hooks

A [civ plugin](civ_plugins.md)'s `on_built` and `on_upgrade` hooks run at that blueprint's `GE_ConstructionComplete` or `GE_UpgradeComplete`, for any player (`_RunHooks`), as `hook(ctx, api)`: `ctx` is `{id, h, bp, owner}` for `on_built` and `{bp, owner}` for `on_upgrade`. Hooks are keyed by function value, so one function several plugins in the game list for a blueprint runs once per event. `api` (`local api`) is all a hook can do to the recorder's state, each function commented there: `refresh` and `recheck` schedule reads on the [timing wheel](#deferred-reads), `reread_owner` is a [blueprint re-read](#blueprint-re-reads), `pulse` runs on a landmark's [pulses](#pulses), and `near`, `_AddNode` and `deposit` find, poll and read nodes.

The hook makers the plugins share, `Civ_RecheckTrait`, `Civ_BerryMill`, `Civ_Spawner` and `Civ_Booster`, are in `civs/civ.scar`, documented there; each civ's page ([Civs](civ_plugins.md#civs)) groups its blueprints under the maker that handles them. A `Civ_Booster` node still at its first amount at the landmark's second pulse is out of reach, and the scarlog shows `[AOE4AI] <bp> <id>: node <id> unchanged by its second pulse; dropped`.

### Production queues

A script's or an AI player's production order fires no event, so a building's `queue` is polled: at its first sight, then once every `_QUEUE_TICKS` (8 ticks, 1 s), on its own tick by ID on the [timing wheel](#deferred-reads) (`_OwnDelay`). Whether a building has a queue (`Entity_HasProductionQueue`) is read with its blueprint ([Blueprint re-reads](#blueprint-re-reads)), and so is the queue. A farm never counts as having one, since its turns on the wheel are for its food.

The items come from `Entity_GetProductionQueueItem` for indexes 0 to `Entity_GetProductionQueueSize` - 1. Index 0 is the item in production.

### Orders and loads

What a unit does (`order`) and carries (its item in `contents`, and `carried_resources`) is read once every `_UNIT_TICKS` (8 ticks, 1 s), each unit on its own tick by ID, since no event tells of a script's or an AI player's order, a finished one or a load picked up. A unit is read sooner after a player's order or one a script [reports](commands.md#reporting-orders), 2 ticks later (a guess at when the order shows), and for 4 ticks after an ability it executes. Herded animals aren't read.

- **Carried item.** The state-model key `is_carrying_entity` says that the unit carries something, and `_CARRY`, a list of functions tried in turn, finds what: a monk's relic in the key `held_ability_target`, a scout's carcass in the state-tree slot `COMMITTED_ABILITY`. Another kind of load is one more function there. The last ID found is kept while the unit still reads as carrying, since a move empties a scout's slot while it still carries the carcass. A carried item is re-read as a gather target is ([Deferred reads](#deferred-reads)), so its `position` follows.
- **Load.** `Entity_GetResource` on the squad's first member; `Squad_GetResource` stays 0. Read only for a unit that has had a `gather_target`.
- **Order.** The first filled state-tree slot in `_ORDERS` gives the type and target. The list's order matters: a builder fills the ability slot too, and a unit on its way fills the move slot, which is read last. `CACHED_ATTACK_TARGET` isn't used, because it outlives the attack. A garrison order fills no slot of its own: the unit shows a move to the building's exact middle, where a click can't send it. So a move to a position in `centres` is written as `garrison` with the building as `target`. A script's plain `Move` to a building's exact middle reads the same.

### Pending orders

No getter shows a shifted order and no event marks one. Don't work it out from whether the unit's current order changes after the event: that is a race, as the order can finish or lag between the event and the read. Instead, command scripts report the orders they give through `AoE4AI_NoteOrder` ([commands.md](commands.md#reporting-orders)), and the recorder keeps them by item ID in the global table `AOE4AI_ORDERS`, which outlives a script.

- **Joining.** An order that isn't queued replaces the unit's list, and stays in it until the unit gets to it. A queued one joins the list when it is known, and starts one when the unit is idle; otherwise the list stays unknown.
- **Leaving.** An entry goes, with those before it, when the unit's current `order` is that one or a later one: the same target, or the same type within `_SPREAD` (5 units) of the spot. A `garrison` goes once the unit is on its way in or inside. The list empties when the unit is idle at two reads in a row; one isn't enough, since an order takes a moment to start. It goes with the unit.
- **A new unit.** Its list starts empty, so orders a script queues behind its walk to the rally point join it. After a rally by hand it stays unknown, since the player may have shifted points onto the rally that no getter gives; a rally no order explains counts as by hand. With no rally, a script's or a cleared one, it is known. `_UnitBuilt` does this at `GE_BuildItemComplete`, which must stay in `_EVENTS`.
- **Its building.** The event doesn't name it, so `_Maker` takes the owner's building whose queue is shorter than at its last read, and the nearest one when there are several. A unit queued since that read, up to 1 s, hides the building, and the list stays unknown.
- **Unknown again.** A player's order to the unit (`GE_SquadCommandIssued`) makes the list unknown, since the order may or may not have been shifted. The event of a group order names only one of its units. So the list also becomes unknown when the unit does something that is not in the list, not its last order and not what it goes on to by itself (`_Strange`, with `_OWN` listing the last, such as `drop_off` after `gather`). The first 8 ticks after an order (`_GRACE`) aren't judged.

The list can be wrong in these cases:

- An order the game refuses stays listed until the unit is idle or reaches a later one.
- A script's order that isn't reported is missing.
- Two spots within 5 units of each other count as one.
- A player's group order of the same type as the unit's current one, such as gathering another tree, isn't noticed on the units its event doesn't name.
- A player's building placement doesn't make the list unknown, because its event names no units.

### Unit orders

`unit_orders` holds the orders a command script set with `AoE4AI_SetUnitOrders` ([commands.md](commands.md#reporting-orders)) for every unit the building produces. They are apart from the building's `rally` and `queue`, and go with the building.

**They are only recorded: nothing sends them to a new unit.** Sending them belongs to the [core commands](../../../plans/specs/core-commands.md#queued-orders). In the game, queued orders come after a new unit's walk to the rally point. Only an unqueued order, given after the unit is produced and before it arrives, replaces that walk.

### Rally points

No getter returns a rally target's ID, so `rally` comes from the orders, and the building's own first rally point (`Entity_GetRallyPointPositions(e).position1`) says which of them holds (`_SettleRally`). The orders are:

- **A player's:** a `GE_EntityCommandIssued` with `command` `CMD_RallyPoint` (`EntityCommandType(12)`), the building as `entity`, and a `target` that is a position `{x, y, z}`, a resource node `{entity, bp}` or a squad such as a sheep `{squad, bp}`. A group order gives one event per building. It is read before the spam rules.
- **A script's:** it fires no event, so the script reports it with `AoE4AI_NoteOrder(..., "rally", ...)` ([commands.md](commands.md#reporting-orders)).

An order waits until the building's own point confirms it, by being within reach of where the order put the rally or of where its target is now. Reach is `_RALLY_SNAP` (0.75 units), as the game moves a click to the middle of a 1 m cell, or `_RALLY_SLACK` (5) for a rally with a target, whose point may be at a building's edge. The newest confirmed order wins. One not confirmed within `_RALLY_SETTLE` (8 ticks) is dropped: the getter gives only the first point, so a shifted click never shows. A rally onto the building itself clears it (`null`).

A point that no order explains is an AI player's rally or a script's unreported one, and is sent as a `position` with no `target`. One within 5 units of an earlier order's target keeps that target, and a shifted click on a target within 5 units of the first point replaces it. That 5 units covers every target is [unchecked in a game](../../../research/unknown_gameplay.md).

When the getter gives no point, the last order that waited out `_RALLY_SETTLE` is taken. It gives none in two cases:

- **The rally's target is gone** (game_0038), where the rally must stay.
- **The building is a town center,** always, though its rally works. So the last order wins there after about a second, a shifted click can't be told from a new rally, and a script's rally that isn't reported is missed.

`position` is always set: the order's position, or the target's, followed while the state holds the target. `target` is the ID the state reports it by (a deer's squad becomes its entity). It is removed once the target is gone, from the state (a felled tree, a used-up node) or from the game (`Entity_IsValid` and `Squad_IsValid` both false), and `position` stays where the target was last. Villagers produced after that walk to the spot and gather from a node of the same resource nearby, or idle if there is none.

A script sets a rally with `LocalCommand_EntityPos(player, egroup, CMD_RallyPoint, pos)`, `LocalCommand_EntityEntity(player, egroup, CMD_RallyPoint, target_egroup)` or `EGroup_SetRallyPoint(egroup, pos)`, a wrapper that takes a position only.

### Events

Only the events in `_EVENTS` are recorded: research, construction, production, income, trade, abilities, kills and commands, the ones that show what the state can't. `GE_SquadSpawn` and `GE_EntitySpawn` aren't: they fire for neither High Trade House deer nor Twin Minaret Medrese orchards. Each is registered with `Rule_AddGlobalEvent`; one that is missing or raises logs `[AOE4AI] event_sub FAIL <name>`. `GE_Ping` and `GE_BroadcastMessage` are registered on their own and recorded under `events` like the others, without the spam rules. `GE_BroadcastMessage` is the channel behind `Command_PlayerBroadcastMessage`, so it can carry script traffic; whether player chat arrives on it is unconfirmed. To find the payload of another event, or test a different registration scope, run the [dump mod](../aoe4dump/dump.md#events), which records them all.

Every event received is recorded, whoever it names, except the two kinds of spam below.

Payload values are converted as they arrive, since the engine may reuse the context after the callback. A payload that fails to convert is recorded as `{"error": "<message>"}`.

A player, squad or entity can arrive as a handle (a table with a per-kind metatable, or userdata) or as a bare ID table, `{PlayerID = n}`, `{SquadID = n}` or `{EntityID = n}` with no other key; all forms are recorded the same way (`_HANDLES`). `bp` and `squad` are added for a squad or entity still in the game; one already gone when the event arrives, such as a victim, gets its ID only. A world-owned one (`World_OwnsSquad`, `World_OwnsEntity`), such as a tree, deposit, wild animal or trade post, has no player owner. `squad` is absent for an entity with no squad, such as a building.

| Engine value | Recorded as |
|---|---|
| Player | `{player}`: the player ID |
| Squad | `{squad, bp}`: the squad ID and blueprint name |
| Entity | `{entity, bp, squad}`. `squad` is the ID of the squad the entity belongs to, which joins a member's events to its squad under `entities`; absent for buildings |
| Position | `{x, y, z}` |
| Blueprint | `{bp}`: the blueprint name |
| SGroup, EGroup | `{sgroup, squads}`, `{egroup, entities}`: the group name and member IDs (`{}` for an empty group) |
| Loc string | Its text |
| Other userdata | `{scartype, str}`. Enums read like `SquadCommandType(62)`; the dump's `enums.json` names them |

Two kinds of spam are dropped:

- `GE_AbilityExecuted` identical to one received within 1.125 s (`_ABILITY_REPEAT`). Always-on abilities such as `mill_influence_eng` and `wool_industries_lan` repeat on the same entity every tick or every second. Two events are identical when every field has the same handle ID, blueprint name, position or value (`_AbilityKey`), read from the raw event, so spam is never copied.
- `GE_PlayerAddResource` with every resource 0.

### Lost writes

`sent` and the buffered `events`, `executed_script` and tree changes only advance when `Misc_WriteFile` reports bytes written, so a failed write's changes go out in the next tick instead of being lost. A write that reports success but never lands is not detected.

### Open questions

- **Squad members:** `Player_GetEntities` leaves out entities in squads (the `.api` doc, confirmed in game_0035), and the dumped API has no getter for a squad's other members, so a squad with more than one member lists only its first.
- **Ground-targeted abilities:** for the local player, where Synchronized Shot (`yeoman_synchronized_lan`) or a conversion is aimed is only in the events. For an opponent it needs command events, which don't fire for AI players. A human opponent is untested.
