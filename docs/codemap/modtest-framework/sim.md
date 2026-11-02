# Simulator

`modtest/sim/` is the Simulator: an engine over the World that advances game state tick by tick, the part the fakes leave out. It reads and changes the World and the blueprint attributes and never imports `env`, `fakes` or lupa, so it runs without a mod or a Lua runtime (the Arena will run it that way); keep that boundary when extending it.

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
| `queue.py` | What production and research share: the building's queue, its checks, charging, the countdown, cancel, and the group-order helpers for mod commands |
| `production.py` | Training squads |
| `research.py` | Researching upgrades and their events |
| `effects.py` | What a player's owned upgrades do to hit points, costs and production time |

## Simulator

| Member | Meaning |
|---|---|
| `Simulator(world, mechanics=())` | Enables each named mechanic; an unknown name raises `SimError` |
| `enable(name)`, `enabled(name)` | Turn a mechanic on after construction; ask whether one is on |
| `command(player, name, **args)` | Issues one command from a test and returns its `Command`; it is applied at the start of the next tick |
| `mod_command(scar_name, args)` | Turns one captured command call (the capture's plain arguments) into entries, through the enabled mechanics' `mod_commands`; the Runner wires `Capture.on_command` to it. A function no enabled mechanic translates makes no entry |
| `step(ticks=1)` | Advances `world.game_time` by `ticks` × `TICK` and runs each tick; returns the events of those ticks. For a Simulator inside a `Runner`, call `runner.step()` instead: the driver owns game time |
| `run_tick()` | One tick without touching game time (what the Runner calls); returns its events |
| `tick` | Ticks run so far; the first tick is 1, as in the recorder's tick files |
| `pending`, `applied` | Entries issued but not yet applied, and the Input stream so far: every entry applied, refused ones included, in application order |
| `events`, `events_at(tick)` | Every `Event` emitted so far; `emit(name, **payload)` is what mechanics call |
| `mechanics` | The enabled `Mechanic` records in tick order |

### A tick

1. Every pending entry stamped with this tick or earlier is applied, in issue order. The first enabled mechanic (in tick order) whose `commands` has the entry's name handles it; none raises `SimError`, since that is a test's mistake, not something the game would do.
2. Each enabled mechanic's `tick` runs, in **registration order** (`MECHANICS`: accounting, production, research), whatever order they were enabled in. Accounting goes first so the population a destroy freed is seen by the population check of the same tick.

A command issued between steps lands at the start of the next tick, before any mechanic ticks, and a mod's command call made during a tick's rules lands at the start of the following tick. Durations are `costs.time` in game seconds, counted down `TICK` (0.125 s) per tick, so an item of `t` seconds issued after tick `N` completes on tick `N + 8t`.

### Input stream entries

`Command` is one engine-level command:

| Field | Meaning |
|---|---|
| `tick` | The tick it is applied on: the one after it was issued |
| `player` | The issuing player's ID. For a mod command, the call's `('player', id)` argument, else the owner of its first `('entity', id)` argument |
| `name` | A mechanic's command name (`train`, `research`, `cancel`) |
| `args` | The command's keyword arguments, below per mechanic |
| `refused` | `None`, or why the World refused it. A refused command is what the game would silently ignore (a foreign or incomplete building, an item it can't produce, short of resources); it changes nothing and stays in `applied`, so a test asserts on this field rather than catching an exception |

### Events

`Event(tick, name, payload)`. Payload values are plain, the capture's convention reversed: `('squad', id)`, `('entity', id)`, `('player', id)` or `('blueprint', kind, name)`. The Runner turns them into handles before `fire_event`. Which events fire, with which fields, is under each mechanic.

### Exceptions

| Exception | Meaning |
|---|---|
| `SimError` | A test's mistake: an unknown mechanic name, or a command no enabled mechanic handles |
| `Refused` | Raised inside a handler and caught by the Simulator, which stores its message in `Command.refused`. Raise it for anything the game would ignore; never let it mean a test mistake |
| `MissingAttribute` | A mechanic read a base-data field the blueprint has no record for (a dummy, a `*_free_*` or viz blueprint, a name the data lacks) and the test didn't supply it through `world.blueprints.override` ([world.md](world.md#blueprint-catalogue)). The message names the blueprint and the dotted field. A `train`/`research` without a blueprint name raises it too |

## Mechanics

A `Mechanic(name, tick, commands={name: handler}, mod_commands={scar_name: translate})`: `tick(sim)` runs once per tick; `handler(sim, command)` applies an entry; `translate(sim, player, args)` turns one captured SCAR call into `(name, args)` pairs. A test enables mechanics by name; with none, the Simulator changes nothing and a command raises `SimError`.

### `accounting`

The only module that writes `Player.resources` and `Player.population`; a later mechanic (gathering, income) goes through `change(sim, player, delta)` too. No commands.

| Function | Rule |
|---|---|
| `charge(sim, player, costs)` | Takes every resource key of `costs` except `popcap` and `time`; refuses when any one is short, so a stockpile never goes negative. Returns what was paid |
| `refund(sim, player, paid)` | Gives back what `charge` returned |
| `population_free(sim, player, popcap)`, `take_population(sim, player, squad, popcap)` | Whether `popcap` more fits under `Player.max_population`; on spawn, sets `Squad.population` and adds it to the player |
| `tick` | Frees the population of every squad in `World.destroyed_squads` whose `population` is still set, then zeroes it |

With accounting off, `charge` takes nothing and population is unlimited, so a test of production alone needs no resources. Spending emits no `GE_PlayerAddResource`.

### `production`

| Command | Arguments | Rule |
|---|---|---|
| `train` | `building` (entity ID), `squad` (squad blueprint name) | Refused unless the building is the player's, complete and not a squad member, the building's `base_id` is in the squad's `produced_by`, and `Player.age` ≥ the squad's `age`. Civ is not checked. Charges `costs` and appends a `QueueItem` |
| `cancel` | `building`, `index` | Removes the item at `index` (0 is the one in production, as `Entity_CancelProductionQueueItem` counts) and refunds what it paid; out of range is refused. Shared with `research`; the same handler does both kinds |

Each tick, for every complete building whose front item is a squad: if the player lacks population for the squad's `costs.popcap`, the countdown waits; otherwise `remaining` drops by `TICK` and, at 0, the squad spawns at the building's position as one member with the data's `hitpoints` (after owned upgrade effects) and `GE_BuildItemComplete` fires with `executer` (the building), `spawnedSquad` and `pbg` (the squad blueprint). Cancelling a squad emits nothing.

Reads: squad `produced_by`, `age`, `costs` (resources, `popcap`, `time`), `hitpoints`; entity `base_id`.

Mod commands: `LocalCommand_EntityBuildSquad(player, egroup, sbp)` becomes one `train` on the group's least-busy building (fewest items queued; first in the group on ties) among the player's complete ones. An empty group, or a blueprint argument that isn't one, makes no entry.

### `research`

| Command | Arguments | Rule |
|---|---|---|
| `research` | `building`, `upgrade` (upgrade blueprint name), `instant=False` | The same building, `produced_by` and age checks as `train`, plus refused when the player already owns the upgrade (`Player.upgrades`) or has it queued in any building. `instant` (the cheat flag of the `LocalCommand_*Upgrade` calls) makes it complete on its first countdown tick |
| `cancel` | `building`, `index` | As for production; cancelling an upgrade emits `GE_UpgradeCancelled` with `executer` the player |

Each tick, for every complete building whose front item is an upgrade: `GE_UpgradeStart` (`executer` the building, `upgrade` the blueprint) fires on the first countdown tick; at 0 the upgrade is appended to `Player.upgrades`, its `hitpoints` effects raise the max and current HP of the player's live squads it selects, and `GE_UpgradeComplete` (`executer` the building) then `GE_UpgradeCancelled` (`executer` the player) fire on that tick, since the game fires both on completion ([Misleading events](../../research/recorder-issues.md#misleading-events)).

Reads: upgrade `produced_by`, `age`, `costs`, `effects`; entity `base_id`.

Mod commands: `LocalCommand_EntityUpgrade(player, egroup, upgrade, instant, queued)` becomes one `research` on the group's least-busy building; `LocalCommand_PlayerUpgrade(player, upgrade, instant, queued)` names no building, so it goes to the player's least-busy complete building whose `base_id` is in the upgrade's `produced_by`; `Entity_CancelProductionQueueItem(entity, index)` (recorded by its fake as a command) becomes a `cancel` by the entity's owner. `queued` is ignored.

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

## Adding a mechanic

1. A module `sim/<name>.py` that ends with `register(Mechanic(NAME, tick, commands=..., mod_commands=...))`. Resource and population changes go through `accounting`; queue work through `queue`; attributes through `data.attribute`, so a missing record raises `MissingAttribute`; events through `sim.emit` with tagged-tuple payloads. Refuse what the game would ignore with `Refused`.
2. Import it in `sim/__init__.py` at its place in the tick order: the import order is the registration order is the tick order.
3. A field it reads that the data file lacks goes into `dump.ATTRIBUTE_FIELDS` (and an effect property into `EFFECT_PROPERTIES`), then regenerate the data file ([env.md](env.md#the-data-file)).
4. Tests in `tests/test_sim_<name>.py`, and a section in [assumed-behaviors.md](assumed-behaviors.md#simulator-mechanics) naming the fields it reads and every rule it assumes.
