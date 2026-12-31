# Core command set

The commands the `aoe4ai` library offers agents. The 46 commands it started from (45 in the live session's `commands.py` and the library's `Move`) became 23, one per purpose, and the library picks the SCAR call from the arguments.

The commands are for a seat only the agent plays: no human gives orders or places buildings there.

Status: implemented. [interface.md](../../interface.md#commandsender-aoe4aigameshimcommands) describes the commands, and [below](#where-the-library-differs) is where they differ from this proposal. What is left is to try [what no game has shown yet](../../research/unknown_gameplay.md#uses-of-the-librarys-commands-not-tried-in-a-game). What works in the game is in [journeys.md](../../research/command-probe/drafts/journeys.md).

## Commands

Almost every command also takes `queued=False`, left out of the signatures below. See [Queued orders](#queued-orders).

| Command | Replaces | Notes |
|---|---|---|
| `Move(units, target)` | `Move`, `MoveToSquad` | Replaces the earlier `Move` and is compatible with it: `Move(squads, x, z, y=0.0)`, positional or by keyword, still works |
| `Attack(attackers, target)` | `AttackSquad`, `AttackBuilding`, `AttackAnimal`, `AttackGround`, `TargetFire` | An attacker can be a building |
| `AttackMove` | unchanged | |
| `Patrol` | unchanged | |
| `Stop` | unchanged | |
| `HoldPosition` | unchanged | |
| `Gather(units, target)` | `Gather`, `GatherSquad`, `PickUpRelic` | |
| `DropOff(units, target=None)` | `DropOff`, `ForceDropOff`, `DropOffHerd`, `DepositRelic`, `DropRelic` | Whatever the units carry or lead: resources, a relic, sheep. Without a target, villagers go to the nearest drop-off, then back to work |
| `Build(builders, ...)`, `builders` may be empty | `Build`, `BuildTogether`, `JoinBuild`, `Wall`, `PlaceWall` | Any building: a new one, helping with a foundation, walls and gates, and siege that military units build in the field. See [Build](#build) |
| `Repair(villagers, target)` | `RepairBuilding`, `RepairSquad` | |
| `Garrison(units, target=None)` | `Garrison`, `GarrisonSquad`, `SeekShelter` | `None` is the nearest building |
| `Ungarrison(holders, x=None, z=None)` | `Ungarrison`, `UngarrisonSquad` | `holders` are buildings and carriers. Units let out of a building do what a unit made there does. See [Ungarrison](#ungarrison) |
| `ReturnToWork(holders)` | `ReturnToWork` | The villagers inside go back to their own earlier targets, whatever the rally |
| `Train` | unchanged | |
| `Research` | unchanged | Leaves age-ups to `AgeUp` |
| `AgeUp(option, ...)` | new | Forwards to `Build` for a landmark or `Research` for an upgrade. Separate because its purpose is distinct |
| `Rally(building, target)` | `Rally`, `RallyToEntity`, `RallyToSquad` | |
| `SetUnitOrders(building, orders)` | unchanged | See [Queued orders](#queued-orders) |
| `Cancel(...)` | `CancelProduction`, `CancelFoundation` | Always refunds, with no `refund` argument. See [Cancel](#cancel) |
| `UseAbility(actors, ability, target=None)` | `UseAbility`, `BuildingAbility`, `Convert` | |
| `PlayerAbility(name)` | `ChooseCivUpgrade` | Any civ special not tied to a unit or building |
| `Delete(targets)` | `DeleteSquads`, `DeleteBuilding` | |
| `Surrender` | unchanged | For any seat |

## Where the library differs

- `Move` takes a target by keyword, `Move(squads, target=...)`: `x` and `z` keep their places, so that calls to the earlier `Move` still work.
- `DropOff` has no way to send villagers back to work after a chosen building. Going back is known to work only [at the nearest drop-off, with one miner](../../research/command-probe/drafts/journeys.md#force-villagers-to-drop-off).
- `Garrison` without a target takes villagers only, since [Seek Shelter](../../research/command-probe/drafts/journeys.md#garrison-villagers-in-the-nearest-building) is a villager ability. Open: what it does for other units.
- `Ungarrison` takes a position only for carriers: a building's units go by its `Rally`. Going back to work is a command of its own, `ReturnToWork`.
- `Build` puts a gate over a finished piece of a wall. Unfinished pieces take the conversion abilities.
- `Train`, `Research`, `UseAbility` and `PlayerAbility` take exact blueprint names only, no short types.
- `Research` doesn't refuse an age-up upgrade. `AgeUp` is the command for it.
- `SetUnitOrders` was added to the proposal, for orders behind a rally.
- `AgeUp` doesn't cover the abilities the Golden Tent may need instead of an upgrade, `age_up_feudal_mon_ha_gol` and its siblings.
- `Delete` of an unfinished building is a `Cancel`.

## Decided

- `Train` and `Research` without the resources are sent and reported, not refused.
- Until a game shows more, `Cancel` and `Delete` refuse an unfinished gate that the ability made, since the game itself charged part of it, and `Delete` gives nothing back for siege built in the field.

## Design points and open items

### Targets

The SCAR call depends on whether an ID is a squad, a building or other entity, or a wild animal. The agent doesn't say: the command script [looks it up when it runs](../../codemap/aoe4ai/gameshim.md#commandscriptwriter). An ID never names both a squad and an entity.

### Queued orders

`queued` is an argument on almost every command. `False`, the default, replaces the current order, so the units switch to the new one; `True` follows it. [Some queued orders visibly didn't work](../../research/command-probe/drafts/journeys.md#queued-orders).

These can't take it, most because their calls [have no `queued` parameter](../../research/command-probe/drafts/localcommand.md#functions). The first three take exactly 4 arguments and raise with a fifth:

| Command | Call |
|---|---|
| `Rally`; `Attack` from a building; a building's `Ungarrison` | `LocalCommand_EntityPos`, `LocalCommand_EntityEntity`, `LocalCommand_EntitySquad` |
| `Cancel` of a foundation; `Delete` of a building | `LocalCommand_Entity` |
| `Train` | `LocalCommand_EntityBuildSquad`, which always adds to the building's queue |
| `PlayerAbility` with an ability blueprint | `LocalCommand_PlayerAbility` |
| `UseAbility` from a building | the calls have the parameter, but the game [ignores an ability sent queued](../../research/command-probe/data/failed_translations.md#useability) |
| `Surrender` | the game's own function, not a `LocalCommand_*` |

A player can shift-queue a rally and a building's attacks. The agent gets the same result another way:

- **Rally.** The agent sets a building's orders once, after its rally, and the mod [gives them to each unit it makes](../../codemap/gamemod/aoe4ai2/orders.md#unit-orders) as queued orders, so the unit walks to the rally point first and then follows them. Only an unqueued order, given after the unit is produced and before it arrives, replaces that walk.
    - Orders sent by hand prove it works: new units walked to the rally point, then followed two `Move(queued=True)` ([live session 8](../../research/command-probe/data/run_report.md#live-session-8-2026-12-29-english-against-an-idle-ai)).
    - The mod's side works with `move` and `garrison` ([live session 10](../../research/command-probe/data/run_report.md#live-session-10-2026-12-30-english-against-an-idle-ai)) and with `gather` ([live session 11](../../research/command-probe/data/run_report.md#live-session-11-2026-12-31-english-against-three-idle-ais)). The library's command for it is `SetUnitOrders`.
- **Attack from a building.** The agent sends the next attack once the target is dead. Untested.

### Ungarrison

- Units let out get the building's rally and `SetUnitOrders` from the [same code](../../codemap/gamemod/aoe4ai2/orders.md#units-let-out) as units it makes.
- A unit that is inside takes no other command: `Ungarrison` or `ReturnToWork` on its holder brings it out. Open: [whether a direct order would](../../research/unknown_gameplay.md#uses-of-the-librarys-commands-not-tried-in-a-game).

### Build

- `PlaceWall` is dropped as a command: a wall with no builders is `Build` with none.
- With no builders the site isn't checked first, since [`Player_CanPlaceStructureOnPosition`](../../research/command-probe/drafts/journeys.md#place-a-building) takes a squad group. A site the game refuses shows as nothing placed.
- Untried: Delhi's troops building walls.

### Cancel

- For a foundation, it always gives the cost back. `Build` or `AgeUp` charged every foundation on the seat, and the game [refunds only what it charged itself](../../research/command-probe/drafts/journeys.md#cancel-a-foundation), so nothing is paid twice.
- A human sharing the seat would break that. It is [an idea for the overseer](../ideas.md#watcher--library); nothing is added for it now.
- For production, [`Entity_CancelProductionQueueItem`](../../research/command-probe/drafts/journeys.md#cancel-a-queued-unit-or-research) is a state function, not a player's order, so in multiplayer it [would probably desync the game](../../research/command-probe/drafts/other-channels.md#direct-state-functions).
