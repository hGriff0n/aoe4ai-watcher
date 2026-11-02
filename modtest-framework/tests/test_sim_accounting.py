"""Accounting: the one place resources and population change."""

from modtest import World
from modtest.sim import Simulator, accounting, ops

TC = "building_town_center_eng"
VILLAGER = "unit_villager_1_abb"


def test_change_is_the_one_place_resources_move() -> None:
    world = World()
    player = world.add_player(id=1, resources={'food': 10})
    sim = Simulator(world, ["accounting"])
    accounting.change(sim, player, {'food': -4, 'gold': 7})
    assert player.resources == {'food': 6, 'gold': 7}


def test_charge_refuses_when_any_resource_is_short() -> None:
    world = World()
    player = world.add_player(id=1, resources={'food': 100, 'gold': 10})
    world.add_entity(id=100, owner=1, bp=TC)
    world.blueprints.override('squad', VILLAGER, costs={'gold': 20})
    sim = Simulator(world, ["accounting", "production"])
    short = sim.command(1, "train", building=100, squad=VILLAGER)
    sim.step()
    assert "lacks {'gold': 20}" in short.refused
    assert player.resources == {'food': 100, 'gold': 10}


def test_population_is_taken_on_spawn_and_freed_on_destroy() -> None:
    world = World()
    player = world.add_player(id=1, resources={'food': 100}, population=3, max_population=5)
    world.add_entity(id=100, owner=1, bp=TC)
    world.blueprints.override('squad', VILLAGER, costs={'time': 0.125})
    declared = world.add_squad(owner=1, bp=VILLAGER)
    sim = Simulator(world, ["accounting", "production"])
    sim.command(1, "train", building=100, squad=VILLAGER)
    sim.step()
    assert player.population == 4
    ops.destroy_squad(sim, declared.id)  # declared: its population was in the declared count
    sim.step()
    assert player.population == 4
    ops.destroy_squad(sim, world.player_squads(1)[0])
    sim.step()
    assert player.population == 3
    sim.step()
    assert player.population == 3
