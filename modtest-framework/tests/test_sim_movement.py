"""Movement over several ticks: straight line at the data's speed, arrival, refusals."""

import pytest

from modtest import World
from modtest.sim import MissingAttribute, Simulator

VILLAGER = "unit_villager_1_abb"  # movement.speed 1.125
KNIGHT = "unit_knight_3_eng"  # movement.speed 1.625


@pytest.fixture
def world() -> World:
    world = World()
    world.add_player(id=1)
    world.add_player(id=2)
    world.add_squad(id=5, owner=1, bp=VILLAGER, pos=(0, 0, 0), count=2)
    world.add_squad(id=6, owner=2, bp=KNIGHT, pos=(50, 0, 50))
    return world


def test_a_squad_walks_straight_to_the_target_and_arrives_exactly_on_it(world: World) -> None:
    sim = Simulator(world, ["movement"])
    command = sim.command(1, "move", squad=5, target=(10, 0, 0))
    sim.step(8)  # 1 s at 1.125 units/s
    assert command.refused is None
    assert world.squads[5].pos == pytest.approx((1.125, 0, 0))
    assert [world.entities[e].pos for e in world.squads[5].entities] == [pytest.approx((1.125, 0, 0))] * 2
    sim.step(71 - 8)  # 71 steps cover 9.98 units
    assert world.squads[5].destination == (10, 0, 0)
    sim.step()
    assert world.squads[5].pos == (10, 0, 0) and world.squads[5].destination is None
    assert sim.events == []
    sim.step(5)
    assert world.squads[5].pos == (10, 0, 0)


def test_the_speed_comes_from_the_data_and_an_override_changes_it(world: World) -> None:
    sim = Simulator(world, ["movement"])
    sim.command(2, "move", squad=6, target=(50, 0, 0))
    sim.step(8)
    assert world.squads[6].pos == pytest.approx((50, 0, 48.375))
    world.blueprints.override('squad', KNIGHT, movement={'speed': 8})
    sim.step(8)
    assert world.squads[6].pos == pytest.approx((50, 0, 40.375))


def test_a_squad_moves_in_three_dimensions_and_the_last_order_wins(world: World) -> None:
    world.blueprints.override('squad', VILLAGER, movement={'speed': 8})  # one unit per tick
    sim = Simulator(world, ["movement"])
    sim.command(1, "move", squad=5, target=(3, 4, 0))
    sim.step(1)
    assert world.squads[5].pos == pytest.approx((0.6, 0.8, 0))
    sim.command(1, "move", squad=5, target=(0.6, 0.8, 2))
    sim.step(2)
    assert world.squads[5].pos == pytest.approx((0.6, 0.8, 2)) and world.squads[5].destination is None


def test_foreign_and_unknown_squads_are_refused(world: World) -> None:
    sim = Simulator(world, ["movement"])
    foreign = sim.command(1, "move", squad=6, target=(0, 0, 0))
    unknown = sim.command(1, "move", squad=99, target=(0, 0, 0))
    sim.step()
    assert "belongs to player 2" in foreign.refused
    assert "no squad 99" in unknown.refused
    assert world.squads[6].pos == (50, 0, 50)


def test_a_squad_without_speed_data_raises_unless_overridden(world: World) -> None:
    world.add_squad(id=7, owner=1, bp="unit_made_up", pos=(0, 0, 0))
    sim = Simulator(world, ["movement"])
    sim.command(1, "move", squad=7, target=(1, 0, 0))
    with pytest.raises(MissingAttribute, match="movement.speed"):
        sim.step()
    world.blueprints.override('squad', "unit_made_up", movement={'speed': 8})
    sim.step()
    assert world.squads[7].pos == (1, 0, 0)


def test_a_mod_move_order_becomes_one_move_per_own_squad_in_the_group(world: World) -> None:
    world.add_squad(id=8, owner=1, bp=VILLAGER, pos=(0, 0, 0))
    group = world.add_group('sgroup', "sg", [5, 6, 8])
    sim = Simulator(world, ["movement"])
    entries = sim.mod_command("LocalCommand_SquadMovePos", (('player', 1), ('sgroup', group.id), (0, 0, 10), False, False, False, 0))
    assert [(c.player, c.name, c.args) for c in entries] == [
        (1, "move", {'squad': 5, 'target': (0, 0, 10)}),
        (1, "move", {'squad': 8, 'target': (0, 0, 10)}),
    ]
    sim.step(8)
    assert world.squads[5].pos == pytest.approx((0, 0, 1.125)) and world.squads[8].pos == world.squads[5].pos
    assert world.squads[6].pos == (50, 0, 50)
    assert sim.mod_command("LocalCommand_SquadMovePos", (('player', 1), ('sgroup', 99), (0, 0, 10))) == []


def test_a_queued_move_is_walked_after_the_one_before_it_and_a_plain_one_replaces_both(world: World) -> None:
    group = world.add_group('sgroup', "sg", [5])
    sim = Simulator(world, ["movement"])

    def order(target: tuple, queued: bool) -> None:
        sim.mod_command("LocalCommand_SquadMovePos", (('player', 1), ('sgroup', group.id), target, queued, False, False, 0))

    order((0, 0, 1), True)  # nothing to wait for
    order((1, 0, 1), True)
    sim.step(40)
    assert world.squads[5].pos == (1, 0, 1) and world.squads[5].destination is None
    order((0, 0, 1), False)
    order((5, 0, 5), True)
    order((1, 0, 2), False)
    sim.step(40)
    assert world.squads[5].pos == (1, 0, 2)
