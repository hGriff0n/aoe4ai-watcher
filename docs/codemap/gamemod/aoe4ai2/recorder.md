# Recorder

`gamemod/aoe4ai2/assets/scar/recorder.scar` records a game for Phase 1: one `initial.json` with the starting game state, then one `tick_NNNNNN.json` per 0.125 s of game time holding every `GE_*` event received in that interval. Building and reloading are in [building.md](../../../building.md#mod).

The output is a Trace, not a Snapshot: nothing is fog-filtered. `initial.json` holds every player's units and all world entities, and events are recorded for all players. Apply the fog filter before any of it enters a decision context.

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

Ticks are numbered from 1 and zero-padded to six digits. Events are subscribed in `AoE4AI_Start`; nothing before game start is recorded.

| Field | Type | Meaning |
|---|---|---|
| `tick` | integer | Sequence number; a gap in the files means writes were lost |
| `gt` | number | Game time in seconds at the write. Use it, not `tick`, to align with other Trace streams |
| `events[]` | array | Every `GE_*` event received since the previous tick, in arrival order |
| `events[].type` | string | Event name, e.g. `GE_SquadCommandIssued` |
| `events[].data` | object | Deep copy of the event context; its fields vary by event type |
| `events[].error` | string | Present instead of `data` when copying or encoding the payload raised |

## Event payload serialization

Event contexts are tables whose values are mostly engine userdata, which have no readable fields. Each userdata is replaced by what identifies it:

| Engine type | Recorded as |
|---|---|
| Player | `{player}`: player ID |
| Squad | `{squad, bp}`: squad ID and blueprint name |
| Entity | `{entity, bp}`: entity ID and blueprint name |
| Position | `{x, y, z}` |
| Blueprint (PBG) | `{bp}`: blueprint name |
| SGroup | `{sgroup, squads}`: group name and spawned squad IDs |
| EGroup | `{egroup, entities}`: group name and entity IDs |
| Anything else, or a conversion that raises | `{scartype, str}`: the SCAR type name and `tostring` of the value |

Functions and coroutines become their `tostring`. A table that contains itself becomes `"<cycle>"` at the repeat. NaN and infinities become `null`, and an empty table is written as `[]`.

Each payload is copied and encoded to JSON inside the event callback, and only the text is buffered until the tick write. Keep it that way: the engine may reuse or invalidate the context after the callback returns, so buffering the raw context records stale or broken values.

To record a new engine type, add a `{ST_*, serializer}` pair to `USERDATA`. It is a list compared with `==` because `scartype` results don't work as table keys.
