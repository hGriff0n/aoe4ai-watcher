# Simulator

`modtest/sim/` is the Simulator: the engine every run is built on. It owns `world.game_time` and the tick loop, applies Input stream entries, runs the enabled mechanics and delivers events. Runs have three layers, each building only on the one below:

1. **The Simulator**: its mechanics and the state primitives in `ops.py` ([below](#state-primitives)).
2. **Clients**: the `Runner`'s Lua host ([driver.md](driver.md#runner)), which subscribes to the Simulator's events and hooks the mod's rules onto its ticks, and the Arena, when it is built. A client issues commands and changes state only through the primitives; no fake writes a World record itself. A client adds no game behavior of its own: `test_a_runner_and_a_bare_simulator_give_the_same_game` (`tests/test_sim_runner.py`) requires a `Runner` with a mod loaded and a bare Simulator given the same commands to end with the same World, events and Input stream.
3. **Tests**, the fixture layer, written as Arrange, Act, Assert ([writing_tests.md](writing_tests.md)).

The package reads and changes the World and the blueprint attributes and never imports `env`, `fakes` or lupa, so it runs without a mod or a Lua runtime; keep that boundary when extending it.

```python
from modtest.sim import Simulator

sim = Simulator(world, ["accounting", "production", "research"])
cmd = sim.command(1, "train", building=100, squad="unit_villager_1_abb")
events = sim.step(160)              # 20 s; returns the events of these ticks
assert cmd.refused is None and events[-1].name == "GE_BuildItemComplete"
```

| Module | Responsibility |
|---|---|
| `simulator.py` | `Simulator`, the `Mechanic` registry, `Command` (Input stream entries), `Event`, `SimError`, `Refused` |
| `data.py` | `attribute(world, kind, name, field, *path)`: a blueprint attribute, or `MissingAttribute`; `has_attribute` |
| `accounting.py` | The one place resources and population change |
| `movement.py` | Walking squads to `Squad.destination`; `send`, `distance`, `position` and `squad_of`, which the other mechanics use |
| `garrison.py` | Squads going inside a building or another squad, and coming out |
| `construction.py` | Placing buildings, building them up, cancelling; `footprint` and `REACH`, which gathering shares |
| `gathering.py` | Workers taking resources from nodes to drop-offs |
| `queue.py` | What production and research share: the building's queue, its checks, charging, the countdown, cancel, and the group-order helpers for mod commands (`group_entities`, `group_squads`, `blueprint_name`) |
| `production.py` | Training squads and rally points |
| `research.py` | Researching upgrades and their events |
| `age_up.py` | Granting an age when its landmark completes |
| `effects.py` | What a player's owned upgrades do to hit points, costs and production time |
| `ops.py` | The state primitives: the changes to a running game that mechanics, fakes and tests share (below) |

## Simulator

| Member | Meaning |
|---|---|
| `Simulator(world, mechanics=())` | Enables each named mechanic and the ones it `requires` (`construction` brings `movement`; `gathering` brings `movement` and `accounting`); an unknown name raises `SimError` |
| `enable(name)`, `enabled(name)` | Turn a mechanic on after construction, with what it requires; ask whether one is on |
| `command(player, name, **args)` | Issues one command from a test and returns its `Command`; it is applied at the start of the next tick |
| `mod_command(scar_name, args)` | Turns one captured command call (the capture's plain arguments) into entries, through the enabled mechanics' `mod_commands`; the Runner wires `Capture.on_command` to it. When several mechanics translate the function, the first in tick order that makes an entry gets it. A function no enabled mechanic translates makes no entry |
| `apply_now(player, name, **args)` | Applies one command at once, between ticks, and delivers its events; returns its `Command`. For a call the game acts on immediately. In `applied` it counts as the next tick's, which is when a `replay` applies it |
| `step(ticks=1)` | Runs `ticks` ticks (below); returns the events emitted during them. The only thing that advances `world.game_time`; `runner.step()` is this same call |
| `subscribe(subscriber)`, `subscribers` | `subscriber(event)` is called with every event, emitted or fired, in subscription order. The Runner subscribes the mod's listeners |
| `after_tick` | Callables run with no arguments at the end of every tick, in list order. The Runner appends `Driver.run_rules` |
| `fire(name, payload=None)` | Records an injected event (stamped with the current `tick`) and delivers it to the subscribers at once, without advancing time; `payload` reaches them as given. `runner.fire_event` goes through it |
| `tick` | Ticks run so far; the first tick is 1, as in the recorder's tick files |
| `replay(commands)` | Queues copies of recorded entries (another run's `applied`, or a hand-written Input stream) at their own ticks; entries for ticks already run apply on the next one |
| `pending`, `applied` | Entries issued but not yet applied, and the Input stream so far: every entry applied, refused ones included, in application order |
| `events`, `events_at(tick)` | Every `Event` emitted or fired so far; `emit(name, **payload)` is what mechanics call, and its event reaches subscribers once every mechanic of the tick has run |
| `mechanics` | The enabled `Mechanic` records in tick order |

### A tick

1. `world.game_time` advances by `TICK` and `tick` by 1.
2. Every pending entry stamped with this tick or earlier is applied, in issue order. The first enabled mechanic (in tick order) whose `commands` has the entry's name handles it; none raises `SimError`, since that is a test's mistake, not something the game would do.
3. Each enabled mechanic's `tick` runs, in **registration order** (`MECHANICS`: accounting, garrison, movement, construction, gathering, production, research, age_up), whatever order they were enabled in. Accounting goes first so the population a destroy freed is seen by the population check of the same tick. Garrison goes before movement so that no step is walked on an order that is lost. Movement goes before construction and gathering so a squad that arrives on a tick is counted as on site, and gathers or deposits, on that same tick. Age-up goes last and reads the previous tick's events, so the age lands the tick after the landmark completes.
4. Every event emitted on this tick goes to every subscriber, so a subscriber sees the tick's whole state.
5. Every `after_tick` hook runs. In a `Runner` that is where the mod's due rules fire, so a rule on tick N sees the squads and events of tick N, as the recorder's tick files show an event in the tick of the spawn.

With no mechanic enabled, a tick only advances time (and runs the subscribers and hooks). A command issued between steps lands at the start of the next tick, before any mechanic ticks, and a mod's command call made during a tick's rules (step 5) lands at the start of the following tick. There are two exceptions: `Entity_CancelProductionQueueItem` ([`production`](#production)), which goes through `apply_now`, and a call that makes one of its mechanic's `at_once` commands (`build`, `cancel_construction`, `train` and `research`), which is applied before the call returns, along with every entry already due on the next tick, in issue order. Durations are `costs.time` in game seconds, counted down `TICK` (0.125 s) per tick, so an item of `t` seconds issued after tick `N` completes on tick `N + 8t`. A squad spawned on tick `N` with a rally point takes its first step on `N + 1`.

### Input stream entries

`Command` is one engine-level command:

| Field | Meaning |
|---|---|
| `tick` | The tick it is applied on: the one after it was issued. An `apply_now` or `at_once` entry has that tick too, though it was applied on the call |
| `player` | The issuing player's ID. For a mod command, the call's `('player', id)` argument, else the owner of its first `('entity', id)` argument |
| `name` | A mechanic's command name (`train`, `research`, `cancel`, `move`, `build`, ...) |
| `args` | The command's keyword arguments, below per mechanic. A position argument is a `(x, y, z)` tuple; anything else raises `SimError` |
| `refused` | `None`, or why the World refused it. A refused command is what the game would silently ignore (a foreign or incomplete building, an item it can't produce, short of resources); it changes nothing and stays in `applied`, so a test asserts on this field rather than catching an exception |

### Events

`Event(tick, name, payload)`. Payload values are plain, the capture's convention reversed: `('squad', id)`, `('entity', id)`, `('player', id)` or `('blueprint', kind, name)`. The Runner's subscriber turns them into handles before the mod's listeners get them. Which events fire, and when, is under each mechanic; their payload fields are in [api/events.md](api/events.md).

### Exceptions

| Exception | Meaning |
|---|---|
| `SimError` | A test's mistake: an unknown mechanic name, a command no enabled mechanic handles, a position argument that isn't `(x, y, z)`, a state primitive given an unknown ID or not exactly one of `squad=`/`entity=`, a rally point with `movement` off ([production](#production)) or an injected event missing a field a mechanic reads ([age_up](#age_up)) |
| `Refused` | Raised inside a handler and caught by the Simulator, which stores its message in `Command.refused`. Raise it for anything the game would ignore; never let it mean a test mistake |
| `MissingAttribute` | A mechanic read a base-data field the blueprint has no record for (a dummy, a `*_free_*` or viz blueprint, a name the data lacks) and the test didn't supply it through `world.blueprints.override` ([world.md](world.md#blueprint-catalogue)). The message names the blueprint and the dotted field. A `train`/`research`/`build` without a blueprint name raises it too |

## Mechanics

A `Mechanic(name, tick, commands={name: handler}, mod_commands={scar_name: translate}, at_once=(), requires=())`: `tick(sim)` runs once per tick; `handler(sim, command)` applies an entry; `translate(sim, player, args)` turns one captured SCAR call into `(name, args)` pairs, or applies it itself through `sim.apply_now` and returns none; `at_once` names the commands that a mod's call carries out before it returns, but `sim.command` doesn't; `requires` names the mechanics enabled along with this one. A test enables mechanics by name; with none, a tick only advances time and a command raises `SimError`.

A squad has one task at a time, kept in `Squad.destination`, `building`, `gathering`, `dropoff` and `entering` ([world.md](world.md#squad)): the **last order wins**, so a `move`, `build`, `gather` or `garrison` clears the other tasks (what a gatherer carries stays with it). Mod commands to a group name only the player's own live squads or entities in it; a group argument may also be a single `('squad', id)`/`('entity', id)`.

### `accounting`

The only module that writes `Player.resources` and `Player.population`; `gathering` deposits through `change(sim, player, delta)` and `construction` through `charge`/`refund`. No commands.

| Function | Rule |
|---|---|
| `charge(sim, player, costs)` | Takes every resource key of `costs` except `popcap` and `time`; refuses when any one is short, so a stockpile never goes negative. Returns what was paid |
| `refund(sim, player, paid)` | Gives back what `charge` returned |
| `population_free(sim, player, popcap)`, `take_population(sim, player, squad, popcap)` | Whether `popcap` more fits under `Player.max_population`; on spawn, sets `Squad.population` and adds it to the player |
| `tick` | Frees the population of every squad in `World.destroyed_squads` whose `population` is still set, then zeroes it |

With accounting off, `charge` takes nothing and population is unlimited, so a test of production or construction alone needs no resources. Spending emits no `GE_PlayerAddResource`.

### `movement`

| Command | Arguments | Rule |
|---|---|---|
| `move` | `squad` (squad ID), `target` (position), `queued=False` | Refused unless the squad is live and the player's. Sets `Squad.destination`; a new order replaces the old one and its queued moves. With `queued`, a walking squad goes there after the moves it has (`Squad.queued_moves`) and a still one at once; one that builds or gathers refuses it, since that isn't modelled. A walk out of something gives way to a queued one too ([garrison](#garrison)) |

Each tick, every squad with a `destination` (in squad-ID order) advances `movement.speed` × `TICK` toward it along the straight 3D line, members moved with it; no pathfinding, collision or terrain. On the tick the rest of the way fits in one step the squad is put exactly on the target and `destination` and `move_reason` cleared, so a reach check in a later mechanic can compare positions, not distances. The next queued move, if any, starts from there on the next tick. Every order that sets a destination goes through `movement.send(squad, target, reason)`, which also sets `Squad.move_reason`. `movement.stop(squad)` ends whatever the squad does, and `movement.order(squad, target, reason, queued)` is `move`'s rule for another mechanic's orders. A squad sent walking whose blueprint has no `movement.speed` raises `MissingAttribute` on that tick, naming the squad and that order ("move order", "queued move order", "build order for site N", "gather order on node N", "trip to drop-off N with its load", "trip back to node N", "rally point of building N"), since several of them are orders the test never gave directly. A squad already standing on its destination arrives without reading `movement.speed`.

Reads: squad `movement.speed` (World units per game second).

Mod commands: `LocalCommand_SquadMovePos(player, sgroup, target, queued, reverseMove, split, acceptableProximity)` becomes one `move` per own squad in the group, `queued` when that flag is set; the flags after it are ignored.

### `garrison`

Requires `movement`.

| Command | Arguments | Rule |
|---|---|---|
| `garrison` | `squad`, `holder` (a building's or squad's ID), `queued=False` | Sends the squad there as a `move` does; it goes in once it stands within reach (`REACH` 1, plus half a building's footprint). With `queued` behind a walk it waits in `Squad.queued_garrison`, and is skipped once something is queued behind it in turn. One that comes first is skipped when something is queued within a tick of it (`movement.SKIPPED`). A plain `move` onto a building doesn't go in. Refused for an unknown holder or a squad that is inside something |
| `ungarrison` | `holder` | Lets everyone out, 5.5 units (`EXIT`) toward positive x. They walk to the building's `rally`, or stand there without one. Refused unless the holder is the player's |
| `return_to_work` | `squad` | Lets that squad out. `BACK` (6) ticks after it came out, and one more for each other squad sent back to work on that tick before it, it walks back to where it was when it was sent in (`Squad.sent_from`) and stands there. Until then its `COMMITTED_ABILITY` slot is filled, and an order from the second tick on, queued or not, replaces the way back. Refused when it isn't inside anything |

What is queued behind going in is never done once the squad is inside, whatever lets it out. A squad for which a building has no room (`Entity.room`), or whose holder is gone, goes on to what is queued, or stands idle. An order given on the first tick outside is lost to the game's own walk out; one given on the next replaces the walk, queued or not. `World.destroy_entity` and `destroy_squad` let those inside out alive on that tick, with no walk of their own. No event tells of a squad that went in or came out.

Not modelled: the room in a squad, which squads a holder takes, going back to gather, and an unload queued behind a carrier's move.

Mod commands, one entry per own squad or holder in the group: `LocalCommand_SquadEntity` and `LocalCommand_SquadSquad` with `SCMD_Load` become `garrison`; `LocalCommand_Entity` and `LocalCommand_EntityPos` with `CMD_UnloadSquads`, and an unqueued `LocalCommand_SquadPos` with `SCMD_UnloadSquads`, `ungarrison`; `LocalCommand_SquadSquadAbility` with `villager_return_to_work`, `return_to_work`.

### `construction`

| Command | Arguments | Rule |
|---|---|---|
| `build` | `blueprint` (entity blueprint name), `pos` (position), `builders` (list of squad IDs, may be empty) | Refused when the footprint leaves the map (centred on the origin: x within ±`width`/2, z within ±`length`/2), shares ground with any non-squad entity's footprint (nodes included; touching edges is allowed), needs an age above `Player.age`, or a builder is not the player's or its `base_id` isn't in the building's `produced_by`; all before anything is charged. Then charges `costs` and adds the building with `complete=False`, `progress` 0, `health` at `START_HEALTH` (10 %) of `hitpoints`, `cost` what was paid; assigns the builders (`Squad.building`, destination the site) and fires `GE_ConstructionStart` |
| `cancel_construction` | `building` (entity ID) | Refused for a foreign or complete building. Refunds `Entity.cost` in full, frees the builders, fires `GE_ConstructionCancelled` and then destroys the entity, all on that tick. A listener sees the site still in the World; a handle kept past the tick raises |

A footprint is a square of side `footprint` (an entity attribute no data record has, so an override, else `FOOTPRINT` 4) around `pos`. Each tick, for every incomplete player-owned building in entity-ID order, the builders in reach (assigned, and within half the footprint plus `REACH` 1 of `pos`) each add `TICK`/`costs.time` to `progress`, so `n` builders take 1/`n` of the time; `health` is `max_health` × (10 % + 90 % × `progress`). `GE_ConstructionWorkerStart` fires on the first such tick, not at placement. At `progress` 1 the building is `complete`, at full health, its builders freed (`Squad.building` None; they stay where they are) and `GE_ConstructionComplete` fires. A site with nobody in reach waits; nothing assigns builders to an existing site except a test setting `Squad.building` itself and walking the squad there with `movement.send`.

Reads: entity `age`, `produced_by`, `costs` (resources and `time`, the build time), `hitpoints`, `footprint` (optional); squad `base_id`. Owned upgrade effects apply to the cost and hit points as for training.

Mod commands: `LocalCommand_PlayerSquadConstructBuilding(player, sgroup, ebp, position, facingPos, queued)` becomes one `build` with the group's own squads as builders and `free=True`; `LocalCommand_PlayerPlaceAndConstructEntitiesPlanned(player, ebp, position, facingPos, queued, payOnApply)` one `build` with no builders, `free` unless `payOnApply` is true; `LocalCommand_Entity(player, egroup, CMD_CancelConstruction)` one `cancel_construction` per own incomplete building in the group, and any other `entityCommand` nothing. Facing and `queued` are ignored. A `free` build charges nothing, so its cancel refunds nothing.

### `gathering`

| Command | Arguments | Rule |
|---|---|---|
| `gather` | `squad` (squad ID), `node` (entity ID) | Refused unless the squad is the player's and its `classes` has `"worker"`, and the node is an entity whose `resources` hold an amount above 0 (any entity: nodes are declared by what they hold, not by blueprint). Sets `Squad.gathering` and the destination to the node |

Each tick, for every squad with `gathering` set, in squad-ID order:

- **At the node** (destination `None`, within half the node's footprint plus `REACH`): takes `rate` × `TICK` of the node's first resource with an amount left, bounded by the room left in `carried` (`capacity` minus everything carried) and by the node. A node holding two resources yields the first until it is gone. When the node's amount reaches 0 it stays at 0 on the map and `GE_EntityKilled` fires for the node, once per resource. A squad at `capacity` heads for a drop-off; with none, it stands at the node, full, until one exists.
- **Going home** (`dropoff` set): on arrival deposits everything carried through `accounting.change`, clears `carried` and `dropoff`, and walks back to the node if it still holds something; otherwise `gathering` is cleared and the squad idles where it is, with no event. A drop-off destroyed or made incomplete on the way is replaced by the next nearest.
- **Node gone or empty**: the squad brings home what it carries, then idles.

The drop-off is the nearest complete building of the squad's player (lowest ID on ties) that takes the resource carried most: per its entity `dropoff` attribute (a list of resource keys), else per `DROPOFFS` by `base_id` (`town-center` and `capital-town-center` everything, `mill` food, `lumber-camp` wood, `mining-camp` gold and stone); a building with neither takes nothing. Rate and capacity are the squad's `gather.rate` and `gather.capacity`, else `RATE` 0.6 per game second and `CAPACITY` 10, the same for every resource.

Reads: squad `classes`, `gather` (optional: `rate`, `capacity`); entity `dropoff` (optional), `base_id`, `footprint` (optional). The data file has no node amounts, rates, capacities or drop-off lists: amounts are declared in `Entity.resources`, the rest overridden or defaulted.

Mod commands: `LocalCommand_SquadEntity(player, sgroup, SCMD_Gather, egroup, queued)` becomes one `gather` per own squad in the group on the target group's first entity; any other `squadCommand` makes no entry.

### `production`

| Command | Arguments | Rule |
|---|---|---|
| `train` | `building` (entity ID), `squad` (squad blueprint name) | Refused unless the building is the player's, complete and not a squad member, the building's `base_id` is in the squad's `produced_by`, `Player.age` ≥ the squad's `age`, and its queue holds fewer than 15 items (`queue.CAPACITY`). Civ is not checked. Charges `costs` and appends a `QueueItem` |
| `cancel` | `building`, `index` | Removes the item at `index` (0 is the one in production, as `Entity_CancelProductionQueueItem` counts) and refunds what it paid; out of range is refused. Shared with `research`; the same handler does both kinds |
| `rally` | `building`, `target` (position) | Sets `Entity.rally` on any of the player's buildings, complete or not; refused for a foreign one or a squad member |

Each tick, for every complete building whose front item is a squad: if the player lacks population for the squad's `costs.popcap`, the countdown waits; otherwise `GE_BuildItemStart` fires on the first countdown tick, `remaining` drops by `TICK` and, at 0, the squad spawns 5.5 units (`EXIT`) from the building's middle, always toward positive x, as one member with the data's `hitpoints` (after owned upgrade effects), sent to the building's `rally` when it has one, and `GE_BuildItemComplete` fires. The walk itself is `movement`'s: a building with a rally point spawning while `movement` is off raises `SimError`, since a rally point means the squad walks and the test is missing a mechanic. Cancelling a squad emits `GE_BuildItemCancelled`.

Reads: squad `produced_by`, `age`, `costs` (resources, `popcap`, `time`), `hitpoints`; entity `base_id`.

Mod commands: `LocalCommand_EntityBuildSquad(player, egroup, sbp)` becomes one `train` on the group's least-busy building (fewest items queued; first in the group on ties) among the player's complete ones. An empty group, or a blueprint argument that isn't one, makes no entry. `LocalCommand_EntityPos(player, egroup, CMD_RallyPoint, target)` becomes one `rally` per own building in the group; any other `entityCommand` makes no entry. `Entity_CancelProductionQueueItem(entity, index)` (recorded by its fake as a command) is a `cancel` by the entity's owner, applied on the call: the item is gone, refunded and its event delivered when the call returns. It does this with `production` or `research` on, for either kind of item.

### `research`

| Command | Arguments | Rule |
|---|---|---|
| `research` | `building`, `upgrade` (upgrade blueprint name), `instant=False` | The same building, `produced_by`, age and queue checks as `train`, plus refused when the player already owns the upgrade (`Player.upgrades`) or has it queued in any building. `instant` (the cheat flag of the `LocalCommand_*Upgrade` calls) makes it complete on its first countdown tick. `GE_UpgradeStart` fires as it is queued |
| `cancel` | `building`, `index` | As for production; cancelling an upgrade emits `GE_UpgradeCancelled` |

Each tick, for every complete building whose front item is an upgrade, `remaining` drops by `TICK`; at 0 the upgrade is appended to `Player.upgrades`, its `hitpoints` effects raise the max and current HP of the player's live squads it selects, and `GE_UpgradeComplete` then `GE_UpgradeCancelled` fire on that tick, since the game fires both on completion ([Misleading events](../../research/replay-files/recorder-issues.md#misleading-events)).

Reads: upgrade `produced_by`, `age`, `costs`, `effects`; entity `base_id`.

Mod commands: `LocalCommand_EntityUpgrade(player, egroup, upgrade, instant, queued)` becomes one `research` on the group's least-busy building; `LocalCommand_PlayerUpgrade(player, upgrade, instant, queued)` names no building, so it goes to the player's least-busy complete building whose `base_id` is in the upgrade's `produced_by`. `queued` is ignored. `Entity_CancelProductionQueueItem` is as under [`production`](#production).

### `age_up`

No commands. Each tick it reads the previous tick's `GE_ConstructionComplete` events (`sim.events_at(sim.tick - 1)`, not a World field, so construction knows nothing about ages): for each whose building is still live, player-owned and has a `classes` record reading `age`, a roman numeral (`i` to `iv`) and `landmark` ("Age II - Military Landmark" is stored as `['age', 'ii', '-', 'military', 'landmark']`), the numeral is the age granted. An injected `GE_ConstructionComplete` counts like an emitted one; one whose payload lacks `entity=('entity', id)` raises `SimError` naming the event, its tick and the field. Only an age above `Player.age` is granted: `Player.age` is set, `feudal_age`/`castle_age`/`imperial_age` appended to `Player.upgrades` and `GE_UpgradeComplete` fired for the landmark, with no `GE_UpgradeStart` or `GE_UpgradeCancelled`. So a second landmark of an age grants nothing, as does a wonder (`classes` has `wonder` only), a town center (`landmark` without `age`) or a landmark declared complete (no event to read); the blueprint name never counts. Wings and dynasties are not modelled. The game's "Age up complete" about 5 s later is not modelled either: nothing marks what it changes.

Reads: entity `classes`.

### The shared queue

`Entity.queue` holds squads and upgrades in one list. Only the front item counts down, so an upgrade behind a squad waits for it and the other way round; a building whose front item belongs to a mechanic that isn't enabled never advances. `queue.buildings(sim)` visits buildings in entity-ID order, so the result is deterministic whatever order the test added them in.

### Effects

An owned upgrade's `effects` records (`{property, select, effect, value}`) apply, in the order the upgrades were gained, to the blueprints their `select` names: by `select.id` matching the target's `base_id`, or by `select.class` with every class of one listed set in the target's `classes`. `effect` is `change` (add `value`) or `multiply`.

| Property | Applied to |
|---|---|
| `hitpoints` | A squad spawning after the upgrade (its members' health), and the player's live squads on the completion tick |
| `foodCost`, `woodCost`, `stoneCost`, `goldCost` | The matching `costs` key of anything queued after the upgrade |
| `productionSpeed` (`multiply` only) | Divides `costs.time` of anything queued after the upgrade |

Only the properties in `dump.EFFECT_PROPERTIES` reach the data file; an owned upgrade whose effects are all other properties (veterancy upgrades, which have none) is owned with no effect.

## State primitives

`ops.py` holds every change a test or a client makes to a record after it was built, and every change a mechanic shares with them, so they all make it the same way. A mechanic still writes the state only it manages (queues, construction progress, carried loads) itself. A test builds records with the World's `add_*` builders and changes them only through these, in Arrange and Act alike; when no primitive fits, add one here rather than write the record. A fake reaches them through `ctx.sim` ([fakes.md](fakes.md#context)), a test through `runner.sim` or its own `Simulator`. `spawn_squad` and the destroys are built on the World's `add_squad` and `destroy_*`, the same constructors a test arranges with, so arranged and acted records are made the same way. `sim` imports `world`, never the reverse.

Every primitive is also a Simulator method, so a test calls `sim.set_age(1, 2)` or `runner.sim.set_pos(7, (62.3, 0, 60))`; mechanics and fakes call the `ops` function with the Simulator first. A primitive acting on a squad or an entity takes one `id`, as the game's functions do: a bare ID must name exactly one live record, and one that names both a squad and an entity (tests pick IDs freely) raises `SimError` until it is wrapped as `squad(7)` or `entity(7)` (from `modtest.sim`).

| Function | Rule |
|---|---|
| `spawn_squad(sim, owner, bp, pos, count=1, health=None, popcap=None)` | Adds a spawned squad of `count` members. `health` defaults to the data's `hitpoints` after the owner's upgrades, else 100 when the blueprint has no `hitpoints` record; `popcap` to the data's `costs.popcap`, else 0. With `accounting` on, `popcap` is taken from the owner's population through `take_population`, without checking the cap. Production and `Squad_CreateAndSpawnToward` both spawn through it |
| `set_resource(sim, player_id, resource, amount)` | Sets one stockpile through `accounting.change`, as a change by the difference. `Player_SetResource` uses it |
| `set_pos(sim, id, pos)` | Places a squad with its members, or one entity, at `pos`. Only the position changes: a mechanic that gives squads orders (movement) must leave them in place across it ([assumed](assumed-behaviors.md)). `movement` places squads through it on every step, and `Squad_SetPosition` and `Entity_SetPosition` use it. An unknown or destroyed ID raises `SimError` |
| `set_health(sim, id, fraction)` | Sets one entity's health, or each member's, to `fraction` of its max health. `Squad_SetHealth` and `Entity_SetHealth` use it; takes an ID as `set_pos` does |
| `set_visible(sim, id, player, visible)` | Records whether `player` sees a squad (and its members) or an entity; the World's visibility is test-set data, with no fog mechanic to override it |
| `set_resources(sim, player_id, resources)` | Replaces the whole stockpile through `accounting.change`; a resource left out is removed |
| `set_population(sim, player_id, population=None, cap=None)` | Sets the population in use and/or the cap (`Player.population`, `max_population`) |
| `set_state_model(sim, player_id, key, value)` | Sets one `Player.state_model` value, such as a civ progress bar, with no event |
| `set_age(sim, player_id, age)` | Sets `Player.age` with no age upgrade and no event: an arranged age, not an age-up |
| `grant_upgrade(sim, player_id, upgrade)` | Adds an upgrade to `Player.upgrades` once, with no event. Its effects reach what is spawned or queued afterwards; research uses it on completion and then raises live squads' hit points itself |
| `defeat_player(sim, player_id)` | Clears `Player.alive`. `Core_SetPlayerDefeated` uses it, then calls the mod's `OnPlayerDefeated` |
| `create_entity(sim, owner, bp, pos, spawned=True, **fields)` | Adds an entity during a run, with any other `Entity` fields (`complete=False`). `Entity_Create` uses it with `spawned=False` |
| `set_spawned(sim, entity, spawned)` | `Entity_Spawn` and `Entity_DeSpawn` use it |
| `set_complete(sim, entity, complete)` | Whether a building is complete; an incomplete one can't produce |
| `set_rally(sim, entity, target)` | A building's rally point (`Entity.rally`); `None` clears it. Production's `rally` command uses it |
| `set_entity_resource(sim, entity, resource, amount)` | What a resource node holds of one resource |
| `set_capture(sim, entity, player, progress)` | How far a player's capture of a holy site is, 0 to 1 (`Entity.capture`); at 1 the player becomes its owner. No event fires |
| `set_targets(sim, squad, targets, destination=None, attack_moving=False)` | What a squad does that no mechanic models: replaces `Squad.targets`, `destination` and `attack_moving`, so a value left out is cleared |
| `set_entity_state_model(sim, entity, key, value)` | Sets one `Entity.state_model` value, such as a civ building's counter, with no event. For a squad, set it on a member: `squad.entities[0]` is the one `Squad_GetFirstEntity` returns |
| `set_blueprint(sim, id, bp)` | Changes a squad's or entity's blueprint in place, keeping its ID, as veterancy or an animal's death does, with no event; takes an ID as `set_pos` does |
| `destroy_squad(sim, squad)`, `destroy_entity(sim, entity)` | Destroy the record as the World's `destroy_*` do ([world.md](world.md#destroying)), firing no event. With `accounting` on, a squad's population is freed on the next tick. `Squad_Destroy` and `Entity_Destroy` use them |

## Adding a mechanic

1. A module `sim/<name>.py` that ends with `register(Mechanic(NAME, tick, commands=..., mod_commands=..., requires=...))`. Resource and population changes go through `accounting`; a spawn or any other change a fake or a test also makes goes through `ops`; queue work through `queue`; walking through `movement.send(squad, target, reason)`, naming the order so a missing `movement.speed` names it too, and leaving the steps to `movement` (name it in `requires`); attributes through `data.attribute`, so a missing record raises `MissingAttribute`, or `data.has_attribute` for an optional one; events through `sim.emit` with tagged-tuple payloads. Refuse what the game would ignore with `Refused`. A squad task it adds clears the other tasks, and theirs clears it.
2. Import it in `sim/__init__.py` at its place in the tick order: the import order is the registration order is the tick order. A mechanic that acts on arrivals goes after `movement`; one that reacts to events of the same tick goes after their emitter, or reads `events_at(sim.tick - 1)` like `age_up`, and fails with `SimError` naming the field when an injected event lacks one it reads.
3. A field it reads that the data file lacks goes into `dump.ATTRIBUTE_FIELDS` (and an effect property into `EFFECT_PROPERTIES`), then regenerate the data file ([env.md](env.md#the-data-file)).
4. Tests in `tests/test_sim_<name>.py`, and a section in [assumed-behaviors.md](assumed-behaviors.md#simulator-mechanics) naming the fields it reads and every rule it assumes.
