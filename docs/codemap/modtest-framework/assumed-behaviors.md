# Assumed behaviors

Every row is something a fake does that was taken from the `.api` file, official SCAR source or a guess, not seen in the game. The table is the work list for an in-game probe spike; correct the fake and move the row to the observed table in [fakes.md](fakes.md#observed-behaviors) once a probe settles it. Sources: `.api` is `Essence_ScarFunctions.api` from `globals.zip`; "official" is the game's own SCAR through the aoe4 MCP; "spike" is [mod_comms.md](../../research/mod_comms.md).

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
| `Player_SetResource` | Sets the stockpile with no clamping and fires no event | `.api` | Whether `GE_PlayerAddResource` fires |
| `Squad_GetHealth` | The sum of member health | `.api` | Compare with the sum of `Entity_GetHealth` over members |
| `Squad_SetHealth`, `Entity_SetHealth` | The second argument is a fraction of max health | `.api` | Whether 1 means full or 100 % |
| `Squad_IsAlive`, `Entity_IsAlive` | Health > 0 | inferred | A despawned or dead-but-present object |
| `Squad_GetPosition`, `Squad_SetPosition` | The squad's own position, not a member average; `SetPosition` moves members along and ignores `toward` | inferred | Position of a spread squad |
| `Squad_Count`, `Squad_GetFirstEntity` | Count members; `GetFirstEntity` raises on an empty squad | `.api` | Return value for an empty squad |
| `Squad_CreateAndSpawnToward(sbp, player, loadout, pos, toward)` | Creates `loadout` (at least 1) spawned member entities at `pos`, ignores `toward`, returns the squad handle, fires no event | `.api` | Loadout 0; the return value; whether the spawn is immediate |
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
| Event payloads | Whatever the test passes to `fire_event` | spike (payload fields are userdata, mostly unknown) | The field names and types per event type |
| `LocalCommand_*`, `Command_*` | Return nil and change nothing | inferred | Return values (some may return a command ID) |
