# Recorder

`gamemod/aoe4ai2/assets/scar/recorder.scar` records a game for Phase 1: one `initial.json` with the starting game state, then one `tick_NNNNNN.json` per 0.125 s of game time holding what changed in the local player's view since the previous tick. Building and reloading are in [building.md](../../../building.md#mod).

`initial.json` is a Trace, not a Snapshot: it is not fog-filtered and holds every player's units and all world entities. Apply the fog filter before any of it enters a decision context. The tick files are fog-filtered: folding them together gives the local player's view.

## Output location

`Misc_WriteFile` only writes under `scratch:` (`Documents/My Games/Age of Empires IV/Scratch/`) and returns 0 bytes without raising on any other path, so a bad path loses data silently.

On init (`AoE4AI_OnInit`) the recorder increments a counter file and writes the game's files under the new number:

| Layout | Counter | Game files |
|---|---|---|
| Folder (tried first) | `Scratch/aoe4ai/last_game.txt` | `Scratch/aoe4ai/game_NNNN/` |
| Flat prefix (fallback) | `Scratch/aoe4ai_last_game.txt` | `Scratch/aoe4ai_game_NNNN_initial.json`, `..._tick_NNNNNN.json` |

The fallback is used when writing the folder counter or a placeholder `initial.json` in the game folder returns 0 bytes. If both fail, the scarlog shows `[AOE4AI] no writable scratch path; recorder disabled` and nothing is recorded. On success it shows `[AOE4AI] recording to <dir>, <n> events subscribed`. Deleting the counter restarts numbering at `0001` and overwrites old games.

## `initial.json`

Written twice. `AoE4AI_OnInit` writes a lobby record (`stage` `init`) with only the fields marked *init* below, so the agent can start planning during loading. `AoE4AI_Start` overwrites it with the full record (`stage` `start`), after `StandardMode_Start` has run and before the first tick. Fields not marked *init* exist only in the full record. If building either raises, the file is `{"error": "<message>"}` instead. A field that fails to read is omitted.

The map name is not recorded: We have not found a SCAR method for getting it (`getmapname` is documented but absent from the actual environment). For generated maps the game logs it in `Documents/My Games/Age of Empires IV/warnings.log` as `MapGen -- Generating with layout <name>` (e.g. `dry_arabia`); take the last such line before `initial.json` appears. The mod can't read that file itself, since `Misc_ReadFile` is confined to `scratch:`.

| Field | Type | Meaning |
|---|---|---|
| `stage` | string | *init*. `init` for the lobby record, `start` once the full record has replaced it. Wait for `start` before reading units or resources |
| `gt` | number | Game time in seconds when the state was taken. Every recorded event comes after it |
| `local_player` | integer | *init*. Player ID of the human at this machine: the player whose view a fog filter should use |
| `map.width`, `map.length` | number | *init*. Map size in world units, the bounds for every `pos` |
| `players[]` | array | *init*. One entry per player, in `World_GetPlayerAt` order |
| `players[].id` | integer | *init*. Player ID; matches `player` in event payloads |
| `players[].name` | string | *init*. Display name |
| `players[].race` | string | *init*. Civilization name |
| `players[].team` | integer | *init*. Team number; equal values are allies |
| `players[].age` | integer | Current age |
| `players[].alive` | boolean | Whether the player is still in the game |
| `players[].start` | `{x,y,z}` | Starting position; locates each base |
| `players[].resources` | object | `food`, `wood`, `gold`, `stone`, `popcap` stockpiles |
| `players[].population` | number | Current personnel population |
| `players[].max_population` | number | Maximum population cap the player can reach |
| `players[].squads[]` | array | Spawned squads: `id`, `bp` (blueprint name), `pos` `{x,y,z}`, `health`. `id` matches `squad` in event payloads |
| `players[].entities[]` | array | Entities (buildings and squad members), same fields as `squads[]`. `id` matches `entity` in event payloads |
| `world_entities[]` | array | Spawned world-owned entities (resources, gaia): `id`, `bp`, `pos`. Static map content, so it is recorded once here and not per tick |

## `tick_NNNNNN.json`

Ticks are numbered from 1 and zero-padded to six digits. Polling starts in `AoE4AI_Start`; nothing before game start is recorded.

Each file is a [JSON merge patch](https://www.rfc-editor.org/rfc/rfc7396) onto the state built from all previous tick files, starting from `{}`. Apply every file in order to get the local player's current view. Tick 1 holds every item visible at the first tick. After that, only fields that changed are sent: a unit that moves sends `{"x": .., "z": ..}` under its ID and nothing else. A tick where nothing changed is `{"gt": .., "tick": ..}`, so every tick still writes a file.

| Field | Type | Meaning |
|---|---|---|
| `tick` | integer | Sequence number; a missing file means a write was lost, and its changes are resent in the next file |
| `gt` | number | Game time in seconds at the write. Use it, not `tick`, to align with other Trace streams |
| `squads` | object | Squad ID → changed fields. Absent when no squad changed |
| `entities` | object | Entity ID → changed fields, for buildings and resource nodes. Absent when none changed |
| `error` | string | Present instead of `squads`/`entities` when the poll raised; the changes are sent in a later tick |

Item fields:

| Field | Type | Meaning |
|---|---|---|
| `owner` | integer | Owning player ID. Absent for resource nodes |
| `bp` | string | Blueprint name |
| `x`, `z` | number | Ground position, rounded to 0.5 world units (`POS_STEP`). Height is not recorded |
| `hp` | integer | Health (summed over members for a squad) |
| `res` | integer | Resource nodes only: amount left |
| `vis` | boolean | Whether the local player can see the item |

### Visibility

Squads and buildings of every player, and the world-owned resource nodes listed in `initial.json`, are polled each tick. The local player's own items are always visible; everything else uses `Player_CanSeeSquad`/`Player_CanSeeEntity`.

- **Never seen:** not sent.
- **Enters sight:** every field that differs from what was last sent, plus `vis: true`. The first sighting sends all fields.
- **Leaves sight:** `{"vis": false}`, then nothing. Its other fields are not read while hidden, so the reader keeps the last seen values, growing staler with time.
- **Dies or despawns in sight:** its ID is set to `null`.
- **Dies while hidden:** not sent. The reader keeps the last seen item with `vis: false`.

Resource nodes are world entities whose blueprint starts with one of `NODE_PREFIXES` (`resource_`, `gaia_`, `relic`, `holy_site`, `building_trade_post`), excluding minimap `dummy` markers. Trees are not polled. A captured animal stops being a node (`null`) and appears in its new owner's `squads`.

### Lost writes

The recorder keeps the state it has sent and diffs against it. That state only advances when `Misc_WriteFile` reports bytes written, so a failed write's changes go out in the next tick instead of being lost. A write that reports success but never lands is not detected.

Events are not recorded. The `GE_*` event recording was removed after the first game review; see git history for `subscribe_events`.
