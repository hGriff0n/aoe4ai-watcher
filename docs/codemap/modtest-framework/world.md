# World

`modtest/world.py` is the World: the plain-data game state a mod test sets up and changes between ticks. Tests build it with `add_*`, change records directly (`world.squads[7].pos = (61, 0, 61)`), and fakes change it for the immediate effects of a call. Changes made between `runner.step()` calls are what the mod sees on its next rule firing; no fake caches World state.

```python
world = World(width=300, length=400)                       # World_GetWidth/GetLength
world.add_player(id=1, name="Me", local=True, resources={'food': 200})
world.add_entity(id=100, owner=1, bp="building_town_center_eng", pos=(10, 0, 10), health=2500)
world.add_squad(id=7, owner=2, bp="unit_knight_3_eng", pos=(60, 0, 60), health=180)
world.set_visible(player=1, squad=7, visible=False)
world.destroy_squad(7)
```

## Records

Every `add_*` takes `id=None` plus the dataclass fields as keywords. IDs left out follow the game's numbering so output looks like a recording: players from 1001, squads from 50001, entities from 1000000001, groups from 1. An explicit `id` also moves the counter past it, so mixing explicit and default IDs never collides.

### `Player`

| Field | Type | Meaning |
|---|---|---|
| `id` | int | `Player_GetID`; the `PlayerID` in the player's handle |
| `name` | str | `Player_GetDisplayName` returns it as a loc string's `LocString` |
| `race` | str | `Player_GetRaceName` (`"english"`) |
| `team` | int | `Player_GetTeam`; equal values are allies |
| `age` | int | `Player_GetCurrentAge` reads it directly; the game derives the age from upgrades |
| `alive` | bool | `Player_IsAlive`; `Core_SetPlayerDefeated` clears it |
| `local` | bool | `Game_GetLocalPlayer` returns the first player flagged, else the first player added |
| `start` | (x, y, z) | `Player_GetStartingPosition` |
| `resources` | dict | Stockpiles by resource key (below); a missing key reads as 0 |
| `population`, `max_population` | int | `Player_GetCurrentPopulation` and `Player_GetMaxPopulationCap`, whatever cap type is asked for |

### `Entity`

| Field | Type | Meaning |
|---|---|---|
| `id` | int | `Entity_GetID`; `Entity_FromID`/`Entity_IsValid` look it up |
| `owner` | int or None | Owning player ID. `None` is a world-owned entity (trees, deposits): `World_OwnsEntity` is true and `Entity_GetPlayerOwner` raises |
| `bp` | str | Blueprint name, resolved through the catalogue (below) by `Entity_GetBlueprint` on each call. `add_entity` leaves it `""`, so always pass one |
| `pos` | (x, y, z) | `Entity_GetPosition` |
| `health`, `max_health` | float | `Entity_GetHealth`/`GetHealthMax`. `add_entity(health=h)` sets both; `Entity_SetHealth(e, fraction)` scales `max_health` |
| `spawned` | bool | `Entity_IsSpawned`; the `*Spawned*` group functions count only spawned members. `Entity_Create` makes one with `False`, `Entity_Spawn` flips it |
| `squad` | int or None | The squad this entity is a member of; `None` for buildings and world objects. `Player_GetEntities` lists only entities with `None` |
| `resources` | dict | What a resource node holds, by resource key, for `Entity_GetResource` |

### `Squad`

A squad is `count` member entities sharing its `bp` and `pos`; `add_squad(health=h)` gives each member `h`, so `Squad_GetHealth` (the sum of member health) returns `count * h`.

| Field | Type | Meaning |
|---|---|---|
| `id` | int | `Squad_GetID`; `Squad_FromID`/`Squad_IsValid` look it up |
| `owner` | int or None | As for `Entity` |
| `bp` | str | Squad blueprint name for `Squad_GetBlueprint`; the members get the same name as their entity blueprint |
| `pos` | (x, y, z) | `Squad_GetPosition` returns this, not a member average; `Squad_SetPosition` moves the members along |
| `spawned` | bool | Copied onto members created by `add_squad` |
| `entities` | [int] | Member entity IDs in creation order; `Squad_Count`, `Squad_GetFirstEntity` |

### `Group`

A named `SGroup` or `EGroup`. `add_group(kind, name, members)` with `kind` `'sgroup'` or `'egroup'`; `members` are squad or entity IDs in insertion order, which is the order `*_GetSquadAt`/`*_ForEach` use. Groups named `__Player_GetSquads_<id>` and `__Player_GetEntities_<id>` are made by those fakes and recomputed on every call; don't rely on their contents between calls.

### Visibility

`world.visibility` is a sparse `(kind, id, player) -> bool` map; anything unset is visible. `set_visible(player, visible, squad=|entity=)` sets one squad (and all its members) or one entity for one player. `Player_CanSeeSquad`/`CanSeeEntity` return true for the player's own objects regardless of the map.

### Destroying

`destroy_entity(id)` removes the entity, takes it out of its squad and every `EGroup`; `destroy_squad(id)` destroys its members too and takes it out of every `SGroup`. Both remember the ID in `destroyed_entities`/`destroyed_squads` so `Entity_IsValid`/`Squad_IsValid` answer false for a handle the mod kept. `Entity_Destroy` and `Squad_Destroy` call these.

## Blueprint catalogue

`world.blueprints` maps `(kind, name)` and `pbgid` to `Blueprint(pbgid, name, kind, pbg_type, path)`, loaded from the data file's `blueprints` for these kinds:

| Kind | Dump type |
|---|---|
| `squad` | `PBG_SquadProperties` |
| `entity` | `PBG_EntityProperties` |
| `upgrade` | `PBG_Upgrade` |
| `ability` | `PBG_Ability` |
| `race` | `PBG_Race` |
| `weapon` | `PBG_Weapon` |
| `slot_item` | `PBG_SlotItem` |

The kind is part of the key: the squad and entity blueprints both named `unit_knight_3_eng` are different blueprints with different pbgids, which is why `Squad.bp` resolves as a squad blueprint and `Entity.bp` as an entity blueprint. `get(kind, name)` never fails: a name the dump lacks gets a synthetic blueprint with a pbgid from 9000000 up, so tests can use any name and `BP_GetName` still round-trips. `from_id(pbgid)` returns `None` for an unknown pbgid, and `BP_GetName` raises on it. To add a kind, add it to `BLUEPRINT_KINDS`; the `PBG_*` constant must be in the data file.

## Resource keys

`Player.resources` and `Entity.resources` are keyed by the `RT_*` constant's suffix in lower case, mapped at install time from the data file (`resource_names`): `food`, `wood`, `gold`, `stone`, `popcap`, `action`, `command`, `merc_byz`, `militia_hre`. `RT_Begin` and `RT_Count` are not resources. A fake given a value that is not an `RT_*` constant raises.
