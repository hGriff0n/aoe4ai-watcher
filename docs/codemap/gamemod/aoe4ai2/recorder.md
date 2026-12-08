# Recorder

`gamemod/aoe4ai2/assets/scar/recorder.scar` records a game for Phase 1: `lobby.json` during loading, then one tick file (`tick_NNN.json`) per 0.125 s of game time holding what changed in the game state since the previous tick. Errors go to their own files ([Errors](#errors)). Building and reloading are in [building.md](../../../building.md#mod).

The tick files hold the full game state, through fog: folded together they give the whole game, with each item's `visible` saying which players see it ([Visibility](#visibility)). Narrowing it to one player's view is the reader's job. `selected`, `on_screen` and `view` are the local player's only.

`schemas/tick.schema.json` is the JSON Schema of both files (`$defs` `lobby` and `tick`), the contract between the recorder and the gameshim's `TickFileReader`. The recorder's mod tests and the package's test recorder files check every file against it, so a change to the output fails the tests until the schema and this page are updated with it.

Every ID the recorder writes is a string, as a JSON object key is: player, squad and entity IDs in keys, in values such as `owner` and `gather_target`, and in event payloads.

## Output location

`Misc_WriteFile` only writes under `scratch:` (`Documents/My Games/Age of Empires IV/Scratch/`) and returns 0 bytes without raising on any other path, so a bad path loses data silently.

On init (`AoE4AI_OnInit`) the recorder increments the counter `Scratch/aoe4ai/last_game.txt` and writes the game's files to `Scratch/aoe4ai/game_NNNN/` under the new number, starting with a `{}` placeholder `lobby.json`. `AoE4AI_GetGameDir()` returns that folder's `scratch:` path, for other modules such as [agent_wait.md](agent_wait.md). If writing the counter or the placeholder returns 0 bytes, the scarlog shows `[AOE4AI] no writable scratch path; recorder disabled` nothing is recorded and `AoE4AI_GetGameDir()` returns nil. On success `AoE4AI_Start` shows `[AOE4AI] recording to <dir>, <n> events subscribed, ring <ring>`, `<ring>` being the [ring size](#ring-size) in use.

Deleting the counter restarts numbering at `0001` and overwrites old games. The Watcher reads the counter before this init to name and create the game's folder, so the recorder's counter rule and the init's timing are a contract with it ([gameshim.md](../../aoe4ai/watcher.md#agent-processes)). `TickFileReader` skips older files in a reused folder ([gameshim.md](../../aoe4ai/gameshim.md#tickfilereader)).

If building `lobby.json` raises, it keeps its `{}` placeholder and the message goes to `errors_lobby.json` ([Errors](#errors)). A field that fails to read is omitted.

### Ring size

`AoE4AI_Start` reads the ring size from the text datastore `aoe4ai_recorder` (`Game_LoadTextDataStore`, then `Game_RetrieveTableData`), the file `Documents/My Games/Age of Empires IV/Users/<profile>/datastore/aoe4ai_recorder.rlt`. Its `ring` field must be a whole number from 0; when the file, the field or a valid value is missing, the recorder uses `RING_DEFAULT` (256) and logs `[AOE4AI] no ring in datastore aoe4ai_recorder; using 256`. It is read at every game's start, so a change applies from the next game. The Watcher writes the field on startup (`python -m aoe4ai --ring-size`, [gameshim.md](../../aoe4ai/watcher.md#recorder-settings)), and the `aoe4ai` package's `config.RING_SIZE` default must match `RING_DEFAULT`.

## `lobby.json`

Written by `AoE4AI_OnInit`, so the agent can start planning during loading. Players arrive with tick 1.

The map name is not recorded: We have not found a SCAR method for getting it (`getmapname` is documented but absent from the actual environment). For generated maps the game logs it in `Documents/My Games/Age of Empires IV/warnings.log` as `MapGen -- Generating with layout <name>` (e.g. `dry_arabia`); take the last such line before `lobby.json` appears. The mod can't read that file itself, since `Misc_ReadFile` is confined to `scratch:`.

| Field | Type | Meaning |
|---|---|---|
| `local_player` | string | Player ID of the human at this machine: whose selection, screen and camera are recorded, and the only key of `selected` and `on_screen` ([Entity fields](#entity-fields)) |
| `map.width`, `map.length` | number | Map size in world units, the bounds for item positions. `view` positions can fall outside them |

## `tick_NNN.json`

Ticks are numbered from 1. Tick `n` goes to `tick_<n % ring>.json`, zero-padded to at least three digits, where `ring` is the [ring size](#ring-size): with the default 256 (32 s of game time), tick 256 overwrites `tick_000.json` and tick 257 `tick_001.json`. With ring 0 there is no ring: tick `n` goes to `tick_<n>.json` (`tick_257.json`) and is never overwritten. The overwrite is the only rotation; the recorder never reads or deletes tick files, so with a ring a game folder holds at most `ring` tick files, `lobby.json` and the errors files. A reader identifies a tick by its `tick` field, never by the file name, and must read each ring file before the recorder laps it. Polling starts in `AoE4AI_Start`; nothing before game start is recorded. Polling stops at `AoE4AI_OnGameOver`, the delegate `Core_OnGameOver` calls when the win condition declares a victory: that call writes one last tick (the defeat and anything else since the previous tick), and no tick follows. The game runs on for some seconds after, until its `GAME OVER` log line, which the Watcher turns into `game_over` `match_end` ([gameshim.md](../../aoe4ai/gameshim.md)); none of that is recorded. Game time is `tick` × 0.125 s.

Each file is a [JSON merge patch](https://www.rfc-editor.org/rfc/rfc7396) onto the state built from all previous tick files, starting from `{}`. Apply the ticks in `tick` order to get the current game state. Tick 1 holds every polled item and every player; trees arrive at their first sighting ([Trees](#trees)). After that, only fields that changed are sent (see [Diff rules](#diff-rules)): a unit that moves sends `{"position": {"x": ..}}` under its ID and nothing else. A tick where nothing changed is `{"tick": n}`, so every tick still writes a file.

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
- **An unknown currency:** a `Player_GetResources` key the recorder doesn't know gives `unknown currency <name>`, once per game. Add it to `CURRENCIES` and the schema's `allResources` to record it.

### Diff rules

The recorder keeps the state it has sent (`sent`), builds the current state in the same layout each tick, and writes the patch between them (`changed`). Once the write lands it applies the patch to `sent` (`commit`). An item's current-state tables are reused and emptied at its next read (`parts`), and every item not read this tick shares one table (`unchanged`), so `commit` copies values into `sent` and nothing may keep a reference to them across ticks.

- **A key missing from the current state** was not read, such as a wild animal's fields between its reads or a read that raised. Nothing is sent and the reader keeps its value.
- **`NULL`** means none, such as `garrison` when the squad isn't garrisoned. It is sent as `null` once, when the reader holds a value, so the reader deletes the key. A table the reader doesn't hold yet is sent without its `NULL` keys: a squad first seen ungarrisoned has no `garrison` key.
- **`complete(t)`** marks a table that lists every key it has, so a key the reader holds that `t` lacks is sent as `null`. `members` and `rally` use it: a dead member is removed, and a rally that loses its `target` removes it.
- **`STEP`**: a number under the key `x`, `y` or `z` (anywhere: positions, `camera_center`, `rally.position`) is sent once it is `POS_STEP` (0.5) or more from the last sent value; `zoom`, `orbit` and `view_angle` at `VIEW_STEP` (0.1). The value is rounded to 0.1 (`PRECISION`), not to the step, so slow drift adds up and the reader sees where the item is to 0.1. Any other value is sent when it differs at all, so a number sent often is rounded first (resources and `hp` to 1).

`json()` writes an empty Lua table as `{}`.

### Player fields

Each tick reads every field of every player.

| Field | Type | Meaning |
|---|---|---|
| `name` | string | Display name; joins the players named in the game's log ([gameshim.md](../../aoe4ai/watcher.md#sessionstate)) |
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

### Entity fields

`visible`, `selected` and `on_screen` are per-player maps keyed by player ID. `visible` has a key for every player; `selected` and `on_screen` only the local player's (`lobby.json` `local_player`).

| Field | Kinds | Type | Meaning |
|---|---|---|---|
| `owner` | squad, building | string | Owning player ID. Absent for resource nodes and trees |
| `blueprint` | all | string | Blueprint name. See [Blueprint re-reads](#blueprint-re-reads) for when a change is sent |
| `position` | all | `{x, z}` | Ground position; see `STEP` in [Diff rules](#diff-rules). Height is not recorded. A garrisoned squad sits at its building's centre. A building doesn't move, so its position is read only when its blueprint is ([Blueprint re-reads](#blueprint-re-reads)) |
| `hp` | squad, building, node | `{current, max}` | Health, rounded to 1; summed over members for a squad |
| `visible` | all | `{<player>: boolean}` | Whether the player can see the item; teammates always share a value ([Visibility](#visibility)). A tree's key turns `true` at that team's first sighting and stays `true`: trees don't move, and the fog still shows them |
| `selected` | squad, building, node | `{<player>: boolean}` | Whether the item is in the local player's selection. The whole selection is read once a tick (`Misc_GetSelectedSquads`/`Misc_GetSelectedEntities`); absent when it can't be read |
| `on_screen` | squad, building, node | `{<player>: boolean}` | Whether the item is on the local player's screen (`Misc_IsSquadOnScreen`/`Misc_IsEntityOnScreen`) |
| `resource` | squad, node, tree, farm | `{current, max}` | Resource left to gather (`Entity_GetRemainingResourceDepositAmount`, on a squad's first member), rounded to 1; 0 for a squad that isn't a deposit. A farm is a building whose blueprint contains `farm`; its food is read as a node's is (see [Resource nodes](#resource-nodes)). A herded sheep stays a squad at 0 HP as a carcass, and this is its food. `max` is the largest amount read, since no API gives a deposit's starting amount and a live sheep may read 0 first. A deposit usually only shrinks, but some gain under certain conditions: a farm refills as it is worked, Abbasid, Ayyubid and Sultanate mills and the Ayyubid Growth wings add to berry bushes, and the Ottoman Twin Minaret Medrese regrows its bushes. `current` then rises, and `max` with it when it passes the largest amount read. A herded animal's (a `gaia_` squad) is read every tick. Any other squad's never changes from its first read, so it is read only when its blueprint is ([Blueprint re-reads](#blueprint-re-reads)). A node's and a tree's only at the times in [Resource nodes](#resource-nodes) and [Trees](#trees) |
| `garrison` | squad | string | ID of the building or squad (a ship, a ram) the squad is garrisoned in. Absent when it isn't |
| `held_item` | squad | integer | Slot items carried (`Squad_GetSlotItemCount`), such as a relic |
| `gather_target` | squad | string | ID of the node, tree or carcass the squad's first member is gathering (`Entity_GetStateTreeTargeting_EntityTarget`, slot `COMMITTED_RESOURCE_DEPOSIT`). Absent when the slot is empty. It follows a villager onto the next tree with no new order, and is absent while the villager walks to a drop-off |
| `state_model` | squad, building, node | `{<key>: number}` | The [item keys](#item-keys) of the item's blueprint. A key that can't be read is absent |
| `members` | squad | `{<entity>: true}` | Member entity IDs; a dead member is sent as `null`. Only the first member (`Squad_GetFirstEntity`) is listed, plus a packed building's own entity; most squads have one member. See [Open questions](#open-questions) |
| `rally` | building | `{position, target}` | Where the building's units go: a position `{x, z}`, and the target's ID while the order's squad or entity exists. Absent when there is none. See [Rally points](#rally-points) |

`garrison`, `gather_target` and `rally.target` give an entity that belongs to a player's squad, such as a herded sheep's carcass or a packed building, by its squad ID: the key it has under `entities` (`item_id`). A world-owned animal or carcass (deer, boar, wild sheep) is a node, given by its entity ID. Which one applies goes by the squad's owner (`World_OwnsSquad`), not the entity's: a herded sheep's carcass entity is world-owned while its squad is the player's (game_0035).

### View

Polled every tick. These are local-only reads, so they must not feed anything synchronized between machines.

| Field | Source | Meaning |
|---|---|---|
| `camera_center` | `Misc_GetScreenCenterPosition` | `{x, y, z}`, the ground point at the centre of the screen |
| `zoom` | `Camera_GetZoomDist` | Camera distance |
| `orbit` | `Camera_GetOrbit` | Camera rotation around `camera_center` |
| `view_angle` | `Camera_GetDeclination` | Camera tilt |

### Visibility

Squads and buildings of every player, and the polled resource nodes, are read in full each tick, in sight or not; wild animals every 2 s and carcasses as in [Resource nodes](#resource-nodes). Trees have their own pass ([Trees](#trees)).

At start the recorder groups the players by `Player_GetTeam` into `teams`, each with one player (`rep`) whose sight stands for the team, since allies share sight. Each read fills `visible` for every team: `true` for the owner's team, otherwise `Player_CanSeeSquad`/`Player_CanSeeEntity` on the team's `rep`, written under every teammate's key (`fill_visible`). A node has no owner, so every team is checked. The grouping isn't written out; a reader rebuilds it from `players[p].team`.

An item first polled sends all its fields. An item gone from the game, in sight or not, is `null` under its ID from that tick, e.g. `"1000005164": null`, and the reader deletes its held state for that ID. `null` only means the item left the polled list; it does not give a cause.

A garrisoned squad stays on the polled list: it sends `garrison` and its position, not `null`.

### What is polled

Each player's `Player_GetSquads` squads are reported as squads. Each entity in `Player_GetEntities` is sorted:

- **In a squad** (`Entity_GetSquad`), such as a packed Mongol building: reported as that squad, under its squad ID, and listed in its `members`. Unpacking ends that squad (`null`) and the building appears under its own ID.
- **Visual or marker:** not a building (`Entity_IsBuilding`) and at 0 HP, such as viz entities, scout falcons and dummies. Not reported. Carcasses and trees are world entities, so this rule doesn't reach them.
- **Anything else:** reported as a building.

World entities are read once, at game start, into the resource nodes and the trees.

### Resource nodes

Resource nodes are world entities whose blueprint starts with one of `NODE_PREFIXES` (`resource_`, `gaia_`, `relic`, `holy_site`, `building_trade_post`), excluding minimap `dummy` markers. A captured animal stops being a node (`null`) and appears as its new owner's squad.

A node spawned after game start, such as a Cifte Minareli Medrese orchard or a High Trade House deer, isn't in that list. When a squad's `gather_target` names an entity that isn't polled, is world-owned or isn't in a squad (a wild animal is a world-owned squad's member), and has a node blueprint, the recorder adds it to the polled nodes, so it appears from the next tick. Such a node can belong to a player rather than the world, so a node stays polled while it is world-owned or has no squad. One that no squad gathers is never added, except what a landmark in `SPAWNERS` spawns. No spawn event fires for those, so at each of the landmark's pulses ([Landmark pulses](#landmark-pulses)), on an `every` cadence, `AoE4AI_Landmarks` lists the world's nodes within `radius` of it whose blueprint contains `match`, and adds any not yet polled:

| Landmark | `match` | `every` | `radius` | Stops |
|---|---|---|---|---|
| Twin Minaret Medrese | `cifte_orchard` | 10 s | 20 | once it has found the 4 orchards it grows, one by one about 40 s apart |
| High Trade House | `deer` | 60 s, its spawn cadence | 30 | when the landmark is gone |

The pulse timings were measured on a Meditation Gardens. If a spawner's timer runs differently, a node is found up to one cadence late, or a deer not at all if it has wandered out of `radius` by then; a hunted one is still added as a gather target.

#### Landmark pulses

A Meditation Gardens and each `SPAWNERS` landmark act on pulses, each landmark on its own cadence: Meditation Gardens 30 s, High Trade House 60 s, Twin Minaret Medrese 10 s. Counted by `World_GetGameTime` from the landmark's `GE_ConstructionComplete`, the first pulse is 0.5 s after it (`PULSE_FIRST`) and the later ones 0.375 s (`PULSE_OFFSET`) past each cadence mark: for the gardens 30.375 s, 60.375 s and so on, as measured in game_0062. The recorder acts on the first tick at or after each pulse.

The gardens' pulses and the landmark searches run in the `AoE4AI_Landmarks` rule, every tick after that tick's poll, so what it reads is sent the tick after. The first Meditation Gardens or `SPAWNERS` landmark to complete starts the rule; it removes itself once no gardens, landmark or queued read is left, and `AoE4AI_OnGameOver` removes it too.

Every node except a wild animal is read each tick. A node's `resource` is read only:

- at its first poll;
- once a second (`REFRESH_TICKS`, 8 ticks), by the `AoE4AI_RefreshNodes` rule, for every node or farm that some squad, any player's, had as its `gather_target` during that second. The same rule re-reads gathered trees (see [Trees](#trees)). Each tick adds its targets to a list; the rule swaps the list for an empty one and reads the nodes in it, and the next tick sends any change;
- at the same refresh, while nobody gathers it, for a farm, Byzantine olive grove (`building_resource_farm_byz`) or Twin Minaret Medrese orchard (`refills`) whose last read was below its `max`, until a read finds it full again. Farms and olive groves refill as they are worked; an orchard regrows to full on a 120 s cycle, gathered out or not, keeping its ID. A farm reads 0 while it is built, so its `GE_ConstructionComplete` also puts it on that list;
- once, at the next refresh, for every berry bush and orchard after a `GE_ConstructionComplete` of a mill in `BERRY_MILLS` (Abbasid, Ayyubid and Sultanate), which adds 100 food to the bushes near it, or a `GE_UpgradeComplete` of an Ayyubid Growth economic wing in `ORCHARD_UPGRADES`, which adds food to the orchards, the berry bushes under a mill's influence that aren't gathered out (Feudal: +50, Castle: +100).
- for the nodes and trees a Meditation Gardens (Zhu Xi's Legacy) grows, not at the refresh but on their own schedule: at each of its pulses ([Landmark pulses](#landmark-pulses), `GARDEN_PULSE` 30 s cadence), 12 times (`GARDEN_PULSES`). Each pulse adds +6% of a gold, stone or berry node's amount at completion and +2.5% of a tree's. At completion the recorder lists the world's gold, stone, berry and other non-animal nodes and trees within `GARDEN_RADIUS` (40 units: its 8-tile aura at 4 units a tile, plus the landmark's half-width) with each one's amount then. Each pulse adds them to a queue, and each tick reads up to `QUEUE_READS` (32) of it, oldest first, so a large pulse spreads over the ticks after it. A node still at its amount at completion on the second pulse's read is out of reach: it is dropped from later pulses and the scarlog shows `[AOE4AI] Meditation Gardens <id>: node <id> unchanged by its second pulse; dropped`. The first pulse's read isn't used for this: if the first boost lands before the amounts at completion are read, a node in reach matches them then too. The nodes are listed once, at completion, whatever any team can see. A tree is read only once it has been reported ([Trees](#trees)).

A wild animal is a node whose blueprint starts with `gaia_huntable` or `gaia_herdable` and doesn't contain `corpse` (`is_animal`), such as a deer, boar, wolf or unclaimed sheep. It is read, sight check included, once every `ANIMAL_TICKS` (16 ticks, 2 s), on the ticks where its ID mod 16 equals `tick` mod 16; tick 1 reads every one. On other ticks nothing is sent for it and the reader keeps its fields, so a move, sighting or loss of sight shows up to 2 s late. Whether it is still there is part of that read, so a removal also shows up to 2 s late. A captured animal is dropped as a node as soon as it shows up as its new owner's squad's first member. A killed animal stays a node under its ID, as a carcass to gather: once a read finds it at 0 hp or with a `corpse` blueprint, it is read each tick until its blueprint is a corpse's, and from then on only on the tick after a gather refresh found it gathered, which also sends it as gone once gathered out. It is otherwise never read again, so its `visible` and `on_screen` stay as they were at that read.

### Trees

Any world entity at game start that isn't a node and whose blueprint contains none of `NOT_TREES` (`dummy`, `dynamic_spawn_marker`, `trade_post`, `deposit`, `_viz`) counts as a tree (`is_tree`). Trees share no blueprint prefix, so another map's decoration or markers can show up as trees; add the name to `NOT_TREES`.

There are too many trees to check every tick, so the trees some team hasn't seen yet are checked in 8 slices (`TREE_SLICES`), one pass per second, with `Player_CanSeeEntity` on each team's `rep` for only the teams that haven't seen that tree (`sight_tree`, which keeps the teams that have in `tree_vis`). A tree leaves the pass once every team has seen it, or once it is felled or gone.

- **First sighting by any team, or first gather by any squad, whichever comes first:** sent in full with `blueprint`, `position`, `resource` and `visible` for every player: `true` for the teams that see it then, `false` for the rest.
- **A later team's first sighting:** `{"visible": {"<its players>": true}}`.

A reported tree is re-read only while some squad has it as its `gather_target`: `AoE4AI_RefreshNodes` reads it once a second and sends any change in `resource.current`. A tree that is no longer valid or spawned, or whose `resource` is 0, is sent as `null`, whoever chopped it: a chopped-out tree can stay spawned. A felled tree isn't reported again even if a squad keeps targeting it.

Trees are never polled and never enter `sent`, so the diff rules don't apply to them.

### Blueprint re-reads

A squad or entity can change blueprint in place, keeping its ID (veterancy, wall to gate, Mongol unpacking, Jeanne d'Arc's levels). `blueprint` is cached and read again only:

- when the item is first read,
- for every item of the upgrading player, for 4 ticks (`REREAD_TICKS`) after a `GE_UpgradeComplete` for a veterancy upgrade: one named `upgrade_unit_<unit>_<tier>`, tier 2 to 5, with or without a civ suffix (`upgrade_unit_spearman_3`, `upgrade_unit_hospitaller_3_tem`). The player is the event's `executer`, or the owner of the building or squad it names; with none found, every item is re-read and the scarlog shows `[AOE4AI] no owner for <upgrade>; re-reading every blueprint`. A few techs that aren't veterancy match the name too (`upgrade_unit_religious_piety_4`) and only cost a re-read. Other upgrades re-read nothing,
- for every item of the constructing player, for 4 ticks after a `GE_ConstructionComplete`: its `player` field (`executer_owner`; the event has no `executer`); with no player, every item is re-read and the scarlog shows `[AOE4AI] no owner for GE_ConstructionComplete; re-reading every blueprint`,
- for an ability's executer, and its squad when the executer is an entity, for 4 ticks after `GE_AbilityExecuted`. Jeanne's levels 2 and 4 fire only this.

A `gaia_` item (a wild or herded animal, or its carcass) reads its blueprint whenever it is read, since an animal turns into a corpse with no event. A killed wild animal is read each tick until its blueprint is a corpse's ([Resource nodes](#resource-nodes)).

The triggers come from the event listeners, before the spam rules, so these three events must stay in `EVENTS`. A change with none of these triggers is not sent. A building's `position` and a non-`gaia_` squad's `resource` are read on the same triggers.

### Civ state

Some civs keep bars, counters and flags in a state model, on the player or on their buildings and units, not in `Player_GetResources`. Each key has a kind, which picks the getter (`STATE_MODEL`) and how the value is sent:

| Kind | Getter | Sent as |
|---|---|---|
| `float`, `int` | `*_GetStateModelFloat`/`Int` | The number, rounded to 1 in `resources.progress_bars` and to 0.01 (`ITEM_STEP`) on items, since item values such as `UI_Progress` are fractions |
| `bool` | `*_GetStateModelBool` | 1 or 0 |
| `player`, `entity`, `squad` | `*_GetStateModelPlayerTarget`/`EntityTarget`/`SquadTarget` | The target's ID |

The engine has no string getter, so a string key can't be added. A key that can't be read (the getter raises or returns nil) is omitted. Keys come from the official HUD (`hudresources.xaml`) or official SCAR; `civ_audit.py` (in aoe4-ai) lists the official ones the recorder doesn't read and checks recorded games against these tables.

#### Player keys

For each player the recorder merges `PROGRESS_ALL` with its own race's entry in `PROGRESS` at its first read, and reads those keys each tick, sent in that player's `resources.progress_bars` by the state-model key. Race variants (`abbasid_ha_01`, `chinese_ha_01`, `hre_ha_01`, `mongol_ha_gol`, `sultanate_ha_tug` and the rest) have no entry, so only `PROGRESS_ALL` is read for them; whether they share the base civ's keys is unconfirmed.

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

#### Item keys

`ITEM_KEYS` lists {Lua pattern on the blueprint name, key → kind}. An item reads the keys of every pattern its `blueprint` matches, each sent under the item's `state_model`, such as `entities["123"].state_model.cistern_network_level_byz`, and diffed like any other field. A squad reads on its first member entity, the HUD's `Leader`; an entity reads on itself. Every polled item is read, whatever its owner's race. Patterns come from base-data blueprint names; those marked inferred are guesses from base data about which blueprint carries the key.

| Pattern | Key | Kind | Meaning |
|---|---|---|---|
| `^building_` | `Relic_Count` | float | Relics garrisoned in the building |
| `^building_` | `UI_Progress` | float | Fill of the building's HUD progress bar, 0 to 1 |
| `^building_` | `show_self_repairing_ui` | float | Nonzero while the HUD shows the building repairing itself |
| `^building_` | `entity_state_gather_stone` | bool | Whether the HUD shows the building gathering stone |
| `^building_` | `healing_count` | int | Above 0 while the building heals nearby units (the HUD's heal buff). Units that heal aren't read |
| `cistern` | `cistern_network_level_byz` | int | Cistern network level |
| `varangian_warcamp` | `varangian_warcamp_spawning`, `_spawning_timer`, `_unit_index` | bool, float, int | Whether the Varangian warcamp is spawning, its timer, and the unit it spawns |
| `guild_hall` | `guild_hall_resource_bank_fre`, `guild_hall_resource_type_fre` | float | The guild hall's banked amount and the resource it banks |
| `prefecture_chi_ha_01` | `jiangnan_tower_unit_index` | int | The index the HUD switches a Jiangnan tower's display on, read on the Zhu Xi prefecture landmark (inferred) |
| `outpost_mal`, `landmarka_mal` | `tolls_max` | float | Toll cap of a Malian toll outpost; the HUD shows the tolls panel only when it is set (inferred) |
| `^unit_official` | `additional_carry_gold_amount` | float | Tax gold the official carries |
| `^building_.*_chi` | `additional_carry_gold_amount` | float | Tax gold the Chinese building holds (official `chinesetrainingconditions.scar` reads it on buildings) |
| `^unit_yatai` | `yatai_berry_count` … `yatai_sheep_count` (berry, boar, deer, farm, fish, sheep) | int | Food sources counted around the yatai |
| `^unit_yatai` | `yatai_current_generation_rate` | float | The yatai's current generation rate |

### Rally points

A rally point set on a building is a `GE_EntityCommandIssued` with `command` `CMD_RallyPoint` (`EntityCommandType(12)`), the building as `entity`, and a `target` that is a position `{x, y, z}`, a resource node `{entity, bp}` or a squad such as a sheep `{squad, bp}`. A group order gives one event per building. The recorder keeps each building's last such event, before the spam rules, as its `rally`. `position` is always set: the order's position, or the target's, followed while the state holds the target. `target` is set when the order names a live squad or entity, under the ID the state reports it by (a deer's squad becomes its entity).

No getter returns a rally target's ID, so a rally no event reported (a script's, or an AI player's, which fire no command events) is read back with `Entity_GetRallyPointPositions(e).position1` as a `position`.

`target` is removed once the target is gone, from the state (a felled tree, a used-up node) or from the game (`Entity_IsValid` and `Squad_IsValid` both false), and `position` stays where the target was last. Villagers produced after that walk to the spot and gather from a node of the same resource nearby, or idle if there is none. The getter reads nothing for such a rally (game_0038).

A script sets one with `LocalCommand_EntityPos(player, egroup, CMD_RallyPoint, pos)` or `EGroup_SetRallyPoint(egroup, pos)` (a wrapper that takes a position only); `LocalCommand_EntityEntity(player, egroup, CMD_RallyPoint, target_egroup)` may set an entity target, which is untested.

### Events

Only the events in `EVENTS` are recorded: research, construction, production, income, trade, abilities, kills and commands, the ones that show what the state can't. `GE_SquadSpawn` and `GE_EntitySpawn` aren't: they fire for neither High Trade House deer nor Twin Minaret Medrese orchards. Each is registered with `Rule_AddGlobalEvent`; one that is missing or raises logs `[AOE4AI] event_sub FAIL <name>`. `GE_Ping` and `GE_BroadcastMessage` are registered on their own and recorded under `events` like the others, without the spam rules. `GE_BroadcastMessage` is the channel behind `Command_PlayerBroadcastMessage`, so it can carry script traffic; whether player chat arrives on it is unconfirmed. To find the payload of another event, or test a different registration scope, run the [dump mod](../aoe4dump/dump.md#events), which records them all.

Every event received is recorded, whoever it names, except the two kinds of spam below.

Payload values are converted as they arrive, since the engine may reuse the context after the callback. A payload that fails to convert is recorded as `{"error": "<message>"}`.

A player, squad or entity can arrive as a handle (a table with a per-kind metatable, or userdata) or as a bare ID table, `{PlayerID = n}`, `{SquadID = n}` or `{EntityID = n}` with no other key; all forms are recorded the same way (`HANDLES`). `bp` and `squad` are added for a squad or entity still in the game; one already gone when the event arrives, such as a victim, gets its ID only. A world-owned one (`World_OwnsSquad`, `World_OwnsEntity`), such as a tree, deposit, wild animal or trade post, has no player owner. `squad` is absent for an entity with no squad, such as a building.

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

- `GE_AbilityExecuted` identical to one received within 1.125 s (`ABILITY_REPEAT`). Always-on abilities such as `mill_influence_eng` and `wool_industries_lan` repeat on the same entity every tick or every second. Two events are identical when every field has the same handle ID, blueprint name, position or value (`ability_key`), read from the raw event, so spam is never copied.
- `GE_PlayerAddResource` with every resource 0.

### Lost writes

`sent` and the buffered `events`, `executed_script` and tree changes only advance when `Misc_WriteFile` reports bytes written, so a failed write's changes go out in the next tick instead of being lost. A write that reports success but never lands is not detected.

### Open questions

- **Squad members:** `Player_GetEntities` leaves out entities in squads (the `.api` doc, confirmed in game_0035), and the dumped API has no getter for a squad's other members, so a squad with more than one member lists only its first.
- **Ground-targeted abilities:** for the local player, where Synchronized Shot (`yeoman_synchronized_lan`) or a conversion is aimed is only in the events. For an opponent it needs command events, which don't fire for AI players. A human opponent is untested.
