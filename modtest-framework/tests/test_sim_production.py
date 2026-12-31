"""Production over several ticks: queue, countdown, spawn, cancel, population wait."""

import pytest

from modtest import World
from modtest.sim import Event, MissingAttribute, Simulator

TC = "building_town_center_eng"  # base_id town-center
BARRACKS = "building_unit_infantry_control_abb"  # base_id barracks
VILLAGER = "unit_villager_1_abb"  # produced by town-center, 50 food, 20 s, popcap 1, 50 HP
SPEARMAN = "unit_spearman_2_abb"  # produced by barracks, age 2


@pytest.fixture
def world() -> World:
    world = World()
    world.add_player(id=1, resources={'food': 120, 'wood': 100, 'gold': 100, 'stone': 0}, population=2, max_population=10)
    world.add_entity(id=100, owner=1, bp=TC, pos=(10, 0, 10), health=2500)
    world.add_entity(id=101, owner=1, bp=BARRACKS, pos=(20, 0, 20), health=1500)
    return world


def test_a_queued_villager_spawns_beside_the_building_after_its_train_time(world: World) -> None:
    sim = Simulator(world, ["production"])
    command = sim.command(1, "train", building=100, squad=VILLAGER)
    assert sim.step(159) == [Event(1, "GE_BuildItemStart", {'pbg': ('blueprint', 'squad', VILLAGER), 'player': ('player', 1)})]
    assert command.refused is None
    assert sim.applied == [command]
    assert world.entities[100].queue[0].bp == VILLAGER
    assert world.entities[100].queue[0].remaining == pytest.approx(0.125)
    assert world.player_squads(1) == []
    events = sim.step()
    squad = world.squads[world.player_squads(1)[0]]
    assert squad.bp == VILLAGER and squad.pos == (15.5, 0, 10)
    assert len(squad.entities) == 1
    assert world.entities[squad.entities[0]].health == 50
    assert events == [Event(160, "GE_BuildItemComplete", {
        'pbg': ('blueprint', 'squad', VILLAGER), 'player': ('player', 1), 'spawnedSquad': ('squad', squad.id)})]
    assert world.entities[100].queue == []
    assert sim.step(8) == []


def test_the_queue_is_sequential_and_an_override_sets_the_time(world: World) -> None:
    world.blueprints.override('squad', VILLAGER, costs={'time': 0.25})
    sim = Simulator(world, ["production"])
    sim.command(1, "train", building=100, squad=VILLAGER)
    sim.command(1, "train", building=100, squad=VILLAGER)
    assert [(e.tick, e.name) for e in sim.step(4)] == [
        (1, "GE_BuildItemStart"), (2, "GE_BuildItemComplete"), (3, "GE_BuildItemStart"), (4, "GE_BuildItemComplete")]
    assert len(world.player_squads(1)) == 2


def test_a_building_refuses_what_it_cant_produce_and_the_wrong_age(world: World) -> None:
    sim = Simulator(world, ["production"])
    wrong_building = sim.command(1, "train", building=101, squad=VILLAGER)
    wrong_age = sim.command(1, "train", building=101, squad=SPEARMAN)
    sim.step()
    assert "can't produce" in wrong_building.refused
    assert "needs age 2" in wrong_age.refused
    assert world.entities[101].queue == []
    sim.set_age(1, 2)
    ok = sim.command(1, "train", building=101, squad=SPEARMAN)
    sim.step()
    assert ok.refused is None


def test_a_full_queue_refuses_an_item_and_charges_nothing(world: World) -> None:
    world.players[1].resources['food'] = 1000
    sim = Simulator(world, ["accounting", "production"])
    commands = [sim.command(1, "train", building=100, squad=VILLAGER) for _ in range(16)]
    sim.step()
    assert [c.refused is not None for c in commands] == [False] * 15 + [True]
    assert world.players[1].resources['food'] == 250


def test_foreign_incomplete_and_unknown_buildings_are_refused(world: World) -> None:
    world.add_player(id=2)
    sim = Simulator(world, ["production"])
    sim.set_complete(101, False)
    foreign = sim.command(2, "train", building=100, squad=VILLAGER)
    incomplete = sim.command(1, "train", building=101, squad=SPEARMAN)
    unknown = sim.command(1, "train", building=999, squad=VILLAGER)
    sim.step()
    assert [c.refused is not None for c in (foreign, incomplete, unknown)] == [True, True, True]


def test_a_blueprint_without_data_raises_unless_overridden(world: World) -> None:
    sim = Simulator(world, ["production"])
    sim.command(1, "train", building=100, squad="unit_made_up")
    with pytest.raises(MissingAttribute, match="unit_made_up"):
        sim.step()
    world.blueprints.override('squad', "unit_made_up", produced_by=["town-center"], age=1, hitpoints=7,
                              costs={'food': 1, 'popcap': 1, 'time': 0.125})
    sim.command(1, "train", building=100, squad="unit_made_up")
    sim.step()
    squad = world.squads[world.player_squads(1)[0]]
    assert world.entities[squad.entities[0]].max_health == 7


def test_the_squad_waits_while_the_player_lacks_population(world: World) -> None:
    world.blueprints.override('squad', VILLAGER, costs={'time': 0.25})
    sim = Simulator(world, ["accounting", "production"])
    sim.set_population(1, population=10)
    sim.command(1, "train", building=100, squad=VILLAGER)
    assert sim.step(5) == []
    assert world.entities[100].queue[0].remaining == pytest.approx(0.25)
    sim.set_population(1, cap=11)
    assert [e.name for e in sim.step(2)] == ["GE_BuildItemStart", "GE_BuildItemComplete"]
    assert world.players[1].population == 11
    squad = world.squads[world.player_squads(1)[0]]
    assert squad.population == 1
    sim.destroy_squad(squad.id)
    sim.step()
    assert world.players[1].population == 10


def test_cancel_removes_the_item_and_refunds_it(world: World) -> None:
    sim = Simulator(world, ["accounting", "production"])
    sim.command(1, "train", building=100, squad=VILLAGER)
    sim.command(1, "train", building=100, squad=VILLAGER)
    sim.step()
    assert world.players[1].resources['food'] == 20
    sim.command(1, "cancel", building=100, index=1)
    sim.step()
    assert world.players[1].resources['food'] == 70
    assert len(world.entities[100].queue) == 1
    bad = sim.command(1, "cancel", building=100, index=3)
    sim.step()
    assert "no queue item 3" in bad.refused


def test_production_alone_charges_nothing(world: World) -> None:
    sim = Simulator(world, ["production"])
    sim.set_resources(1, {})
    command = sim.command(1, "train", building=100, squad=VILLAGER)
    sim.step()
    assert command.refused is None
    assert world.players[1].resources == {}


def test_a_spawned_squad_walks_to_the_rally_point_when_the_building_has_one(world: World) -> None:
    world.blueprints.override('squad', VILLAGER, costs={'time': 0.125}, movement={'speed': 8})
    sim = Simulator(world, ["production", "movement"])
    command = sim.command(1, "rally", building=100, target=(15.5, 0, 20))
    sim.command(1, "train", building=100, squad=VILLAGER)
    sim.command(1, "train", building=100, squad=VILLAGER)
    sim.step(2)
    assert command.refused is None and world.entities[100].rally == (15.5, 0, 20)
    first, second = [world.squads[s] for s in world.player_squads(1)]
    assert first.pos == (15.5, 0, 11) and first.destination == (15.5, 0, 20)  # spawned on tick 1, walked on tick 2
    assert second.pos == (15.5, 0, 10) and second.destination == (15.5, 0, 20)
    sim.step(10)
    assert first.pos == (15.5, 0, 20) and first.destination is None
    foreign = sim.command(1, "rally", building=999, target=(0, 0, 0))
    sim.step()
    assert "no building 999" in foreign.refused


def test_a_mod_rally_order_sets_the_rally_point_of_own_buildings(world: World) -> None:
    world.add_player(id=2)
    world.add_entity(id=300, owner=2, bp=TC, pos=(50, 0, 50), health=2500)
    group = world.add_group('egroup', "g", [100, 300])
    sim = Simulator(world, ["production"])
    [entry] = sim.mod_command("LocalCommand_EntityPos", (('player', 1), ('egroup', group.id), "CMD_RallyPoint", (1, 0, 2)))
    assert entry.args == {'building': 100, 'target': (1, 0, 2)}
    assert sim.mod_command("LocalCommand_EntityPos", (('player', 1), ('egroup', group.id), "CMD_Move", (1, 0, 2))) == []
    sim.step()
    assert world.entities[100].rally == (1, 0, 2) and world.entities[300].rally is None


def test_cancelling_a_squad_names_it_and_its_player(world: World) -> None:
    sim = Simulator(world, ["production"])
    sim.command(1, "train", building=100, squad=VILLAGER)
    sim.command(1, "cancel", building=100)
    assert sim.step() == [Event(1, "GE_BuildItemCancelled", {'pbg': ('blueprint', 'squad', VILLAGER), 'player': ('player', 1)})]
