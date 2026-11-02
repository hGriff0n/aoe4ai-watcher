"""Gathering over many ticks: gather, carry, walk to the drop-off, deposit, depletion."""

import pytest

from modtest import World
from modtest.sim import Event, Simulator

TC = "building_town_center_eng"  # takes everything
MILL = "building_econ_food_control_abb"  # base_id mill: food
LUMBER = "building_econ_wood_control_abb"  # base_id lumber-camp: wood
BUSH = "resource_food_forage_berry_bush"
VILLAGER = "unit_villager_1_abb"  # classes ['worker']
KNIGHT = "unit_knight_3_eng"


@pytest.fixture
def world() -> World:
    world = World()
    world.add_player(id=1, resources={'food': 0, 'wood': 0})
    world.add_player(id=2)
    world.add_entity(id=100, owner=1, bp=TC, pos=(0, 0, 10), health=2500)
    world.add_entity(id=200, owner=None, bp=BUSH, pos=(0, 0, 0), resources={'food': 20})
    world.add_squad(id=5, owner=1, bp=VILLAGER, pos=(0, 0, 0))
    world.add_squad(id=7, owner=1, bp=KNIGHT, pos=(0, 0, 0))
    world.blueprints.override('squad', VILLAGER, movement={'speed': 8}, gather={'rate': 8, 'capacity': 10})
    return world


def test_a_villager_gathers_carries_deposits_and_empties_the_node(world: World) -> None:
    sim = Simulator(world, ["gathering"])
    assert sim.enabled("movement") and sim.enabled("accounting")
    command = sim.command(1, "gather", squad=5, node=200)
    sim.step(10)  # one food per tick, on the spot
    assert command.refused is None
    villager = world.squads[5]
    assert villager.carried == {'food': 10} and world.entities[200].resources == {'food': 10}
    assert villager.dropoff == 100 and villager.destination == (0, 0, 10)
    sim.step(9)
    assert world.players[1].resources['food'] == 0 and villager.pos == (0, 0, 9)
    sim.step()  # arrives on tick 20 and deposits on the same tick
    assert world.players[1].resources['food'] == 10 and villager.carried == {}
    assert villager.dropoff is None and villager.destination == (0, 0, 0)
    sim.step(10)  # back at the bush on tick 30, first food that tick
    assert villager.carried == {'food': 1}
    sim.step(9)  # the bush runs dry on tick 39
    assert world.entities[200].resources == {'food': 0} and 200 in world.entities
    assert sim.events == [Event(39, "GE_EntityKilled", {'victim': ('entity', 200)})]
    sim.step(10)
    assert world.players[1].resources['food'] == 20
    assert villager.gathering is None and villager.destination is None and villager.pos == (0, 0, 10)
    assert sim.step(5) == []


def test_the_defaults_apply_without_an_override() -> None:
    world = World()
    world.add_player(id=1)
    world.add_entity(id=200, owner=None, bp=BUSH, pos=(0, 0, 0), resources={'food': 20})
    world.add_squad(id=5, owner=1, bp=VILLAGER, pos=(0, 0, 0))
    sim = Simulator(world, ["gathering"])
    sim.command(1, "gather", squad=5, node=200)
    sim.step(8)
    assert world.squads[5].carried == {'food': pytest.approx(0.6)}


def test_non_workers_non_nodes_and_foreign_squads_are_refused(world: World) -> None:
    sim = Simulator(world, ["gathering"])
    knight = sim.command(1, "gather", squad=7, node=200)
    not_a_node = sim.command(1, "gather", squad=5, node=100)
    foreign = sim.command(2, "gather", squad=5, node=200)
    sim.step()
    assert "not a worker" in knight.refused
    assert "holds no resources" in not_a_node.refused
    assert "belongs to player 1" in foreign.refused
    assert world.squads[5].gathering is None


def test_the_nearest_building_that_takes_the_resource_is_the_drop_off(world: World) -> None:
    world.add_entity(id=101, owner=1, bp=LUMBER, pos=(0, 0, 4), health=500)
    world.add_entity(id=102, owner=1, bp=MILL, pos=(0, 0, 6), health=500)
    world.add_entity(id=103, owner=1, bp=MILL, pos=(0, 0, 7), health=500, complete=False)
    sim = Simulator(world, ["gathering"])
    sim.command(1, "gather", squad=5, node=200)
    sim.step(10)
    assert world.squads[5].dropoff == 102
    world.blueprints.override('entity', LUMBER, dropoff=["food", "wood"])
    world.entities[200].resources['food'] = 100
    sim.step(21)  # 6 ticks there, deposit, 6 back, 10 gathering: full again on tick 31
    assert world.squads[5].dropoff == 101 and world.players[1].resources['food'] == 10


def test_a_villager_with_nowhere_to_drop_off_stands_full(world: World) -> None:
    world.destroy_entity(100)
    sim = Simulator(world, ["gathering"])
    sim.command(1, "gather", squad=5, node=200)
    sim.step(15)
    villager = world.squads[5]
    assert villager.carried == {'food': 10} and villager.dropoff is None and villager.pos == (0, 0, 0)
    world.add_entity(id=104, owner=1, bp=TC, pos=(0, 0, 10), health=2500)
    sim.step(11)
    assert world.players[1].resources['food'] == 10


def test_a_mod_gather_order_becomes_one_gather_per_own_squad(world: World) -> None:
    world.add_squad(id=8, owner=2, bp=VILLAGER, pos=(0, 0, 0))
    squads = world.add_group('sgroup', "s", [5, 8])
    bush = world.add_group('egroup', "e", [200])
    sim = Simulator(world, ["gathering"])
    entries = sim.mod_command("LocalCommand_SquadEntity", (('player', 1), ('sgroup', squads.id), "SCMD_Gather", ('egroup', bush.id), False))
    assert [(c.player, c.name, c.args) for c in entries] == [(1, "gather", {'squad': 5, 'node': 200})]
    assert sim.mod_command("LocalCommand_SquadEntity", (('player', 1), ('sgroup', squads.id), "SCMD_Move", ('egroup', bush.id), False)) == []
