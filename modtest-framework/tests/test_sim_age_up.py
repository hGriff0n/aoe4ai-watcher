"""Age-up: a completed age landmark grants the next age on the following tick."""

import pytest

from modtest import World
from modtest.sim import Event, Simulator
from modtest.sim.age_up import granted_age

ABBEY = "building_landmark_age1_westminster_abbey_eng"  # classes: age ii landmark
WHITE_TOWER = "building_landmark_age2_white_tower_eng"  # classes: age iii landmark
WONDER = "building_wonder_age4_blue_mosque_ott"
VILLAGER = "unit_villager_1_abb"


@pytest.fixture
def world() -> World:
    world = World()
    world.add_player(id=1, age=1, resources={'food': 5000, 'gold': 5000, 'wood': 5000, 'stone': 5000})
    world.add_squad(id=5, owner=1, bp=VILLAGER, pos=(30, 0, 30))
    for bp in (ABBEY, WHITE_TOWER, WONDER):
        world.blueprints.override('entity', bp, costs={'time': 0.25})  # 2 ticks
    return world


def test_the_age_comes_from_the_landmarks_classes_not_its_name() -> None:
    assert granted_age(["age", "ii", "-", "religious", "landmark"]) == 2
    assert granted_age(["age", "iv", "-", "defensive", "landmark"]) == 4
    assert granted_age(["economy", "&", "population", "building", "landmark"]) is None
    assert granted_age(["wonder"]) is None
    assert granted_age(["population", "building"]) is None


def test_a_completed_landmark_grants_the_age_on_the_next_tick(world: World) -> None:
    sim = Simulator(world, ["construction", "age_up"])
    sim.command(1, "build", blueprint=ABBEY, pos=(30, 0, 30), builders=[5])
    sim.step(2)
    landmark = max(world.entities)
    assert world.entities[landmark].complete and world.players[1].age == 1
    assert [e.name for e in sim.events] == ["GE_ConstructionStart", "GE_ConstructionWorkerStart", "GE_ConstructionComplete"]
    assert sim.step() == [Event(3, "GE_UpgradeComplete", {
        'executer': ('entity', landmark), 'upgrade': ('blueprint', 'upgrade', "feudal_age")})]
    assert world.players[1].age == 2 and world.players[1].upgrades == ["feudal_age"]
    assert sim.step(3) == []


def test_a_second_landmark_of_the_same_age_a_wonder_and_a_declared_one_grant_nothing(world: World) -> None:
    world.players[1].age = 2
    world.add_entity(id=100, owner=1, bp=WHITE_TOWER, pos=(0, 0, 0), health=5000)  # declared complete
    sim = Simulator(world, ["construction", "age_up"])
    sim.command(1, "build", blueprint=ABBEY, pos=(30, 0, 30), builders=[5])
    sim.step(3)
    assert world.players[1].age == 2 and world.players[1].upgrades == []
    world.players[1].age = 4
    world.blueprints.override('squad', VILLAGER, movement={'speed': 8 * 100})  # there in one tick
    sim.command(1, "build", blueprint=WONDER, pos=(-30, 0, -30), builders=[5])
    sim.step(4)
    assert [e.name for e in sim.events].count("GE_UpgradeComplete") == 0
    assert world.entities[max(world.entities)].complete


def test_ages_chain_through_castle(world: World) -> None:
    sim = Simulator(world, ["construction", "age_up"])
    sim.command(1, "build", blueprint=ABBEY, pos=(30, 0, 30), builders=[5])
    sim.step(3)
    sim.command(1, "build", blueprint=WHITE_TOWER, pos=(-30, 0, 30), builders=[5])
    sim.step(1)  # placed: age 2 is enough; the villager walks 60 units first
    assert sim.applied[-1].refused is None
    world.blueprints.override('squad', VILLAGER, movement={'speed': 8 * 60})
    sim.step(4)
    assert world.players[1].age == 3 and world.players[1].upgrades == ["feudal_age", "castle_age"]
