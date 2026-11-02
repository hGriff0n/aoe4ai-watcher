"""Stage 2 end to end: from a town center and villagers, through gathering, construction
and age-up, to a trained unit walking to its rally point."""

import pytest

from modtest import World
from modtest.sim import Simulator

TC = "building_town_center_eng"
BARRACKS = "building_unit_infantry_control_abb"  # 150 wood, built by villagers
ABBEY = "building_landmark_age1_westminster_abbey_eng"  # 400 food 200 gold, grants age 2
TREE = "oak_med_wild"  # a world entity with no base-data record: a node is what it holds
BUSH = "resource_food_forage_berry_bush"
VILLAGER = "unit_villager_1_abb"
SPEARMAN = "unit_spearman_2_abb"  # age 2, 60 food 20 wood, from a barracks


@pytest.fixture
def world() -> World:
    world = World(width=200, length=200)
    world.add_player(id=1, local=True, age=1, resources={'food': 350, 'wood': 0, 'gold': 200, 'stone': 0}, max_population=10)
    world.add_entity(id=100, owner=1, bp=TC, pos=(0, 0, 0), health=2500)
    world.add_entity(id=200, owner=None, bp=TREE, pos=(0, 0, 10), resources={'wood': 1000})
    world.add_entity(id=201, owner=None, bp=BUSH, pos=(10, 0, 0), resources={'food': 1000})
    for id in (5, 6, 7):
        world.add_squad(id=id, owner=1, bp=VILLAGER, pos=(2, 0, 2))
    # short times, so the game fits in a few hundred ticks; costs stay the data's
    world.blueprints.override('squad', VILLAGER, movement={'speed': 8}, gather={'rate': 40, 'capacity': 10})
    world.blueprints.override('squad', SPEARMAN, costs={'time': 1}, movement={'speed': 8})
    world.blueprints.override('entity', BARRACKS, costs={'time': 2})
    world.blueprints.override('entity', ABBEY, costs={'time': 2})
    return world


def test_play_from_a_town_center_to_a_trained_unit(world: World) -> None:
    sim = Simulator(world, ["accounting", "movement", "construction", "gathering", "production", "research", "age_up"])
    player = world.players[1]

    # Two villagers on wood, one on food: a trip is 10 units out, 2 ticks of gathering, 10 back.
    sim.command(1, "gather", squad=5, node=200)
    sim.command(1, "gather", squad=6, node=200)
    sim.command(1, "gather", squad=7, node=201)
    sim.step(200)  # 25 s: each villager makes about 8 trips of 10
    assert player.resources['wood'] >= 150 and player.resources['food'] >= 400
    assert world.entities[200].resources['wood'] < 1000

    # The wood builds a barracks; the food and gold a landmark. The builders drop their work.
    barracks = sim.command(1, "build", blueprint=BARRACKS, pos=(-10, 0, 0), builders=[5, 6])
    abbey = sim.command(1, "build", blueprint=ABBEY, pos=(0, 0, -10), builders=[7])
    sim.step()
    assert barracks.refused is None and abbey.refused is None
    assert world.squads[5].gathering is None and world.squads[5].building is not None
    barracks_id, abbey_id = sorted(e for e in world.entities if world.entities[e].bp in (BARRACKS, ABBEY))
    sim.step(40)
    assert world.entities[barracks_id].complete and world.entities[abbey_id].complete
    assert player.age == 2 and player.upgrades == ["feudal_age"]
    names = [e.name for e in sim.events]
    assert names.index("GE_ConstructionComplete") < names.index("GE_UpgradeComplete")

    # The builders are idle now; one goes back to food for the spearman's 60.
    assert all(world.squads[s].building is None and world.squads[s].gathering is None for s in (5, 6, 7))
    sim.command(1, "gather", squad=7, node=201)
    sim.step(60)
    assert player.resources['food'] >= 60

    # A spearman needs age 2 and the barracks; it spawns there and walks to the rally point.
    sim.command(1, "rally", building=barracks_id, target=(-10, 0, 5))
    train = sim.command(1, "train", building=barracks_id, squad=SPEARMAN)
    sim.step()
    assert train.refused is None
    assert world.entities[barracks_id].queue[0].bp == SPEARMAN
    sim.step(7)  # 8 ticks of 1 s in all
    spearman = world.squads[max(world.squads)]
    assert spearman.bp == SPEARMAN and sim.events[-1].name == "GE_BuildItemComplete"
    assert spearman.pos == (-10, 0, 0) and spearman.destination == (-10, 0, 5)
    assert player.population == 1
    sim.step(5)
    assert spearman.pos == (-10, 0, 5) and spearman.destination is None

    # Every entry applied, none refused, and the same game replays identically.
    assert [c.name for c in sim.applied] == ["gather", "gather", "gather", "build", "build", "gather", "rally", "train"]
    assert all(c.refused is None for c in sim.applied)
    assert replay(sim) == (sim.tick, player.resources, [(e.tick, e.name) for e in sim.events])


def replay(played: Simulator) -> tuple:
    """Plays the same Input stream on a fresh copy of the starting World."""
    world = World(width=200, length=200)
    world.add_player(id=1, local=True, age=1, resources={'food': 350, 'wood': 0, 'gold': 200, 'stone': 0}, max_population=10)
    world.add_entity(id=100, owner=1, bp=TC, pos=(0, 0, 0), health=2500)
    world.add_entity(id=200, owner=None, bp=TREE, pos=(0, 0, 10), resources={'wood': 1000})
    world.add_entity(id=201, owner=None, bp=BUSH, pos=(10, 0, 0), resources={'food': 1000})
    for id in (5, 6, 7):
        world.add_squad(id=id, owner=1, bp=VILLAGER, pos=(2, 0, 2))
    world.blueprints.override('squad', VILLAGER, movement={'speed': 8}, gather={'rate': 40, 'capacity': 10})
    world.blueprints.override('squad', SPEARMAN, costs={'time': 1}, movement={'speed': 8})
    world.blueprints.override('entity', BARRACKS, costs={'time': 2})
    world.blueprints.override('entity', ABBEY, costs={'time': 2})
    sim = Simulator(world, [m.name for m in played.mechanics])
    for entry in played.applied:
        sim.pending.append(type(entry)(entry.tick, entry.player, entry.name, dict(entry.args)))
    sim.step(played.tick)
    return sim.tick, world.players[1].resources, [(e.tick, e.name) for e in sim.events]
