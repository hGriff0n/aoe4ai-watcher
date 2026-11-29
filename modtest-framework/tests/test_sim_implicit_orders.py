"""Data an order needs that the test didn't give directly: a squad sent walking by a rally
point, a build, a gather or a drop-off trip fails naming that order, not just the blueprint;
a rally point with movement off and a malformed injected event fail as the test's mistakes."""

import pytest

from modtest import World
from modtest.sim import MissingAttribute, SimError, Simulator

TC = "building_town_center_eng"
HOUSE = "building_house_control_abb"
ABBEY = "building_landmark_age1_westminster_abbey_eng"
BUSH = "resource_food_forage_berry_bush"
WALKER = "unit_walker_without_speed"  # a made-up worker with every record but movement.speed


@pytest.fixture
def world() -> World:
    world = World()
    world.add_player(id=1, resources={'food': 500, 'wood': 500, 'gold': 500, 'stone': 500})
    world.add_entity(id=100, owner=1, bp=TC, pos=(0, 0, 10), health=2500)
    world.add_entity(id=200, owner=None, bp=BUSH, pos=(0, 0, 0), resources={'food': 100})
    world.blueprints.override('squad', WALKER, base_id="villager", classes=["worker"], age=1, hitpoints=50,
                              produced_by=["town-center"], costs={'food': 1, 'popcap': 1, 'time': 0.125},
                              gather={'rate': 80, 'capacity': 10})
    return world


def test_a_move_order_names_itself(world: World) -> None:
    world.add_squad(id=5, owner=1, bp=WALKER)
    sim = Simulator(world, ["movement"])
    sim.command(1, "move", squad=5, target=(5.0, 0.0, 0.0))
    with pytest.raises(MissingAttribute, match=r"squad 5 can't walk for its move order: .*movement\.speed"):
        sim.step()


def test_a_rally_point_names_the_building(world: World) -> None:
    sim = Simulator(world, ["movement", "production"])
    sim.set_rally(100, (20.0, 0.0, 20.0))
    sim.command(1, "train", building=100, squad=WALKER)
    sim.step()  # spawns, with its destination at the rally point
    with pytest.raises(MissingAttribute, match="rally point of building 100: .*'unit_walker_without_speed'"):
        sim.step()


def test_a_rally_point_with_movement_off_is_the_tests_mistake(world: World) -> None:
    sim = Simulator(world, ["production"])
    sim.set_rally(100, (20.0, 0.0, 20.0))
    sim.command(1, "train", building=100, squad=WALKER)
    with pytest.raises(SimError, match="building 100 has a rally point, but the movement mechanic is off"):
        sim.step()


def test_a_build_order_names_the_site(world: World) -> None:
    world.add_squad(id=5, owner=1, bp=WALKER, pos=(30, 0, 30))
    sim = Simulator(world, ["construction"])
    sim.command(1, "build", blueprint=HOUSE, pos=(10.0, 0.0, 10.0), builders=[5])
    with pytest.raises(MissingAttribute, match=r"for its build order for site \d+"):
        sim.step()


def test_a_gather_order_names_the_node(world: World) -> None:
    world.add_squad(id=5, owner=1, bp=WALKER, pos=(30, 0, 30))
    sim = Simulator(world, ["gathering"])
    sim.command(1, "gather", squad=5, node=200)
    with pytest.raises(MissingAttribute, match="for its gather order on node 200"):
        sim.step()


def test_a_drop_off_trip_names_the_drop_off(world: World) -> None:
    world.add_squad(id=6, owner=1, bp=WALKER, pos=(0, 0, 0))  # already at the bush: no walk there
    sim = Simulator(world, ["gathering"])
    sim.command(1, "gather", squad=6, node=200)
    sim.step()  # arrives where it stands and fills up in one tick (rate 80 × 0.125 = 10)
    assert world.squads[6].carried == {'food': 10}
    with pytest.raises(MissingAttribute, match="for its trip to drop-off 100 with its load"):
        sim.step()


def test_an_injected_construction_complete_without_entity_names_the_field(world: World) -> None:
    sim = Simulator(world, ["age_up"])
    sim.step()
    sim.fire("GE_ConstructionComplete", {'pbg': ('blueprint', 'entity', ABBEY)})
    with pytest.raises(SimError, match=r"GE_ConstructionComplete on tick 1 needs entity=\('entity', id\)"):
        sim.step()


def test_an_injected_construction_complete_grants_the_age(world: World) -> None:
    world.add_entity(id=101, owner=1, bp=ABBEY, pos=(40, 0, 40))
    sim = Simulator(world, ["age_up"])
    sim.step()
    sim.fire("GE_ConstructionComplete", {'entity': ('entity', 101), 'player': ('player', 1)})
    sim.step()
    assert world.players[1].age == 2
