
## Writing mod tests

The Mod test runner (`modtest-framework/`, see its [codemap](readme.md)) runs a mod's SCAR in a Lua 5.3 host against fake SCAR API functions over a World the test builds, without the game. Tests for a given mod should be written to the mod's `tests/` folder (so `aoe4ai2` mod tests would go at `gamemod/aoe4ai2/tests/`). `modtest-framework/tests` is reserved for tests of the modtest-framework in general.

A mod test is written as Arrange, Act, Assert: Arrange builds the starting World and constructs and starts a `Runner`; Act steps game time, issues commands and fires events; Arrange and Act alike change an existing record only through the Simulator's state primitives; Assert reads what the mod emitted and what the World holds:

```python
import json

from modtest import Runner, World
from modtest.sim import ops

world = World(width=300, length=400)
world.add_player(id=1, name="Me", local=True)
world.add_player(id=2, name="Bot", team=2)       # a squad's owner must exist
world.add_squad(id=7, owner=2, bp="unit_knight_3_eng", pos=(60, 0, 60), health=180)
runner = Runner(MOD_ROOT, "winconditions/aoe4ai2.scar", world)
runner.start()                                   # loads the entry file, runs the startup hooks
runner.step()                                    # one tick of 0.125 s; due Rule_* callbacks fire
runner.sim.set_pos(7, (62.3, 0, 60))   # or runner.sim.destroy_squad(7), ...
runner.step()
assert json.loads(runner.scratch["aoe4ai/game_0001/tick_002.json"])["entities"]["7"] == {"position": {"x": 62.3}}
```

- `MOD_ROOT` is the mod's `assets/scar/` directory and the entry is the wincondition file under it. A mod that `loadfile`s from an absolute Windows directory (`aoe4dump`'s `dynimport.scar`) needs `prefixes={that_dir: MOD_ROOT}` so it runs unchanged.
- `runner.start(until="OnInit")` runs the startup hooks only that far, to test one hook; the next `start()` continues. Registered modules get each hook in a random order (the game's order is not known), reshuffled per call; the runner prints its seed, and `Runner(..., seed=n)` replays a run while you debug a failure. Never commit a test with `seed=` set: a test must pass in every order.
- Build records with the World's `add_*` builders and set blueprint data with `world.blueprints.override` ([world.md](world.md)). Every later change, in Arrange or Act, goes through the primitives in `modtest.sim.ops` ([sim.md](sim.md#state-primitives)), the same code the fakes and mechanics use: `runner.sim.set_age(1, 2)` (or `sim.set_age(1, 2)` with no mod), not `world.players[1].age = 2`. Add a primitive there when none fits; it becomes a Simulator method by being listed in `ops.PRIMITIVES`. To replay a recorded game, use `sim.replay(other.applied)`.
- Fire events with `runner.fire_event("GE_PlayerKilled", {'victim': 2})`: an injected event reaches the mod's listeners like one the game sent. It drives the simulation too: a mechanic reads it like an emitted one, so a `GE_ConstructionComplete` fired for a landmark grants its age on the next tick, and a payload missing a field the mechanic reads fails with `SimError` ([sim.md](sim.md#age_up)).
- Assert on `runner.scratch` (files the mod wrote under `scratch:`), `runner.prints` and `runner.commands` (every `LocalCommand_*`/`Command_*` call with its arguments), see [driver.md](driver.md).

Every `Runner` is built on a Simulator (`runner.sim`). Without `simulator=`, it has no mechanics and models nothing between ticks: no movement, combat, gathering, production or fog updates. A command is captured and changes nothing, so a test can check that the mod issued `LocalCommand_SquadMovePos` with the right arguments, not that the squad arrived. Fakes answer with what the World holds; where a fake's behavior was guessed rather than seen in the game it is listed in [assumed-behaviors.md](assumed-behaviors.md). A `NotFaked` error names a SCAR function with no fake yet; add one as [fakes.md](fakes.md#adding-a-fake) says.

### With mechanics

Passing `simulator=` a `Simulator` ([sim.md](sim.md)) over the same World makes its enabled mechanics run between ticks: movement, garrisoning, construction, gathering, training (with rally points), research, the age a landmark grants, and the resources and population these move. Everything else (combat, vision, pathfinding) is still declared, not simulated. `modtest-framework/tests/test_sim_play.py` plays a game from a town center and three villagers to a trained unit and is the model for a test over several mechanics.

```python
from modtest.sim import Simulator

world = World()
world.add_player(id=1, local=True, age=2, resources={'food': 500, 'gold': 500})
world.add_entity(id=100, owner=1, bp="building_town_center_eng", pos=(10, 0, 10), health=2500)
world.blueprints.override('squad', "unit_villager_1_abb", costs={'time': 0.5})   # 4 ticks instead of 20 s
sim = Simulator(world, ["accounting", "production", "research"])
runner = Runner(MOD_ROOT, "winconditions/aoe4ai2.scar", world, simulator=sim)
runner.start()
cmd = sim.command(1, "train", building=100, squad="unit_villager_1_abb")   # applied at the start of the next tick
runner.step(4)
assert cmd.refused is None
assert runner.events[-1].name == "GE_BuildItemComplete"
assert world.players[1].resources['food'] == 450 and world.player_squads(1)
```

- Enable only the mechanics the test is about: with `accounting` off, nothing is charged and population is unlimited. Enabling `construction` brings `movement` along, and `gathering` brings `movement` and `accounting`. The order given doesn't matter; mechanics tick in their fixed order.
- Each tick runs the mechanics first, delivers their `GE_*` events to the mod's listeners, then fires the mod's due rules. `runner.step()` and `sim.step()` are the same clock; a test of mechanics alone drives a bare `Simulator` with no mod or `Runner` at all. A command the mod issues becomes an entry the same way as `sim.command(...)` and is applied on the following tick: `LocalCommand_EntityBuildSquad`, `LocalCommand_EntityUpgrade`, `LocalCommand_PlayerUpgrade`, `LocalCommand_SquadMovePos`, `LocalCommand_PlayerSquadConstructBuilding`, `LocalCommand_PlayerPlaceAndConstructEntitiesPlanned`, `LocalCommand_Entity` with `CMD_CancelConstruction`, `LocalCommand_SquadEntity` with `SCMD_Gather` and `LocalCommand_EntityPos` with `CMD_RallyPoint`. The exceptions, applied within the call, are the two calls that place a building, the cancel of one and `Entity_CancelProductionQueueItem` ([sim.md](sim.md#a-tick)). The test commands are `train`, `research`, `cancel`, `rally`, `move`, `build`, `cancel_construction` and `gather`.
- A player's clicks aren't modelled: a test fires their events with `runner.fire_event` and changes the World to match. The game's `GE_SquadCommandIssued` for a group order names one squad only, so fire it for one and change the orders of all.
- Costs, times and speeds come from the data file's blueprint attributes; `world.blueprints.override(kind, name, **attrs)` changes them for one World, and supplies a record for a blueprint that has none ([world.md](world.md#blueprint-catalogue)). A `MissingAttribute` error names the blueprint and field to override. Gather rates, carry limits, footprints and drop-off lists are overrides only (`gather=`, `footprint=`, `dropoff=`); node amounts are declared in `Entity.resources`.
- Assert on `Command.refused` (set when the game would have ignored the command: wrong building, can't produce, short of resources, bad placement; the entry stays in `sim.applied`), on `runner.events` (every event the Simulator emitted or the test fired, with plain payloads), and on the World records the mechanics keep: `Entity.queue`, `progress`, `complete`, `Player.resources`, `Player.population`, `Player.age`, `Player.upgrades`, `Squad.pos`, `destination`, `carried`, the new squads in `world.squads`.
- Every rule a mechanic applies that was not seen in the game is listed under [Simulator mechanics](assumed-behaviors.md#simulator-mechanics); a test that depends on one is testing an assumption.
