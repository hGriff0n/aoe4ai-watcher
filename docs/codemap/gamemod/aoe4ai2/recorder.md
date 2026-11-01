# Recorder

`gamemod/aoe4ai2/assets/scar/recorder.scar` records a game for Phase 1: `lobby.json` during loading, `init.json` with the starting game state, then one `tick_NNNNNN.json` per 0.125 s of game time holding what changed in the local player's view since the previous tick. Building and reloading are in [building.md](../../../building.md#mod).

`init.json` and the tick files are fog-filtered: `init.json` plus the ticks folded onto it gives the local player's view. `lobby.json` holds only what the lobby already shows. The one exception is the `events` field in the tick files, which is not fog-filtered: drop it before any tick enters a decision context.

## Output location

`Misc_WriteFile` only writes under `scratch:` (`Documents/My Games/Age of Empires IV/Scratch/`) and returns 0 bytes without raising on any other path, so a bad path loses data silently.

On init (`AoE4AI_OnInit`) the recorder increments a counter file and writes the game's files under the new number:

| Layout | Counter | Game files |
|---|---|---|
| Folder (tried first) | `Scratch/aoe4ai/last_game.txt` | `Scratch/aoe4ai/game_NNNN/` |
| Flat prefix (fallback) | `Scratch/aoe4ai_last_game.txt` | `Scratch/aoe4ai_game_NNNN_lobby.json`, `..._init.json`, `..._tick_NNNNNN.json` |

The fallback is used when writing the folder counter or a placeholder `lobby.json` in the game folder returns 0 bytes. If both fail, the scarlog shows `[AOE4AI] no writable scratch path; recorder disabled` and nothing is recorded. On success it shows `[AOE4AI] recording to <dir>, <n> events subscribed`. Deleting the counter restarts numbering at `0001` and overwrites old games.

If building `lobby.json` or `init.json` raises, the file is `{"error": "<message>"}` instead. A field that fails to read is omitted.

## `lobby.json`

Written by `AoE4AI_OnInit`, so the agent can start planning during loading.

The map name is not recorded: We have not found a SCAR method for getting it (`getmapname` is documented but absent from the actual environment). For generated maps the game logs it in `Documents/My Games/Age of Empires IV/warnings.log` as `MapGen -- Generating with layout <name>` (e.g. `dry_arabia`); take the last such line before `lobby.json` appears. The mod can't read that file itself, since `Misc_ReadFile` is confined to `scratch:`.

| Field | Type | Meaning |
|---|---|---|
| `local_player` | integer | Player ID of the human at this machine: the player whose view the recording shows |
| `map.width`, `map.length` | number | Map size in world units, the bounds for every `pos` |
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
| `players[].squads[]` | array | Spawned squads in sight: `id`, `bp` (blueprint name), `pos` `{x,y,z}`, `health`. `id` matches `squad` in event payloads |
| `players[].entities[]` | array | Entities in sight (buildings and squad members), same fields as `squads[]`. `id` matches `entity` in event payloads |
| `world_entities[]` | array | Spawned world-owned entities in sight (resources, gaia): `id`, `bp`, `pos` |

## `tick_NNNNNN.json`

Ticks are numbered from 1 and zero-padded to six digits. Polling starts in `AoE4AI_Start`; nothing before game start is recorded.

Each file is a [JSON merge patch](https://www.rfc-editor.org/rfc/rfc7396) onto the state built from all previous tick files, starting from `{}`. Apply every file in order to get the local player's current view. Tick 1 holds every item visible at the first tick. After that, only fields that changed are sent: a unit that moves sends `{"x": .., "z": ..}` under its ID and nothing else. A tick where nothing changed is `{"gt": .., "tick": ..}`, so every tick still writes a file.

| Field | Type | Meaning |
|---|---|---|
| `tick` | integer | Sequence number; a missing file means a write was lost, and its changes are resent in the next file |
| `gt` | number | Game time in seconds at the write. Use it, not `tick`, to align with other Trace streams |
| `squads` | object | Squad ID → changed fields. Absent when no squad changed |
| `entities` | object | Entity ID → changed fields, for buildings and resource nodes. Absent when none changed |
| `trees` | object | Tree ID → `bp`, `x`, `z`. Each tree is sent once, at first sight. Absent when none were spotted |
| `view` | object | What the player is looking at, each entry holding only the fields that changed. Absent when none changed. See [View](#view) |
| `pings` | array | Raw `GE_Ping` payloads received since the last written tick. Not a merge patch: each entry is delivered once. Absent when none. The payload shape is unconfirmed |
| `broadcasts` | array | Raw `GE_BroadcastMessage` payloads (`type`, `player`, `message`), delivered like `pings`. This is the channel behind `Command_PlayerBroadcastMessage`, so it can carry script traffic. Whether player chat arrives on it is unconfirmed, and nothing filters error messages |
| `events` | object | `GE_*` name → raw payloads received since the last written tick, delivered like `pings`. Not fog-filtered. Absent when none. See [Events](#events) |
| `error` | string | Present instead of `squads`/`entities`/`view` when the poll raised; the changes are sent in a later tick |

Item fields:

| Field | Type | Meaning |
|---|---|---|
| `owner` | integer | Owning player ID. Absent for resource nodes |
| `bp` | string | Blueprint name |
| `x`, `z` | number | Ground position, rounded to 0.5 world units (`POS_STEP`). Height is not recorded |
| `hp` | integer | Health (summed over members for a squad) |
| `res` | integer | Resource nodes only: amount left |
| `vis` | boolean | Whether the local player can see the item |
| `sel` | boolean | Whether the item is in the local player's selection (`Misc_IsSquadSelected`/`Misc_IsEntitySelected`). Absent if the read raises. Stale while `vis` is false |
| `scr` | boolean | Whether the item is on screen (`Misc_IsSquadOnScreen`/`Misc_IsEntityOnScreen`). Absent if the read raises. Stale while `vis` is false |

### View

These are polled every tick. Trees aren't polled, so they have no `sel` or `scr`.

| Field | Source | Fields |
|---|---|---|
| `cursor` | `Misc_GetMouseOnTerrain` | `x`, `y`, `z` |
| `camera` | `Camera_GetCurrentTargetPos` | `x`, `y`, `z` |
| `camera_pos` | `Camera_GetCurrentPos` | `x`, `y`, `z` |
| `camera_goal` | `Camera_GetTargetPos` | `x`, `y`, `z` |
| `camera_pivot` | `Camera_GetPivot` | `x`, `y`, `z` |
| `screen_center` | `Misc_GetScreenCenterPosition` | `x`, `y`, `z` |
| `rig` | `Camera_GetZoomDist`, `Camera_GetOrbit`, `Camera_GetDeclination` | `zoom`, `orbit`, `declination`, rounded to 0.1 (`VIEW_STEP`) |
| `hover` | `Misc_GetMouseOverSquad`, `Misc_GetMouseOverEntity` | `squad`, `entity`: the ID under the mouse. `null` when there's none, and absent if the read raises. Not checked against fog |

### Visibility

Squads and buildings of every player, and the world-owned resource nodes found at game start, are polled each tick. The local player's own items are always visible; everything else uses `Player_CanSeeSquad`/`Player_CanSeeEntity`.

- **Never seen:** not sent.
- **Enters sight:** every field that differs from what was last sent, plus `vis: true`. The first sighting sends all fields.
- **Leaves sight:** `{"vis": false}`, then nothing. Its other fields are not read while hidden, so the reader keeps the last seen values, growing staler with time.
- **Dies or despawns in sight:** the value under its ID is `null`, e.g. `"1000005164": null`. The reader deletes its held state for that ID. `null` only means the item left the polled list; it does not give a cause.
- **Dies or despawns while hidden:** not sent. The reader keeps the last seen item with `vis: false`.

Resource nodes are world entities whose blueprint starts with one of `NODE_PREFIXES` (`resource_`, `gaia_`, `relic`, `holy_site`, `building_trade_post`), excluding minimap `dummy` markers. A captured animal stops being a node (`null`) and appears in its new owner's `squads`.

### Open questions

- **Garrisoned units:** the poll reads only spawned squads (`SGroup_GetSpawnedSquadAt`), and whether a garrisoned squad stays on that list is untested. If it doesn't, garrisoning sends `null` as a death does, and unloading sends all fields as if the unit were new.
- **Trees:** any world entity that isn't a node or a marker counts as a tree (`is_tree`), so other maps' decoration may be reported as trees. Unseen trees are checked with `Player_CanSeeEntity` in slices, one pass per second, and whether that call reports trees reliably is still being tested. A seen tree is never checked again, so a felled tree still reads as standing.
- **Ground-targeted abilities:** whether the agent can see where an opponent's Synchronized Shot (`yeoman_synchronized_lan`) or conversion is aimed is untested. The polling sees a target circle only if it is an entity owned by a player, since world entities are listed once at game start. Otherwise it needs an event listener, and whether command events fire for opponents is also untested.

### Lost writes

The recorder keeps the state it has sent and diffs against it. That state and the buffered `pings`/`broadcasts`/`events` only advance when `Misc_WriteFile` reports bytes written, so a failed write's changes go out in the next tick instead of being lost. A write that reports success but never lands is not detected.

### Events

Every `GE_*` event is recorded under `events` for the all-civ runs, so they don't need repeating if the state diffs turn out to miss something. This is an experiment, and the listeners may be removed afterwards. `GE_Ping` and `GE_BroadcastMessage` stay either way, in their own `pings` and `broadcasts` fields.

Each event is registered in up to four ways, and each payload's `via` field says which one delivered it. An event that reaches several listeners is recorded once for each:

| `via` | Registration | Registered on |
|---|---|---|
| `global` | `Rule_AddGlobalEvent` | The game. Doesn't cover `GE_Ping` or `GE_BroadcastMessage`, which have their own fields |
| `player` | `Rule_AddPlayerEvent` | Every player, at start |
| `squad` | `Rule_AddSquadEvent` | Every polled squad, at first poll |
| `entity` | `Rule_AddEntityEvent` | Each squad's first member (`Squad_GetFirstEntity`), and every building and resource node, at first poll. Not trees or other squad members |

Registering doesn't depend on fog. `Rule_AddSGroupEvent` and `Rule_AddEGroupEvent` aren't used, since they only call the squad and entity versions for each group member. Each type accepts only some events, and the rest raise when registered. The scarlog shows the result once per type, for its first target: `[AOE4AI] listen via=squad ok=<n> of <total> accepted=<names> first_error=<message>`.

A `squad` payload is the same event as the `global` one, with `executer` set to the `SquadID` where `global` has the member's `EntityID`.

Two kinds of spam are dropped, separately for each `via`:

- `GE_AbilityExecuted` and `GE_AbilityComplete` identical to one received in the previous tick. Always-on abilities such as `mill_influence_eng` and `golden_age_bonus_1_abb` fire on the same entity every tick, so only the first tick of a run is recorded.
- `GE_PlayerAddResource` with every resource 0.
