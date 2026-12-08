# Command probe

`gamemod/aoe4ai2/assets/scar/cmdprobe.scar` sends real player commands by name from the console and logs whether each one changed anything, to find which `LocalCommand_*` functions work from a mod script and with what arguments. The wincondition stub `import`s it, so it is packaged with the mod and an edit needs a rebuild ([building.md](../../../building.md#aoe4ai2)). The research it serves, and the script that parses its log, are in [research/command-probe](../../../research/command-probe/readme.md).

## Console functions

| Function | Does |
|---|---|
| `CmdProbe_Exec(name, key, ...)` | Runs command `name`. Each key fills the command's next slot, in slot order; trailing slots can be left out (see [Keys](#keys)). One probe runs at a time: an `Exec` while one is in flight logs `busy id=<running> skipped=<new>` and does nothing |
| `CmdProbe_List()` | Logs every command with its slots (`name(kind\|kind,owner)`), its check, and each dispatch key's cells in the order they are tried. This is the reference for what each command accepts |
| `CmdProbe_Find(text)` | Logs every squad, entity, upgrade and ability blueprint name containing `text`, then a `matches=` count. Type tags can't be listed through the API, so only names are searched |
| `CmdProbe_Inspect()` | Logs the kind, ID, blueprint, relation to the local player and position of the squad or entity under the mouse |
| `CmdProbe_Monitor(on)` | With no argument or `true`, logs every command event (`GE_PlayerCommandIssued`, `GE_SquadCommandIssued`, `GE_EntityCommandIssued`, `GE_DefaultCommandIssued`, `GE_SquadBuildCommandIssued`, `GE_FormationSquadGroupCommandIssued`, `GE_AbilityExecuted`) until called with `false`. Clicking a button then shows the command it sends with its enum and parameters, which is how to find the command type and target a UI action sends. The payload carries no blueprint or `cmdparam`. See [Log](#log) |
| `CmdProbe_StartSeq()` | Starts the built-in sequence (`_SEQUENCE`) over: logs the control groups it expects (`_SEQ_GROUPS`: `cg2` a builder villager, `cg5` military), what later steps need built or trained (`_SEQ_NEEDS`, as `seq needs` lines: barracks, mill, market, trade cart, monastery, a monk holding a relic, AI opponent) and the first step as `seq next step=<i>/<n> setup="..." run=CmdProbe_Exec(...)` |
| `CmdProbe_Retry()` | Runs the current sequence step again, for after fixing its setup. Logs `seq busy` while a probe is in flight and `seq error` before the first `Next` |
| `CmdProbe_Next()` | Runs the next sequence step through `CmdProbe_Exec`, then logs the setup for the step after it. Starts the sequence if `StartSeq` wasn't called. A step with only a setup is done by hand and logs `run=by hand`. While a probe is in flight it logs `seq busy` and doesn't advance; after the last step it logs `seq done`. The steps are only the commands that haven't worked yet in [the run report](../../../research/command-probe/data/run_report.md): cancel, queue a unit and a tech, the palisade, buy, trade, relic deposit and the attacks, with fixed `home:d,s` positions; the ones that need an AI opponent come last |
| `CmdProbe_OnCheck()` | Rule callback, not for the console: runs when the current attempt's check window ends |

Commands are sent as the local player (`Game_GetLocalPlayer`). The dev console blocks game input while it is open, so `mouse` keys typed in it read the origin and nothing under the cursor; use positions or control groups there.

## Keys

A key is a string. The resolver tries the kinds a slot accepts in order and takes the first that matches:

| Kind | Key | Resolves to |
|---|---|---|
| `unit_bp`, `building_bp`, `tech`, `ability` | A blueprint name or short name, such as `spearman` or `wheelbarrow` | A blueprint, found by the [blueprint chain](#blueprint-chain) |
| `resource` | `food`, `wood`, `gold`, `stone` | The `RT_*` value. In a `where` slot it becomes the nearest node that gives it, searched by the words in `_RESOURCE_NODES` |
| `squads`, `entities` | An [instance key](#instance-keys) | A group of instances, built in an `SGroup`/`EGroup` named `cmdprobe_<slot>` |
| `position` | `mouse` (terrain under the mouse, else the home position), `mark` (set by the `mark` command), `home` (the starting position), `home:d,s` (d metres from the starting position toward the map centre, the origin, and s to the side of that line), `x,z`, or an instance key | A position. An instance key gives the centre of the matches, unless the slot also accepts that instance kind itself |

### Instance keys

`[owner:][idle:]name[:n]`, `mouse` for whatever is under the mouse, or `cg<n>` for every squad (or entity, in an `entities` slot) in control group n, 0-9, read with `Misc_GetControlGroupContents`.

- **name** matches a blueprint name exactly, or as a run of whole `_`-separated words in it (`spear` doesn't match `spearman_2`, `spearman` does), or as a type tag (`Squad_IsOfType`/`Entity_IsOfType`).
- **owner** is `own`, `ally`, `enemy` or `neutral`, relative to the local player; without it the slot's owner applies (`friendly` and `any` exist only as slot owners). World-owned items are `neutral`. Neutral squads, such as unclaimed sheep, are not searched.
- **n** applies in a `who` slot: the n nearest matches. Without it a `who` slot takes every match; any other slot takes the nearest one.
- **idle:** keeps only idle squads, when there are any. In a `who` slot idle squads sort first anyway.

Distances are measured from the `who` actors, else from the mouse. `who` resolves first for this reason, then `what`, `amount` and `where`.

An omitted `who` key takes the current selection (except in `queue`), then the slot's fallback key (such as `villager:1` for `build` or `idle:villager` for `gather`). `ability` falls back to the player itself. When `queue` has no `who` key, it tries each of the player's finished buildings with a production queue in turn, and `PlayerUpgrade` once after them. An omitted key in any other slot uses the slot's default, usually `mouse`; the key `-` omits a slot to give a later one a key (`CmdProbe_Exec("ability", "core_formation_wedge", "-", "cg5")`). A key that resolves to nothing logs `bad_arg`. `cancel` narrows its `who` entities to the ones with something in their production queue, when any has.

### Blueprint chain

A blueprint key is tried, in order, as:

1. a type converted by `Cardinal_ConvertTypeToSquadBlueprint`/`Cardinal_ConvertTypeToEntityBlueprint` (squads and entities only), which picks the civ variant and age tier;
2. the name with the civ suffix: the first three letters of the race name (`jpn` for `japanese`, listed in `_SUFFIX_EXCEPTIONS`), plus any `_ha_<n>` variant;
3. the exact name (a generic blueprint such as `building_defense_palisade` exists but builds nothing, so the civ variant goes first);
4. for techs, the name under each of `_TECH_PREFIXES` (`upgrade_`, `upgrade_unit_`, `upgrade_unit_town_center_`), with and without the suffix.

## Commands

`_COMMANDS` holds one entry per command:

| Field | Meaning |
|---|---|
| `slots` | The command's slots in key order: `{name, kinds, owner =, default =, fallback =}`. Slot names are `who`, `what`, `where` and `amount` |
| `check` | Which [check](#checks) decides whether the command worked |
| `by` | The dispatch key: a slot name, giving that slot's resolved kind, or a function of the resolved context |
| `fns` | Dispatch key → cells tried in order |
| `producers` | Set on `queue` only: lets `who` be empty and search producers instead |

A cell names a function and its extras:

- `Fn` calls `LocalCommand_Fn`, with the arguments `_ARGS.Fn` builds from the resolved refs. `queued`, `skipCostAndPrereq`, `instant` and `payOnApply` are always `false`.
- `Fn/ENUM` passes the global `ENUM` (an `SCMD_*`, `CMD_*` or `PCMD_*`) as the command type.
- `Fn@ability` sends the ability blueprint `ability` instead of the `what` one; `%s` in it is filled from the `what` key (`core_market_buy_%s`).
- `Fn/ENUM#n` passes n as the call's `cmdparam` (`EntityExt/CMD_CancelProduction#0`), so each value is its own attempt.
- `A+B` sends both calls as one attempt (`patrol`'s second cell: a patrol point at the mark, then at the position).

Each cell is one attempt. When an attempt raises it logs `error` and the next cell is tried at once; when its check sees no change it logs `no_effect` and the next is tried. The first `ok` ends the probe. Adding a command takes a `_COMMANDS` entry, plus an `_ARGS` builder for any function not yet in it.

Dispatch that the slot kinds don't show:

| Command | Picks |
|---|---|
| `build` | The fence and spline functions when the building's name contains `wall`, `palisade` or `fence`. Buildings face away from the builder |
| `cancel` | The construction-cancel functions when the `who` entity is under construction, else the production-cancel ones. The last production cell, `CancelQueueItem`, calls `Entity_CancelProductionQueueItem(entity, 0)`: a script call on the simulation, not a player command (`_FUNCTIONS`, `_NO_PLAYER`) |
| `relic` | The deposit ability when the `where` entity is the player's own, else pick-up |
| `mark` | Sends nothing: stores the `where` position for the `mark` key and logs `ok` |

## Checks

Before each attempt the probe reads a snapshot; a one-shot rule reads it again after the window. A different value is `ok`.

| Check | Snapshot | Window (s) |
|---|---|---|
| `queue` | Summed production queue size of the `who` entities | 2 |
| `cancel` | Queue size plus whether each `who` entity is still valid | 2 |
| `position` | Centre of the `who` squads | 3 |
| `active` | For squads, each one's idle and active-command state; for entities, each one's active command; for the player, its resources | 3 |
| `spawned` | Number of the player's spawned squads, so `garrison` and `ungarrison` pass whatever squads moved | 10 |
| `foundation` | Number of the player's entities with the `what` blueprint | 5 |
| `resources` | The player's food, wood, gold and stone | 1 |
| `gone` | How many of the `who` IDs are still valid | 1 |
| `rally` | First rally point of the first `who` entity | 0.5 |

A command that changes something the snapshot doesn't read logs `no_effect` though it worked.

## Log

Every line starts with `[CMDPROBE] `. Each attempt, and each command that fails before sending, logs one result line:

`id=3 cmd=attack what=- where=town_center:entities(enemy,n=1,id=1000123) who=spearman:1:squads(own,n=1,id=1000456) fn=SquadEntityAttack result=ok detail="true/false->false/true" args="SquadEntityAttack(player, squads[1000456], entities[1000123], false, false, , false)" res=f200/w150/g100/s0 age=1`

| Field | Meaning |
|---|---|
| `id` | Probe number, counted from 1 per load. Every attempt of one `Exec` shares it |
| `cmd` | Command name |
| `what`, `where`, `who` | `<key>:<kind>(<detail>)`, or `-` when the slot is empty. Detail is `<relation>,n=<count>,id=<first ID>` for instances, `x,z` for positions, else the name. `key` is `selection` or `producer`/`producers` when `who` came from those. Shows what the key actually resolved to |
| `fn` | The cell sent, `-` when nothing was |
| `result` | `ok`: the check saw a change. `no_effect`: it didn't; the next cell follows. `error`: the call raised; `detail` is the message. `bad_arg`: the command, a key or the dispatch key didn't resolve; `detail` names the slot and the kinds tried |
| `detail` | For checks, `<before>-><after>` snapshot values |
| `args` | Each `LocalCommand_*` call the attempt sent, `+` between calls: the function, then its arguments with groups as `squads[<ids>]`/`entities[<ids>]` (up to 5), positions as `x,z`, blueprints as `bp:<name>`, enums as the engine prints them. `-` when nothing was sent |
| `res`, `age` | The player's resources and age at the log, for telling a cost or prerequisite failure from a wrong call |

While `CmdProbe_Monitor` is on, each command event logs one line:

`event=GE_SquadCommandIssued gt=42.125 {command=SquadCommandType(23) squad=squad:1000456(unit_spearman_2_eng) target=12.0,40.5}`

The payload prints field by field with sorted keys: squads and entities as `squad:<id>(<blueprint>)`/`entity:<id>(<blueprint>)`, players as `p<id>`, positions as `x,z`, blueprints as `bp:<name>`, nested tables in braces down to 3 levels, and anything else, enums included, as `tostring` gives it. `probe_log.py parse` skips these lines.
