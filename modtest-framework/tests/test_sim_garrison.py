"""Going inside and coming out, as game_0096 to game_0098 showed it."""

from typing import Any, List

import pytest

from modtest import World
from modtest.sim import Simulator
from modtest.sim.garrison import BACK

VILLAGER, RAM, HOUSE = 5, 6, 100
RALLY, FIRST, SECOND = (30, 0, 0), (-10, 0, 0), (0, 0, 20)


@pytest.fixture
def world() -> World:
    world = World()
    world.add_player(id=1)
    world.blueprints.override('squad', "unit_villager_1_eng", movement={'speed': 8})
    world.add_squad(id=VILLAGER, owner=1, bp="unit_villager_1_eng", pos=(10, 0, 0))
    world.add_squad(id=RAM, owner=1, bp="unit_ram_3_eng", pos=(0, 0, 0))
    world.add_entity(id=HOUSE, owner=1, bp="building_defense_outpost_eng", pos=(0, 0, 0))
    return world


def inside(world: World, holder: int, *behind: tuple) -> Simulator:
    sim = Simulator(world, ["garrison"])
    sim.command(1, "garrison", squad=VILLAGER, holder=holder)
    sim.step(2)  # or the garrison is skipped
    for spot in behind:
        sim.command(1, "move", squad=VILLAGER, target=spot, queued=True)
    sim.step(40)
    assert world.held_by(holder) == [VILLAGER]
    return sim


@pytest.mark.parametrize('command, ends_at', [
    (("ungarrison", {'holder': HOUSE}), RALLY), (("return_to_work", {'squad': VILLAGER}), (10, 0, 0))])
def test_orders_queued_behind_going_in_are_never_done(world: World, command: Any, ends_at: tuple) -> None:
    world.entities[HOUSE].rally = RALLY
    sim = inside(world, HOUSE, FIRST, SECOND)
    sim.command(1, command[0], **command[1])
    sim.step(60)
    assert world.held_by(HOUSE) == [] and world.squads[VILLAGER].pos == ends_at


@pytest.mark.parametrize('behind, ends_at', [([], HOUSE), ([FIRST], FIRST)], ids=["last", "between"])
def test_a_garrison_behind_a_move_is_taken_only_as_the_last_order(world: World, behind: List[tuple], ends_at: Any) -> None:
    sim = Simulator(world, ["garrison"])
    sim.command(1, "move", squad=VILLAGER, target=SECOND)
    sim.command(1, "garrison", squad=VILLAGER, holder=HOUSE, queued=True)
    for spot in behind:
        sim.command(1, "move", squad=VILLAGER, target=spot, queued=True)
    sim.step(100)
    assert world.held_by(HOUSE) == ([VILLAGER] if ends_at == HOUSE else [])
    assert ends_at == HOUSE or world.squads[VILLAGER].pos == ends_at


@pytest.mark.parametrize('wait', [0, 1, 2])
def test_an_order_right_behind_a_first_garrison_skips_it(world: World, wait: int) -> None:
    sim = Simulator(world, ["garrison"])
    sim.command(1, "garrison", squad=VILLAGER, holder=HOUSE)
    sim.step(wait)
    sim.command(1, "move", squad=VILLAGER, target=FIRST, queued=True)
    sim.step(60)
    assert world.held_by(HOUSE) == ([VILLAGER] if wait == 2 else [])
    assert wait == 2 or world.squads[VILLAGER].pos == FIRST


def test_a_move_onto_a_building_doesnt_go_in(world: World) -> None:
    sim = Simulator(world, ["garrison"])
    sim.command(1, "move", squad=VILLAGER, target=(0, 0, 0))
    sim.step(60)
    assert world.held_by(HOUSE) == []


@pytest.mark.parametrize('behind', [[], [FIRST]])
def test_a_full_building_turns_them_away(world: World, behind: List[tuple]) -> None:
    world.entities[HOUSE].room = 0
    world.squads[VILLAGER].pos = (20, 0, 0)
    sim = Simulator(world, ["garrison"])
    sim.command(1, "garrison", squad=VILLAGER, holder=HOUSE)
    sim.step(2)
    for spot in behind:
        sim.command(1, "move", squad=VILLAGER, target=spot, queued=True)
    sim.step(60)
    villager = world.squads[VILLAGER]
    assert world.held_by(HOUSE) == [] and villager.destination is None and villager.entering is None
    assert villager.pos == FIRST or not behind


@pytest.mark.parametrize('wait, goes_back', [(4, False), (BACK, True)])
def test_the_way_back_starts_late_and_an_order_before_it_replaces_it(world: World, wait: int, goes_back: bool) -> None:
    sim = inside(world, HOUSE)
    sim.command(1, "return_to_work", squad=VILLAGER)
    sim.step(wait)
    villager = world.squads[VILLAGER]
    assert (villager.destination is not None, 'COMMITTED_ABILITY' in villager.targets) == (goes_back, not goes_back)
    sim.command(1, "move", squad=VILLAGER, target=FIRST, queued=True)
    sim.step()
    assert villager.destination == ((10, 0, 0) if goes_back else FIRST)
    sim.step(60)
    assert villager.pos == FIRST and not villager.targets


@pytest.mark.parametrize('queued', [False, True])
def test_an_order_on_the_first_tick_outside_is_lost_and_one_on_the_next_isnt(world: World, queued: bool) -> None:
    world.entities[HOUSE].rally = RALLY
    sim = inside(world, HOUSE)
    sim.command(1, "ungarrison", holder=HOUSE)
    sim.step()
    assert world.held_by(HOUSE) == []
    sim.command(1, "move", squad=VILLAGER, target=FIRST)
    sim.step(60)
    assert world.squads[VILLAGER].pos == RALLY
    sim = inside(world, HOUSE)
    sim.command(1, "ungarrison", holder=HOUSE)
    sim.step(2)
    sim.command(1, "move", squad=VILLAGER, target=FIRST, queued=queued)
    sim.step(20)  # too few to go by the rally
    assert world.squads[VILLAGER].pos == FIRST


@pytest.mark.parametrize('holder', [RAM, HOUSE])
def test_units_survive_what_held_them(world: World, holder: int) -> None:
    sim = inside(world, holder)
    (world.destroy_squad if holder == RAM else world.destroy_entity)(holder)
    sim.step(5)
    squad = world.squads[VILLAGER]
    assert (squad.hold_entity, squad.hold_squad, squad.pos) == (None, None, (0, 0, 0))
    names: List[str] = [e.name for e in sim.events]
    assert names == []  # nothing tells of it
