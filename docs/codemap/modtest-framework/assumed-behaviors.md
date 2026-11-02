# Assumed behaviors

Every row is something a fake or a Simulator mechanic does that was taken from the `.api` file, official SCAR source or a guess, not seen in the game. The table is the work list for an in-game probe spike; correct the fake and move the row to the observed table in [fakes.md](fakes.md#observed-behaviors) once a probe settles it. Sources: `.api` is `Essence_ScarFunctions.api` from `globals.zip`; "official" is the game's own SCAR through the aoe4 MCP; "spike" is [mod_comms.md](../../research/mod_comms.md); "recorder" is [recorder-issues.md](../../research/recorder-issues.md), whose runs mostly had cheats on, so only which events fire, in what order and with which IDs counts as observed there, never a duration or amount.

| Function | Assumption | Best source | What to probe in-game |
|---|---|---|---|
| `import` | Paths are relative to `assets/scar/`, never to the importing file; a mod file shadows a game script of the same name | official scripts use root-relative paths | Import by a path relative to the importer; a mod `cardinal.scar` next to the game's |
| `loadfile` | A missing file returns `nil, "cannot open <path>"`; a compile error returns `nil, message` | stock Lua 5.3 | The exact second value for a missing path |
| Every fake taking a handle | A handle of another kind, a destroyed or unknown record, or `nil` raises a Lua error naming the function and argument | inferred | Return value or error of `Squad_GetID` on a destroyed squad and on nil |
| `Entity_FromID`, `Squad_FromID`, `Player_FromId` | An unknown ID raises | inferred | nil, error or an invalid handle for an unknown ID |
| `Entity_IsValid`, `Squad_IsValid` | Take the numeric ID; true for any existing record, spawned or not; false for destroyed or unknown | `.api` (`Integer id`) | Passing a handle; a created-but-unspawned entity; a despawned one |
| `Entity_IsSpawned` | Reads the record's `spawned` flag; a despawned entity is still valid | `.api` | Whether `Entity_DeSpawn` keeps the ID valid |
| `*_GetSquadAt`, `*_GetEntityAt`, `*_GetSpawned*At`, `World_GetPlayerAt` | 1-based; out of range raises | official usage is 1-based | Index 0 and count + 1 |
| `SGroup_Create`, `EGroup_Create` | Return the existing group of that name instead of a second one; `*_CreateIfNotFound` is the same | inferred from `CreateIfNotFound` existing | Whether `Create` of an existing name clears it, errors or aliases it |
| `SGroup_Destroy`, `EGroup_Destroy` | The handle raises afterwards; members are untouched | inferred | Behavior of a kept handle after destroy |
| `SGroup_Add`, `EGroup_Add`, `*_Remove` | A duplicate add is ignored; removing a non-member is a no-op | inferred | Duplicate membership |
| `*_ForEach(group, f)` | Calls `f(group, index, item)` in insertion order and stops when `f` returns true; returns whether it stopped | `.api` | The return value; iteration order |
| `World_GetAllEntities(egroup)` | Replaces the group's members with every live entity, spawned or not | `.api` | Whether despawned entities are included and whether the group is cleared first |
| `Player_GetSquads`, `Player_GetEntities` | Return an `SGroup`/`EGroup` named `__Player_GetSquads_<id>`/`__Player_GetEntities_<id>` whose members are recomputed on each call; `Player_GetEntities` lists only entities that are not squad members | `.api` ("excluding ones in squad") | Whether the game returns a live group, its name, and whether it is the same group each call |
| `Player_CanSeeSquad`, `Player_CanSeeEntity` | Own objects are always visible; others per the World's visibility map, visible by default; the `all` flag of `Player_CanSeeSquad` is ignored | inferred | Meaning of `all`; a despawned own entity |
| `Player_GetCurrentPopulation`, `Player_GetMaxPopulationCap` | The cap-type argument is ignored; the record holds the personnel numbers | `.api` | Values per `CT_*` cap type |
| `Player_GetCurrentAge` | Reads `Player.age` instead of checking age upgrades | official (reduces to `Player_HasUpgrade` on the age upgrades) | The value before any age-up, and which upgrades count |
| `Player_GetDisplayName` | Returns a loc string whose `LocString` is `Player.name` | recorder reads `.LocString`; `metatables.json` | The field for AI players and localized names |
| `Player_GetResource`, `Entity_GetResource` | A resource never set reads 0; a non-`RT_*` value raises | inferred | `Entity_GetResource` on a non-resource entity |
| `Player_SetResource` | Sets the stockpile through accounting with no clamping and fires no event | `.api` | Whether `GE_PlayerAddResource` fires |
| `Squad_GetHealth` | The sum of member health | `.api` | Compare with the sum of `Entity_GetHealth` over members |
| `Squad_SetHealth`, `Entity_SetHealth` | The second argument is a fraction of max health | `.api` | Whether 1 means full or 100 % |
| `Squad_IsAlive`, `Entity_IsAlive` | Health > 0 | inferred | A despawned or dead-but-present object |
| `Squad_GetPosition`, `Squad_SetPosition` | The squad's own position, not a member average; `SetPosition` moves members along and ignores `toward` | inferred | Position of a spread squad |
| `Squad_SetPosition` on a moving squad | A scripted teleport changes only the position: the squad keeps the order it was carrying out and its destination | inferred | Whether the game cancels the move, or the squad walks on from the new position |
| `Squad_Count`, `Squad_GetFirstEntity` | Count members; `GetFirstEntity` raises on an empty squad | `.api` | Return value for an empty squad |
| `Squad_CreateAndSpawnToward(sbp, player, loadout, pos, toward)` | Creates `loadout` (at least 1) spawned member entities at `pos`, ignores `toward`, returns the squad handle, fires no event. Members get the data's `hitpoints` after upgrades, else 100. With `accounting` on, the squad takes the data's `costs.popcap` (0 without a record) from the player's population even past the cap | `.api`; inferred for population | Loadout 0; the return value; whether the spawn is immediate; whether a scripted spawn counts toward and respects the population cap |
| `Squad_Destroy`, `Entity_Destroy` | Immediate removal: members go with the squad, groups drop the ID, no `GE_SquadKilled`/`GE_EntityKilled` fires | `.api` | Whether groups still list it that tick; which events fire |
| `Entity_Create(ebp, player, pos, snap)` | Makes an unspawned entity; `snap` is ignored; `Entity_Spawn`/`Entity_DeSpawn` flip the flag | `.api` | Whether creation also spawns |
| `Entity_GetSquad` | nil for an entity in no squad | inferred | nil or error |
| `Entity_GetPlayerOwner`, `Squad_GetPlayerOwner` | Raise for a world-owned object | inferred | Return value for a tree or deposit |
| `World_OwnsEntity`, `World_OwnsSquad` | True when the record's owner is `None` | `.api` (description says "squad" for both) | Nothing |
| `World_GetRand(min, max)` | Returns `min`, deterministically | none | Whether `max` is inclusive |
| `scartype` | Enum userdata maps to `ST_ENUM`, unknown values to `ST_UNKNOWN`, `ST_CONST*` is never returned | `.api` and `enums.json` | `scartype` of a `GE_*` constant, a `CMD_*` enum and a function |
| `BP_Get{Squad,Entity,Upgrade,Ability}Blueprint(name)`, `BP_GetName(bp)` | The getters never fail: an unknown name gets a synthetic blueprint (pbgid ≥ 9000000); `BP_GetName` of a pbgid the catalogue lacks raises | none (test convenience) | The error for an unknown name and for a foreign pbgid |
| `Misc_WriteFile` | The returned byte count is the UTF-8 length; a later write to the same path replaces the text | spike (returns bytes) | Count for non-ASCII text; append vs replace |
| `Misc_ReadFile` | Returns `""` for a path never written or outside `scratch:` | spike (confined to `scratch:`) | nil vs `""` for a missing file |
| `fatal(message)` | Raises a Lua error carrying the message | inferred | Whether `fatal` is catchable by `pcall` and what it does to the game |
| `Core_SetPlayerDefeated(player, presentation, reason)` | Sets `alive` false, records a command call and calls `OnPlayerDefeated(player, reason)` on each module; `presentation` is not called and no game-over check follows | official `core.scar` | What the game does after the last opponent is defeated |
| Rule callbacks | Called as `f(context, data)` with an empty table as `context` | 119 official callbacks take `(context, data)` | The fields of `context` for a tick rule |
| `Rule_AddInterval(f, n)` | First fires `n` seconds after registration | official `rulesystem.scar` | The first firing time |
| `Rule_Add`, `Rule_AddInterval`, `Rule_AddOneShot` | A rule fires on the first tick at or after it is due, never on the tick it was added; same-tick rules fire in registration order | inferred | Firing order and whether a rule can fire within its registration tick |
| `Rule_AddOneShot(f, 0)` | Fires on the next tick | official `rulesystem.scar` | Whether delay 0 fires in the same tick |
| `Rule_Remove`, `Rule_ChangeInterval`, `Rule_Exists` | `Remove` of an unregistered function is a no-op; `ChangeInterval` resets the next firing to now + interval; `Exists` is true for event rules too | inferred | Each |
| `Rule_AddGlobalEvent`, `Rule_Add{Player,Squad,Entity}Event` | Any `GE_*` value is accepted for any scope; a scoped listener fires for every event of that type regardless of target | spike (181 global registrations succeeded; the game refuses some scoped ones) | Which events each scope accepts; whether a scoped listener filters by target |
| `Rule_RemoveGlobalEvent(f, event)` | Removes every event listener of `f`; `event` is ignored | inferred | Whether only the named event's listener goes |
| Event payloads | Whatever the test passes to `fire_event`, or what a Simulator mechanic emits (below) | spike (payload fields are userdata, mostly unknown) | The field names and types per event type |
| `LocalCommand_*`, `Command_*` | Return nil; change nothing unless a Simulator mechanic translates them (below) | inferred | Return values (some may return a command ID) |
| `Entity_IsBuilding`, `Entity_HasProductionQueue` | True for a player-owned entity that is not a squad member; the same answer for both | inferred | A world-owned entity; a wall, a gate or a deposit; a building with no queue (a house) |
| `Entity_GetProductionQueueSize`, `Entity_GetProductionQueueItem`, `Entity_GetProductionQueueItemType` | Index 0 is the item in production; out of range raises; `Item` returns the squad or upgrade blueprint; `ItemType` is `PITEM_Spawn` for a squad and `PITEM_Upgrade` for an upgrade | `.api`; the `PITEM_*` constants | Whether indexes are 0-based; the type of a queued upgrade |
| `Entity_CancelProductionQueueItem(entity, index)` | Records a command and, with the `research` mechanic on, cancels and refunds the item at `index` on the next tick | `.api` | Whether the refund is immediate and complete |
| `Player_HasUpgrade(player, upgrade)` | True when the upgrade's name is in `Player.upgrades`, whether declared or researched | official (`Player_GetCurrentAge` reduces to it) | Nothing |

## Simulator mechanics

Each mechanic ([sim.md](sim.md)) is driven by the base-data fields named here (data) and otherwise by the rules below. Durations and amounts are never evidence from the recorder's cheat runs; one tick is taken as the mean where the recordings disagree, and no rule draws a random number.

| Mechanic | Data fields read |
|---|---|
| `accounting` | `costs` (every key but `popcap` and `time` is a resource; `popcap` is the population taken) |
| `production` | squad `produced_by`, `age`, `costs` (`time`, `popcap`, resources), `hitpoints`; entity `base_id` |
| `research` | upgrade `produced_by`, `age`, `costs`, `effects` (`property`, `select.id`, `select.class`, `effect`, `value`); entity `base_id`; squad `base_id` for effect selection |

Observed, from the recorder: `GE_BuildItemComplete` carries `spawnedSquad` ([Event IDs can't be joined](../../research/recorder-issues.md#event-ids-cant-be-currently-joined-to-squads)); squads wait on the population cap, `game_0013` ([Misleading events](../../research/recorder-issues.md#misleading-events)); `GE_UpgradeCancelled` fires on the same tick as `GE_UpgradeComplete` on completion (same section); `GE_UpgradeStart` and `GE_UpgradeComplete` have the building as `executer` and `GE_UpgradeCancelled` the player ([Most subscribed events never fire](../../research/recorder-issues.md#most-subscribed-events-never-fire)). Everything else:

| Mechanic | Assumption | Best source | What to probe in-game |
|---|---|---|---|
| `accounting` | A charge takes all of the cost or nothing; spending emits no `GE_PlayerAddResource` | inferred | Whether the event fires on spending; what happens when one resource is short |
| `accounting` | Population freed by a destroy is seen by the same tick's population check | inferred | Whether a waiting squad spawns on the tick its predecessor dies or the next |
| `production`, `research` | Producibility is `base_id in produced_by` and `age` only; civ is not checked, because the data's civ codes don't match `Player.race` and a mod's blueprints are civ-specific anyway | data | Whether a civ's town center refuses another civ's villager blueprint |
| `production` | The front item counts down `costs.time` one tick at a time and completes on the tick `remaining` reaches 0: an item queued by the mod on tick N with 0.125 s left completes on N+1 | recorder (command, then event one tick later, with instant build) | Completion tick of a real 20 s villager |
| `production` | While the player lacks population for the front squad, its countdown waits (not only the spawn) | inferred (the game shows "population cap" and a stalled bar) | Whether the bar fills and the spawn alone waits |
| `production` | A spawned squad has one member, at the building's position, with the data's `hitpoints` | data has no loadout size | Member count of a multi-member squad; spawn position and rally |
| `production` | `GE_BuildItemComplete` payload: `executer` (the building) and `pbg` (the squad blueprint), next to the observed `spawnedSquad` | inferred names | The field names |
| `production` | Cancelling a squad emits no event | `GE_BuildItemCancelled` never seen in the recorder | Whether it fires |
| `production`, `research` | A group order (`LocalCommand_EntityBuildSquad`, `LocalCommand_EntityUpgrade`) goes to the player's complete building in the group with the fewest items queued, first in the group on ties | inferred | Which building the game picks |
| `research` | `LocalCommand_PlayerUpgrade` names no building, so it goes to the player's least-busy complete building whose `base_id` is in the upgrade's `produced_by`; `instant` completes on the first tick; `queued` is ignored | inferred | Which building the game uses; the meaning of `queued` |
| `research` | An upgrade already owned or already queued in any of the player's buildings is refused | inferred | Whether the same upgrade can be queued twice |
| `research` | On one completion tick, `GE_UpgradeComplete` fires before `GE_UpgradeCancelled` | the pair is observed; the order within the tick is inferred | The order within the tick |
| `research` | `GE_UpgradeStart` fires on the first countdown tick, not when queued | inferred | Whether it fires when queued behind another item |
| `research` | The upgrade payload field is named `upgrade` | inferred | The field name |
| `research` | An upgrade's `hitpoints` effects raise max and current HP of the player's live squads by the same amount on the completion tick | recorder: same-tick for veterancy in `game_0003`; other techs landed one or two ticks later ([Blueprint changes](../../research/recorder-issues.md#blueprint-changes-in-place-are-not-recorded)) | The tick per tech kind; whether current HP rises too |
| `research` | Cost effects scale the matching `costs` key and `productionSpeed` divides `costs.time` for items queued after the upgrade; an effect outside `dump.EFFECT_PROPERTIES` has no effect; a veterancy upgrade (`upgrades` category, no effects) is owned with no effect; effects of owned upgrades apply in the order gained | data shape | Veterancy blueprint switches; stacking order of `change` and `multiply` |
| Runner | A mod command's player is its `('player', id)` argument, else the owner of its first entity argument | inferred | Nothing |
| Runner | Simulator events reach the mod's listeners before the rules of the same tick | recorder (events in the tick of the spawn) | Whether a tick rule can see a squad before its event |
| Runner | Payload handles are Lua tables, so a mod that walks a payload by Lua type sees the ID fields (`{EntityID = 100}`), where the game gives userdata | handles are tables (env.md) | Nothing to probe; a mod serializing payloads differs here by design |
