"""Construction over several ticks: placement checks, builders, progress and health, cancel."""

import pytest

from modtest import World
from modtest.sim import Event, Simulator

TC = "building_town_center_eng"
HOUSE = "building_house_control_abb"  # built by villager, 50 wood, age 1
BARRACKS = "building_unit_infantry_control_abb"  # 150 wood, 30 s, 1500 HP, age 1
LANDMARK = "building_landmark_age1_westminster_abbey_eng"  # age 1, 400 food 200 gold, 190 s
VILLAGER = "unit_villager_1_abb"  # base_id villager
KNIGHT = "unit_knight_3_eng"


@pytest.fixture
def world() -> World:
    world = World(width=100, length=100)
    world.add_player(id=1, resources={'food': 1000, 'wood': 400, 'gold': 100, 'stone': 0})
    world.add_player(id=2)
    world.add_entity(id=100, owner=1, bp=TC, pos=(0, 0, 0), health=2500)
    world.add_squad(id=5, owner=1, bp=VILLAGER, pos=(20, 0, 20))
    world.add_squad(id=6, owner=1, bp=VILLAGER, pos=(20, 0, 20))
    world.add_squad(id=7, owner=1, bp=KNIGHT, pos=(20, 0, 20))
    world.blueprints.override('entity', BARRACKS, costs={'time': 1})  # 8 ticks
    return world


def events(sim: Simulator) -> list:
    return [(e.tick, e.name) for e in sim.events]


def test_a_builder_on_site_raises_the_building_from_ten_percent_to_complete(world: World) -> None:
    sim = Simulator(world, ["accounting", "construction"])
    command = sim.command(1, "build", blueprint=BARRACKS, pos=(20, 0, 20), builders=[5])
    sim.step()
    assert command.refused is None
    site = world.entities[max(world.entities)]
    assert world.players[1].resources['wood'] == 250
    assert (site.bp, site.owner, site.pos, site.complete, site.max_health) == (BARRACKS, 1, (20, 0, 20), False, 1500)
    assert site.cost == {'wood': 150}
    assert site.progress == pytest.approx(1 / 8)
    assert site.health == pytest.approx(150 + 1350 / 8)
    assert world.squads[5].building == site.id
    assert events(sim) == [(1, "GE_ConstructionStart"), (1, "GE_ConstructionWorkerStart")]
    sim.step(6)
    assert not site.complete and site.progress == pytest.approx(7 / 8)
    sim.step()
    assert site.complete and site.health == 1500 and site.progress == 1
    assert world.squads[5].building is None
    assert sim.events[-1] == Event(8, "GE_ConstructionComplete", {
        'entity': ('entity', site.id), 'pbg': ('blueprint', 'entity', BARRACKS), 'player': ('player', 1)})
    assert sim.step(3) == []


def test_two_builders_build_twice_as_fast_and_builders_walk_there_first(world: World) -> None:
    world.blueprints.override('squad', VILLAGER, movement={'speed': 8})  # one unit per tick
    sim = Simulator(world, ["construction"])  # movement comes with it
    sim.set_pos(6, (20, 0, 10))
    assert sim.enabled("movement")
    sim.command(1, "build", blueprint=BARRACKS, pos=(20, 0, 20), builders=[5, 6])
    sim.step(5)
    site = world.entities[max(world.entities)]
    assert site.progress == pytest.approx(5 / 8)  # squad 5 alone so far
    assert world.squads[6].destination == (20, 0, 20) and world.squads[6].pos == (20, 0, 15)
    sim.step(2)  # squad 6 is in reach (3 units) from tick 7 on: 1 + 2 steps of 1/8
    assert site.progress == pytest.approx(5 / 8 + 1 / 8 + 2 / 8)
    assert site.complete and sim.events[-1].tick == 7


def test_a_site_with_nobody_on_it_waits_and_a_complete_building_has_nothing_to_cancel(world: World) -> None:
    sim = Simulator(world, ["accounting", "construction"])
    sim.command(1, "build", blueprint=BARRACKS, pos=(40, 0, 40), builders=[])
    sim.step(20)
    site = world.entities[max(world.entities)]
    assert site.progress == 0 and site.health == 150 and not site.complete
    assert events(sim) == [(1, "GE_ConstructionStart")]
    done = sim.command(1, "cancel_construction", building=100)
    sim.step()
    assert "is complete" in done.refused


def test_placement_rules_refuse_and_charge_nothing(world: World) -> None:
    sim = Simulator(world, ["accounting", "construction"])
    off_map = sim.command(1, "build", blueprint=HOUSE, pos=(49, 0, 0), builders=[5])
    on_the_tc = sim.command(1, "build", blueprint=HOUSE, pos=(3, 0, 3), builders=[5])
    too_early = sim.command(1, "build", blueprint="building_landmark_age2_white_tower_eng", pos=(30, 0, -30), builders=[5])
    knight = sim.command(1, "build", blueprint=HOUSE, pos=(-30, 0, -30), builders=[7])
    foreign = sim.command(2, "build", blueprint=HOUSE, pos=(-30, 0, 30), builders=[5])
    poor = sim.command(1, "build", blueprint=LANDMARK, pos=(30, 0, 30), builders=[5])
    sim.step()
    assert "off the 100x100 map" in off_map.refused
    assert "overlaps entity 100" in on_the_tc.refused
    assert "needs age 2" in too_early.refused
    assert "can't build" in knight.refused
    assert "belongs to player 1" in foreign.refused
    assert "lacks" in poor.refused
    assert len(world.entities) == 4 and world.players[1].resources['wood'] == 400
    assert sim.events == []
    sim.set_resource(1, 'gold', 200)
    ok = sim.command(1, "build", blueprint=LANDMARK, pos=(30, 0, 30), builders=[5])
    sim.step()
    assert ok.refused is None


def test_footprints_come_from_an_override_or_the_default(world: World) -> None:
    world.blueprints.override('entity', TC, footprint=10)
    sim = Simulator(world, ["construction"])
    close = sim.command(1, "build", blueprint=HOUSE, pos=(6, 0, 0), builders=[])
    clear = sim.command(1, "build", blueprint=HOUSE, pos=(7, 0, 0), builders=[])
    sim.step()
    assert "overlaps" in close.refused and clear.refused is None
    beside = sim.command(1, "build", blueprint=HOUSE, pos=(11, 0, 0), builders=[])
    sim.step()
    assert clear.refused is None and beside.refused is None  # 4-unit footprints touch at 4 apart


def test_cancel_refunds_removes_the_site_and_frees_the_builders(world: World) -> None:
    sim = Simulator(world, ["accounting", "construction"])
    sim.command(1, "build", blueprint=BARRACKS, pos=(20, 0, 20), builders=[5])
    sim.step(3)
    site = max(world.entities)
    sim.command(1, "cancel_construction", building=site)
    sim.step()
    assert site not in world.entities and site in world.destroyed_entities
    assert world.players[1].resources['wood'] == 400
    assert world.squads[5].building is None
    assert sim.events[-1] == Event(4, "GE_ConstructionCancelled", {
        'entity': ('entity', site), 'pbg': ('blueprint', 'entity', BARRACKS), 'player': ('player', 1)})


def test_mod_commands_become_build_and_cancel_entries(world: World) -> None:
    sim = Simulator(world, ["construction"])
    builders = world.add_group('sgroup', "b", [5, 7, 99])
    [entry] = sim.mod_command("LocalCommand_PlayerSquadConstructBuilding",
                              (('player', 1), ('sgroup', builders.id), ('blueprint', HOUSE), (30, 0, 30), (31, 0, 30), False))
    assert (entry.name, entry.args) == ("build", {'blueprint': HOUSE, 'pos': (30, 0, 30), 'builders': [5, 7], 'free': True})
    [planned] = sim.mod_command("LocalCommand_PlayerPlaceAndConstructEntitiesPlanned",
                                (('player', 1), ('blueprint', HOUSE), (-30, 0, 30), (-31, 0, 30), False, True))
    assert planned.args == {'blueprint': HOUSE, 'pos': (-30, 0, 30), 'builders': [], 'free': False}
    assert "can't build" in entry.refused and planned.refused is None
    site = max(world.entities)
    group = world.add_group('egroup', "e", [site, 100])
    assert sim.mod_command("LocalCommand_Entity", (('player', 1), ('egroup', group.id), "CMD_Stop")) == []
    [cancel] = sim.mod_command("LocalCommand_Entity", (('player', 1), ('egroup', group.id), "CMD_CancelConstruction"))
    assert cancel.args == {'building': site}
    assert site not in world.entities


def test_a_mods_own_construct_call_places_at_once_and_for_free(world: World) -> None:
    sim = Simulator(world, ["accounting", "construction"])
    before = dict(world.players[1].resources)
    builders = world.add_group('sgroup', "b", [5])
    sim.mod_command("LocalCommand_PlayerSquadConstructBuilding",
                    (('player', 1), ('sgroup', builders.id), ('blueprint', HOUSE), (30, 0, 30), (31, 0, 30), False))
    site = max(world.entities)
    assert world.entities[site].bp == HOUSE
    group = world.add_group('egroup', "e", [site])
    sim.mod_command("LocalCommand_Entity", (('player', 1), ('egroup', group.id), "CMD_CancelConstruction"))
    assert site not in world.entities and world.players[1].resources == before
