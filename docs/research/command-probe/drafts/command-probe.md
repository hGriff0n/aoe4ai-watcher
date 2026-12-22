# Command probe

This is the plan the probe module was built from. For what to test next, [journeys.md](journeys.md) supersedes it: work through the journeys' "Next" lines, not the command × kind checklist in [Validation loop](#validation-loop). Results and signatures are in [localcommand.md](localcommand.md), which also replaces the catalog step 6 describes. Where the runs proved this plan wrong, those two files are right:

- There is no `stance` command to test, since players can't set a stance.
- The market owns the `buy` and `sell` abilities, so `PlayerAbility` can't send them.
- The `garrison`, `ungarrison`, `rally` and `ability` checks can't see their effects.
- Functions marked "not in `.api`" are in it, except the two formation ones.

The villager auto-queue (`LocalCommand_EntityBuildSquad`, commit `4c9c647`) showed a mod script can issue real player commands. This plan finds out which of the engine's command functions work, and with what arguments, by calling them from the in-game console.

## Inventory

Source: the live dump in `data/globals/` (`functions.json`, `enums.json`). The official `.api` file lists a few functions the dump doesn't have (for example `LocalCommand_PlayerSquadConstructBuildingCheat`), so the dump decides what exists.

### Command functions (64)

Every function takes `player` first. Below, `eg` is an EGroup, `sg` an SGroup, `pos` a Position, `q` the `queued` bool, `skip` is `skipCostAndPrereq`.

**Entity (buildings): send from an EGroup**

| Function | Arguments after `player` | Enum |
|---|---|---|
| `LocalCommand_Entity` | `eg, cmd` | `CMD_*` |
| `LocalCommand_EntityExt` | `eg, cmd, int, q` | `CMD_*` |
| `LocalCommand_EntityPos` | `eg, cmd, pos` | `CMD_*` |
| `LocalCommand_EntityEntity` | `eg, cmd, targetEg` | `CMD_*` |
| `LocalCommand_EntitySquad` | `eg, cmd, targetSg` | `CMD_*` |
| `LocalCommand_EntityPosSquad` | `eg, cmd, pos, sg` | `CMD_*` |
| `LocalCommand_EntityBuildSquad` | `eg, squadPbg` | known working |
| `LocalCommand_EntityUpgrade` | `eg, upgradePbg, instant, q` | |
| `LocalCommand_EntityAbility` | `eg, abilityPbg, skip, q` | |
| `LocalCommand_EntityPosAbility` | `eg, pos, abilityPbg, skip, q` | |
| `LocalCommand_EntityPosDirAbility` | `eg, pos, dir, abilityPbg, skip, q` | |
| `LocalCommand_EntityTargetEntityAbility` | `eg, entityId, abilityPbg, skip, q` | |
| `LocalCommand_EntityTargetSquadAbility` | `eg, squadId, abilityPbg, skip, q` | |

**Squad (units): send from an SGroup**

| Function | Arguments after `player` | Enum |
|---|---|---|
| `LocalCommand_Squad` | `sg, cmd, q` | `SCMD_*` |
| `LocalCommand_SquadExt` | `sg, cmd, int, q` | `SCMD_*` |
| `LocalCommand_SquadPos` | `sg, cmd, pos, q` | `SCMD_*` |
| `LocalCommand_SquadPosExt` | not in `.api`; resolve from dump | `SCMD_*` |
| `LocalCommand_SquadEntity` | `sg, cmd, targetEg, q` | `SCMD_*` |
| `LocalCommand_SquadEntityExt` | `sg, cmd, targetEg, int, q` | `SCMD_*` |
| `LocalCommand_SquadEntityBool` | `sg, cmd, targetEg, bool, q` | `SCMD_*` |
| `LocalCommand_SquadSquad` | `sg, cmd, targetSg, q` | `SCMD_*` |
| `LocalCommand_SquadSquadExt` | not in `.api`; resolve from dump | `SCMD_*` |
| `LocalCommand_SquadMovePos` | `sg, pos, q, reverse, split, proximity` | |
| `LocalCommand_SquadMovePosFacing` | `sg, pos, facing, q, reverse, split, proximity` | |
| `LocalCommand_SquadAttackMovePos` | `sg, cmd, pos, planName, q, split` | `SCMD_*` |
| `LocalCommand_SquadPositionAttack` | `sg, pos, checkFow, stationary, planName, q` | |
| `LocalCommand_SquadEntityAttack` | `sg, targetEg, checkFow, stationary, planName, q` | |
| `LocalCommand_SquadSquadAttack` | `sg, targetSg, checkFow, stationary, planName, q` | |
| `LocalCommand_SquadRetreatPos` | `sg, pos, q, allowNonInteractive` | |
| `LocalCommand_SquadPath` | `sg, pathName, pathIndex, fromClosest, loopType, attackMove, pauseTime, forward, q` | |
| `LocalCommand_SquadUpgrade` | `sg, upgradePbg, instant, q` | |
| `LocalCommand_SquadAbility` | `sg, abilityPbg, skip, q` | |
| `LocalCommand_SquadPosAbility` | `sg, pos, abilityPbg, skip, q` | |
| `LocalCommand_SquadEntityAbility` | `sg, targetEg, abilityPbg, skip, q` | |
| `LocalCommand_SquadSquadAbility` | `sg, targetSg, abilityPbg, skip, q` | |
| `LocalCommand_SquadMultiTargetAbility` | not in `.api`; resolve from dump | |
| `LocalCommand_SquadEntityLoad` / `SquadSquadLoad` | not in `.api`; resolve from dump | |
| `LocalCommand_SquadSetCombatStance` / `SquadSetWeaponPreference` | not in `.api`; resolve from dump | |
| `LocalCommand_BeginSendingSquadCommandsAsFormation` / `End…` | not in `.api`; resolve from dump | |

**Player: commands with no unit as the actor**

| Function | Arguments after `player` | Enum |
|---|---|---|
| `LocalCommand_Player` | `dest, cmd` | `PCMD_*` |
| `LocalCommand_PlayerExt` | `dest, cmd, int, q` | `PCMD_*` |
| `LocalCommand_PlayerPos` | `dest, cmd, pos` | `PCMD_*` |
| `LocalCommand_PlayerPosExt` | `dest, cmd, pos, int, q` | `PCMD_*` |
| `LocalCommand_PlayerEntity` | `dest, cmd, targetEg` | `PCMD_*` |
| `LocalCommand_PlayerUpgrade` | `upgradePbg, instant, q` | |
| `LocalCommand_PlayerAbility` / `PlayerPosAbility` / `PlayerPosDirAbility` / `PlayerMultiTargetAbility` | `dest, [pos, [dir]], abilityPbg, skip` | |
| `LocalCommand_PlayerSquadConstructBuilding` | `sg, ebp, pos, facingPos, q` | |
| `LocalCommand_PlayerSquadConstructFence` / `…Field` / `…SlottedSpline*` | `sg, ebp, posStart, posEnd, q` | |
| `LocalCommand_PlayerPlaceAndConstructEntitiesPlanned` | `ebp, pos, facingPos, q, payOnApply` | |
| `LocalCommand_PlayerPlaceAndConstructFencePlanned` / `…SlottedSpline*` | `ebp, posStart, posEnd, q, payOnApply` | |
| `SynchronizedCommand_PlayerAbility` / `…PosAbility` / `…PosDirAbility` | same as the `LocalCommand_` versions | |

Out of scope: `LocalCommand_Init`, `Command_PlayerBroadcastMessage`.

### Command enums

- `SCMD_*` (56): squad commands, for example `Move`, `Attack`, `AttackMove`, `Gather`, `BuildStructure`, `Stop`, `HoldPosition`, `Load`/`Unload`, `Patrol`, `Retreat`, `Trade`, `Upgrade`, `Face`.
- `CMD_*` (61): entity commands. The `.api` doc names only `DefaultAction`, `Stop`, `Destroy`, `BuildSquad`, `CancelProduction`, `RallyPoint` and `AttackForced` as valid for `LocalCommand_Entity`. Many others (`Death`, `Stun`, `Projectile`, `KnockedBack`) look like engine-internal states.
- `PCMD_*` (22): player commands, including `Upgrade`, `CancelProduction`, `ResourceDonation`, `Surrender`, and the `Cheat*`/`AIPlayer*` ones.

The probe only uses an enum value through a named command that needs it. A value that no player action maps to stays untested.

## The console function

One new file, `gamemod/aoe4ai2/assets/scar/cmdprobe.scar`, loaded with `DynImport` from the wincondition so it reloads without a rebuild. Every action goes through one named-command entry point. There is no raw or sweep mode. The public names follow the SCAR style guide's `<Namespace>_<Verb>` pattern.

```lua
CmdProbe_Exec(command, ...)   -- run a named command; its args are keys
CmdProbe_List()               -- print every command, its slots, and the functions each key kind picks
CmdProbe_Find("spear")        -- print the blueprint names and type tags that match
CmdProbe_Inspect()            -- print the blueprint name, type tags and owner of what's under the mouse
```

Examples:

```lua
CmdProbe_Exec("queue", "spearman")                    -- unit → EntityBuildSquad at a barracks
CmdProbe_Exec("queue", "wheelbarrow")                 -- tech → EntityUpgrade at a town center
CmdProbe_Exec("build", "house", "mark", "villager:2") -- 2 villagers build a house at the marked point
CmdProbe_Exec("gather", "gold", "villager:5")         -- 5 villagers go to the nearest gold
CmdProbe_Exec("attack", "town_center", "spearman")    -- your spearmen attack the nearest enemy town center
CmdProbe_Exec("attack", "archer")                     -- the selection attacks the nearest enemy archers
CmdProbe_Exec("garrison", "town_center", "villager")  -- every villager garrisons the nearest own town center
CmdProbe_Exec("ability", "villager_repair", "mouse")  -- ability aimed at whatever is under the mouse
```

## Keys

Every argument after the command name is a key. One shared resolver turns every key into a typed **ref**, for every command. Each command then picks its engine function from the ref's kind. So a key works the same way in every command. For example, `spearman` is a unit to produce in `queue`, an enemy target in `attack`, and your own actors in the `who` slot.

### Slots

Each command takes up to three slots, in a fixed order that `CmdProbe_List()` prints.

| Slot | Meaning | When omitted |
|---|---|---|
| `what` | the thing to make, build, research, use or set (unit, building, tech, ability, resource, stance) | required where the command has it |
| `where` | the target or place: an instance, a position, a player | `mouse`: what's under the mouse, else the mouse position |
| `who` | your actors | the selection, else the command's default actor |

### Ref kinds

| Kind | Example keys | How it's resolved |
|---|---|---|
| `unit_bp` | `villager`, `spearman`, `unit_spearman_2_fre` | the blueprint chain below |
| `building_bp` | `house`, `barracks`, `palisade_wall`, a landmark name | the blueprint chain below |
| `tech` | `wheelbarrow`, `spearman_2`, `feudal_age_abb` | the blueprint chain below |
| `ability` | `villager_repair`, `core_market_buy_food` | the blueprint chain below |
| `resource` | `food`, `wood`, `gold`, `stone` | fixed words |
| `stance` | `aggressive`, `defensive`, `standground`, `holdfire` | fixed words |
| `squads` | any unit type tag or unit blueprint name | nearest matching squads in the world |
| `entities` | any building or object type tag, blueprint name, or `sheep`, `berry`, `deer`, `tree`, `relic`, `farm` | nearest matching entities in the world |
| `position` | `mouse`, `mark`, `home`, `"x,z"`, or any `squads`/`entities` key | the coordinates, or the found instance's position |
| `player` | `p1`…`p8`, `ally`, `enemy` | the player in that slot, or the nearest one with that relationship |

The same key can resolve to several kinds. Each command slot lists the kinds it accepts, in order of preference. The resolver tries them in that order, and the first one that resolves wins.

**Blueprint chain** (for `unit_bp`, `building_bp`, `tech` and `ability`), first match wins:

1. Unit or building type through `Cardinal_ConvertTypeToSquadBlueprint` / `…EntityBlueprint`, which handle civ variants and age tiers.
2. Exact blueprint name through `BP_Get{Squad,Entity,Upgrade,Ability}Blueprint`.
3. The same name with the player's civ suffix added (`…_jpn`).
4. Short tech names: `upgrade_` + key, then `upgrade_unit_` + key, then `upgrade_unit_town_center_` + key, each with and without the civ suffix.

**Instance search** (for `squads` and `entities`):

- Candidates come from `World_GetAllSquadsOfType` / `World_GetAllEntitiesOfType`, or from `Squad_IsOfType` / `Entity_IsOfType` or a blueprint-name match.
- The slot sets an owner filter, and a prefix on the key overrides it: `own:`, `enemy:`, `ally:` or `neutral:` (`attack own:house` is allowed).
- The nearest candidate to the actors' centre wins, found with `World_GetClosest`. When there are no actors, the nearest to the mouse wins.
- In the `who` slot, the key matches all of your instances of that type. A `:n` suffix (`villager:3`) takes the `n` nearest, idle ones first.
- `resource` in a `where` slot becomes the nearest neutral node, farm or tree that gives that resource.

### Commands and how they pick a function

The function depends on the `where`/`what` kind, plus whether the actors are squads, buildings or the player. When a cell lists more than one function, they're tried in order: if a call errors or has no effect, the next attempt uses the next function, and every attempt is logged.

| Command | Slots (accepted kinds, owner) | Ref kind → function |
|---|---|---|
| `queue` | what (`unit_bp`, `tech`, `ability`), who (`entities`, own) | `unit_bp` → `EntityBuildSquad` · `tech` → `EntityUpgrade` → `PlayerUpgrade` · `ability` → `EntityAbility` (Abbasid wings and similar) |
| `build` | what (`building_bp`), where (`position`), who (`squads`, own; default the nearest idle villager) | building → `PlayerSquadConstructBuilding` → `PlayerPlaceAndConstructEntitiesPlanned` · wall/palisade/fence (by type tag) → `PlayerSquadConstructFence` → `PlayerSquadConstructSlottedSpline`, from `mark` to `where` |
| `gather` | where (`resource`, `entities` neutral/own), who (`squads`, own; default idle villagers) | `entities` → `SquadEntity` `SCMD_Gather` |
| `repair` | where (`entities` own, `squads` own), who (`squads`, own) | `entities` → `SquadEntityAbility` `villager_repair` → `SquadEntity` `SCMD_DefaultAction` · `squads` (siege) → `SquadSquadAbility` `villager_repair` |
| `move` | where (`position`, `squads` own), who (`squads`, own) | `position` → `SquadMovePos` → `SquadPos` `SCMD_Move` · `squads` → `SquadSquad` `SCMD_Move` (follow) |
| `attackmove` | where (`position`), who (`squads`, own) | `position` → `SquadAttackMovePos` → `SquadPos` `SCMD_AttackMove` |
| `attack` | where (`squads` enemy, `entities` enemy, `position`), who (`squads` or `entities`, own) | squad actors: `squads` → `SquadSquadAttack` → `SquadSquad` `SCMD_Attack` · `entities` → `SquadEntityAttack` → `SquadEntity` `SCMD_Attack` · `position` → `SquadPositionAttack` (ground attack) — building actors: `entities` → `EntityEntity` `CMD_Attack` · `squads` → `EntitySquad` `CMD_Attack` |
| `rally` | where (`position`, `entities`, `squads`), who (`entities`, own) | `position` → `EntityPos` `CMD_RallyPoint` · `entities` → `EntityEntity` `CMD_RallyPoint` · `squads` → `EntitySquad` `CMD_RallyPoint` |
| `garrison` | where (`entities` own, `squads` own), who (`squads`, own) | `entities` → `SquadEntity` `SCMD_Load` → `SquadEntityLoad` · `squads` (ships, rams) → `SquadSquad` `SCMD_Load` → `SquadSquadLoad` |
| `ungarrison` | who (`entities` or `squads`, own), where (`position`) | building actors → `Entity` `CMD_Unload` → `EntityPos` `CMD_UnloadSquads` · squad actors → `SquadPos` `SCMD_UnloadSquads` |
| `trade` | where (`entities`, own/ally market), who (`squads`, own; default the traders) | `entities` → `SquadEntity` `SCMD_Trade` |
| `relic` | where (`entities` neutral relic, or own building), who (`squads`, own; default monks) | relic → `SquadEntity` `SCMD_PickUpSimItem` → `SquadEntityAbility` `pickup_relic` · own building → `SquadEntityAbility` `monk_statetree_deposit_relic` |
| `patrol` | where (`position`), who (`squads`, own) | `SquadPos` `SCMD_Patrol` from `mark`, then `SquadPos` `SCMD_AddPatrolPoint` |
| `stance` | what (`stance`), who (`squads`, own) | `SquadSetCombatStance` → `SquadExt` `SCMD_CombatStance` |
| `stop` | who (`squads` or `entities`, own) | squads → `Squad` `SCMD_Stop` · entities → `Entity` `CMD_Stop` |
| `hold` | who (`squads`, own) | `Squad` `SCMD_HoldPosition` |
| `ability` | what (`ability`), where (none, `position`, `entities`, `squads`), who (`squads`, `entities` or the player) | Actor kind picks `Squad*`, `Entity*` or `Player*`. The `where` kind picks the variant: none → `SquadAbility` / `EntityAbility` / `PlayerAbility` · `position` → `SquadPosAbility` / `EntityPosAbility` / `PlayerPosAbility` · `entities` → `SquadEntityAbility` / `EntityTargetEntityAbility` · `squads` → `SquadSquadAbility` / `EntityTargetSquadAbility` |
| `buy` / `sell` | what (`resource`) | `PlayerAbility` `core_market_buy_<res>` / `core_market_sell_<res>` |
| `tribute` | what (`resource`), amount, where (`player`) | `PlayerExt` `PCMD_ResourceDonation` |
| `cancel` | who (`entities` own, a building or a foundation) | producing building → `Entity` `CMD_CancelProduction` → `Player` `PCMD_CancelProduction` · foundation → `EntityEntity` `CMD_CancelConstruction` |
| `delete` | who (`squads` or `entities`, own) | squads → `Squad` `SCMD_Destroy` · entities → `Entity` `CMD_Destroy` |
| `mark` | where (`position`) | none: stores the point for `build` walls and `patrol` |

Monk conversion and healing, Khan arrows, the Rus bounty and other civ actions are `ability` keys. They don't get commands of their own.

Ages advance by building a landmark, so the age-up is `build <landmark>`. `queue feudal_age_abb`-style techs cover the civs that age up through an upgrade.

### Producer search

When `queue` has no `who` and nothing is selected, it looks for a building that can make the item. It sends the command to the player's complete buildings that have a production queue, one at a time. After each, it waits 0.5 s and checks whether that building's `Entity_GetProductionQueueSize` grew. The log records which building took the item, so a map of item to producer builds up without a hand-kept table. The same search with `World_GetClosest` order serves `who`-less `ability` calls on buildings.

### Fixed arguments

| Arg | Value |
|---|---|
| `player` | `Game_GetLocalPlayer()` |
| facing | from the actors' centre toward `where` |
| `queued`, `skipCostAndPrereq`, `instant`, `payOnApply` | `false` |

`skipCostAndPrereq` and `instant` stay `false` on every call, so the probe only tests what a legal player action can do.

## Results and logging

Every attempt prints one line to the SCAR log under a fixed prefix, so a script can parse it. The line records each slot's key, the kind it resolved to, and the function picked:

```
[CMDPROBE] id=17 cmd=attack where=town_center:entities(enemy,id=4211) who=spearman:squads(own,n=6) fn=LocalCommand_SquadEntityAttack result=ok detail="active cmd idle->attack" res=f120/w80/g0/s0 age=2
```

| Result | Meaning |
|---|---|
| `bad_arg` | a slot's key didn't resolve to any kind the slot accepts, so nothing was sent; `detail` lists the kinds tried and the nearest names from `CmdProbe_Find` |
| `error` | the call raised an error inside `pcall`; the message goes in `detail` |
| `ok` | the command was sent, and the expected state change was seen in the command's check window |
| `no_effect` | the command was sent, but no change was seen in the check window |

Each command names the change it expects and how long to wait:

| Change | Commands | Window |
|---|---|---|
| production queue grows | `queue` | 0.5 s |
| production queue shrinks, or the foundation is gone | `cancel` | 0.5 s |
| actor position changes | `move`, `attackmove`, `patrol`, `ungarrison` | 3 s |
| active command changes | `attack`, `gather`, `repair`, `trade`, `relic`, `stop`, `hold`, `stance`, `ability` | 3 s |
| actors disappear into the holder | `garrison` | 3 s |
| a new foundation appears | `build` | 5 s |
| resources change | `buy`, `sell`, `tribute` | 1 s |
| the actor is gone | `delete` | 1 s |
| rally position changes | `rally` | 0.5 s |

The resources and age on each line separate a bad setup (couldn't afford it, missing a prerequisite) from a function that really does nothing.

## Validation loop

1. **Build the probe.** Write one Mod test runner test with a fake world. It checks that the resolver gives the right kind for each slot's preference order (`spearman` as `unit_bp` in `queue`, as enemy `squads` in `attack`, as own `squads` in `who`), the owner prefixes, the `:n` suffix, the blueprint chain's civ-suffix and short-tech steps, the function each kind dispatches to, the fallback to the next function, and that `bad_arg` sends nothing.
2. **Checklist run.** The checklist has one row per command × kind accepted by its `where` or `what` slot. Each row gives a console line and a setup note ("enemy TC visible", "200 gold"). A short script in `docs/research/command-probe/code/` generates it from `CmdProbe_List()` output. Run it in a skirmish on a fixed map and save the SCAR log.
3. **Civ spread.** Repeat the `queue`, `build` and `ability` rows for at least three civs with different blueprint suffixes, for example English, Japanese and Abbasid.
4. **Parse.** The same script turns `[CMDPROBE]` lines into a table of command × kind × function × result in `data/`.
5. **Triage.** Fix `error` and `bad_arg`, usually resolver gaps or a wrong arg order, and rerun. A `no_effect` gets one retry with a fixed setup before its function is marked unusable for that command and kind.
6. **Graduate.** For each command × kind, the function that worked becomes the only one in its cell. That table is the command catalog the AI layer issues against, which is a follow-up issue. The table and measurements go in the PR, not in `docs/`.

## Open questions

- Can the console call a mod global directly, or does it need a `UI_CreateCommand` or chat hook? Check this first, with `CmdProbe_List()`.
- Do the selection and mouse functions work from a console call? If they don't, `mouse` falls back to `home`, and `who` needs a key.
- What type tags do resource nodes carry (berries, gold, stone, fish, trees)? `CmdProbe_Inspect()` on each node answers this in the first session, and the `resource` → node mapping is filled in from it.
- `LocalCommand_*` sends as the local player. Commands for an AI player slot are out of scope here.
