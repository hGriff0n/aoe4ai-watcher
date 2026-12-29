"""Research over several ticks: queue, GE_UpgradeStart, completion events, effects, cancel."""

import pytest

from modtest import World
from modtest.sim import Event, Simulator

TC = "building_town_center_eng"  # town-center
VILLAGER = "unit_villager_1_abb"  # base_id villager
TEXTILES = "upgrade_villager_health"  # town-center, age 2, 50 food 100 gold, 20 s, +50 villager HP
WHEELBARROW = "upgrade_unit_town_center_wheelbarrow_1"  # mill, age 1


@pytest.fixture
def world() -> World:
    world = World()
    world.add_player(id=1, age=2, resources={'food': 100, 'wood': 0, 'gold': 150, 'stone': 0})
    world.add_entity(id=100, owner=1, bp=TC, pos=(10, 0, 10), health=2500)
    world.add_squad(id=5, owner=1, bp=VILLAGER, health=50)
    return world


def test_an_upgrade_starts_completes_and_is_owned(world: World) -> None:
    sim = Simulator(world, ["accounting", "research"])
    command = sim.command(1, "research", building=100, upgrade=TEXTILES)
    first = sim.step()
    assert command.refused is None
    assert world.players[1].resources == {'food': 50, 'wood': 0, 'gold': 50, 'stone': 0}
    assert first == [Event(1, "GE_UpgradeStart", {'executer': ('entity', 100), 'upgrade': ('blueprint', 'upgrade', TEXTILES)})]
    assert sim.step(158) == []
    last = sim.step()
    assert [e.name for e in last] == ["GE_UpgradeComplete", "GE_UpgradeCancelled"]
    assert last[0].payload == {'executer': ('entity', 100), 'upgrade': ('blueprint', 'upgrade', TEXTILES)}
    assert last[1].payload == {'executer': ('player', 1), 'upgrade': ('blueprint', 'upgrade', TEXTILES)}
    assert world.players[1].upgrades == [TEXTILES]
    assert world.entities[100].queue == []


def test_hitpoints_effects_apply_to_live_squads_and_to_new_ones(world: World) -> None:
    world.blueprints.override('upgrade', TEXTILES, costs={'time': 0.125})
    world.blueprints.override('squad', VILLAGER, costs={'time': 0.125})
    member = world.entities[world.squads[5].entities[0]]
    sim = Simulator(world, ["production", "research"])
    sim.set_health(member.id, 0.6)  # 30 of 50
    sim.command(1, "research", building=100, upgrade=TEXTILES)
    sim.step()
    assert (member.health, member.max_health) == (80, 100)
    sim.command(1, "train", building=100, squad=VILLAGER)
    sim.step()
    new = world.squads[world.player_squads(1)[-1]]
    assert world.entities[new.entities[0]].max_health == 100


def test_effects_can_select_by_class(world: World) -> None:
    world.blueprints.override('upgrade', "upgrade_tougher", produced_by=["town-center"], age=1, costs={'time': 0.125},
                              effects=[{'property': "hitpoints", 'select': {'class': [["worker"]]}, 'effect': "multiply", 'value': 2}])
    sim = Simulator(world, ["research"])
    sim.command(1, "research", building=100, upgrade="upgrade_tougher")
    sim.step()
    assert world.entities[world.squads[5].entities[0]].max_health == 100  # the villager's classes hold "worker"


def test_declared_upgrades_apply_their_effects_too(world: World) -> None:
    world.blueprints.override('squad', VILLAGER, costs={'time': 0.125})
    sim = Simulator(world, ["production"])
    sim.grant_upgrade(1, TEXTILES)
    sim.command(1, "train", building=100, squad=VILLAGER)
    sim.step()
    new = world.squads[world.player_squads(1)[-1]]
    assert world.entities[new.entities[0]].health == 100


def test_cancel_refunds_and_fires_only_the_cancelled_event(world: World) -> None:
    sim = Simulator(world, ["accounting", "research"])
    sim.command(1, "research", building=100, upgrade=TEXTILES)
    sim.step(3)
    sim.command(1, "cancel", building=100, index=0)
    events = sim.step()
    assert [e.name for e in events] == ["GE_UpgradeCancelled"]
    assert world.players[1].resources == {'food': 100, 'wood': 0, 'gold': 150, 'stone': 0}
    assert world.players[1].upgrades == []


def test_refusals_wrong_building_age_owned_and_duplicate(world: World) -> None:
    sim = Simulator(world, ["research"])
    sim.set_age(1, 1)
    wrong_building = sim.command(1, "research", building=100, upgrade=WHEELBARROW)
    wrong_age = sim.command(1, "research", building=100, upgrade=TEXTILES)
    sim.step()
    assert "can't produce" in wrong_building.refused
    assert "needs age 2" in wrong_age.refused
    sim.set_age(1, 2)
    first = sim.command(1, "research", building=100, upgrade=TEXTILES)
    duplicate = sim.command(1, "research", building=100, upgrade=TEXTILES)
    sim.step()
    assert first.refused is None
    assert "already researching" in duplicate.refused
    sim.grant_upgrade(1, TEXTILES)
    owned = sim.command(1, "research", building=100, upgrade=TEXTILES)
    sim.step()
    assert "already owns" in owned.refused


def test_an_upgrade_starts_when_queued_behind_another_item(world: World) -> None:
    sim = Simulator(world, ["production", "research"])
    sim.command(1, "train", building=100, squad=VILLAGER)
    sim.command(1, "research", building=100, upgrade=TEXTILES)
    assert [e.name for e in sim.step(2)] == ["GE_UpgradeStart", "GE_BuildItemStart"]


def test_an_upgrade_in_the_queue_blocks_the_squad_behind_it(world: World) -> None:
    world.blueprints.override('upgrade', TEXTILES, costs={'time': 0.25})
    world.blueprints.override('squad', VILLAGER, costs={'time': 0.125})
    sim = Simulator(world, ["production", "research"])
    sim.command(1, "research", building=100, upgrade=TEXTILES)
    sim.command(1, "train", building=100, squad=VILLAGER)
    names = [(e.tick, e.name) for e in sim.step(3)]
    assert names == [(1, "GE_UpgradeStart"), (2, "GE_UpgradeComplete"), (2, "GE_UpgradeCancelled"),
                     (3, "GE_BuildItemStart"), (3, "GE_BuildItemComplete")]
