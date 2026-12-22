# The probe module

`cmdprobe.scar` sends player commands by name from the in-game console and logs whether each one changed anything. It lives on aoe4-ai's unmerged `claude/command-probe` branch; this file describes it at `e1635cf`. The branch's `docs/codemap/gamemod/aoe4ai2/cmdprobe.md` has the full key syntax and log format. To plan a session, start from the [session steps](../readme.md#session-steps).

The wincondition imports the module, so an edit to it needs a rebuild. It has no raw mode: every call belongs to a named command.

## Console functions

| Function | Does |
|---|---|
| `CmdProbe_Exec(command, key, ...)` | runs a named command. Its arguments are [keys](#keys). One runs at a time |
| `CmdProbe_List()` | prints every command, its slots, and the calls each kind of key picks |
| `CmdProbe_Find("spear")` | prints the blueprint names that contain the text |
| `CmdProbe_Inspect()` | prints the blueprint name and owner of what's under the mouse. The console [blocks the mouse](../data/run_report.md#run-1-2026-11-23-hre-age-ii-no-opponent) while it is open |
| `CmdProbe_Monitor(on)` | prints the command events of orders given through the UI, until called with `false` |
| `CmdProbe_StartSeq()`, `CmdProbe_Next()`, `CmdProbe_Retry()` | run the built-in sequence step by step. It holds a few of the commands that hadn't worked by run 3, not every journey's "Next" line |

```lua
CmdProbe_Exec("queue", "spearman")                       -- unit: EntityBuildSquad at each producer in turn
CmdProbe_Exec("build", "house", "home:30,0", "villager:2") -- 2 villagers build a house 30 m from the start
CmdProbe_Exec("gather", "gold", "villager:5")            -- 5 villagers go to the nearest gold
CmdProbe_Exec("attack", "town_center", "spearman")       -- your spearmen attack the nearest enemy town center
CmdProbe_Exec("ability", "core_formation_wedge", "-", "cg5") -- control group 5, with no target
```

## Keys

A command takes up to three slots, in the order `CmdProbe_List()` prints. `-` skips one.

| Slot | Meaning | When omitted |
|---|---|---|
| `what` | the thing to make, build, research or use | required where the command has it |
| `where` | the target or place | the command's default, usually `mouse` |
| `who` | your actors | the selection, else the command's default actor. `queue` ignores the selection |

One resolver turns a key into a kind of thing, trying the kinds the slot accepts in order. So `spearman` is a unit to produce in `queue`, an enemy target in `attack`, and your own actors in `who`.

| Kind | Example keys |
|---|---|
| unit, building, tech or ability blueprint | `villager`, `house`, `wheelbarrow`, `villager_repair`, or a full blueprint name |
| resource | `food`, `wood`, `gold`, `stone`. As a target it becomes the nearest node |
| squads or entities | a type tag or blueprint name, `cg1` for a control group, `mouse` |
| position | `mouse`, `mark`, `home`, `home:30,0` (metres toward the map centre, then to the side), `x,z`, or any squads or entities key |

- **Blueprint names** are tried as a unit or building type first, then with the player's civ suffix, then exactly, then with the `upgrade_` prefixes for a tech. The civ suffix goes before the exact name because a generic blueprint such as `building_defense_palisade` resolves but builds nothing.
- **Instances** match in the world by owner, and a prefix overrides the slot's owner: `own:`, `ally:`, `enemy:` or `neutral:`. A target is the nearest match. `who` takes every match, or the nearest `n` with `:n`, idle ones first. `idle:` keeps only idle ones. A key that names a building can match more buildings than the one meant.

## Commands

When a cell lists several calls, the next one is tried when a call errors or its check sees no change. Names leave out `LocalCommand_`. Once one call is shown to work, drop the others from its cell.

| Command | Calls, in order |
|---|---|
| `queue` | unit: `EntityBuildSquad`; tech: `EntityUpgrade`, `PlayerUpgrade`; ability: `EntityAbility` |
| `build` | building: `PlayerSquadConstructBuilding`, `PlayerPlaceAndConstructEntitiesPlanned`; wall, palisade or fence, from `mark` to `where`: `PlayerSquadConstructFence`, `PlayerSquadConstructSlottedSpline` |
| `gather` | entity: `SquadEntity/SCMD_Gather`; squad: `SquadSquad/SCMD_Gather` |
| `repair` | building: `SquadEntityAbility` with `villager_repair`, `SquadEntity/SCMD_DefaultAction`; squad: `SquadSquadAbility` with `villager_repair` |
| `move` | position: `SquadMovePos`, `SquadPos/SCMD_Move`; squad: `SquadSquad/SCMD_Move` |
| `attackmove` | `SquadAttackMovePos/SCMD_AttackMove`, `SquadPos/SCMD_AttackMove` |
| `attack` | from squads: `SquadSquadAttack`, `SquadSquad/SCMD_Attack`; `SquadEntityAttack`, `SquadEntity/SCMD_Attack`; position: `SquadPositionAttack`. From buildings: `EntityEntity/CMD_Attack`, `EntitySquad/CMD_Attack` |
| `rally` | `EntityPos`, `EntityEntity` or `EntitySquad`, with `CMD_RallyPoint` |
| `garrison` | building: `SquadEntity/SCMD_Load`, `SquadEntityLoad/SCMD_Load`; ram or other squad: `SquadSquad/SCMD_Load`, `SquadSquadLoad/SCMD_Load` |
| `ungarrison` | from a building: `Entity/CMD_Unload`, `EntityPos/CMD_UnloadSquads`; from a squad: `SquadPos/SCMD_UnloadSquads` |
| `trade` | `SquadEntity/SCMD_Trade` |
| `relic` | relic: `SquadEntityAbility` with `pickup_relic`; own building: the same with `monk_statetree_deposit_relic` |
| `patrol` | `SquadPos/SCMD_AddPatrolPoint`, then the same at `mark` and at the position |
| `stop`, `hold` | `Squad/SCMD_Stop` or `Entity/CMD_Stop`; `Squad/SCMD_HoldPosition` |
| `ability` | the `Squad…Ability`, `Entity…Ability` or `Player…Ability` form for the actor and target. Civ actions such as monk conversion or khan arrows are `ability` keys, not commands |
| `buy`, `sell` | `EntityAbility` on the market, with `core_market_buy_<res>` or `core_market_sell_<res>` |
| `cancel` | production: `Entity/CMD_CancelProduction`, `EntityExt/CMD_CancelProduction` with 0 and 1, `Player/PCMD_CancelProduction`, then the direct `Entity_CancelProductionQueueItem`; foundation: `EntityEntity/CMD_CancelConstruction`, `Entity/CMD_CancelConstruction` |
| `delete` | `Squad/SCMD_Destroy` or `Entity/CMD_Destroy` |
| `mark` | none: stores a position for walls and patrols |

There is no command for tribute, surrender, wall gates, adding builders or a second queued order. A call no command makes needs an entry in `_COMMANDS`, and one in `_ARGS` when the function is new.

`queue` without a `who` sends the order to each finished building with a production queue, one at a time, and the log shows which one took it.

`queued`, `skipCostAndPrereq`, `instant` and `payOnApply` are always `false`. Keep `skipCostAndPrereq` and `instant` that way, so the probe only tests what a player could do. A "Next" line that needs `queued` `true` needs a change to the module.

## Results and logging

Each attempt prints one `[CMDPROBE]` line, which `probe_log.py parse` reads. `who`, `what` and `where` show what each key resolved to, `args` the call as sent, and `res` and `age` tell a cost or prerequisite problem from a call that does nothing.

| Result | Meaning |
|---|---|
| `bad_arg` | a key didn't resolve, or no call fits it. Nothing was sent |
| `error` | the call raised an error, given in `detail` |
| `ok` | what the check reads changed within its window |
| `no_effect` | it didn't change. The order may still have worked |

| The check reads | Commands | Window |
|---|---|---|
| production queue size | `queue` | 2 s |
| production queue size, and whether the building still exists | `cancel` | 2 s |
| actor position | `move`, `attackmove`, `patrol` | 3 s |
| idle and active-command state | `attack`, `gather`, `repair`, `trade`, `relic`, `stop`, `hold`, `ability` | 3 s |
| number of spawned squads | `garrison`, `ungarrison` | 10 s |
| number of buildings with that blueprint | `build` | 5 s |
| resources | `buy`, `sell` | 1 s |
| whether the actor still exists | `delete` | 1 s |
| rally position | `rally` | 0.5 s |

[localcommand.md](localcommand.md#evidence) says which of these checks can't see their effect.

## Open question

Which words find each resource node? `_RESOURCE_NODES` is a guess. Wood, gold and berries were found with it; stone hasn't been looked for.
