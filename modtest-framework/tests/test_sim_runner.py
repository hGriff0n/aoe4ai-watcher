"""The Runner with a Simulator: mod commands become Input stream entries, Simulator events
reach the mod's listeners before its rules, and the queue fakes read the World."""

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
    assert [(c.tick, c.name, c.args) for c in runner.simulator.pending] == [(2, "train", {'building': 100, 'squad': VILLAGER})]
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
    assert runner.simulator.applied[0].refused is None
    assert world.players[1].resources['food'] == 450


def test_a_test_command_is_applied_on_the_runners_next_tick(runner: Runner, world: World) -> None:
    runner.start()
    runner.simulator.command(1, "research", building=100, upgrade=TEXTILES)
    runner.step(2)
    assert log(runner) == ["tick 0.125 squads=0", f"upgrade {TEXTILES} by 100", "tick 0.25 squads=0"]
    assert world.players[1].upgrades == [TEXTILES]
    assert runner.events[-2].name == "GE_UpgradeComplete"


def test_queue_fakes_read_the_world(runner: Runner, world: World) -> None:
    runner.start()
    runner.simulator.command(1, "train", building=100, squad=VILLAGER)
    runner.simulator.command(1, "research", building=100, upgrade=TEXTILES)
    runner.step()
    lua = lambda code: runner.env.run_string("return " + code, "t")  # noqa: E731
    assert lua("Entity_IsBuilding(Entity_FromID(100))") is True
    assert lua("Entity_GetProductionQueueSize(Entity_FromID(100))") == 2
    assert lua("BP_GetName(Entity_GetProductionQueueItem(Entity_FromID(100), 1))") == TEXTILES
    assert lua("Entity_GetProductionQueueItemType(Entity_FromID(100), 0) == PITEM_Spawn") is True
    assert lua("Entity_GetProductionQueueItemType(Entity_FromID(100), 1) == PITEM_Upgrade") is True
    assert lua(f"Player_HasUpgrade(Player_FromId(1), BP_GetUpgradeBlueprint('{TEXTILES}'))") is False
    runner.env.run_string("Entity_CancelProductionQueueItem(Entity_FromID(100), 1)", "t")
    assert runner.commands[-1].args == (('entity', 100), 1)
    runner.step()
    assert lua("Entity_GetProductionQueueSize(Entity_FromID(100))") == 1
    assert world.players[1].resources == {'food': 450, 'gold': 500}


def test_a_simulator_over_another_world_is_refused(tmp_path: Path, world: World) -> None:
    (tmp_path / "mod.scar").write_text(MOD, encoding="utf-8")
    with pytest.raises(ValueError):
        Runner(tmp_path, "mod.scar", world, simulator=Simulator(World()))


def test_without_a_simulator_commands_still_change_nothing(tmp_path: Path, world: World) -> None:
    (tmp_path / "mod.scar").write_text(MOD, encoding="utf-8")
    runner = Runner(tmp_path, "mod.scar", world)
    runner.start()
    runner.env.run_string("Train()", "t")
    runner.step(4)
    assert world.player_squads(1) == [] and runner.events == []
    assert world.players[1].resources['food'] == 500
