# Core command set

The commands the `aoe4ai` library offers agents, as the live session's [`commands.py`](../../research/command-probe/code/commands.py) moves into it. The 46 commands it started from (45 in `commands.py` and the library's `Move`) become 21, one per purpose, and the library picks the SCAR call from the arguments.

The commands are for a seat only the agent plays: no human gives orders or places buildings there.

Status: the 13 unit commands are implemented: `Move`, `Attack`, `AttackMove`, `Patrol`, `Stop`, `HoldPosition`, `Gather`, `DropOff`, `Repair`, `Garrison`, `Ungarrison`, `Delete` and `Surrender`. [interface.md](../../interface.md#commandsender-aoe4aigameshimcommands) describes them, and [below](#where-the-unit-commands-differ) is where they differ from this proposal. The building and player commands aren't implemented and may still change: `Build`, `Train`, `Research`, `AgeUp`, `Rally`, `Cancel`, `UseAbility` and `PlayerAbility`. Of those, only `Build` taking in `BuildTogether`, walls and gates is [decided](../../adr/0002-charge-building-cost.md#consequences). What works in the game is in [journeys.md](../../research/command-probe/drafts/journeys.md).

## Commands

Almost every command also takes `queued=False`, left out of the signatures below. See [Queued orders](#queued-orders).

| Command | Replaces | Notes |
|---|---|---|
| `Move(units, target)` | `Move`, `MoveToSquad` | Added alongside the [published](../../interface.md#commandsender-aoe4aigameshimcommands) `Move(squads, x, z, y=0.0)`, which keeps working |
| `Attack(attackers, target)` | `AttackSquad`, `AttackBuilding`, `AttackAnimal`, `AttackGround`, `TargetFire` | An attacker can be a building |
| `AttackMove` | unchanged | |
| `Patrol` | unchanged | |
| `Stop` | unchanged | |
| `HoldPosition` | unchanged | |
| `Gather(units, target)` | `Gather`, `GatherSquad`, `PickUpRelic` | |
| `DropOff(units, target=None, resume=False)` | `DropOff`, `ForceDropOff`, `DropOffHerd`, `DepositRelic`, `DropRelic` | Whatever the units carry or lead: resources, a relic, sheep. `resume` sends villagers back to their previous target |
| `Build(builders, ...)`, `builders` may be empty | `Build`, `BuildTogether`, `JoinBuild`, `Wall`, `PlaceWall` | Any building: a new one, helping with a foundation, walls and gates, and siege that military units build in the field. See [Build](#build) |
| `Repair(villagers, target)` | `RepairBuilding`, `RepairSquad` | |
| `Garrison(units, target=None)` | `Garrison`, `GarrisonSquad`, `SeekShelter` | `None` is the nearest building |
| `Ungarrison(source, ...)` | `Ungarrison`, `UngarrisonSquad`, `ReturnToWork` | `source` is a building or carrier, or villagers to send back to work |
| `Train` | unchanged | |
| `Research` | unchanged | Leaves age-ups to `AgeUp` |
| `AgeUp(option, ...)` | new | Forwards to `Build` for a landmark or `Research` for an upgrade. Separate because its purpose is distinct. See [AgeUp](#ageup) |
| `Rally(building, target)` | `Rally`, `RallyToEntity`, `RallyToSquad` | |
| `Cancel(...)` | `CancelProduction`, `CancelFoundation` | Always refunds, with no `refund` argument. See [Cancel](#cancel) |
| `UseAbility(actors, ability, target=None)` | `UseAbility`, `BuildingAbility`, `Convert` | See [UseAbility](#useability) |
| `PlayerAbility(name)` | `ChooseCivUpgrade` | Any civ special not tied to a unit or building. See [PlayerAbility](#playerability) |
| `Delete(targets)` | `DeleteSquads`, `DeleteBuilding` | |
| `Surrender` | unchanged | |

## Where the unit commands differ

- `Move` takes a target only by keyword, `Move(squads, target=...)`, since `x` and `z` keep their published places.
- `DropOff` refuses `resume` with a chosen building, and needs `resume=True` when it has no target. `resume` is known to work only [at the nearest drop-off, with one miner](../../research/command-probe/drafts/journeys.md#force-villagers-to-drop-off).
- `Garrison` without a target takes villagers only, since [Seek Shelter](../../research/command-probe/drafts/journeys.md#garrison-villagers-in-the-nearest-building) is a villager ability. Open: what it does for other units.
- `Ungarrison(sources, x, z)` takes several buildings and carriers, and a position. Without a position it takes villagers only. Going back to work is known only [after Seek Shelter](../../research/command-probe/drafts/journeys.md#ungarrison-and-return-to-previous-work).

## Design points and open items

### Targets

The SCAR call depends on whether an ID is a squad, a building or other entity, or a wild animal. The agent doesn't say: the command script [looks it up when it runs](../../codemap/aoe4ai/gameshim.md#commandscriptwriter). An ID never names both a squad and an entity.

### Queued orders

`queued` is an argument on almost every command. `False`, the default, replaces the current order, so the units switch to the new one; `True` follows it. [Some queued orders visibly didn't work](../../research/command-probe/drafts/journeys.md#queued-orders).

These can't take it, because their calls [have no `queued` parameter](../../research/command-probe/drafts/localcommand.md#functions). The first three take exactly 4 arguments and raise with a fifth:

| Command | Call |
|---|---|
| `Rally`; `Attack` from a building; `Ungarrison` of a building | `LocalCommand_EntityPos`, `LocalCommand_EntityEntity`, `LocalCommand_EntitySquad` |
| `Cancel` of a foundation; `Delete` of a building | `LocalCommand_Entity` |
| `Train` | `LocalCommand_EntityBuildSquad`, which always adds to the building's queue |
| `PlayerAbility` with an ability blueprint | `LocalCommand_PlayerAbility` |
| `Surrender` | the game's own function, not a `LocalCommand_*` |

A player can shift-queue a rally and a building's attacks. The agent gets the same result another way:

- **Rally.** The agent sets a building's orders once, after its rally, and the mod [gives them to each unit it makes](../../codemap/gamemod/aoe4ai2/orders.md#unit-orders) as queued orders, so the unit walks to the rally point first and then follows them. Only an unqueued order, given after the unit is produced and before it arrives, replaces that walk.
    - Orders sent by hand prove it works: new units walked to the rally point, then followed two `Move(queued=True)` ([live session 8](../../research/command-probe/data/run_report.md#live-session-8-2026-12-29-english-against-an-idle-ai)).
    - The mod's side works with `move` and `garrison` ([live session 10](../../research/command-probe/data/run_report.md#live-session-10-2026-12-30-english-against-an-idle-ai)); a `gather` in the list is untested. What is left is the library command that calls `AoE4AI_SetUnitOrders`.
- **Attack from a building.** The agent sends the next attack once the target is dead. Untested.

### Build

- When it places something new, `Build` takes the cost itself, at once. When the target is a foundation that is already placed, it charges nothing.
- Villagers are sent only if given. A building or wall can be placed with no builders, and a later `Build` on it sends some.
- `PlaceWall` is dropped as a command: a wall with no builders is `Build` with none.
- With no builders, `LocalCommand_PlayerSquadConstructBuilding` can't be used, since it needs a squad group. The `Planned` calls take none: send them with `payOnApply` `false`, plus our own charge. For a building, `false` is [known to place without charging](../../research/command-probe/drafts/journeys.md#place-a-building); for [the fence version](../../research/command-probe/drafts/localcommand.md#player-functions) it is untried, and so are landmarks, farms and rams through a `Planned` call.
- Open: the site check with no builders. [`Player_CanPlaceStructureOnPosition`](../../research/command-probe/drafts/journeys.md#place-a-building) takes a squad group, and whether it works with an empty one is unchecked.
- A wall is charged [per segment](../../research/command-probe/drafts/journeys.md#build-a-wall-with-a-gate), so `Build` needs the segment count for its check and charge.
- A gate is a second step: an ability on a segment that is already placed.
- Untried: a [ram with the charge](../../research/command-probe/drafts/journeys.md#build-a-ram-with-military-units), and Delhi's troops building walls.

### AgeUp

The arguments [depend on the civ](../../research/command-probe/drafts/journeys.md#age-up): a landmark takes builders and a position, an upgrade needs the building that offers it. A wing and the Golden Tent haven't been sent, and the Golden Tent may need an ability instead of an upgrade. A commandery started but wasn't seen to finish.

### Cancel

- For a foundation, it always gives the cost back. `Build` charged every foundation on the seat, and the game [refunds only what it charged itself](../../research/command-probe/drafts/journeys.md#cancel-a-foundation), so nothing is paid twice.
- A human sharing the seat would break that. It is [an idea for the overseer](../ideas.md#watcher--library); nothing is added for it now.
- For production, it names the item by its place in the building's `queue`, 0 for the one in production, and sends [`Entity_CancelProductionQueueItem`](../../research/command-probe/drafts/journeys.md#cancel-a-queued-unit-or-research). The game gives the whole cost back itself, and no count is kept. It is a state function, not a player's order, so in multiplayer it [would probably desync the game](../../research/command-probe/drafts/other-channels.md#direct-state-functions).
- An upgrade is cancelled the same way, with its [whole cost back](../../research/command-probe/data/run_report.md#live-session-8-2026-12-29-english-against-an-idle-ai).

### UseAbility

The library needs a table of the abilities that take a target, including those whose target is the actor itself, such as `monk_conversion`. Sent without it, they [fire and do nothing](../../research/command-probe/drafts/journeys.md#use-a-unit-or-building-ability).

### PlayerAbility

It sends `LocalCommand_PlayerUpgrade` or `LocalCommand_PlayerAbility`, depending on whether the name is an upgrade or an ability blueprint. Only the first is [known to work](../../research/command-probe/drafts/localcommand.md#player-functions).
