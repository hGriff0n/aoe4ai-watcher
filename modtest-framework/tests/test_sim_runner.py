"""The Runner with a Simulator: mod commands become Input stream entries, Simulator events
reach the mod's listeners before its rules, and the queue fakes read the World."""

import copy
from pathlib import Path

import pytest

from modtest import Runner, World
from modtest.sim import Simulator

TC = "building_town_center_eng"
VILLAGER = "unit_villager_1_abb"
TEXTILES = "upgrade_villager_health"

MOD = """
Core_RegisterModule("T")
log = {}
local function note(s) log[#log + 1] = s end
function T_OnBuilt(ctx) note("built " .. Squad_GetID(ctx.spawnedSquad) .. " at " .. World_GetGameTime()) end
function T_OnUpgrade(ctx) note("upgrade " .. BP_GetName(ctx.upgrade) .. " by " .. Entity_GetID(ctx.executer)) end
function T_EveryTick()
    note("tick " .. World_GetGameTime() .. " squads=" .. SGroup_Count(Player_GetSquads(Player_FromId(1))))
end
function T_Start()
    Rule_AddGlobalEvent(T_OnBuilt, GE_BuildItemComplete)
    Rule_AddGlobalEvent(T_OnUpgrade, GE_UpgradeComplete)
    Rule_Add(T_EveryTick)
end
function Train()
    local eg = EGroup_CreateIfNotFound("tc")
    EGroup_Add(eg, Entity_FromID(100))
    LocalCommand_EntityBuildSquad(Player_FromId(1), eg, BP_GetSquadBlueprint("unit_villager_1_abb"))
end
"""


@pytest.fixture
def world() -> World:
    world = World()
    world.add_player(id=1, local=True, age=2, resources={'food': 500, 'gold': 500})
    world.add_entity(id=100, owner=1, bp=TC, pos=(10, 0, 10), health=2500)
    world.blueprints.override('squad', VILLAGER, costs={'time': 0.5})
    world.blueprints.override('upgrade', TEXTILES, costs={'time': 0.25})
    return world


@pytest.fixture
def runner(tmp_path: Path, world: World) -> Runner:
    (tmp_path / "mod.scar").write_text(MOD, encoding="utf-8")
    sim = Simulator(world, ["accounting", "production", "research"])
    return Runner(tmp_path, "mod.scar", world, simulator=sim)


def log(runner: Runner) -> list:
    return list(runner.env.run_string("return log", "t").values())


def test_a_mod_command_becomes_an_entry_and_its_event_reaches_the_mod_before_the_rules(runner: Runner, world: World) -> None:
    runner.start()
    runner.step()
    runner.env.run_string("Train()", "t")
    assert runner.commands[-1].name == "LocalCommand_EntityBuildSquad"
    player, group, blueprint = runner.commands[-1].args
    assert (player, group[0], blueprint) == (('player', 1), 'egroup', ('blueprint', VILLAGER))
    assert [(c.tick, c.name, c.args) for c in runner.sim.pending] == [(2, "train", {'building': 100, 'squad': VILLAGER})]
    runner.step(4)
    squad = world.player_squads(1)[0]
    assert log(runner) == [
        "tick 0.125 squads=0",
        "tick 0.25 squads=0",
        "tick 0.375 squads=0",
        "tick 0.5 squads=0",
        f"built {squad} at 0.625",  # the event lands before the tick rule of its tick
        "tick 0.625 squads=1",
    ]
    assert runner.sim.applied[0].refused is None
    assert world.players[1].resources['food'] == 450


def test_a_test_command_is_applied_on_the_runners_next_tick(runner: Runner, world: World) -> None:
    runner.start()
    runner.sim.command(1, "research", building=100, upgrade=TEXTILES)
    runner.step(2)
    assert log(runner) == ["tick 0.125 squads=0", f"upgrade {TEXTILES} by 100", "tick 0.25 squads=0"]
    assert world.players[1].upgrades == [TEXTILES]
    assert runner.events[-2].name == "GE_UpgradeComplete"


def test_queue_fakes_read_the_world(runner: Runner, world: World) -> None:
    runner.start()
    runner.sim.command(1, "train", building=100, squad=VILLAGER)
    runner.sim.command(1, "research", building=100, upgrade=TEXTILES)
    runner.step()
    lua = lambda code: runner.env.run_string("return " + code, "t")  # noqa: E731
    assert lua("Entity_IsBuilding(Entity_FromID(100))") is True
    assert lua("Entity_GetProductionQueueSize(Entity_FromID(100))") == 2
    assert lua("BP_GetName(Entity_GetProductionQueueItem(Entity_FromID(100), 1))") == TEXTILES
    assert lua("Entity_GetProductionQueueItemType(Entity_FromID(100), 0) == PITEM_Spawn") is True
    assert lua("Entity_GetProductionQueueItemType(Entity_FromID(100), 1) == PITEM_Upgrade") is True
    assert lua(f"Player_HasUpgrade(Player_FromId(1), BP_GetUpgradeBlueprint('{TEXTILES}'))") is False
    # takes effect and is heard on the call, not on the next tick
    heard = []
    runner.sim.subscribe(lambda e: heard.append(e.name))
    runner.env.run_string("Entity_CancelProductionQueueItem(Entity_FromID(100), 1)", "t")
    assert runner.commands[-1].args == (('entity', 100), 1)
    assert lua("Entity_GetProductionQueueSize(Entity_FromID(100))") == 1
    assert world.players[1].resources == {'food': 450, 'gold': 500}
    runner.step()
    assert heard == ["GE_UpgradeCancelled"]
    runner.env.run_string("Entity_CancelProductionQueueItem(Entity_FromID(100), 9)", "t")
    assert "no queue item 9" in runner.sim.applied[-1].refused


def test_a_simulator_over_another_world_is_refused(tmp_path: Path, world: World) -> None:
    (tmp_path / "mod.scar").write_text(MOD, encoding="utf-8")
    with pytest.raises(ValueError):
        Runner(tmp_path, "mod.scar", world, simulator=Simulator(World()))


def test_without_mechanics_commands_still_change_nothing(tmp_path: Path, world: World) -> None:
    (tmp_path / "mod.scar").write_text(MOD, encoding="utf-8")
    runner = Runner(tmp_path, "mod.scar", world)
    runner.start()
    runner.env.run_string("Train()", "t")
    runner.step(4)
    assert runner.sim.mechanics == [] and runner.sim.tick == 4
    assert world.player_squads(1) == [] and runner.events == [] and runner.sim.pending == []
    assert world.players[1].resources['food'] == 500


def snapshot(world: World) -> dict:
    return copy.deepcopy({'time': world.game_time, 'players': world.players, 'squads': world.squads,
                          'entities': world.entities})


def test_a_runner_and_a_bare_simulator_give_the_same_game(tmp_path: Path) -> None:
    """The Lua host is a client of the Simulator, not a second engine: the same commands give
    the same World and events whether or not a mod is loaded on top."""
    def build() -> World:
        world = World()
        world.add_player(id=1, local=True, age=2, resources={'food': 500, 'gold': 500})
        world.add_entity(id=100, owner=1, bp=TC, pos=(10, 0, 10), health=2500)
        world.blueprints.override('squad', VILLAGER, costs={'time': 0.5})
        return world

    def play(sim: Simulator, step) -> None:
        sim.command(1, "train", building=100, squad=VILLAGER)
        sim.command(1, "research", building=100, upgrade=TEXTILES)
        step(3)
        sim.command(1, "cancel", building=100, index=0)
        step(200)

    bare = Simulator(build(), ["accounting", "production", "research"])
    play(bare, bare.step)
    (tmp_path / "mod.scar").write_text(MOD, encoding="utf-8")
    world = build()
    runner = Runner(tmp_path, "mod.scar", world, simulator=Simulator(world, ["accounting", "production", "research"]))
    runner.start()
    play(runner.sim, runner.step)
    assert snapshot(world) == snapshot(bare.world)
    assert runner.events == bare.events
    assert [(c.tick, c.name, c.args, c.refused) for c in runner.sim.applied] == [
        (c.tick, c.name, c.args, c.refused) for c in bare.applied]
    assert len(log(runner)) == 203 + 1  # every tick's rule, plus the upgrade's listener


def test_a_runner_and_a_bare_simulator_give_the_same_stage_2_game(tmp_path: Path) -> None:
    """The parity check over stage 2's mechanics: moving, building a landmark, gathering to a
    drop-off, the age it grants and a trained squad walking to its rally point."""
    abbey = "building_landmark_age1_westminster_abbey_eng"  # 400 food 200 gold, grants age 2

    def build() -> World:
        world = World(width=200, length=200)
        world.add_player(id=1, local=True, resources={'food': 600, 'wood': 0, 'gold': 300, 'stone': 0})
        world.add_entity(id=100, owner=1, bp=TC, pos=(0, 0, 0), health=2500)
        world.add_entity(id=200, owner=None, bp="resource_food_forage_berry_bush", pos=(10, 0, 0), resources={'food': 200})
        for id in (5, 6, 7):
            world.add_squad(id=id, owner=1, bp=VILLAGER, pos=(2, 0, 2))
        world.blueprints.override('squad', VILLAGER, costs={'time': 0.5}, movement={'speed': 8},
                                  gather={'rate': 40, 'capacity': 10})
        world.blueprints.override('entity', abbey, costs={'time': 2})
        return world

    def play(sim: Simulator, step) -> None:
        sim.command(1, "move", squad=5, target=(-10.0, 0.0, -10.0))
        sim.command(1, "gather", squad=6, node=200)
        sim.command(1, "build", blueprint=abbey, pos=(0.0, 0.0, -20.0), builders=[7])
        sim.command(1, "rally", building=100, target=(-30.0, 0.0, 0.0))
        step(30)
        sim.command(1, "train", building=100, squad=VILLAGER)
        step(40)

    mechanics = ["accounting", "movement", "construction", "gathering", "production", "age_up"]
    bare = Simulator(build(), mechanics)
    play(bare, bare.step)
    (tmp_path / "mod.scar").write_text(MOD, encoding="utf-8")
    world = build()
    runner = Runner(tmp_path, "mod.scar", world, simulator=Simulator(world, mechanics))
    runner.start()
    play(runner.sim, runner.step)
    assert snapshot(world) == snapshot(bare.world)
    assert runner.events == bare.events
    assert [(c.tick, c.name, c.args, c.refused) for c in runner.sim.applied] == [
        (c.tick, c.name, c.args, c.refused) for c in bare.applied]
    # the scenario reached every stage-2 mechanic, and the mod heard about it
    # 600 food, less 400 for the abbey and 50 for the villager: the rest is what was gathered
    assert world.players[1].age == 2 and world.players[1].resources['food'] > 150
    trained = max(world.squads)
    assert world.squads[trained].pos == (-30.0, 0.0, 0.0)
    assert {e.name for e in runner.events} >= {"GE_ConstructionComplete", "GE_UpgradeComplete", "GE_BuildItemComplete"}
    landmark = next(e.id for e in world.entities.values() if e.bp == abbey)
    assert f"upgrade feudal_age by {landmark}" in log(runner)
    assert any(line.startswith(f"built {trained} at ") for line in log(runner))


def test_a_test_fired_event_goes_through_the_simulator(runner: Runner, world: World) -> None:
    world.add_squad(id=7, owner=1, bp=VILLAGER)
    runner.start()
    runner.step()
    runner.fire_event("GE_BuildItemComplete", {'spawnedSquad': ('squad', 7)})
    assert runner.events[-1].name == "GE_BuildItemComplete" and runner.events[-1].tick == 1
    assert log(runner)[-1] == "built 7 at 0.125"
    value = runner.env.globals.GE_BuildItemComplete
    runner.fire_event(value, {'spawnedSquad': ('squad', 7)})
    assert runner.events[-1].name == "GE_BuildItemComplete"
    with pytest.raises(ValueError, match="not a GE_"):
        runner.fire_event(-1)


def test_a_scripted_spawn_takes_population_like_a_trained_one(tmp_path: Path, world: World) -> None:
    (tmp_path / "mod.scar").write_text(MOD, encoding="utf-8")
    runner = Runner(tmp_path, "mod.scar", world, simulator=Simulator(world, ["accounting"]))
    runner.sim.set_population(1, population=3)
    runner.start()
    sid = runner.env.run_string(
        "return Squad_GetID(Squad_CreateAndSpawnToward(BP_GetSquadBlueprint('unit_villager_1_abb'), "
        "Player_FromId(1), 1, World_Pos(1, 0, 1)))", "t")
    assert world.squads[sid].population == 1 and world.players[1].population == 4
    assert world.entities[world.squads[sid].entities[0]].max_health == 50  # the data's hitpoints
    runner.env.run_string(f"Squad_Destroy(Squad_FromID({sid}))", "t")
    runner.step()
    assert world.players[1].population == 3


STAGE2_MOD = """
Core_RegisterModule("T")
log = {}
local function note(s) log[#log + 1] = s end
function T_OnStart(ctx) note("start " .. BP_GetName(ctx.pbg)) end
function T_OnDone(ctx) note("done " .. Entity_GetID(ctx.entity) .. " hp=" .. Entity_GetHealth(ctx.entity)) end
function T_Start()
    Rule_AddGlobalEvent(T_OnStart, GE_ConstructionStart)
    Rule_AddGlobalEvent(T_OnDone, GE_ConstructionComplete)
end
function Orders()
    local sg = SGroup_CreateIfNotFound("v")
    SGroup_Add(sg, Squad_FromID(5))
    LocalCommand_SquadMovePos(Player_FromId(1), sg, World_Pos(5, 0, 5), false, false, false, 0)
    LocalCommand_PlayerSquadConstructBuilding(Player_FromId(1), sg, BP_GetEntityBlueprint("building_house_control_abb"), World_Pos(20, 0, 20), World_Pos(21, 0, 20), false)
end
"""


def test_stage_2_mod_commands_become_entries_through_the_capture(tmp_path: Path) -> None:
    world = World()
    world.add_player(id=1, local=True, resources={'wood': 100})
    world.add_squad(id=5, owner=1, bp=VILLAGER, pos=(20, 0, 20))
    world.blueprints.override('entity', "building_house_control_abb", costs={'time': 0.25})
    (tmp_path / "mod.scar").write_text(STAGE2_MOD, encoding="utf-8")
    runner = Runner(tmp_path, "mod.scar", world, simulator=Simulator(world, ["accounting", "construction"]))
    runner.start()
    runner.env.run_string("Orders()", "t")
    # the construct call is carried out at once, after the orders before it, and free, unlike a player's
    assert [(c.name, c.args) for c in runner.sim.applied] == [
        ("move", {'squad': 5, 'target': (5.0, 0.0, 5.0)}),
        ("build", {'blueprint': "building_house_control_abb", 'pos': (20.0, 0.0, 20.0), 'builders': [5], 'free': True}),
    ]
    assert runner.sim.pending == []
    assert world.entities[max(world.entities)].bp == "building_house_control_abb"
    runner.step(3)
    assert world.players[1].resources['wood'] == 100
    assert log(runner) == ["start building_house_control_abb", f"done {max(world.entities)} hp=750.0"]
