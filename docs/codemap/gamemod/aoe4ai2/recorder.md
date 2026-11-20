# Recorder

`gamemod/aoe4ai2/assets/scar/recorder.scar` records a game for Phase 1: `lobby.json` during loading, `init.json` with the starting game state, then one `tick_NNNNNN.json` per 0.125 s of game time holding what changed in the local player's view since the previous tick. Building and reloading are in [building.md](../../../building.md#mod).

`init.json` and the tick files are fog-filtered: `init.json` plus the ticks folded onto it gives the local player's view. `lobby.json` holds only what the lobby already shows. `events` keeps only events that name something the local team owns or can see (see [Events](#events)). `pings` and `broadcasts` are not filtered.

`gamemod/aoe4ai2/recorder.schema.json` is the JSON Schema of all three files (`$defs` `lobby`, `init` and `tick`), the contract between the recorder and the harness's game shim. The recorder's mod tests check every file they make it write against it, so a change to the output fails the tests until the schema and this page are updated with it.

## Output location

`Misc_WriteFile` only writes under `scratch:` (`Documents/My Games/Age of Empires IV/Scratch/`) and returns 0 bytes without raising on any other path, so a bad path loses data silently.

On init (`AoE4AI_OnInit`) the recorder increments the counter `Scratch/aoe4ai/last_game.txt` and writes the game's files to `Scratch/aoe4ai/game_NNNN/` under the new number, starting with a `{}` placeholder `lobby.json`. If writing the counter or the placeholder returns 0 bytes, the scarlog shows `[AOE4AI] no writable scratch path; recorder disabled` and nothing is recorded. On success it shows `[AOE4AI] recording to <dir>, <n> events subscribed`.

Deleting the counter restarts numbering at `0001` and overwrites old games. The harness doesn't read the counter: it finds the game's folder by its new `lobby.json` and skips older files in a reused folder ([gameshim.md](../../harness/gameshim.md#filestatechannel)).

If building `lobby.json` or `init.json` raises, the file is `{"error": "<message>"}` instead. A field that fails to read is omitted.

## `lobby.json`

Written by `AoE4AI_OnInit`, so the agent can start planning during loading.

The map name is not recorded: We have not found a SCAR method for getting it (`getmapname` is documented but absent from the actual environment). For generated maps the game logs it in `Documents/My Games/Age of Empires IV/warnings.log` as `MapGen -- Generating with layout <name>` (e.g. `dry_arabia`); take the last such line before `lobby.json` appears. The mod can't read that file itself, since `Misc_ReadFile` is confined to `scratch:`.

| Field | Type | Meaning |
|---|---|---|
| `local_player` | integer | Player ID of the human at this machine: the player whose view the recording shows |
| `map.width`, `map.length` | number | Map size in world units, the bounds for item positions. `view` positions can fall outside them |
| `players[]` | array | One entry per player, in `World_GetPlayerAt` order |
| `players[].id` | integer | Player ID; matches `player` in event payloads |
| `players[].name` | string | Display name |
| `players[].race` | string | Civilization name |
| `players[].team` | integer | Team number; equal values are allies |

## `init.json`

Written by `AoE4AI_Start`, after `StandardMode_Start` has run and before the first tick. It does not repeat `local_player` or `map`; read those from `lobby.json`. Other players' entries hold only the lobby fields and the units in sight. Fields marked *own* appear only on the local player's entry.

| Field | Type | Meaning |
|---|---|---|
| `gt` | number | Game time in seconds when the state was taken |
| `players[]` | array | One entry per player, in `World_GetPlayerAt` order, with the `lobby.json` player fields |
| `players[].age` | integer | *own*. Current age |
| `players[].alive` | boolean | *own*. Whether the player is still in the game |
| `players[].start` | `{x,y,z}` | *own*. Starting position; locates the base |
| `players[].resources` | object | *own*. `food`, `wood`, `gold`, `stone`, `popcap` stockpiles |
| `players[].population` | number | *own*. Current personnel population |
| `players[].max_population` | number | *own*. Maximum population cap the player can reach |
| `players[].squads[]` | array | Spawned squads in sight, then packed buildings in sight as their squads: `id`, `bp` (blueprint name), `pos` `{x,y,z}`, `health`. `id` matches `squad` in event payloads |
| `players[].entities[]` | array | Buildings in sight, same fields as `squads[]`, filtered like the tick `entities`. Squad members are not listed. `id` matches `entity` in event payloads |
| `world_entities[]` | array | Spawned world-owned entities in sight: `id`, `bp`, `pos`. Includes resources, gaia, trees and markers; the ticks sort these into nodes and trees and drop the markers |

## `tick_NNNNNN.json`

Ticks are numbered from 1 and zero-padded to six digits. Polling starts in `AoE4AI_Start`; nothing before game start is recorded.

Each file is a [JSON merge patch](https://www.rfc-editor.org/rfc/rfc7396) onto the state built from all previous tick files, starting from `{}`. Apply every file in order to get the local player's current view. Tick 1 holds every item visible at the first tick. After that, only fields that changed are sent: a unit that moves sends `{"x": .., "z": ..}` under its ID and nothing else. A tick where nothing changed is `{"gt": .., "tick": ..}`, so every tick still writes a file.

| Field | Type | Meaning |
|---|---|---|
| `tick` | integer | Sequence number; a missing file means a write was lost, and its changes are resent in the next file |
| `gt` | number | Game time in seconds at the write. Use it, not `tick`, to align with other Trace streams |
| `squads` | object | Squad ID → changed [item fields](#item-fields). Absent when no squad changed |
| `entities` | object | Entity ID → changed item fields, for buildings and resource nodes. Absent when none changed. See [Entities](#entities) |
| `trees` | object | Tree ID → `bp`, `x`, `z`, `res` at first sight, then `res` alone when it changes, or `null` once the tree is felled. Absent when none of these happened. See [Trees](#trees) |
| `player` | object | Local player ID → changed `age`, `pop` (personnel population), `max_pop`, `food`, `wood`, `gold`, `stone`, `popcap`, plus any other numeric entry of `Player_GetResources`, such as civ currencies (`merc_byz`), plus the local civ's [progress bars](#progress-bars). Resources are rounded to 1. Absent when none changed |
| `view` | object | What the player is looking at, each entry holding only the fields that changed. Absent when none changed. See [View](#view) |
| `pings` | array | Raw `GE_Ping` payloads received since the last written tick. Not a merge patch: each entry is delivered once. Absent when none. The payload shape is unconfirmed |
| `broadcasts` | array | Raw `GE_BroadcastMessage` payloads (`type`, `player`, `message`), delivered like `pings`. This is the channel behind `Command_PlayerBroadcastMessage`, so it can carry script traffic. Whether player chat arrives on it is unconfirmed, and nothing filters error messages |
| `events` | object | `GE_*` name → payloads received since the last written tick, delivered like `pings`. Absent when none. See [Events](#events) |
| `error` | string | Present instead of `squads`/`entities`/`player`/`view` when the poll raised; the changes are sent in a later tick |

### Item fields

| Field | Type | Meaning |
|---|---|---|
| `owner` | integer | Owning player ID. Absent for resource nodes |
| `bp` | string | Blueprint name. See [Blueprint re-reads](#blueprint-re-reads) for when a change is sent |
| `x`, `z` | number | Ground position, rounded to 0.5 world units (`POS_STEP`). Height is not recorded. A garrisoned squad sits at its building's centre |
| `hp` | integer | Health (summed over members for a squad) |
| `garrison` | integer or `false` | Squads only: ID of the building the squad is garrisoned in, or `false` when it isn't |
| `held` | integer | Squads only: slot items carried (`Squad_GetSlotItemCount`), such as a relic |
| `res` | number | Squads and resource nodes: resource left to gather (`Entity_GetRemainingResourceDepositAmount`, on a squad's first member), rounded to 1. A herded sheep stays a squad at 0 HP as a carcass, and this is its food. A squad's is read every tick; a node's only at the times in [Entities](#entities). Absent if the read raises |
| `gather_target` | integer or `false` | Squads only: ID of the node, tree or carcass the squad's first member is gathering (`Entity_GetStateTreeTargeting_EntityTarget`, slot `COMMITTED_RESOURCE_DEPOSIT`), `false` when the slot is empty. It follows a villager onto the next tree with no new order, and is `false` while the villager walks to a drop-off. A target that belongs to a player's squad, such as a herded sheep's carcass, is given by its squad ID, the key it has under `squads`. A world-owned animal or carcass (deer, boar, wild sheep) is a node, given by its entity ID, the key it has under `entities`. Absent if the read raises |
| `vis` | boolean | Whether the local player can see the item |
| `sel` | boolean | Whether the item is in the local player's selection (`Misc_IsSquadSelected`/`Misc_IsEntitySelected`). Absent if the read raises. Stale while `vis` is false |
| `scr` | boolean | Whether the item is on screen (`Misc_IsSquadOnScreen`/`Misc_IsEntityOnScreen`). Absent if the read raises. Stale while `vis` is false |

### Blueprint re-reads

A squad or entity can change blueprint in place, keeping its ID (veterancy, wall to gate, Mongol unpacking, Jeanne d'Arc's levels). `bp` is cached and read again only:

- when the item is first seen or comes back into sight,
- for every item, for 4 ticks (`REREAD_TICKS`) after any `GE_UpgradeComplete` or `GE_ConstructionComplete`,
- for an ability's executer, and its squad when the executer is an entity, for 4 ticks after `GE_AbilityExecuted`. Jeanne's levels 2 and 4 fire only this.

The triggers come from the event listeners, before the fog filter, so these three events must stay in `EVENTS`. A change with none of these triggers is not sent.

### Progress bars

Some civs fill a bar that the game keeps in the player's state model, not in `Player_GetResources`. At start the recorder picks the local player's race from `PROGRESS` and reads only that race's keys each tick, rounded to 1, under `player` by the state-model key:

| Race | Key | Read | Bar |
|---|---|---|---|
| `ottoman` | `imperial_council_exp_ott` | `Player_GetStateModelFloat` | Progress toward the next vizier point |
| `french_ha_01` | `jeanne_d_arc_total_experience` | `Player_GetStateModelFloat` | Jeanne d'Arc's experience |
| `rus` | `master_hunter_bounty_total_rus` | `Player_GetStateModelFloat` | Hunting bounty |

The keys are the ones official SCAR reads. A bar's maximum isn't read. A point the bar has earned and not yet spent is a resource, so it arrives with the other `Player_GetResources` keys: the Ottoman vizier point is `command`, 1 while a point waits and 0 once spent. The vizier picked is a `GE_UpgradeComplete` whose `executer` is the player, such as `upgrade_imperial_mehter_drums_ott`.

### View

Polled every tick. These are local-only reads, so they must not feed anything synchronized between machines.

| Field | Source | Fields |
|---|---|---|
| `screen_center` | `Misc_GetScreenCenterPosition` | `x`, `y`, `z`, rounded to 0.5 (`POS_STEP`) |
| `rig` | `Camera_GetZoomDist`, `Camera_GetOrbit`, `Camera_GetDeclination` | `zoom`, `orbit`, `declination`, rounded to 0.1 (`VIEW_STEP`) |

### Visibility

Squads and buildings of every player, and the world-owned resource nodes found at game start, are polled each tick. The local player's own items are always visible; everything else uses `Player_CanSeeSquad`/`Player_CanSeeEntity`.

- **Never seen:** not sent.
- **Enters sight:** every field that differs from what was last sent, plus `vis: true`. The first sighting sends all fields.
- **Leaves sight:** `{"vis": false}`, then nothing. Its other fields are not read while hidden, so the reader keeps the last seen values, growing staler with time.
- **Dies or despawns in sight:** the value under its ID is `null`, e.g. `"1000005164": null`. The reader deletes its held state for that ID. `null` only means the item left the polled list; it does not give a cause.
- **Dies or despawns while hidden:** not sent, and not sent later either: seeing the spot again doesn't remove it. The reader keeps the last seen item with `vis: false` for the rest of the game. Resource nodes are the exception, see [Entities](#entities).

A garrisoned squad stays on the polled list: it sends `garrison` and its position, not `null`.

### Entities

`Player_GetEntities` holds more than buildings, so each entity in it is sorted:

- **Packed building:** an entity with a squad (`Entity_GetSquad`), such as a packed Mongol building. It moves, so it is reported under `squads` by its squad ID. Unpacking ends that squad (`null`) and the building appears under `entities`.
- **Visual or marker:** not a building (`Entity_IsBuilding`) and at 0 HP, such as viz entities, scout falcons and dummies. Not reported. Carcasses and trees are world entities, so this rule doesn't reach them.
- **Anything else:** reported under `entities`.

Resource nodes are world entities whose blueprint starts with one of `NODE_PREFIXES` (`resource_`, `gaia_`, `relic`, `holy_site`, `building_trade_post`), excluding minimap `dummy` markers. They use the item fields of a building plus `res`, without `owner`. A captured animal stops being a node (`null`) and appears in its new owner's `squads`.

A node spawned after game start, such as a Cifte Minareli Medrese orchard, isn't in that list. When a squad's `gather_target` names an entity that isn't polled, isn't in a squad and has a node blueprint, the recorder adds it to the polled nodes, so it appears under `entities` from the next tick. Such a node can belong to a player rather than the world (inferred for the orchards, which the player-entity scan never reported in `game_0029` or `game_0030`), so a node stays polled while it is world-owned or has no squad.

Node updates are filtered by visibility. Every node is checked each tick with `Player_CanSeeEntity`, but only a node in sight is read. A hidden node sends `{"vis": false}` once and then nothing, so the reader keeps its last seen `res`.

A node's `res` is read only:

- when it comes into sight, the first time or again after being hidden, so a node mined out in fog that stays spawned at 0 sends `res: 0` then;
- once a second (`REFRESH_TICKS`, 8 ticks), by the `AoE4AI_RefreshNodes` rule, for every node in sight that some squad had as its `gather_target` during that second. The same rule re-reads gathered trees (see [Trees](#trees)). Each tick adds its targets to a list; the rule swaps the list for an empty one and reads the nodes in it, and the next tick sends any change.

So a node in sight that nobody gathers from, such as one an opponent works in fog, keeps the `res` it had when it came into sight.

A node that despawns in fog: the recorder keeps its last seen spot and sends it as `null` once `Player_CanSeePosition` sees that spot (the spot is checked at height 0). Until then the reader keeps it hidden with its stale `res`.

### Trees

Any world entity at game start that isn't a node and whose blueprint contains none of `NOT_TREES` (`dummy`, `dynamic_spawn_marker`, `trade_post`, `deposit`, `_viz`) counts as a tree (`is_tree`). Trees share no blueprint prefix, so another map's decoration or markers can show up under `trees`; add the name to `NOT_TREES`.

There are too many trees to check every tick, so the unseen ones are checked with `Player_CanSeeEntity` in 8 slices (`TREE_SLICES`), one pass per second. A tree is sent at first sight with `bp`, `x`, `z` and `res` (`Entity_GetRemainingResourceDepositAmount`, rounded to 1), and is then dropped from the pass. A visible squad's `gather_target` that names a tree the pass hasn't reached yet sends it in full that tick instead.

A seen tree is re-read only while some squad has it as its `gather_target`: `AoE4AI_RefreshNodes` reads it once a second and sends any change in `res`. A tree that is no longer valid or spawned, or whose `res` is 0, is sent as `null`: a chopped-out tree can stay spawned. A felled tree isn't reported again even if a squad keeps targeting it. A tree nobody in sight is gathering keeps its last `res`, so wood cut by a squad out of sight isn't seen.

### Open questions

- **Ground-targeted abilities:** for the local player, where Synchronized Shot (`yeoman_synchronized_lan`) or a conversion is aimed is only in the events. For an opponent it needs command events, which don't fire for AI players. A human opponent is untested.

### Lost writes

The recorder keeps the state it has sent and diffs against it. That state and the buffered `pings`/`broadcasts`/`events`/`trees` only advance when `Misc_WriteFile` reports bytes written, so a failed write's changes go out in the next tick instead of being lost. A write that reports success but never lands is not detected.

### Events

Only the events in `EVENTS` are recorded: research, construction, production, income, trade, abilities, kills and commands, the ones that show what the state can't. Each is registered with `Rule_AddGlobalEvent`; one that is missing or raises logs `[AOE4AI] event_sub FAIL <name>`. To find the payload of another event, or test a different registration scope, run the [dump mod](../aoe4dump/dump.md#events), which records them all.

An event is kept only if a top-level value of its payload is a player on the local player's team, or a live squad or entity that the local team owns or the local player can see. A squad or entity already gone when the event arrives, such as a victim, can't be checked and doesn't count, so an event is dropped when every item it names is hidden or gone, or it names none. `GE_Ping` and `GE_BroadcastMessage` have their own fields and are not filtered.

Payload values are converted as they arrive, since the engine may reuse the context after the callback:

A player, squad or entity can arrive as a handle (a table with a per-kind metatable, or userdata) or as a bare ID table, `{PlayerID = n}`, `{SquadID = n}` or `{EntityID = n}` with no other key; all forms are recorded the same way (`HANDLES`). `bp` and `squad` are added only for a squad or entity the local team owns or sees, since a visible event can also name one in fog, such as an attacker.

| Engine value | Recorded as |
|---|---|
| Player | `{player}`: the player ID |
| Squad | `{squad, bp}`: the squad ID and blueprint name |
| Entity | `{entity, bp, squad}`. `squad` is the ID of the squad the entity belongs to, which joins a member's events to `squads`; absent for buildings |
| Position | `{x, y, z}` |
| Blueprint | `{bp}`: the blueprint name |
| SGroup, EGroup | `{sgroup, squads}`, `{egroup, entities}`: the group name and member IDs |
| Loc string | Its text |
| Other userdata | `{scartype, str}`. Enums read like `SquadCommandType(62)`; the dump's `enums.json` names them |

Two kinds of spam are dropped:

- `GE_AbilityExecuted` identical to one received within 1.125 s (`ABILITY_REPEAT`). Always-on abilities such as `mill_influence_eng` and `wool_industries_lan` repeat on the same entity every tick or every second.
- `GE_PlayerAddResource` with every resource 0.

### Rally points

A rally point set on a building is a `GE_EntityCommandIssued` with `command` `CMD_RallyPoint` (`EntityCommandType(12)`), the building as `entity`, and a `target` that is a position `{x, y, z}`, a resource node `{entity, bp}` or a squad such as a sheep `{squad, bp}`. A group order gives one event per building. In `game_0029`, the 89 rally events were 51 positions, 20 nodes and 18 squads. A script sets one with `LocalCommand_EntityPos(player, egroup, CMD_RallyPoint, pos)` or `EGroup_SetRallyPoint(egroup, pos)` (a wrapper that takes a position only); `LocalCommand_EntityEntity(player, egroup, CMD_RallyPoint, target_egroup)` may set an entity target, which is untested. `Entity_GetRallyPointPositions(entity)` reads a building's rally points back as positions (`position1`, `position2`, ...). The recorder doesn't read it yet.
