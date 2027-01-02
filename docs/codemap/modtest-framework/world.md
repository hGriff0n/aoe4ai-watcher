# World

`modtest/world.py` is the World: the plain-data game state a mod test sets up and changes between ticks. A test arranges it with `add_*`, `set_visible` and blueprint overrides, then changes a running game through the Simulator's state primitives ([sim.md](sim.md#state-primitives)), which are built on these same methods; fakes change it for the immediate effects of a call, and the Simulator's mechanics change it between ticks through the fields they keep on its records. Changes made between `runner.step()` calls are what the mod sees on its next rule firing; no fake caches World state.

`world.game_time` starts at 0 and only `Simulator.step` advances it, by `world.TICK` (0.125 s) per tick ([sim.md](sim.md#a-tick)). `TICK` lives here, not in the driver, because the Simulator never imports the Lua host.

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
| `id` | int | `Player_GetID`; the `PlayerID` in the player's handle. `World_GetPlayerAt` goes by it, ascending |
| `slot` | int | `Player_GetSlotIndex`: the lobby slot, from 1 at the top. `add_player` gives the number of players so far plus one when left out |
| `name` | str | `Player_GetDisplayName` returns it as a loc string's `LocString` |
| `race` | str | `Player_GetRaceName` (`"english"`) |
| `team` | int | `Player_GetTeam`; equal values are allies |
| `age` | int | `Player_GetCurrentAge` reads it directly; the game derives the age from upgrades |
| `alive` | bool | `Player_IsAlive`; `Core_SetPlayerDefeated` clears it through `ops.defeat_player` |
| `local` | bool | `Game_GetLocalPlayer` returns the first player flagged, else the first player added |
| `ai` | bool | `AI_IsAIPlayer`: played by the game's built-in AI. Defaults `False`, a human |
| `ai_enabled` | bool | Whether that AI is switched on; `AI_Enable` sets it. Defaults `True`; meaningless for a human. The Simulator plays no AI, so it changes nothing else |
| `start` | (x, y, z) | `Player_GetStartingPosition` |
| `resources` | dict | Stockpiles by resource key (below); a missing key reads as 0 |
| `population`, `max_population` | int | `Player_GetCurrentPopulation` and `Player_GetMaxPopulationCap`, whatever cap type is asked for. Declared squads are counted in the declared `population`; the `accounting` mechanic adds spawned squads to it, and a squad that wouldn't fit under `max_population` waits in its queue |
| `upgrades` | [str] | Owned upgrade blueprint names in the order gained; `Player_HasUpgrade` reads it, the `research` mechanic appends to it, and `sim.effects` applies their effects in this order. Declare one here to start a test with it owned |
| `state_model` | {str: float} | Player state-model values by key, such as a civ progress bar; `Player_GetStateModelFloat`/`Int`/`Bool` read it |

### `Entity`

| Field | Type | Meaning |
|---|---|---|
| `id` | int | `Entity_GetID`; `Entity_FromID`/`Entity_IsValid` look it up |
| `owner` | int or None | Owning player ID. `None` is a world-owned entity (trees, deposits): `World_OwnsEntity` is true and `Entity_GetPlayerOwner` raises |
| `bp` | str | Blueprint name, resolved through the catalogue (below) by `Entity_GetBlueprint` on each call. `add_entity` leaves it `""`, so always pass one |
| `pos` | (x, y, z) | `Entity_GetPosition` |
| `health`, `max_health` | float | `Entity_GetHealth`/`GetHealthMax`. `add_entity(health=h)` sets both; `Entity_SetHealth(e, fraction)` scales `max_health` |
| `spawned` | bool | `Entity_IsSpawned`; the `*Spawned*` group functions count only spawned members. `Entity_Create` makes one with `False` (`sim.create_entity`), `Entity_Spawn`/`DeSpawn` flip it (`ops.set_spawned`) |
| `squad` | int or None | The squad this entity is a member of; `None` for buildings and world objects. `Player_GetEntities` lists only entities with `None` |
| `resources` | dict | What a resource node holds, by resource key, for `Entity_GetResource`, which on a squad's member gives `Squad.carried` instead while the squad carries a load. Any entity with an amount above 0 is a node to the `gathering` mechanic, which draws it down and leaves it at 0 |
| `complete` | bool | Whether a building is finished. Defaults `True`, so every declared building produces; a `False` building refuses `train`/`research`, its queue doesn't advance and it is no drop-off. The `construction` mechanic adds sites with `False` and flips it when `progress` reaches 1 |
| `queue` | [`QueueItem`] | The production queue, front first; `Entity_GetProductionQueue*` read it and the Simulator's queue fills and empties it |
| `progress` | float | Construction done, 0 to 1; `construction` raises it while builders are in reach and `health` with it. Meaningless once `complete` |
| `cost` | dict | What was paid to place the building, by resource key; `cancel_construction` refunds it. Empty for a declared building, so cancelling one refunds nothing |
| `room` | int or None | How many squads fit inside, for `garrison`; `None` for any number. Only the test sets it |
| `rally` | (x, y, z) or None | Where squads this building trains walk to: `production` gives a spawned squad it as `destination`. `None` leaves them where they spawn |
| `state_model` | {str: float} | Entity state-model values by key, such as a civ building's counter; `Entity_GetStateModelFloat`/`Int`/`Bool` read it. A key read with `Entity_GetStateModelEntityTarget` holds an entity ID |
| `capture` | {int: float} | A holy site's capture progress, 0 to 1, by player ID, for `Player_GetStrategicPointCaptureProgress`. `sim.set_capture` sets it |

#### `QueueItem`

| Field | Type | Meaning |
|---|---|---|
| `kind` | str | `'squad'` (training) or `'upgrade'` (research); `Entity_GetProductionQueueItemType` maps it to `PITEM_Spawn`/`PITEM_Upgrade` |
| `bp` | str | Blueprint name of that kind |
| `remaining` | float | Game seconds of work left; only the front item counts down, `TICK` per tick, and it completes when this reaches 0 |
| `cost` | dict | What was paid when queued, by resource key; refunded on cancel |
| `started` | bool | Whether the countdown has begun. Only `production` reads it, to fire a unit's `GE_BuildItemStart` once |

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
| `hold_entity` | int or None | The building the squad is garrisoned in; `Squad_IsInHoldEntity`, `Squad_GetHoldEntity`. The test sets it, or the `garrison` mechanic, which also puts the squad at the holder's `pos` |
| `hold_squad` | int or None | The squad, such as a ram or a ship, it is loaded in; `Squad_IsInHoldSquad`, `Squad_GetHoldSquad`. Set as `hold_entity` is, and independent of it: clear one when setting the other. `Squad.release(toward=None, back_in=None)` clears both and, with `garrison` on, starts the walk out, with `back_in` after that many ticks |
| `entering` | int or None | The building or squad it is to go into |
| `entering_ticks` | int | Ticks since that became its order |
| `queued_garrison` | int or None | The one it goes into at the end of its `queued_moves` |
| `sent_from` | (x, y, z) or None | Where it was when it was sent in, and goes back to when it returns to work |
| `out_ticks` | int or None | Ticks since it came out of something; `None` once its walk out is under way or replaced |
| `walk_out` | (x, y, z) or None | Where that walk goes; `None` to stand there |
| `back_in` | int or None | Ticks outside after which that walk starts, when it is the way back to work |
| `population` | int | Population the squad takes, set from `costs.popcap` when it spawns through `sim.ops.spawn_squad` with `accounting` on (production, `Squad_CreateAndSpawnToward`) and freed from its owner when it's destroyed. Declared squads keep 0: their population is in the declared `Player.population` |
| `destination` | (x, y, z) or None | Where the squad is walking to; `None` when still. Only `movement` moves a squad toward it; `construction`, `gathering` and a rally point set it through `movement.send`, as does a test arranging a declared squad that starts out walking |
| `queued_moves` | [(x, y, z)] | Where the squad goes after `destination`, in turn: the `move`s given with `queued` while it walked |
| `move_reason` | str | The order that sent the squad walking ("rally point of building 100", "trip to drop-off 100 with its load"), set with `destination` by `movement.send`; a missing `movement.speed` error names it, to tell which order walked a squad the test never moved. Empty when still |
| `building` | int or None | The construction site this squad is assigned to; `construction` counts it as a builder while it is in reach and clears this on completion or cancel |
| `gathering` | int or None | The resource node this squad works; cleared when the node is gone and the load is home |
| `carried` | dict | What the squad carries, by resource key, until it deposits; stays with it when it takes another order |
| `dropoff` | int or None | The drop-off building it's walking to with a full load; `None` on the way out or at the node |
| `targets` | {str: int} | Entity IDs by [state-tree slot](api/entity.md#state-tree-slots) name, for what no mechanic fills, such as `ATTACK_COMMAND_TARGET`. Only the test sets it (`sim.set_targets`) |
| `attack_moving` | bool | Whether the squad's walk is an attack-move, for `Squad_IsAttackMoving`. Only the test sets it (`sim.set_targets`) |

`destination`, `building`, `gathering`, `dropoff` and `entering` together are the squad's one task: each of the Simulator's orders clears the others ([sim.md](sim.md#mechanics)).

#### Wild animals

A wild animal in the game is a world-owned squad (`owner=None`) with one member entity of the same blueprint, such as `gaia_huntable_deer`. Map animals at the start and animals spawned during the game, such as the High Trade House's deer, have the same shape (`game_0051`). Build one the same way: a squad with `owner=None` and `count=0`, then its member with `add_entity(owner=None, squad=<the squad's id>, resources=...)`, appended to the squad's `entities`. `wild_deer` in `gamemod/aoe4ai2/tests/test_example_mod.py` does this. Its food is on the member entity, which is the ID a hunter's `gather_target` and the recorder's node use. A bare entity with no squad is a deposit, such as a berry bush or a gold vein, not an animal.

### `Group`

A named `SGroup` or `EGroup`. `add_group(kind, name, members)` with `kind` `'sgroup'` or `'egroup'`; `members` are squad or entity IDs in insertion order, which is the order `*_GetSquadAt`/`*_ForEach` use. Groups named `__Player_GetSquads_<id>` and `__Player_GetEntities_<id>` are made by those fakes and recomputed on every call; don't rely on their contents between calls.

### Visibility

`world.visibility` is a sparse `(kind, id, player) -> bool` map; anything unset is visible. `set_visible(player, visible, squad=|entity=)` sets one squad (and all its members) or one entity for one player. `Player_CanSeeSquad`/`CanSeeEntity` return true for the player's own objects regardless of the map.

`world.sees_ground` is a function `(player ID, x, z) -> bool`, what `Player_CanSeePosition` returns. The default sees everything; a test assigns its own. It and `visibility` don't affect each other.

### Terrain

`world.terrain` is a function `(x, z) -> (type, height, walkable)`, `type` being 1 for land or 2 for water. The default is flat, walkable land; a test assigns its own. Only the `World_*` terrain fakes read it: no mechanic does, so squads walk over water and cliffs.

### Lobby options

`world.win_condition_options` is what `Setup_GetWinConditionOptions` returns: `{section key: {option key: value}}`, empty by default. Set the values the mod reads, such as `{'section_agent_seats': {'option_agent_seat_1': True}}`; a key left out reads as nil.

### Destroying

`destroy_entity(id)` removes the entity, takes it out of its squad and every `EGroup`; `destroy_squad(id)` destroys its members too and takes it out of every `SGroup`. Both let the squads inside out alive, with no event; `held_by(id)` lists them. Both remember the ID so `Entity_IsValid`/`Squad_IsValid` answer false for a handle the mod kept: `destroyed_entities` is a set of IDs, `destroyed_squads` a `{id: Squad}` dict keeping the record, so the `accounting` mechanic can read the owner and `population` to free. `sim.ops.destroy_entity`/`destroy_squad` call these, and `Entity_Destroy`/`Squad_Destroy` call those.

## Blueprint catalogue

`world.blueprints` maps `(kind, name)` and `pbgid` to `Blueprint(pbgid, name, kind, pbg_type, path, attributes)`, loaded from the data file's `blueprints` for these kinds:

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

`Blueprint.attributes` is the blueprint's record from the data file's `attributes` key ([env.md](env.md#the-data-file)), the base data the Simulator's mechanics read; `{}` for a blueprint without a record (dummies, `*_free_*`, viz entities, synthetic names). It is deep-copied per catalogue because the data file is cached and shared across Envs, so overrides never leak between Worlds.

`override(kind, name, **attributes)` sets attributes on one blueprint for this World, so a test can say a unit takes 2 s without depending on the real number, or give a record to a blueprint that has none:

```python
world.blueprints.override('squad', 'unit_villager_1_abb', costs={'time': 2})          # merges into costs: food etc. stay
world.blueprints.override('squad', 'unit_villager_1_eng', produced_by=['town-center'], age=1,
                          costs={'food': 50, 'popcap': 1, 'time': 2}, hitpoints=50)   # a blueprint with no record
```

A dict value merges one level deep into the existing dict; any other value, and a dict where there is none, replaces the attribute. A mechanic that reads a field still missing raises `MissingAttribute` ([sim.md](sim.md#exceptions)). Some attributes exist only through overrides, since no data record has them: `footprint`, `gather` and `dropoff` ([sim.md](sim.md#construction)).

## Resource keys

`Player.resources` and `Entity.resources` are keyed by the `RT_*` constant's suffix in lower case, mapped at install time from the data file (`resource_names`): `food`, `wood`, `gold`, `stone`, `popcap`, `action`, `command`, `merc_byz`, `militia_hre`. `RT_Begin` and `RT_Count` are not resources. A fake given a value that is not an `RT_*` constant raises.
