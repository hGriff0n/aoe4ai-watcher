"""The Simulator with no mechanics, the Input stream, and blueprint attributes and overrides."""

import copy

import pytest

from modtest import World
from modtest.sim import MissingAttribute, Simulator, SimError, attribute, ops


def snapshot(world: World) -> dict:
    return copy.deepcopy({
        'players': world.players, 'squads': world.squads, 'entities': world.entities, 'groups': world.groups,
    })


def test_a_simulator_with_no_mechanics_changes_nothing_but_time() -> None:
    world = World()
    world.add_player(id=1, resources={'food': 100}, population=3)
    world.add_entity(id=100, owner=1, bp="building_town_center_eng")
    world.add_squad(id=5, owner=1, bp="unit_villager_1_eng")
    before = snapshot(world)
    sim = Simulator(world)
    events = sim.step(10)
    assert snapshot(world) == before
    assert events == [] and sim.events == []
    assert sim.tick == 10
    assert world.game_time == pytest.approx(1.25)


def test_a_command_is_stamped_with_the_next_tick_and_needs_a_mechanic() -> None:
    world = World()
    world.add_player(id=1)
    sim = Simulator(world)
    sim.step(2)
    command = sim.command(1, "train", building=100, squad="unit_villager_1_eng")
    assert command.tick == 3
    assert sim.pending == [command] and sim.applied == []
    with pytest.raises(SimError, match="train"):
        sim.step()


def test_unknown_mechanic_names_are_refused() -> None:
    with pytest.raises(SimError, match="teleportation"):
        Simulator(World(), mechanics=["teleportation"])


def test_blueprint_attributes_come_from_the_data_file() -> None:
    world = World()
    assert attribute(world, 'squad', "unit_villager_1_abb", 'costs', 'time') == 20
    assert attribute(world, 'squad', "unit_villager_1_abb", 'produced_by') == ["capital-town-center", "town-center"]
    assert attribute(world, 'entity', "building_town_center_eng", 'base_id') == "town-center"
    assert attribute(world, 'upgrade', "upgrade_villager_health", 'effects') == [
        {'effect': "change", 'property': "hitpoints", 'select': {'id': ["villager"]}, 'value': 50}
    ]


def test_a_blueprint_without_a_record_raises_naming_it() -> None:
    world = World()
    with pytest.raises(MissingAttribute, match="'unit_villager_1_abb_free_abb' has no attribute 'costs.time'"):
        attribute(world, 'squad', "unit_villager_1_abb_free_abb", 'costs', 'time')
    with pytest.raises(MissingAttribute, match="made_up"):
        attribute(world, 'squad', "unit_made_up", 'hitpoints')


def test_overrides_merge_into_the_record_of_this_world_only() -> None:
    world = World()
    world.blueprints.override('squad', "unit_villager_1_abb", costs={'time': 0.25}, hitpoints=1)
    assert attribute(world, 'squad', "unit_villager_1_abb", 'costs', 'time') == 0.25
    assert attribute(world, 'squad', "unit_villager_1_abb", 'costs', 'food') == 50
    assert attribute(world, 'squad', "unit_villager_1_abb", 'hitpoints') == 1
    assert attribute(World(), 'squad', "unit_villager_1_abb", 'costs', 'time') == 20
    world.blueprints.override('squad', "unit_made_up", costs={'food': 1, 'time': 2})
    assert attribute(world, 'squad', "unit_made_up", 'costs') == {'food': 1, 'time': 2}


def test_a_tick_delivers_its_events_to_subscribers_then_runs_after_tick_hooks() -> None:
    world = World()
    world.add_player(id=1, resources={'food': 100})
    world.add_entity(id=100, owner=1, bp="building_town_center_eng")
    world.blueprints.override('squad', "unit_villager_1_abb", costs={'time': 0.125})
    sim = Simulator(world, ["production"])
    order = []
    sim.subscribe(lambda e: order.append((e.tick, e.name, len(world.squads))))
    sim.after_tick.append(lambda: order.append((sim.tick, "after", world.game_time)))
    sim.command(1, "train", building=100, squad="unit_villager_1_abb")
    sim.step()
    assert order == [(1, "GE_BuildItemComplete", 1), (1, "after", 0.125)]
    sim.fire("GE_Ping", {'sender': 1})
    assert order[-1] == (1, "GE_Ping", 1)
    assert [e.name for e in sim.events] == ["GE_BuildItemComplete", "GE_Ping"]


def test_primitives_place_and_destroy_through_the_world() -> None:
    world = World()
    world.add_player(id=1)
    squad = world.add_squad(id=7, owner=1, bp="unit_villager_1_abb", count=2)
    building = world.add_entity(id=100, owner=1, bp="building_town_center_eng")
    sim = Simulator(world)
    ops.set_pos(sim, (5.0, 0.0, 6.0), squad=7)
    ops.set_pos(sim, (9.0, 0.0, 9.0), entity=100)
    assert squad.pos == (5.0, 0.0, 6.0)
    assert [world.entities[m].pos for m in squad.entities] == [(5.0, 0.0, 6.0)] * 2
    assert building.pos == (9.0, 0.0, 9.0)
    members = list(squad.entities)
    ops.destroy_squad(sim, 7)
    ops.destroy_entity(sim, 100)
    assert 7 in world.destroyed_squads and not set(members) & set(world.entities)
    assert 100 in world.destroyed_entities


def test_health_and_visibility_primitives_and_argument_checks() -> None:
    world = World()
    world.add_player(id=1)
    squad = world.add_squad(id=7, owner=1, bp="unit_villager_1_abb", health=50, count=2)
    tc = world.add_entity(id=100, owner=1, bp="building_town_center_eng", health=2500)
    sim = Simulator(world)
    ops.set_health(sim, 0.5, squad=7)
    assert [world.entities[e].health for e in squad.entities] == [25, 25]
    ops.set_health(sim, 0.1, entity=100)
    assert tc.health == 250
    ops.set_visible(sim, player=2, visible=False, squad=7)
    assert not world.is_visible('entity', squad.entities[0], 2)
    with pytest.raises(SimError, match="exactly one"):
        ops.set_pos(sim, (1, 0, 1))
    with pytest.raises(SimError, match="exactly one"):
        ops.set_health(sim, 1.0, squad=7, entity=100)
    with pytest.raises(SimError, match="no squad 99"):
        ops.set_pos(sim, (1, 0, 1), squad=99)
    with pytest.raises(SimError, match="no entity 99"):
        ops.set_health(sim, 1.0, entity=99)


def test_player_and_entity_primitives() -> None:
    world = World()
    player = world.add_player(id=1, resources={'food': 50, 'gold': 5})
    node = world.add_entity(id=200, owner=None, bp="resource_gold_deposit", resources={'gold': 900})
    sim = Simulator(world, ["accounting"])
    ops.set_resources(sim, 1, {'food': 10, 'wood': 20})
    assert player.resources == {'food': 10, 'wood': 20}
    ops.set_population(sim, 1, population=4, cap=50)
    assert (player.population, player.max_population) == (4, 50)
    ops.set_age(sim, 1, 3)
    ops.grant_upgrade(sim, 1, "upgrade_villager_health")
    ops.grant_upgrade(sim, 1, "upgrade_villager_health")
    assert player.age == 3 and player.upgrades == ["upgrade_villager_health"]
    ops.defeat_player(sim, 1)
    assert player.alive is False
    house = ops.create_entity(sim, 1, "building_house_control_abb", (5, 0, 5), spawned=False, complete=False)
    assert (house.owner, house.spawned, house.complete) == (1, False, False)
    ops.set_spawned(sim, house.id, True)
    ops.set_complete(sim, house.id, True)
    assert house.spawned and house.complete
    ops.set_entity_resource(sim, 200, 'gold', 100)
    assert node.resources == {'gold': 100}
    assert sim.events == []
    with pytest.raises(SimError, match="no player 9"):
        ops.set_age(sim, 9, 2)


def test_replay_queues_recorded_entries_at_their_own_ticks() -> None:
    def build() -> World:
        world = World()
        world.add_player(id=1, resources={'food': 200})
        world.add_entity(id=100, owner=1, bp="building_town_center_eng")
        world.blueprints.override('squad', "unit_villager_1_abb", costs={'time': 0.25})
        return world

    first = Simulator(build(), ["accounting", "production"])
    first.step(2)
    first.command(1, "train", building=100, squad="unit_villager_1_abb")
    first.step(5)
    again = Simulator(build(), ["accounting", "production"])
    copies = again.replay(first.applied)
    assert [c.tick for c in copies] == [3] and copies[0] is not first.applied[0]
    again.step(7)
    assert again.events == first.events
    assert again.world.players[1].resources == first.world.players[1].resources
