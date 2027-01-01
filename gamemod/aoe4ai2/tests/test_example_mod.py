"""End-to-end tests of gamemod/aoe4ai2 (the recorder) over several ticks: start, change the
World, step, assert on what the mod wrote to scratch. This is the model for mod tests."""

import json
from pathlib import Path

import pytest

from jsonschema import Draft202012Validator

from modtest import Runner, World
from modtest.sim import Simulator
from modtest.world import QueueItem

MOD_ROOT = Path(__file__).resolve().parents[1] / "assets" / "scar"
GAME = "aoe4ai/game_0001/"


@pytest.fixture
def world() -> World:
    world = World(width=300, length=400)
    world.sees_ground = lambda player, x, z: False
    world.add_player(id=1, name="Me", race="english", team=1, local=True, start=(10, 0, 10),
                     resources={'food': 200, 'wood': 150, 'gold': 100, 'stone': 0, 'popcap': 20},
                     population=6, max_population=200, age=1)
    world.add_player(id=2, name="Bot", race="french", team=2)
    world.add_entity(id=100, owner=1, bp="building_town_center_eng", pos=(10, 0, 10), health=2500)
    world.add_entity(id=101, owner=1, bp="building_unit_infantry_control_eng", pos=(0, 0, 40), health=1000)
    world.add_squad(id=5, owner=1, bp="unit_villager_1_eng", pos=(12, 0, 12), health=50)
    world.add_squad(id=7, owner=2, bp="unit_knight_3_eng", pos=(60, 0, 60), health=180)
    world.add_entity(id=300, owner=None, bp="resource_gold_deposit", pos=(20, 0, 20), resources={'gold': 900})
    world.add_entity(id=301, owner=None, bp="tree_ponytail", pos=(30, 0, 30), resources={'wood': 100})
    return world


SCHEMA = json.loads((MOD_ROOT.parents[3] / "schemas" / "tick.schema.json").read_text(encoding="utf-8"))


def schema_errors(name: str, text: str) -> list:
    """Where a recorder file breaks tick.schema.json, the contract with the harness's game shim."""
    kind = name.split("_")[0].removesuffix(".json")  # tick_, errors_, lobby.json or terrain.json
    validator = Draft202012Validator({"$ref": f"#/$defs/{kind}", **SCHEMA})
    return [f"{name}: {e.json_path}: {e.message}" for e in validator.iter_errors(json.loads(text))]


def test_the_schema_rejects_misspelled_keys() -> None:
    tick = {"tick": 1, "players": {"1": {"populaton": {}}}, "entities": {"2": {"hp": {"maximum": 1}}}}
    assert len(schema_errors("tick_000001.json", json.dumps(tick))) == 2


@pytest.fixture
def runner(world: World):
    runner = Runner(MOD_ROOT, "winconditions/aoe4ai2.scar", world)
    yield runner
    # every test also checks that what it made the recorder write fits the schema
    files = {path.removeprefix(GAME): text for path, text in runner.scratch.items() if path.startswith(GAME)}
    assert [e for name, text in files.items() for e in schema_errors(name, text)] == []


RING = 256  # recorder.scar's _RING_DEFAULT: tick files kept when the datastore has no ring


def tick(runner: Runner, n: int) -> dict:
    return json.loads(runner.scratch[f"{GAME}tick_{n % RING:03d}.json"])


def test_entry_file_imports_and_registers_its_modules(runner: Runner) -> None:
    runner.start()
    assert runner.modules == ["AoE4AI", "AoE4AIWait", "Mod"]
    civs = runner.env.imported[6:-1]
    assert runner.env.imported[:6] + runner.env.imported[-1:] == [
        "recorder.scar", "commands.scar", "script_helpers.scar", "orders.scar", "terrain.scar", "civs/civ.scar",
        "agent_wait.scar"]
    # every civ plugin file is imported
    assert sorted(civs) == sorted(f"civs/{f.name}" for f in (MOD_ROOT / "civs").glob("*.scar") if f.name != "civ.scar")
    assert runner.env.game_imports == ["cardinal.scar", "scarutil.scar", "gamemodes/standard_mode.scar"]


def entities(runner: Runner, n: int) -> dict:
    return tick(runner, n).get("entities", {})


def test_start_writes_only_the_lobby(runner: Runner) -> None:
    runner.start()
    assert runner.scratch["aoe4ai/last_game.txt"] == "1"
    lobby = json.loads(runner.scratch[f"{GAME}lobby.json"])
    assert lobby == {"local_player": "1", "seats": {"1": "1", "2": "2"}, "seat_numbering": "lobby_slot", "map": {"width": 300, "length": 400}}
    assert f"{GAME}init.json" not in runner.scratch
    assert any(line.startswith("[AOE4AI] recording to scratch:aoe4ai/game_0001/") for line in runner.prints)


def test_first_tick_holds_every_item_and_every_players_economy(runner: Runner) -> None:
    runner.start()
    assert not any(k.startswith(f"{GAME}tick_") for k in runner.scratch)
    runner.step()
    first = tick(runner, 1)
    assert first["tick"] == 1
    assert "gt" not in first
    assert first["entities"]["7"] == {"owner": "2", "blueprint": "unit_knight_3_eng", "position": {"x": 60, "z": 60},
                                      "hp": {"current": 180}, "resource": {"current": 0, "max": 0},
                                      "visible": {"1": True, "2": True}, "order": {"type": "idle"}, "members": {str(runner.world.squads[7].entities[0]): True}}
    assert first["entities"]["300"]["resource"] == {"current": 900, "max": 900}
    assert first["entities"]["301"] == {"blueprint": "tree_ponytail", "position": {"x": 30, "z": 30},
                                        "resource": {"current": 100, "max": 100}, "visible": {"1": True, "2": True}}
    me, bot = first["players"]["1"], first["players"]["2"]
    assert me["resources"] == {"food": 200, "wood": 150, "gold": 100, "stone": 0,
                               "progress_bars": {"total_keep_count": 0}}
    assert me["population"] == {"current": 6, "max": 20}
    assert (me["name"], me["race"], me["team"], me["age"], me["alive"]) == ("Me", "english", 1, 1, True)
    assert (bot["name"], bot["race"], bot["team"], bot["alive"]) == ("Bot", "french", 2, True)
    assert {"age", "population", "resources"} <= bot.keys()


def test_players_are_sent_again_only_when_they_change(runner: Runner) -> None:
    runner.start()
    runner.step()
    runner.sim.set_resource(1, 'food', 250)
    runner.step()
    assert tick(runner, 2)["players"] == {"1": {"resources": {"food": 250}}}


def test_a_hidden_squad_is_still_read(runner: Runner, world: World) -> None:
    runner.start()
    runner.step()
    runner.sim.set_visible(7, player=1, visible=False)
    runner.step()
    assert entities(runner, 2) == {"7": {"visible": {"1": False}}}
    runner.sim.set_pos(7, (61, 0, 61))
    runner.step()
    assert entities(runner, 3) == {"7": {"position": {"x": 61, "z": 61}}}


def test_destroyed_squad_out_of_sight_is_null(runner: Runner, world: World) -> None:
    runner.start()
    runner.step()
    runner.sim.set_visible(7, player=1, visible=False)
    runner.sim.destroy_squad(7)
    runner.step()
    assert entities(runner, 2) == {"7": None}


def test_moved_squad_sends_only_the_axis_that_moved_a_step(runner: Runner, world: World) -> None:
    runner.start()
    runner.step()
    runner.sim.set_pos(7, (60.3, 0, 60))
    runner.step()
    assert "entities" not in tick(runner, 2)
    runner.sim.set_pos(7, (62.34, 0, 60))
    runner.step()
    assert entities(runner, 3) == {"7": {"position": {"x": 62.3}}}


def test_slow_drift_adds_up(runner: Runner, world: World) -> None:
    runner.start()
    runner.step()
    for n, x in enumerate((60.2, 60.4, 60.6), start=2):
        runner.sim.set_pos(7, (x, 0, 60))
        runner.step()
    assert [entities(runner, n) for n in (2, 3, 4)] == [{}, {}, {"7": {"position": {"x": 60.6}}}]


def wild_deer(world: World, id: int = 320, pos=(40, 0, 40)) -> None:
    """A wild deer as the game has it (game_0051): a world-owned gaia_huntable_deer squad whose one
    member entity has the same blueprint."""
    squad = world.add_squad(owner=None, bp="gaia_huntable_deer", pos=pos, health=5, count=0)
    world.add_entity(id=id, owner=None, bp="gaia_huntable_deer", pos=pos, health=5, squad=squad.id,
                     resources={'food': 350})
    squad.entities.append(id)


def test_a_wild_animal_is_read_every_two_seconds(runner: Runner, world: World) -> None:
    wild_deer(world)
    runner.start()
    runner.step()
    assert entities(runner, 1)["320"]["position"] == {"x": 40, "z": 40}
    for n in range(2, 21):
        runner.sim.set_pos(320, (40 + n, 0, 40))
        runner.step()
    # 320 % 16 == 0, so it is read on ticks 16 and 32
    assert [n for n in range(2, 21) if "320" in entities(runner, n)] == [16]
    assert entities(runner, 16)["320"] == {"position": {"x": 56}}
    runner.sim.destroy_entity(320)
    runner.step(12)
    # its presence is read with the rest of it, so its removal is sent on its next read
    assert [n for n in range(21, 33) if "320" in entities(runner, n)] == [32]
    assert entities(runner, 32)["320"] is None


def test_a_killed_animal_is_read_only_once_gathered(runner: Runner, world: World) -> None:
    wild_deer(world)
    runner.start()
    runner.step(15)
    runner.sim.set_health(320, 0)
    runner.sim.set_blueprint(320, "gaia_food_deer_corpse")
    runner.step()  # tick 16 reads it, dead
    assert entities(runner, 16)["320"]["hp"]["current"] == 0
    for n in range(17, 40):
        runner.sim.set_pos(320, (40 + n, 0, 40))
        runner.step()
    assert [n for n in range(17, 40) if "320" in entities(runner, n)] == []


def test_a_killed_animal_is_read_until_its_blueprint_is_a_corpse(runner: Runner, world: World) -> None:
    wild_deer(world)
    runner.start()
    runner.step(15)
    runner.sim.set_health(320, 0)
    runner.step(3)  # tick 16 reads it dead, still a deer, then each tick until it is a corpse
    runner.sim.set_blueprint(320, "gaia_food_deer_corpse")
    runner.step(4)
    assert [entities(runner, n)["320"].get("blueprint") for n in range(17, 23) if "320" in entities(runner, n)]         == ["gaia_food_deer_corpse"]


def test_a_herded_sheep_reads_its_corpse_blueprint_with_no_event(runner: Runner, world: World) -> None:
    world.add_squad(id=8, owner=1, bp="gaia_herdable_sheep", pos=(14, 0, 14), health=10)
    runner.start()
    runner.step()
    runner.sim.set_blueprint(8, "gaia_herdable_sheep_corpse")
    runner.step()
    assert entities(runner, 2)["8"]["blueprint"] == "gaia_herdable_sheep_corpse"


def veterancy(runner: Runner, unit: int, bp: str, upgrade: str, executer: tuple) -> None:
    runner.sim.set_blueprint(unit, bp)
    runner.fire_event("GE_UpgradeComplete", {'executer': executer, 'upgrade': ('blueprint', 'upgrade', upgrade)})


def test_veterancy_rereads_its_owners_units(runner: Runner, world: World) -> None:
    world.add_squad(id=9, owner=1, bp="unit_archer_2_eng", pos=(14, 0, 14), health=50)
    runner.start()
    runner.step()
    veterancy(runner, 9, "unit_archer_3_eng", "upgrade_unit_archer_3_eng", ('entity', 100))
    runner.step(2)
    assert entities(runner, 2)["9"]["blueprint"] == "unit_archer_3_eng"


def test_an_enemys_veterancy_rereads_its_units_in_sight(runner: Runner) -> None:
    runner.start()
    runner.step()
    veterancy(runner, 7, "unit_knight_4_eng", "upgrade_unit_knight_4", ('player', 2))
    runner.step()
    assert entities(runner, 2)["7"]["blueprint"] == "unit_knight_4_eng"


def test_veterancy_leaves_other_players_blueprints_alone(runner: Runner) -> None:
    runner.start()
    runner.step()
    veterancy(runner, 7, "unit_knight_4_eng", "upgrade_unit_archer_3_eng", ('entity', 100))
    runner.step(5)
    assert all("blueprint" not in entities(runner, n).get("7", {}) for n in range(2, 7))


def test_an_upgrade_that_isnt_veterancy_rereads_nothing(runner: Runner) -> None:
    runner.start()
    runner.step()
    veterancy(runner, 5, "unit_villager_2_eng", "upgrade_unit_town_center_wheelbarrow_1", ('entity', 100))
    runner.step(5)
    assert all("blueprint" not in entities(runner, n).get("5", {}) for n in range(2, 7))


def test_destroyed_squad_in_sight_is_null(runner: Runner, world: World) -> None:
    runner.start()
    runner.step()
    runner.sim.destroy_squad(7)
    runner.step()
    assert entities(runner, 2) == {"7": None}


def test_squad_spawned_by_the_world_appears_with_all_fields(runner: Runner, world: World) -> None:
    runner.start()
    runner.step(2)
    world.add_squad(id=9, owner=1, bp="unit_archer_2_eng", pos=(14, 0, 14), health=70)
    runner.step()
    assert entities(runner, 3) == {"9": {"owner": "1", "blueprint": "unit_archer_2_eng", "position": {"x": 14, "z": 14},
                                         "hp": {"current": 70}, "resource": {"current": 0, "max": 0},
                                         "order": {"type": "idle"}, "visible": {"1": True, "2": True}, "members": {str(world.squads[9].entities[0]): True}}}


def test_an_items_own_team_always_sees_it(runner: Runner, world: World) -> None:
    runner.sim.set_visible(7, player=2, visible=False)
    runner.sim.set_visible(5, player=2, visible=False)
    runner.start()
    runner.step()
    assert entities(runner, 1)["7"]["visible"] == {"1": True, "2": True}
    assert entities(runner, 1)["5"]["visible"] == {"1": True, "2": False}


def test_a_teams_sight_is_shared_by_its_players(world: World) -> None:
    world.add_player(id=3, name="Ally", race="english", team=1)
    runner = Runner(MOD_ROOT, "winconditions/aoe4ai2.scar", world)
    runner.start()
    runner.step()
    assert entities(runner, 1)["7"]["visible"] == {"1": True, "2": True, "3": True}


def test_a_construction_rereads_only_its_owners_blueprints(runner: Runner) -> None:
    runner.start()
    runner.step()
    runner.sim.set_blueprint(7, "unit_knight_4_eng")
    runner.sim.set_blueprint(5, "unit_villager_2_eng")
    runner.fire_event("GE_ConstructionComplete", {'entity': ('entity', 100), 'player': ('player', 1), 'pbg': ('blueprint', 'entity', "building_town_center_eng")})
    runner.step(5)
    assert entities(runner, 2)["5"]["blueprint"] == "unit_villager_2_eng"
    assert all("blueprint" not in entities(runner, n).get("7", {}) for n in range(2, 7))


def test_events_fired_by_the_test_land_in_the_next_tick(runner: Runner) -> None:
    runner.start()
    runner.step()
    runner.fire_event("GE_SquadKilled", {'victim': ('squad', 7), 'killer': ('entity', 100)})
    runner.fire_event("GE_Ping", {'sender': 1})
    runner.step()
    second = tick(runner, 2)
    # handles become their IDs, with the blueprint of each one in sight
    assert second["events"]["GE_SquadKilled"] == [{
        "victim": {"squad": "7", "bp": "unit_knight_3_eng"},
        "killer": {"entity": "100", "bp": "building_town_center_eng"},
    }]
    assert second["events"]["GE_Ping"] == [{"sender": 1}]
    assert "events" not in tick(runner, 1)


def test_spam_is_dropped(runner: Runner) -> None:
    """A repeat of an ability event within _ABILITY_REPEAT (1.125 s) and income of nothing."""
    runner.start()
    runner.step()
    ability = {'executer': ('entity', 100), 'ability': "toggle_x"}
    runner.fire_event("GE_AbilityExecuted", ability)
    runner.fire_event("GE_AbilityExecuted", ability)
    runner.fire_event("GE_PlayerAddResource", {'player': ('player', 1), 'resources': {'food': 0}})
    runner.fire_event("GE_PlayerAddResource", {'player': ('player', 1), 'resources': {'food': 5}})
    runner.step(10)  # 1.25 s later
    runner.fire_event("GE_AbilityExecuted", ability)
    runner.step()
    assert tick(runner, 2)["events"] == {
        "GE_AbilityExecuted": [{"executer": {"entity": "100", "bp": "building_town_center_eng"}, "ability": "toggle_x"}],
        "GE_PlayerAddResource": [{"player": {"player": "1"}, "resources": {"food": 5}}],
    }
    assert tick(runner, 12)["events"]["GE_AbilityExecuted"] == [
        {"executer": {"entity": "100", "bp": "building_town_center_eng"}, "ability": "toggle_x"}]


def test_an_empty_payload_is_an_object(runner: Runner) -> None:
    runner.start()
    runner.step()
    runner.fire_event("GE_Ping", {})
    runner.step()
    assert tick(runner, 2)["events"]["GE_Ping"] == [{}]


def test_an_event_naming_items_by_bare_id_tables_is_resolved(runner: Runner) -> None:
    """Event payloads in the game name items as {EntityID = n} and the like (game_0027)."""
    runner.start()
    runner.step()
    runner.fire_event("GE_EntityKilled", {'victim': {'EntityID': 300}, 'killerOwner': {'PlayerID': 2}})
    runner.step()
    assert tick(runner, 2)["events"]["GE_EntityKilled"] == [{
        "victim": {"entity": "300", "bp": "resource_gold_deposit"}, "killerOwner": {"player": "2"},
    }]


def test_a_table_with_an_id_field_and_more_keeps_its_fields(runner: Runner) -> None:
    runner.start()
    runner.step()
    runner.fire_event("GE_EntityKilled", {'victim': {'EntityID': 300}, 'info': {'EntityID': 300, 'n': 2}})
    runner.step()
    assert tick(runner, 2)["events"]["GE_EntityKilled"][0]["info"] == {"EntityID": 300, "n": 2}


def test_an_event_naming_only_hidden_or_gone_items_is_kept(runner: Runner) -> None:
    runner.start()
    runner.step()
    runner.sim.set_visible(7, player=1, visible=False)
    runner.fire_event("GE_SquadKilled", {'victim': {'SquadID': 7}, 'killer': {'EntityID': 999}})
    runner.step()
    assert tick(runner, 2)["events"]["GE_SquadKilled"] == [{
        "victim": {"squad": "7", "bp": "unit_knight_3_eng"}, "killer": {"entity": "999"},
    }]


def rally_click(runner: Runner, target, building: int = 101) -> None:
    """The event alone, before or without the building's own rally following."""
    runner.fire_event("GE_EntityCommandIssued", {'command': runner.ctx.enum("CMD_RallyPoint"),
                                                 'entity': ('entity', building), 'target': target})


def rally_order(runner: Runner, target) -> None:
    """A player's rally order on building 101: the event, and the rally the game then sets."""
    if isinstance(target, tuple):
        pos = (runner.world.squads if target[0] == 'squad' else runner.world.entities)[target[1]].pos
    else:
        pos = (target.x, target.y, target.z)
    runner.sim.set_rally(101, pos)
    rally_click(runner, target)


def test_a_rally_names_its_target_and_drops_it_for_a_position(runner: Runner) -> None:
    runner.start()
    runner.step()
    assert "rally" not in entities(runner, 1)["101"]
    rally_order(runner, ('entity', 300))
    runner.step()
    assert entities(runner, 2) == {"101": {"rally": {"target": "300", "position": {"x": 20, "z": 20}}}}
    rally_order(runner, runner.ctx.h.position(10.04, 0, 20))
    runner.step()
    assert entities(runner, 3) == {"101": {"rally": {"target": None, "position": {"x": 10}}}}
    runner.step()
    assert "entities" not in tick(runner, 4)


def test_a_rally_onto_a_squad_member_names_the_squad_and_stays_where_it_was_placed(runner: Runner) -> None:
    runner.start()
    runner.step()
    rally_order(runner, ('entity', runner.world.squads[5].entities[0]))
    runner.step()
    assert entities(runner, 2)["101"]["rally"] == {"target": "5", "position": {"x": 12, "z": 12}}
    runner.world.squads[5].pos = (40, 0, 40)
    runner.step(12)  # the flag doesn't move (game_0096)
    assert sent_values(runner, "101", "rally", 3, 15) == []


def test_a_rally_onto_a_world_owned_squad_names_its_entity(runner: Runner) -> None:
    deer = runner.world.add_squad(id=9, owner=None, bp="gaia_huntable_deer", pos=(30, 0, 30))
    runner.start()
    runner.step()
    rally_order(runner, ('squad', 9))
    runner.step()
    assert entities(runner, 2)["101"]["rally"] == {"target": str(deer.entities[0]), "position": {"x": 30, "z": 30}}


def test_a_rally_onto_a_target_that_is_gone_keeps_its_spot(runner: Runner) -> None:
    runner.start()
    runner.step()
    rally_order(runner, ('entity', 300))
    runner.step()
    runner.world.destroy_entity(300)
    runner.sim.set_rally(101, None)  # the getter gives nothing for a rally whose target is gone (game_0038)
    runner.step(12)
    assert [entities(runner, n)["101"] for n in range(3, 15) if "101" in entities(runner, n)] == [{"rally": {"target": None}}]


def test_a_scripts_rally_replaces_an_earlier_ordered_one(runner: Runner) -> None:
    runner.start()
    runner.step()
    rally_order(runner, ('entity', 300))
    runner.step(12)
    assert [n for n in range(2, 14) if "101" in entities(runner, n)] == [2]  # the order holds while the rally agrees
    runner.sim.set_rally(101, (50, 0, 50))  # as a script order does: no event
    runner.step()
    assert entities(runner, 14)["101"] == {"rally": {"target": None, "position": {"x": 50, "z": 50}}}


def test_a_rally_waits_for_the_building_and_a_shifted_click_never_shows(runner: Runner) -> None:
    """The clicks of game_0091, ticks 12010 to 12027: a new rally, then two shifted behind it."""
    runner.sim.set_rally(101, (121.5, 0, -52.5))
    runner.start()
    runner.step()
    rally_click(runner, runner.ctx.h.position(159.09, 0, -54.38))
    runner.step()
    assert entities(runner, 2) == {}  # the building still gives its old rally
    runner.sim.set_rally(101, (159.5, 0, -54.5))
    rally_click(runner, runner.ctx.h.position(140.5, 0, -64.61))
    rally_click(runner, runner.ctx.h.position(127.9, 0, -51.94))
    runner.step(16)
    assert [entities(runner, n)["101"] for n in range(3, 19) if "101" in entities(runner, n)] == [
        {"rally": {"position": {"x": 159.1, "z": -54.4}}}]


def test_a_rally_onto_the_building_itself_is_none(runner: Runner) -> None:
    runner.start()
    rally_order(runner, ('entity', 300))
    runner.step()
    runner.sim.set_rally(101, None)
    rally_click(runner, ('entity', 101))
    runner.step(12)
    assert [entities(runner, n)["101"] for n in range(2, 14) if "101" in entities(runner, n)] == [{"rally": None}]
    runner.sim.set_rally(101, (50, 0, 50))
    runner.step()
    assert entities(runner, 14)["101"] == {"rally": {"position": {"x": 50, "z": 50}}}


def test_a_scripts_rally_at_a_town_center_replaces_a_clicked_one(runner: Runner) -> None:
    """The getter never gives a town center's rally, so the recorder goes by the orders (game_0091)."""
    runner.start()
    rally_click(runner, runner.ctx.h.position(90, 0, 50), building=100)
    runner.step(10)
    assert [entities(runner, n)["100"] for n in range(2, 11) if "100" in entities(runner, n)] == [
        {"rally": {"position": {"x": 90, "z": 50}}}]
    group = 'local function g(id) local g = EGroup_CreateIfNotFound("g" .. id) EGroup_Add(g, Entity_FromID(id)) return g end\n'
    runner.scratch[f"{GAME}cmd_0_1.scar"] = group + "AoE4AI_NoteOrder(g(100), 'rally', g(300))"
    runner.step(10)
    assert f"{GAME}errors_000011.json" not in runner.scratch
    assert [entities(runner, n)["100"] for n in range(11, 21) if "100" in entities(runner, n)] == [
        {"rally": {"target": "300", "position": {"x": 20, "z": 20}}}]
    rally_click(runner, ('entity', 100), building=100)
    runner.step()
    assert entities(runner, 21)["100"] == {"rally": None}


def test_a_rally_onto_a_unit_keeps_it_as_it_walks_off(runner: Runner) -> None:
    runner.start()
    runner.step()
    rally_order(runner, ('squad', 5))
    runner.world.squads[5].pos = (60, 0, 12)
    runner.step(12)
    assert [entities(runner, n)["101"] for n in range(2, 14) if "101" in entities(runner, n)] == [
        {"rally": {"target": "5", "position": {"x": 12, "z": 12}}}]


def test_a_buildings_queue_is_sent_in_order_whoever_queued_it(runner: Runner, world: World) -> None:
    villager, textiles = QueueItem('squad', "unit_villager_1_eng", 20), QueueItem('upgrade', "upgrade_econ_villager_hp_1", 20)
    enemy = world.add_entity(id=200, owner=2, bp="building_town_center_fre", pos=(60, 0, 60), queue=[villager])
    runner.start()
    runner.step()
    assert "queue" not in entities(runner, 1)["100"]
    assert entities(runner, 1)["200"]["queue"] == ["unit_villager_1_eng"]
    world.entities[100].queue = [villager, villager, textiles]  # as a script order does: no event
    enemy.queue = []
    runner.step(8)
    sends = [(n, id, e["queue"]) for n in range(2, 10) for id, e in entities(runner, n).items()]
    # each on its own tick: 100 % 8 is 4 and 200 % 8 is 0
    assert sends == [(4, "100", ["unit_villager_1_eng", "unit_villager_1_eng", "upgrade_econ_villager_hp_1"]), (8, "200", None)]
    world.entities[100].queue.pop(0)
    runner.step(8)
    assert [entities(runner, n)["100"] for n in range(10, 18) if "100" in entities(runner, n)] == [
        {"queue": ["unit_villager_1_eng", "upgrade_econ_villager_hp_1"]}]


def test_a_holder_lists_what_is_inside_it_and_a_passenger_names_it(runner: Runner, world: World) -> None:
    ram = world.add_squad(id=20, owner=1, bp="unit_ram_3_eng", pos=(30, 0, 30))
    rider = world.add_squad(id=21, owner=1, bp="unit_spearman_1_eng", pos=(30, 0, 30), hold_squad=ram.id)
    runner.start()
    runner.step()
    assert entities(runner, 1)["21"]["garrison"] == "20"
    assert entities(runner, 1)["20"]["contents"] == {"21": True}
    assert "contents" not in entities(runner, 1)["100"]
    world.squads[5].hold_entity = 100
    rider.hold_squad, rider.hold_entity = None, 100
    runner.step()
    assert entities(runner, 2) == {"5": {"garrison": "100"}, "21": {"garrison": "100"},
                                   "20": {"contents": None}, "100": {"contents": {"5": True, "21": True}}}
    rider.hold_entity = None
    runner.step()
    assert entities(runner, 3) == {"21": {"garrison": None}, "100": {"contents": {"21": None}}}


def test_an_unknown_currency_is_reported_once_in_the_ticks_errors_file(world: World) -> None:
    world.players[1].resources['silver_xyz'] = 5
    runner = Runner(MOD_ROOT, "winconditions/aoe4ai2.scar", world)
    runner.start()
    runner.step(2)
    assert json.loads(runner.scratch[f"{GAME}errors_000001.json"]) == ["unknown currency silver_xyz"]
    assert "errors" not in tick(runner, 1)
    assert f"{GAME}errors_000002.json" not in runner.scratch


def test_eight_ticks_are_one_game_second(runner: Runner) -> None:
    runner.start()
    runner.step(8)
    assert runner.game_time == 1.0
    assert len([k for k in runner.scratch if k.startswith(f"{GAME}tick_")]) == 8


def test_ticks_past_the_ring_overwrite_its_oldest_files(runner: Runner) -> None:
    runner.start()
    runner.step(RING + 1)
    assert len([k for k in runner.scratch if k.startswith(f"{GAME}tick_")]) == RING
    assert json.loads(runner.scratch[f"{GAME}tick_000.json"])["tick"] == RING


def ticks_written(runner: Runner) -> dict:
    return {k.removeprefix(GAME): json.loads(v)["tick"] for k, v in runner.scratch.items() if k.startswith(f"{GAME}tick_")}


def test_the_ring_size_comes_from_the_datastore(runner: Runner) -> None:
    runner.datastores["aoe4ai_recorder"] = {"ring": 4}
    runner.start()
    runner.step(5)
    assert ticks_written(runner) == {"tick_000.json": 4, "tick_001.json": 5, "tick_002.json": 2, "tick_003.json": 3}


def test_ring_zero_keeps_every_tick_in_its_own_file(runner: Runner) -> None:
    runner.datastores["aoe4ai_recorder"] = {"ring": 0}
    runner.start()
    runner.step(RING + 1)
    assert len(ticks_written(runner)) == RING + 1
    assert ticks_written(runner)["tick_257.json"] == RING + 1


def test_a_bad_ring_in_the_datastore_falls_back_to_the_default(runner: Runner) -> None:
    runner.datastores["aoe4ai_recorder"] = {"ring": -3}
    runner.start()
    assert any(f"ring {RING}" in line for line in runner.prints)


CMD = f"{GAME}cmd_0_1.scar"


def test_ticks_off_writes_no_ticks_but_keeps_the_game_folder_lobby_and_commands(runner: Runner) -> None:
    runner.datastores["aoe4ai_recorder"] = {"enable_tick_export": False}
    runner.scratch[CMD] = 'return {"skipped"}'
    runner.start()
    runner.step(8)
    runner.ctx.env.globals.AoE4AI_OnGameOver()
    runner.step(8)
    assert ticks_written(runner) == {}
    assert runner.ctx.env.globals.AoE4AI_GetGameDir() == GAME.replace("aoe4ai/", "scratch:aoe4ai/")
    assert json.loads(runner.scratch[f"{GAME}lobby.json"])["local_player"] == "1"
    # the script ran, and with no tick its errors go to the log
    assert CMD not in runner.scratch
    assert "[AOE4AI] command error cmd_0_1: skipped" in runner.prints


def test_commands_off_leaves_the_scripts_and_still_writes_ticks(runner: Runner) -> None:
    runner.datastores["aoe4ai_recorder"] = {"process_command_scripts": False}
    runner.scratch[CMD] = "return {}"
    runner.start()
    runner.step(8)
    assert len(ticks_written(runner)) == 8
    assert runner.scratch.pop(CMD)  # popped, as the fixture reads every file in the game folder as JSON


def test_ticks_and_commands_off_still_wait_for_the_agents(world: World) -> None:
    world.win_condition_options = {'section_agent_seats': {'option_agent_seat_1': True}}
    runner = Runner(MOD_ROOT, "winconditions/aoe4ai2.scar", world)
    runner.datastores["aoe4ai_recorder"] = {"enable_tick_export": False, "process_command_scripts": False}
    runner.scratch[CMD] = "return {}"
    runner.start()
    runner.step(2)
    assert "AoE4AIAgentWait" in runner.capture.ui
    assert runner.capture.sim_rate == 0
    runner.scratch[f"{GAME}agent_1.json"] = "{}"
    runner.ctx.env.globals.AoE4AIWait_Continue()
    runner.step(8)
    runner.ctx.env.globals.AoE4AI_OnGameOver()
    assert runner.capture.ui == {}
    assert ticks_written(runner) == {}
    assert CMD in runner.scratch


###
# With the Simulator
###


def test_a_queued_villager_shows_up_in_the_recording_when_trained(world: World) -> None:
    """End to end: queue a unit, step until it's done, and the recorder's tick files show
    the GE_BuildItemComplete event and the new squad with every field."""
    sim = Simulator(world, ["accounting", "production"])
    runner = Runner(MOD_ROOT, "winconditions/aoe4ai2.scar", world, simulator=sim)
    sim.set_resource(1, 'food', 50)
    runner.start()
    runner.step()
    # the Abbasid villager is produced by any town-center and has base data; the English one has none
    sim.command(1, "train", building=100, squad="unit_villager_1_abb")
    runner.step(159)  # 20 s of train time
    assert world.players[1].resources['food'] == 0
    squads = {str(s) for s in world.squads}
    assert not any(squads & set(entities(runner, n)) for n in range(2, 161))
    runner.step()
    squad = world.squads[world.player_squads(1)[-1]]
    last = tick(runner, 161)
    assert last["events"]["GE_BuildItemComplete"] == [{
        "player": {"player": "1"},
        "spawnedSquad": {"squad": str(squad.id), "bp": "unit_villager_1_abb"},
        "pbg": {"bp": "unit_villager_1_abb"},
    }]
    assert last["entities"][str(squad.id)] == {
        "owner": "1", "blueprint": "unit_villager_1_abb", "position": {"x": 15.5, "z": 10},
        "hp": {"current": 50}, "resource": {"current": 0, "max": 0}, "visible": {"1": True, "2": True},
        "order": {"type": "idle"}, "pending_orders": [], "members": {str(squad.entities[0]): True}}
    assert world.players[1].population == 7


def test_a_gathering_villager_names_its_node(world: World) -> None:
    world.blueprints.override('squad', "unit_villager_1_abb", movement={'speed': 8}, gather={'rate': 1, 'capacity': 10})
    world.add_squad(id=6, owner=1, bp="unit_villager_1_abb", pos=(20, 0, 20), health=50)
    sim = Simulator(world, ["gathering"])
    runner = Runner(MOD_ROOT, "winconditions/aoe4ai2.scar", world, simulator=sim)
    runner.start()
    runner.step()
    assert "gather_target" not in entities(runner, 1)["6"]
    sim.command(1, "gather", squad=6, node=300)
    runner.step()
    assert entities(runner, 2)["6"]["gather_target"] == "300"


def test_a_villager_on_a_carcass_names_the_carcass_squad(world: World) -> None:
    world.blueprints.override('squad', "unit_villager_1_abb", movement={'speed': 8}, gather={'rate': 1, 'capacity': 10})
    world.add_squad(id=6, owner=1, bp="unit_villager_1_abb", pos=(20, 0, 20), health=50)
    sheep = world.add_squad(id=8, owner=1, bp="gaia_herdable_sheep", pos=(22, 0, 22), health=0)
    sim = Simulator(world, ["gathering"])
    sim.set_entity_resource(sheep.entities[0], 'food', 100)
    runner = Runner(MOD_ROOT, "winconditions/aoe4ai2.scar", world, simulator=sim)
    runner.start()
    runner.step()
    sim.command(1, "gather", squad=6, node=sheep.entities[0])
    runner.step()
    assert entities(runner, 2)["6"]["gather_target"] == "8"


def test_a_villager_on_a_herded_carcass_the_world_owns_names_the_squad(world: World) -> None:
    """A herded sheep's carcass entity is world-owned while its squad is the player's (game_0035)."""
    world.blueprints.override('squad', "unit_villager_1_abb", movement={'speed': 8}, gather={'rate': 1, 'capacity': 10})
    world.add_squad(id=6, owner=1, bp="unit_villager_1_abb", pos=(20, 0, 20), health=50)
    sheep = world.add_squad(id=8, owner=1, bp="gaia_herdable_sheep_corpse", pos=(22, 0, 22), count=0)
    carcass = world.add_entity(owner=None, bp="gaia_food_sheep_corpse", pos=(22, 0, 22), health=0, squad=8)
    sheep.entities.append(carcass.id)
    sim = Simulator(world, ["gathering"])
    sim.set_entity_resource(carcass.id, 'food', 100)
    runner = Runner(MOD_ROOT, "winconditions/aoe4ai2.scar", world, simulator=sim)
    runner.start()
    runner.step()
    sim.command(1, "gather", squad=6, node=carcass.id)
    runner.step()
    assert entities(runner, 2)["6"]["gather_target"] == "8"


def test_a_villager_on_a_world_animal_names_the_node(world: World) -> None:
    """A deer stays world-owned when killed, so it is polled as a node under its entity ID (game_0031)."""
    world.blueprints.override('squad', "unit_villager_1_abb", movement={'speed': 8}, gather={'rate': 1, 'capacity': 10})
    world.add_squad(id=6, owner=1, bp="unit_villager_1_abb", pos=(20, 0, 20), health=50)
    deer = world.add_squad(id=8, owner=None, bp="gaia_food_deer_corpse", pos=(22, 0, 22), health=0)
    carcass = deer.entities[0]
    sim = Simulator(world, ["gathering"])
    sim.set_entity_resource(carcass, 'food', 350)
    runner = Runner(MOD_ROOT, "winconditions/aoe4ai2.scar", world, simulator=sim)
    runner.start()
    runner.step()
    sim.command(1, "gather", squad=6, node=carcass)
    runner.step(24)
    assert entities(runner, 2)["6"]["gather_target"] == str(carcass)
    sends = [entities(runner, n)[str(carcass)]["resource"]["current"] for n in range(3, 26)
             if "resource" in entities(runner, n).get(str(carcass), {})]
    assert sends and sends[-1] < 350


def gathering_runner(world: World) -> tuple[Runner, Simulator]:
    world.blueprints.override('squad', "unit_villager_1_abb", movement={'speed': 8}, gather={'rate': 1, 'capacity': 10})
    world.add_squad(id=6, owner=1, bp="unit_villager_1_abb", pos=(30, 0, 28), health=50)
    sim = Simulator(world, ["gathering"])
    runner = Runner(MOD_ROOT, "winconditions/aoe4ai2.scar", world, simulator=sim)
    runner.start()
    runner.step()
    return runner, sim


def tree_sends(runner: Runner, ticks: range) -> list:
    return [entities(runner, n)["301"] for n in ticks if "301" in entities(runner, n)]


def test_a_tree_is_sent_at_its_first_sighting_by_any_team(runner: Runner) -> None:
    runner.sim.set_visible(301, player=1, visible=False)
    runner.sim.set_visible(301, player=2, visible=False)
    runner.start()
    runner.step(8)
    assert tree_sends(runner, range(1, 9)) == []
    runner.sim.set_visible(301, player=2, visible=True)
    runner.step(8)
    assert tree_sends(runner, range(9, 17)) == [{"blueprint": "tree_ponytail", "position": {"x": 30, "z": 30},
                                                   "resource": {"current": 100, "max": 100},
                                                   "visible": {"1": False, "2": True}}]
    runner.sim.set_visible(301, player=1, visible=True)
    runner.step(8)
    assert tree_sends(runner, range(17, 25)) == [{"visible": {"1": True}}]
    runner.step(8)
    assert tree_sends(runner, range(25, 33)) == []


def test_a_seen_tree_nobody_gathers_is_not_reread(runner: Runner) -> None:
    runner.start()
    runner.step()
    runner.sim.set_entity_resource(301, 'wood', 40)
    runner.step(16)
    assert tree_sends(runner, range(2, 18)) == []


def test_a_gathered_tree_sends_its_wood_and_is_felled_when_empty(world: World) -> None:
    runner, sim = gathering_runner(world)
    assert entities(runner, 1)["301"]["resource"] == {"current": 100, "max": 100}
    sim.command(1, "gather", squad=6, node=301)
    runner.step()
    sim.set_entity_resource(301, 'wood', 40)
    runner.step(8)
    sends = tree_sends(runner, range(3, 11))
    assert len(sends) == 1 and 30 < sends[0]["resource"]["current"] <= 40  # the villager keeps chopping
    sim.set_entity_resource(301, 'wood', 0)
    runner.step(16)
    assert tree_sends(runner, range(11, 27))[-1:] == [None]
    runner.step(8)
    assert tree_sends(runner, range(27, 35)) == []


def test_a_gathered_tree_destroyed_is_felled(world: World) -> None:
    runner, sim = gathering_runner(world)
    sim.command(1, "gather", squad=6, node=301)
    runner.step()
    sim.destroy_entity(301)
    runner.step(8)
    assert tree_sends(runner, range(3, 11)) == [None]


def test_a_rally_onto_a_felled_tree_keeps_its_spot(world: World) -> None:
    runner, sim = gathering_runner(world)
    rally_order(runner, ('entity', 301))
    sim.command(1, "gather", squad=6, node=301)
    runner.step()
    assert entities(runner, 2)["101"]["rally"] == {"target": "301", "position": {"x": 30, "z": 30}}
    sim.set_entity_resource(301, 'wood', 0)
    runner.step(16)
    rallies = [entities(runner, n)["101"]["rally"] for n in range(3, 19) if "101" in entities(runner, n)]
    assert rallies == [{"target": None}]


def test_a_civ_progress_bar_is_read_only_for_its_race(world: World) -> None:
    world.add_player(id=3, name="Other", race="ottoman", team=1)
    runner = Runner(MOD_ROOT, "winconditions/aoe4ai2.scar", world)
    runner.sim.set_state_model(1, "imperial_council_exp_ott", 40)
    runner.start()
    runner.step()
    assert "imperial_council_exp_ott" not in tick(runner, 1)["players"]["1"]["resources"]["progress_bars"]
    assert "imperial_council_exp_ott" in tick(runner, 1)["players"]["3"]["resources"]["progress_bars"]


def test_the_ottoman_vizier_bar_is_sent_when_it_changes() -> None:
    world = World()
    world.sees_ground = lambda player, x, z: False
    world.add_player(id=1, name="Me", race="ottoman", team=1, local=True)
    runner = Runner(MOD_ROOT, "winconditions/aoe4ai2.scar", world)
    runner.start()
    runner.step()
    assert tick(runner, 1)["players"]["1"]["resources"]["progress_bars"]["imperial_council_exp_ott"] == 0
    runner.sim.set_state_model(1, "imperial_council_exp_ott", 30.4)
    runner.step()
    assert tick(runner, 2)["players"] == {"1": {"resources": {"progress_bars": {"imperial_council_exp_ott": 30}}}}


def test_the_keep_count_is_read_for_every_race(world: World) -> None:
    runner = Runner(MOD_ROOT, "winconditions/aoe4ai2.scar", world)
    runner.sim.set_state_model(1, "total_keep_count", 2)
    runner.start()
    runner.step()
    assert tick(runner, 1)["players"]["1"]["resources"]["progress_bars"]["total_keep_count"] == 2


def test_a_bool_key_is_sent_as_one_or_zero() -> None:
    world = World()
    world.add_player(id=1, name="Me", race="chinese", team=1, local=True)
    runner = Runner(MOD_ROOT, "winconditions/aoe4ai2.scar", world)
    runner.sim.set_state_model(1, "dynasty_2_was_completed_chi", True)
    runner.start()
    runner.step()
    player = tick(runner, 1)["players"]["1"]["resources"]["progress_bars"]
    assert player["dynasty_2_was_completed_chi"] == 1
    assert player["dynasty_3_was_completed_chi"] == 0


def test_an_entity_target_key_is_sent_as_the_entity_id() -> None:
    world = World()
    world.add_player(id=1, name="Me", race="mongol", team=1, local=True)
    world.add_entity(id=100, owner=1, bp="building_town_center_mon", pos=(10, 0, 10), health=2500)
    runner = Runner(MOD_ROOT, "winconditions/aoe4ai2.scar", world)
    runner.sim.set_state_model(1, "khan_active_spawner_mon", 100)
    runner.start()
    runner.step()
    assert tick(runner, 1)["players"]["1"]["resources"]["progress_bars"]["khan_active_spawner_mon"] == "100"


def test_an_entity_target_key_names_a_squad_member_by_its_squad() -> None:
    world = World()
    world.add_player(id=1, name="Me", race="mongol", team=1, local=True)
    packed = world.add_squad(id=6, owner=1, bp="building_town_center_mon", pos=(10, 0, 10))
    runner = Runner(MOD_ROOT, "winconditions/aoe4ai2.scar", world)
    runner.sim.set_state_model(1, "khan_active_spawner_mon", packed.entities[0])
    runner.start()
    runner.step()
    assert tick(runner, 1)["players"]["1"]["resources"]["progress_bars"]["khan_active_spawner_mon"] == "6"


def test_a_building_sends_its_blueprints_state_keys(world: World) -> None:
    runner = Runner(MOD_ROOT, "winconditions/aoe4ai2.scar", world)
    runner.sim.set_entity_state_model(100, "Relic_Count", 2)
    runner.start()
    runner.step()
    town_center = tick(runner, 1)["entities"]["100"]["state_model"]
    assert town_center["Relic_Count"] == 2
    assert "cistern_network_level_byz" not in town_center  # only a cistern reads it
    runner.sim.set_entity_state_model(100, "UI_Progress", 0.25)
    runner.step()
    assert tick(runner, 2)["entities"]["100"] == {"state_model": {"UI_Progress": 0.25}}


def test_a_unit_without_state_keys_sends_none(runner: Runner) -> None:
    runner.start()
    runner.step()
    assert "state_model" not in tick(runner, 1)["entities"]["7"]


def test_a_squad_sends_its_first_members_state_keys() -> None:
    world = World()
    world.add_player(id=1, name="Me", race="japanese_ha_sen", team=1, local=True)
    yatai = world.add_squad(id=6, owner=1, bp="unit_yatai_1_jpn_ha_sen", pos=(20, 0, 20), health=100)
    runner = Runner(MOD_ROOT, "winconditions/aoe4ai2.scar", world)
    runner.sim.set_entity_state_model(yatai.entities[0], "yatai_farm_count", 3)
    runner.start()
    runner.step()
    assert tick(runner, 1)["entities"]["6"]["state_model"]["yatai_farm_count"] == 3


def test_a_gather_target_spawned_after_start_is_polled_as_a_node(world: World) -> None:
    world.blueprints.override('squad', "unit_villager_1_abb", movement={'speed': 8}, gather={'rate': 1, 'capacity': 10})
    world.add_squad(id=6, owner=1, bp="unit_villager_1_abb", pos=(20, 0, 20), health=50)
    sim = Simulator(world, ["gathering"])
    runner = Runner(MOD_ROOT, "winconditions/aoe4ai2.scar", world, simulator=sim)
    runner.start()
    runner.step()
    # a landmark's orchard, which isn't in the start-of-game node list
    orchard = sim.create_entity(None, "resource_cifte_orchard_ott", (22, 0, 22), health=0, resources={'food': 300})
    sim.command(1, "gather", squad=6, node=orchard.id)
    runner.step()
    assert entities(runner, 2)["6"]["gather_target"] == str(orchard.id)
    assert str(orchard.id) not in entities(runner, 2)
    runner.step()
    assert entities(runner, 3)[str(orchard.id)]["resource"] == {"current": 300, "max": 300}


def test_a_node_in_sight_sends_res_only_at_a_refresh_while_gathered(world: World) -> None:
    world.blueprints.override('squad', "unit_villager_1_abb", movement={'speed': 8}, gather={'rate': 1, 'capacity': 10})
    world.add_squad(id=6, owner=1, bp="unit_villager_1_abb", pos=(20, 0, 20), health=50)
    sim = Simulator(world, ["gathering"])
    runner = Runner(MOD_ROOT, "winconditions/aoe4ai2.scar", world, simulator=sim)
    runner.start()
    runner.step()
    sim.set_entity_resource(300, 'gold', 850)  # nobody gathers it yet
    runner.step(16)
    assert not any("300" in entities(runner, n) for n in range(2, 18))
    sim.command(1, "gather", squad=6, node=300)
    runner.step(24)
    sends = [n for n in range(18, 42) if "resource" in entities(runner, n).get("300", {})]
    assert 2 <= len(sends) <= 3
    assert all(b - a == 8 for a, b in zip(sends, sends[1:]))
    assert entities(runner, sends[-1])["300"]["resource"]["current"] < 850


def test_a_node_back_in_sight_keeps_its_res_until_a_refresh(runner: Runner, world: World) -> None:
    runner.start()
    runner.step()
    runner.sim.set_visible(300, player=1, visible=False)
    runner.step()
    runner.sim.set_entity_resource(300, 'gold', 700)
    runner.sim.set_visible(300, player=1, visible=True)
    runner.step()
    assert entities(runner, 3)["300"] == {"visible": {"1": True}}


def test_a_node_gone_in_fog_is_null_at_once(runner: Runner, world: World) -> None:
    runner.start()
    runner.step()
    runner.sim.set_visible(300, player=1, visible=False)
    runner.sim.set_visible(300, player=2, visible=False)
    runner.step()
    runner.sim.destroy_entity(300)
    runner.step()
    assert entities(runner, 3)["300"] is None


def test_game_over_writes_a_last_tick_and_stops(runner: Runner) -> None:
    runner.start()
    runner.step(2)
    runner.env.globals.Core_SetPlayerDefeated(runner.env.globals.Player_FromId(2), None, None)
    runner.env.globals.Core_OnGameOver()
    last = tick(runner, 3)
    assert last["tick"] == 3 and last["players"]["2"]["alive"] is False
    runner.step(10)
    assert max(ticks_written(runner).values()) == 3


def test_a_farm_sends_its_food_at_first_poll_and_at_a_refresh_while_gathered(world: World) -> None:
    world.add_entity(id=400, owner=1, bp="building_resource_farm_eng", pos=(30, 0, 30), resources={'food': 1000})
    world.add_squad(id=6, owner=1, bp="unit_villager_1_abb", pos=(30, 0, 30), health=50)
    runner = Runner(MOD_ROOT, "winconditions/aoe4ai2.scar", world)
    runner.start()
    runner.step()
    assert entities(runner, 1)["400"]["resource"] == {"current": 1000, "max": 1000}
    runner.sim.set_entity_resource(400, 'food', 900)
    runner.step(8)
    assert not any("resource" in entities(runner, n).get("400", {}) for n in range(2, 10))
    world.squads[6].gathering = 400  # the target only; no gathering mechanic runs
    runner.step(16)
    sends = [entities(runner, n)["400"]["resource"] for n in range(10, 26) if "resource" in entities(runner, n).get("400", {})]
    assert sends and sends[0] == {"current": 900}


def test_a_wild_animal_spawned_after_start_is_polled_once_gathered(world: World) -> None:
    world.blueprints.override('squad', "unit_villager_1_abb", movement={'speed': 8}, gather={'rate': 1, 'capacity': 10})
    world.add_squad(id=6, owner=1, bp="unit_villager_1_abb", pos=(20, 0, 20), health=50)
    sim = Simulator(world, ["gathering"])
    runner = Runner(MOD_ROOT, "winconditions/aoe4ai2.scar", world, simulator=sim)
    runner.start()
    runner.step()
    # a High Trade House deer (game_0051), which isn't in the start-of-game node list
    # 403 % _ANIMAL_TICKS == 3, so it is read on tick 3
    wild_deer(world, id=403, pos=(22, 0, 22))
    sim.command(1, "gather", squad=6, node=403)
    runner.step()
    assert entities(runner, 2)["6"]["gather_target"] == "403"
    runner.step()
    assert entities(runner, 3)["403"]["blueprint"] == "gaia_huntable_deer"


def food_sends(runner: Runner, id: str, ticks) -> list:
    return [entities(runner, n)[id]["resource"]["current"] for n in ticks if "resource" in entities(runner, n).get(id, {})]


def test_a_farm_below_full_is_read_while_idle_until_full_again(runner: Runner, world: World) -> None:
    world.add_entity(id=400, owner=1, bp="building_resource_farm_eng", pos=(30, 0, 30), resources={'food': 120})
    world.add_squad(id=6, owner=1, bp="unit_villager_1_abb", pos=(30, 0, 30), health=50)
    world.squads[6].gathering = 400  # the target only; no gathering mechanic runs
    runner.start()
    runner.step()
    runner.sim.set_entity_resource(400, 'food', 100)
    runner.step(8)
    assert food_sends(runner, "400", range(2, 10)) == [100]
    world.squads[6].gathering = None
    runner.sim.set_entity_resource(400, 'food', 110)
    runner.step(8)
    assert food_sends(runner, "400", range(10, 18)) == [110]
    runner.sim.set_entity_resource(400, 'food', 120)
    runner.step(8)
    assert food_sends(runner, "400", range(18, 26)) == [120]
    # full again, so no longer read until something gathers it
    runner.sim.set_entity_resource(400, 'food', 90)
    runner.step(16)
    assert food_sends(runner, "400", range(26, 42)) == []


def test_a_farm_finished_with_nobody_on_it_sends_its_food(runner: Runner, world: World) -> None:
    world.add_entity(id=400, owner=1, bp="building_resource_farm_eng", pos=(30, 0, 30), resources={'food': 0},
                     complete=False)
    runner.start()
    runner.step()
    assert entities(runner, 1)["400"]["resource"] == {"current": 0, "max": 0}
    runner.sim.set_entity_resource(400, 'food', 120)
    runner.fire_event("GE_ConstructionComplete", {'entity': ('entity', 400), 'player': ('player', 1),
                                                  'pbg': ('blueprint', 'entity', "building_resource_farm_eng")})
    runner.step(16)
    assert food_sends(runner, "400", range(2, 18)) == [120]


def test_a_berry_mill_rereads_berry_bushes_once(runner: Runner, world: World) -> None:
    world.add_entity(id=330, owner=None, bp="resource_food_forage_berry_bush_sml", pos=(50, 0, 50), resources={'food': 200})
    world.add_player(id=3, name="Ally", race="abbasid", team=1)  # the mill's hook is the Abbasids'
    world.add_entity(id=410, owner=3, bp="building_econ_food_control_abb", pos=(52, 0, 52))
    runner.start()
    runner.step()
    runner.sim.set_entity_resource(330, 'food', 300)
    runner.fire_event("GE_ConstructionComplete", {'entity': ('entity', 410), 'player': ('player', 3),
                                                  'pbg': ('blueprint', 'entity', "building_econ_food_control_abb")})
    runner.step(16)
    assert food_sends(runner, "330", range(2, 18)) == [300]
    runner.sim.set_entity_resource(330, 'food', 250)
    runner.step(16)
    assert food_sends(runner, "330", range(18, 34)) == []


GARDENS = "building_landmark_age1_meditation_gardens_control_chi_ha_01"


def test_meditation_gardens_reread_nearby_nodes_every_30_game_seconds(runner: Runner, world: World) -> None:
    world.add_entity(id=330, owner=None, bp="resource_food_forage_berry_bush_sml", pos=(55, 0, 55), resources={'food': 200})
    world.add_entity(id=332, owner=None, bp="resource_stone_deposit_small", pos=(45, 0, 45), resources={'stone': 500})
    world.add_entity(id=331, owner=None, bp="resource_gold_deposit_small", pos=(150, 0, 150), resources={'gold': 1000})
    world.add_player(id=3, name="Ally", race="chinese_ha_01", team=1)
    world.add_entity(id=420, owner=3, bp=GARDENS, pos=(50, 0, 50))
    runner.start()
    runner.step()
    runner.fire_event("GE_ConstructionComplete", {'entity': ('entity', 420), 'player': ('player', 3),
                                                  'pbg': ('blueprint', 'entity', GARDENS)})
    # the event is taken at game time 0.125, and tick n runs at n * 0.125. AoE4AI_Landmarks runs after
    # each tick's poll, so the first pulse, at 0.625 (tick 5), schedules its nodes over ticks 6 to 13
    runner.step()
    runner.sim.set_entity_resource(330, 'food', 210)
    runner.sim.set_entity_resource(331, 'gold', 1100)
    runner.step(3)
    assert food_sends(runner, "330", range(3, 6)) == []
    runner.step(8)
    assert food_sends(runner, "330", range(6, 14)) == [210]
    assert food_sends(runner, "331", range(2, 14)) == []  # out of reach
    runner.sim.set_entity_resource(330, 'food', 220)
    runner.step(230)
    assert food_sends(runner, "330", range(14, 244)) == []
    runner.step(8)  # the second, at 30.5 (30.375 s after completion, tick 244), is read over ticks 245 to 252
    assert food_sends(runner, "330", range(244, 252)) == [220]
    # the stone is still at its amount at completion at the second pulse, so it's dropped; not at the first
    assert sum("node 332 unchanged by its second pulse; dropped" in line for line in runner.prints) == 1
    runner.sim.set_entity_resource(330, 'food', 230)
    runner.sim.set_entity_resource(332, 'stone', 600)
    runner.step(240)  # and every 30 s after
    assert food_sends(runner, "330", range(252, 492)) == [230]
    assert food_sends(runner, "332", range(14, 492)) == []


MEDRESE = "building_landmark_age1_cifte_minareli_medrese_ott"
ORCHARD = "resource_cifte_orchard_front_ott"


def test_a_medrese_adds_the_orchards_it_grows_every_10_game_seconds(runner: Runner, world: World) -> None:
    world.add_player(id=3, name="Ally", race="ottoman", team=1)
    world.add_entity(id=430, owner=3, bp=MEDRESE, pos=(60, 0, 60))
    runner.start()
    runner.step()
    world.add_entity(id=431, owner=None, bp=ORCHARD, pos=(66, 0, 60), resources={'food': 175})
    runner.fire_event("GE_ConstructionComplete", {'entity': ('entity', 430), 'player': ('player', 3),
                                                  'pbg': ('blueprint', 'entity', MEDRESE)})
    runner.step(16)  # searched at its first pulse, 0.5 s after completion
    assert any(entities(runner, n).get("431", {}).get("blueprint") == ORCHARD for n in range(2, 18))
    world.add_entity(id=432, owner=None, bp=ORCHARD, pos=(54, 0, 60), resources={'food': 175})
    runner.step(80)  # and on its 10 s cadence after
    assert any(entities(runner, n).get("432", {}).get("blueprint") == ORCHARD for n in range(18, 98))


def test_a_medrese_orchard_below_full_is_read_while_idle_until_full_again(runner: Runner, world: World) -> None:
    world.add_player(id=3, name="Ally", race="ottoman", team=1)  # the orchard's refill trait is the Ottomans'
    world.add_entity(id=431, owner=None, bp=ORCHARD, pos=(66, 0, 60), resources={'food': 175})
    world.add_squad(id=6, owner=3, bp="unit_villager_1_ott", pos=(66, 0, 60), health=50)
    world.squads[6].gathering = 431  # the target only; no gathering mechanic runs
    runner.start()
    runner.step()
    runner.sim.set_entity_resource(431, 'food', 100)
    runner.step(8)
    world.squads[6].gathering = None
    runner.step(8)
    runner.sim.set_entity_resource(431, 'food', 175)  # regrown on its 120 s cycle
    runner.step(8)
    assert food_sends(runner, "431", range(2, 26)) == [100, 175]
    # full again, so no longer read until something gathers it
    runner.sim.set_entity_resource(431, 'food', 90)
    runner.step(16)
    assert food_sends(runner, "431", range(26, 42)) == []


HIGH_TRADE_HOUSE = "building_landmark_age2_muscovy_trade_company_control_rus"


def test_a_high_trade_house_adds_its_deer_every_60_game_seconds(runner: Runner, world: World) -> None:
    world.add_player(id=3, name="Ally", race="rus", team=1)
    world.add_entity(id=440, owner=3, bp=HIGH_TRADE_HOUSE, pos=(70, 0, 70))
    runner.start()
    runner.step()
    wild_deer(world, id=441, pos=(75, 0, 70))
    runner.fire_event("GE_ConstructionComplete", {'entity': ('entity', 440), 'player': ('player', 3),
                                                  'pbg': ('blueprint', 'entity', HIGH_TRADE_HOUSE)})
    runner.step(32)  # searched at its first pulse, 0.5 s after completion; an animal is polled on its 16-tick slot
    assert any("441" in entities(runner, n) for n in range(2, 34))
    wild_deer(world, id=442, pos=(65, 0, 70))
    runner.step(440)
    assert not any("442" in entities(runner, n) for n in range(34, 474))
    runner.step(40)  # the next pulse is 60.375 s after completion, at tick 484
    assert any("442" in entities(runner, n) for n in range(474, 514))


def test_a_destroyed_meditation_gardens_stops_pulsing(runner: Runner, world: World) -> None:
    world.add_entity(id=330, owner=None, bp="resource_food_forage_berry_bush_sml", pos=(55, 0, 55), resources={'food': 200})
    world.add_player(id=3, name="Ally", race="chinese_ha_01", team=1)
    world.add_entity(id=420, owner=3, bp=GARDENS, pos=(50, 0, 50))
    runner.start()
    runner.step()
    runner.fire_event("GE_ConstructionComplete", {'entity': ('entity', 420), 'player': ('player', 3),
                                                  'pbg': ('blueprint', 'entity', GARDENS)})
    runner.step(13)  # past the first pulse's reads
    runner.sim.destroy_entity(420)
    runner.sim.set_entity_resource(330, 'food', 220)
    runner.step(250)  # past the second pulse
    assert food_sends(runner, "330", range(14, 264)) == []


def test_a_civs_landmark_hook_is_off_when_no_player_is_that_civ(runner: Runner, world: World) -> None:
    world.add_entity(id=430, owner=1, bp=MEDRESE, pos=(60, 0, 60))  # player 1 is English
    runner.start()
    runner.step()
    world.add_entity(id=431, owner=None, bp=ORCHARD, pos=(66, 0, 60), resources={'food': 175})
    runner.fire_event("GE_ConstructionComplete", {'entity': ('entity', 430), 'player': ('player', 1),
                                                  'pbg': ('blueprint', 'entity', MEDRESE)})
    runner.step(16)
    assert not any("431" in entities(runner, n) for n in range(2, 18))


def test_an_upgrade_no_civ_in_the_game_lists_as_veterancy_rereads_nothing(runner: Runner) -> None:
    runner.start()
    runner.step()
    veterancy(runner, 5, "unit_villager_2_eng", "upgrade_unit_hospitaller_3_tem", ('entity', 100))
    runner.step(5)
    assert all("blueprint" not in entities(runner, n).get("5", {}) for n in range(2, 7))


def test_a_landmark_with_no_hook_is_reported_once_as_unknown(runner: Runner, world: World) -> None:
    keep = "building_landmark_age2_example_eng"
    world.add_entity(id=450, owner=1, bp=keep, pos=(80, 0, 80))
    world.add_entity(id=451, owner=1, bp=keep, pos=(90, 0, 90))
    runner.start()
    runner.step()
    for id in (450, 451):
        runner.fire_event("GE_ConstructionComplete", {'entity': ('entity', id), 'player': ('player', 1),
                                                      'pbg': ('blueprint', 'entity', keep)})
        runner.step()
    assert json.loads(runner.scratch[f"{GAME}errors_000002.json"]) == [f"unknown landmark {keep}"]
    assert f"{GAME}errors_000003.json" not in runner.scratch


def test_the_english_landmarks_seen_in_a_game_are_known(runner: Runner, world: World) -> None:
    runner.start()
    for id, bp in ((450, "building_landmark_age1_westminster_abbey_eng"), (451, "building_landmark_age3_windsor_castle_eng")):
        world.add_entity(id=id, owner=1, bp=bp, pos=(80, 0, id - 400))
        runner.fire_event("GE_ConstructionComplete", {'entity': ('entity', id), 'player': ('player', 1), 'pbg': ('blueprint', 'entity', bp)})
    runner.step()
    assert not [f for f in runner.scratch if "errors_" in f]


def test_the_golden_gate_is_known(runner: Runner, world: World) -> None:
    gate = "building_landmark_age1_golden_gate_vladimir_control_rus"  # seen in game_0093
    world.add_player(id=3, name="Rus", race="rus", team=2)
    world.add_entity(id=450, owner=3, bp=gate, pos=(80, 0, 80))
    runner.start()
    runner.fire_event("GE_ConstructionComplete", {'entity': ('entity', 450), 'player': ('player', 3), 'pbg': ('blueprint', 'entity', gate)})
    runner.step()
    assert not [f for f in runner.scratch if "errors_" in f]


def test_a_landmark_a_civ_trait_names_is_known_but_one_its_civ_wide_trait_matches_is_not(world: World) -> None:
    world.add_player(id=3, name="Zhu", race="chinese_ha_01", team=2)
    tower, library = "building_landmark_age1_prefecture_chi_ha_01", "building_landmark_age3_library_chi_ha_01"
    world.add_entity(id=460, owner=3, bp=tower, pos=(80, 0, 80))
    world.add_entity(id=461, owner=3, bp=library, pos=(90, 0, 90))
    runner = Runner(MOD_ROOT, "winconditions/aoe4ai2.scar", world)
    runner.start()
    runner.step()
    for id, bp in ((460, tower), (461, library)):
        runner.fire_event("GE_ConstructionComplete", {'entity': ('entity', id), 'player': ('player', 3),
                                                      'pbg': ('blueprint', 'entity', bp)})
    runner.step()
    assert json.loads(runner.scratch[f"{GAME}errors_000002.json"]) == [f"unknown landmark {library}"]


def test_a_veterancy_shaped_upgrade_no_civ_lists_is_reported_as_unknown(runner: Runner) -> None:
    runner.start()
    runner.step()
    veterancy(runner, 5, "unit_villager_1_eng", "upgrade_unit_new_unit_4_eng", ('entity', 100))
    runner.step()
    assert json.loads(runner.scratch[f"{GAME}errors_000002.json"]) == ["unknown upgrade upgrade_unit_new_unit_4_eng"]


def order(runner: Runner, n: int, id: str = "5"):
    return entities(runner, n).get(id, {}).get("order")


def test_a_units_order_follows_what_it_does(runner: Runner, world: World) -> None:
    runner.start()
    runner.step()
    assert order(runner, 1) == {"type": "idle"}
    steps = [
        ({}, (40, 0, 50), False, {"type": "move", "position": {"x": 40, "z": 50}}),
        ({}, (40, 0, 50), True, {"type": "attack_move"}),
        ({"ATTACK_COMMAND_TARGET": world.squads[7].entities[0]}, (60, 0, 60), False, {"type": "attack", "target": "7", "position": None}),
        ({"COMMITTED_ENTITY_MOVE_TARGET": 100}, (10, 0, 10), False, {"type": "move", "target": "100"}),
        # a builder's slots, as game_0091 read them
        ({"COMMITTED_ABILITY": 100, "COMMITTED_CONSTRUCT": 100}, None, False, {"type": "build"}),
        ({"COMMITTED_ABILITY": 300}, None, False, {"type": "ability", "target": "300"}),
        # a villager with a full load keeps its node in RESOURCE_DEPOSIT
        ({"RESOURCE_DEPOSIT": 300, "COMMITTED_RESOURCE_DROPOFF": 100, "COMMITTED_ENTITY_MOVE_TARGET": 100}, (10, 0, 10), False,
         {"type": "drop_off", "target": "100"}),
        # busy with something the slots don't name
        ({"CACHED_ATTACK_TARGET": 100}, None, False, None),
        ({}, None, False, {"type": "idle"}),
    ]
    for i, (targets, destination, attacks, expected) in enumerate(steps):
        runner.sim.set_targets(5, targets, destination, attacks)
        runner.step(8)
        sent = [entities(runner, n)["5"]["order"] for n in range(2 + 8 * i, 10 + 8 * i) if "order" in entities(runner, n).get("5", {})]
        assert sent == [expected], targets


def test_a_players_order_shows_before_the_units_own_tick(runner: Runner) -> None:
    runner.start()
    runner.step(5)  # squad 5's own tick, then every 8th
    runner.sim.set_targets(5, {}, (40, 0, 50))
    runner.fire_event("GE_SquadCommandIssued", {'squad': ('squad', 5)})
    runner.step(2)
    assert order(runner, 7) == {"type": "move", "position": {"x": 40, "z": 50}}


def test_a_garrisoned_unit_has_no_order(runner: Runner, world: World) -> None:
    runner.start()
    runner.step()
    world.squads[5].hold_entity = 100
    runner.step(8)
    assert [entities(runner, n)["5"]["order"] for n in range(2, 10) if "order" in entities(runner, n).get("5", {})] == [None]


def test_a_monk_lists_the_relic_it_carries(runner: Runner, world: World) -> None:
    world.add_entity(id=302, owner=None, bp="relic", pos=(25, 0, 25), health=0)
    monk = world.add_squad(id=6, owner=2, bp="unit_monk_3_fre", pos=(25, 0, 25))
    member = monk.entities[0]
    runner.sim.set_entity_state_model(member, "is_carrying_entity", 1)
    runner.sim.set_entity_state_model(member, "held_ability_target", 302)
    runner.start()
    runner.step()
    assert entities(runner, 1)["6"]["contents"] == {"302": True}
    assert "302" in entities(runner, 1)
    runner.sim.set_entity_state_model(member, "is_carrying_entity", 0)
    runner.sim.set_entity_state_model(member, "held_ability_target", member)  # what the key holds after a drop
    runner.fire_event("GE_AbilityExecuted", {'executer': ('entity', member)})
    runner.step()
    assert entities(runner, 2)["6"] == {"contents": None}


def test_a_scout_keeps_its_carcass_when_another_order_empties_the_slot(runner: Runner, world: World) -> None:
    deer = world.add_squad(id=9, owner=None, bp="gaia_huntable_deer_corpse", pos=(25, 0, 25), health=0).entities[0]
    scout = world.add_squad(id=6, owner=1, bp="unit_scout_1_eng", pos=(25, 0, 25))
    runner.sim.set_entity_state_model(scout.entities[0], "is_carrying_entity", 1)
    runner.sim.set_targets(6, {"COMMITTED_ABILITY": deer}, (10, 0, 10))
    runner.start()
    runner.step()
    first = entities(runner, 1)["6"]
    assert first["contents"] == {str(deer): True}
    assert first["order"] == {"type": "move", "position": {"x": 10, "z": 10}}  # not the pickup, which is done
    runner.sim.set_targets(6, {}, (40, 0, 40))
    runner.sim.set_pos(9, (30, 0, 25))
    runner.step(16)
    assert not any("contents" in entities(runner, n).get("6", {}) for n in range(2, 18))
    assert any(entities(runner, n).get(str(deer)) == {"position": {"x": 30}} for n in range(2, 18))


def test_a_gatherer_sends_what_it_carries_until_it_drops_it_off(world: World) -> None:
    runner, sim = gathering_runner(world)
    sim.command(1, "gather", squad=6, node=301)
    runner.step(200)
    loads = [entities(runner, n)["6"]["carried_resources"] for n in range(2, 202) if "carried_resources" in entities(runner, n).get("6", {})]
    wood = [load and load["wood"] for load in loads]
    dropped = wood.index(None)
    assert wood[:dropped] == sorted(wood[:dropped]) and wood[dropped - 1] == 10
    assert "carried_resources" not in entities(runner, 1)["6"]


def test_a_holy_site_names_its_owner_and_who_is_capturing_it(runner: Runner, world: World) -> None:
    world.add_entity(id=304, owner=None, bp="holy_site", pos=(60, 0, -60), health=0)
    runner.start()
    runner.step()
    assert not {"owner", "capture"} & entities(runner, 1)["304"].keys()
    runner.sim.set_capture(304, 2, 0.504)
    runner.step(8)
    runner.sim.set_capture(304, 2, 1)
    runner.step(8)
    assert [entities(runner, n)["304"] for n in range(2, 18) if "304" in entities(runner, n)] == [
        {"capture": {"2": 0.5}}, {"owner": "2", "capture": None}]


@pytest.mark.parametrize("name, ground", [
    # a cliff with the trees that stand above it, blocked too but on flat ground
    ("cliff", ["...###.......", "...###.......", "...###......."]),
    ("river", ["..~===~......", ".~===~.......", "..~~~~......."]),
])
def test_the_terrain_file_tells_cliffs_from_trees_and_deep_water_from_shallow(name: str, ground: list) -> None:
    """Cells recorded in game_0091 as [cell type, blocked, height]: 5 rows of 15, the outer ones only as neighbours
    (the river's rows aren't adjacent)."""
    cells = json.loads((Path(__file__).parent / "terrain_game_0091.json").read_text(encoding="utf-8"))[name]
    world = World(width=60, length=20)
    world.add_player(id=1, local=True)
    world.add_squad(owner=1, bp="unit_villager_1_eng")

    def terrain(x: float, z: float):
        kind, blocked, height = cells[int((z + 10) // 4)][int((x + 30) // 4)]
        return kind, height, not blocked

    world.terrain = terrain
    runner = Runner(MOD_ROOT, "winconditions/aoe4ai2.scar", world)
    runner.start()
    assert runner.scratch[f"{GAME}terrain.json"] == "{}"
    runner.step()
    text = runner.scratch[f"{GAME}terrain.json"]
    assert schema_errors("terrain.json", text) == []
    written = json.loads(text)
    assert [row[1:-1] for row in written["ground"][1:-1]] == ground
    assert written["cell"] == 4 and written["height"] == [[int(h + 0.5) for _, _, h in row] for row in cells]


def test_a_large_maps_terrain_is_spread_over_ticks(runner: Runner) -> None:
    runner.start()
    runner.step(7)  # 300 x 400 m: 7500 cells, 1000 a tick
    assert runner.scratch[f"{GAME}terrain.json"] == "{}"
    runner.step()
    assert len(json.loads(runner.scratch[f"{GAME}terrain.json"])["ground"]) == 100


GROUPS = """
local function units(...) local g = SGroup_Create("units" .. table.concat({...}, "_")) for _, id in ipairs({...}) do SGroup_Add(g, Squad_FromID(id)) end return g end
local function things(...) local g = EGroup_Create("things" .. table.concat({...}, "_")) for _, id in ipairs({...}) do EGroup_Add(g, Entity_FromID(id)) end return g end
"""


def script(runner: Runner, seq: int, text: str) -> None:
    runner.scratch[f"{GAME}cmd_{seq}_1.scar"] = GROUPS + text
    runner.step()
    n = len([p for p in runner.scratch if p.startswith(f"{GAME}tick_")])
    assert f"{GAME}errors_{n:06d}.json" not in runner.scratch, runner.scratch[f"{GAME}errors_{n:06d}.json"]


def sent_values(runner: Runner, id: str, field: str, start: int, end: int) -> list:
    return [entities(runner, n)[id][field] for n in range(start, end) if field in entities(runner, n).get(id, {})]


def test_a_scripts_orders_are_pending_until_the_unit_gets_to_them(runner: Runner, world: World) -> None:
    runner.start()
    runner.step()
    assert "pending_orders" not in entities(runner, 1)["5"]
    move, gather = {"type": "move", "position": {"x": 40, "z": 50}}, {"type": "gather", "target": "300"}
    runner.sim.set_targets(5, {"COMMITTED_RESOURCE_DEPOSIT": 300})  # already at the node it is to come back to
    runner.step(8)
    script(runner, 0, """AoE4AI_NoteOrder(units(5), "move", World_Pos(40, 0, 50), false)
AoE4AI_NoteOrder(units(5), "gather", things(300), true)
AoE4AI_NoteOrder(units(5), "garrison", things(100), true)""")
    assert entities(runner, 10)["5"]["pending_orders"] == [move, gather, {"type": "garrison", "target": "100"}]
    runner.step(8)
    assert sent_values(runner, "5", "pending_orders", 11, 19) == []  # not taken for the gather that waits
    runner.sim.set_targets(5, {}, (42, 0, 50))  # its place in the group
    runner.step(8)
    runner.sim.set_targets(5, {"COMMITTED_RESOURCE_DEPOSIT": 300})
    runner.step(8)
    assert sent_values(runner, "5", "pending_orders", 19, 35) == [
        [gather, {"type": "garrison", "target": "100"}], [{"type": "garrison", "target": "100"}]]
    # one that isn't queued replaces them, and one the unit never starts goes once it stands idle
    script(runner, 1, 'AoE4AI_NoteOrder(units(5), "build", World_Pos(1, 0, 1), false)')
    assert entities(runner, 35)["5"]["pending_orders"] == [{"type": "build", "position": {"x": 1, "z": 1}}]
    runner.sim.set_targets(5, {})
    runner.step(24)
    assert sent_values(runner, "5", "pending_orders", 36, 60) == [[]]


def test_a_scouts_queued_orders_stay_known_while_it_brings_in_its_deer(runner: Runner, world: World) -> None:
    """Shapes from game_0096, 50094 from 9477 to 9902: the kill, the delivery nobody ordered, and the queued move."""
    world.add_entity(id=302, owner=None, bp="gaia_huntable_deer_corpse", pos=(25, 0, 25), health=0)
    world.squads[5].bp = "unit_scout_1_eng"
    member = world.squads[5].entities[0]
    runner.start()
    runner.step()
    script(runner, 0, """AoE4AI_NoteOrder(units(5), "attack", things(302), false)
AoE4AI_NoteOrder(units(5), "move", World_Pos(30, 0, -100), true)""")
    runner.sim.set_targets(5, {"ATTACK_COMMAND_TARGET": 302})
    runner.step(16)
    runner.sim.set_entity_state_model(member, "is_carrying_entity", 1)
    runner.sim.set_targets(5, {"COMMITTED_ABILITY": 302}, (31, 0, -129))
    runner.step(16)
    move = [{"type": "move", "position": {"x": 30, "z": -100}}]
    assert sent_values(runner, "5", "pending_orders", 3, 35) == [move]
    runner.sim.set_entity_state_model(member, "is_carrying_entity", 0)
    runner.sim.set_targets(5, {}, (30, 0, -100))
    runner.step(16)
    assert sent_values(runner, "5", "pending_orders", 35, 51) == [[]]


def test_a_garrison_order_shows_as_one_and_is_taken_up(runner: Runner, world: World) -> None:
    """Shapes from game_0092: 50076's order at 6902, its walk to the town center's middle, and inside at 6916."""
    runner.start()
    runner.step()
    script(runner, 0, """AoE4AI_NoteOrder(units(5), "garrison", things(100), false)
AoE4AI_NoteOrder(units(5), "move", World_Pos(40, 0, 50), true)""")
    x, _, z = world.entities[100].pos
    runner.sim.set_targets(5, {}, (x, 0, z))
    runner.step(8)
    move = [{"type": "move", "position": {"x": 40, "z": 50}}]
    assert sent_values(runner, "5", "order", 3, 11) == [{"type": "garrison", "target": "100"}]
    assert sent_values(runner, "5", "pending_orders", 3, 11) == [move]
    world.squads[5].hold_entity = 100
    runner.sim.set_targets(5, {})
    runner.step(24)
    assert sent_values(runner, "5", "pending_orders", 11, 35) == [[]]  # the game never does the move (game_0096)
    # sent in from a list that ends with it, and inside before any read of the walk
    world.squads[5].hold_entity = None
    script(runner, 1, 'AoE4AI_NoteOrder(units(5), "garrison", things(100), false)')
    world.squads[5].hold_entity = 100
    runner.step(8)
    assert entities(runner, 35)["5"]["pending_orders"] == [{"type": "garrison", "target": "100"}]
    assert sent_values(runner, "5", "pending_orders", 36, 44) == [[]]


@pytest.mark.parametrize("later, expected", [
    ({"destination": (-120.5, 0, -2.5)}, [None]),  # the order at 7760, neither the last one's spot nor the next's
    ({"targets": {"COMMITTED_RESOURCE_DEPOSIT": 300}}, [None]),
    ({"destination": (-180, 0, -75)}, [[]]),  # the next in turn, as at 7411
    ({"destination": (-100, 0, 5)}, []),  # still at it
])
def test_an_order_no_event_named_the_unit_for_makes_its_pending_ones_unknown(runner: Runner, later: dict, expected: list) -> None:
    """A group click names one squad (game_0092, tick 7757): the others show it only in their own order."""
    runner.start()
    runner.step()
    script(runner, 0, """AoE4AI_NoteOrder(units(5), "move", World_Pos(-100, 0, 5), false)
AoE4AI_NoteOrder(units(5), "move", World_Pos(-180, 0, -75), true)""")
    runner.sim.set_targets(5, {}, (-100, 0, 5))
    runner.step(16)
    assert sent_values(runner, "5", "pending_orders", 3, 19) == [[{"type": "move", "position": {"x": -180, "z": -75}}]]
    runner.sim.set_targets(5, later.get("targets", {}), later.get("destination"))
    runner.step(8)
    assert sent_values(runner, "5", "pending_orders", 19, 27) == expected


def test_work_a_gatherer_goes_on_to_by_itself_keeps_its_pending_orders(runner: Runner) -> None:
    runner.start()
    runner.step()
    script(runner, 0, """AoE4AI_NoteOrder(units(5), "gather", things(300), false)
AoE4AI_NoteOrder(units(5), "move", World_Pos(40, 0, 50), true)""")
    for targets in ({"COMMITTED_RESOURCE_DEPOSIT": 300}, {"COMMITTED_RESOURCE_DROPOFF": 100}, {"COMMITTED_RESOURCE_DEPOSIT": 300}):
        runner.sim.set_targets(5, targets)
        runner.step(16)
    assert sent_values(runner, "5", "pending_orders", 3, 51) == [[{"type": "move", "position": {"x": 40, "z": 50}}]]


@pytest.mark.parametrize("rally, known", [("script", True), ("none", True), ("hand", False), ("hand, then script", True),
                                          ("script, then shifted by hand", False)])
def test_a_new_units_orders_are_known_unless_its_rally_was_set_by_hand(runner: Runner, world: World, rally: str, known: bool) -> None:
    """Shapes from game_0092, 5224 to 5317: made by the building whose queue got shorter, walks to its
    rally, then follows the move a script queued behind it."""
    world.entities[101].queue.append(QueueItem('squad', "unit_spearman_2_eng", remaining=99))
    runner.start()
    runner.step()
    for by in rally.split(", then "):
        if by == "script":
            runner.sim.set_rally(101, (30, 0, 30))
            script(runner, 0, 'AoE4AI_NoteOrder(things(101), "rally", World_Pos(30, 0, 30))')
        elif by == "shifted by hand":
            rally_click(runner, runner.ctx.h.position(60, 0, 30))
        elif by == "hand":
            rally_order(runner, runner.ctx.h.position(50, 0, 30))
        runner.step(16)
    x, _, z = world.entities[101].pos
    world.entities[101].queue.clear()
    world.add_squad(id=40, owner=1, bp="unit_spearman_2_eng", pos=(x + 6, 0, z))
    runner.sim.set_targets(40, {}, (30, 0, 30))
    runner.fire_event("GE_BuildItemComplete", {'pbg': ('blueprint', 'squad', "unit_spearman_2_eng"),
                                               'player': ('player', 1), 'spawnedSquad': ('squad', 40)})
    runner.step()
    n = len(ticks_written(runner))
    assert entities(runner, n)["40"].get("pending_orders") == ([] if known else None)
    move = [{"type": "move", "position": {"x": -165, "z": -25}}]
    runner.step(15)
    script(runner, int("script" in rally), 'AoE4AI_NoteOrder(units(40), "move", World_Pos(-165, 0, -25), true)')
    runner.step(16)  # still on its way to the rally point
    assert sent_values(runner, "40", "pending_orders", n + 1, n + 33) == ([move] if known else [])
    runner.sim.set_targets(40, {}, (-165, 0, -25))
    runner.step(8)
    assert sent_values(runner, "40", "pending_orders", n + 33, n + 41) == ([[]] if known else [])


def test_units_made_on_one_tick_belong_to_the_nearest_building(runner: Runner, world: World) -> None:
    world.add_entity(id=102, owner=1, bp="building_unit_infantry_control_eng", pos=(-50, 0, 12))
    world.add_entity(id=103, owner=1, bp="building_unit_infantry_control_eng", pos=(-50, 0, 0))
    for id in (102, 103):
        world.entities[id].queue.append(QueueItem('squad', "unit_spearman_2_eng", remaining=99))
    runner.start()
    runner.step()
    rally_click(runner, runner.ctx.h.position(50, 0, 30), 103)
    runner.step()
    for id in (102, 103):
        world.entities[id].queue.clear()
    world.add_squad(id=41, owner=1, bp="unit_spearman_2_eng", pos=(-50, 0, 18.4))
    world.add_squad(id=42, owner=1, bp="unit_spearman_2_eng", pos=(-50, 0, -6.4))
    for id in (41, 42):
        runner.fire_event("GE_BuildItemComplete", {'pbg': ('blueprint', 'squad', "unit_spearman_2_eng"),
                                                   'player': ('player', 1), 'spawnedSquad': ('squad', id)})
    runner.step()
    new = entities(runner, 3)
    assert new["41"]["pending_orders"] == [] and "pending_orders" not in new["42"]


def test_a_players_order_makes_the_pending_ones_unknown_until_a_script_replaces_them(runner: Runner) -> None:
    runner.start()
    runner.sim.set_targets(5, {"COMMITTED_CONSTRUCT": 100})
    move = 'AoE4AI_NoteOrder(units(5), "move", World_Pos(40, 0, 50), %s)'
    script(runner, 0, move % "false")
    runner.fire_event("GE_SquadCommandIssued", {'squad': ('squad', 5)})
    runner.step()
    assert entities(runner, 2)["5"]["pending_orders"] is None
    script(runner, 1, move % "true")  # behind orders nobody knows
    assert sent_values(runner, "5", "pending_orders", 3, 4) == []
    script(runner, 2, move % "false")
    assert entities(runner, 4)["5"]["pending_orders"] == [{"type": "move", "position": {"x": 40, "z": 50}}]


def test_a_dead_units_orders_go_with_it(runner: Runner) -> None:
    runner.start()
    script(runner, 0, 'AoE4AI_NoteOrder(units(5), "move", World_Pos(40, 0, 50), false)')
    runner.sim.destroy_squad(5)
    runner.step()
    assert runner.env.lua.eval('next(AOE4AI_ORDERS)') is None


def test_a_building_lists_the_orders_for_its_new_units_apart_from_its_rally(runner: Runner) -> None:
    runner.start()
    runner.sim.set_rally(101, (30, 0, 30))
    script(runner, 0, 'AoE4AI_SetUnitOrders(things(101), {{"move", World_Pos(40, 0, 50)}, {"gather", things(300)}})')
    assert entities(runner, 1)["101"]["unit_orders"] == [
        {"type": "move", "position": {"x": 40, "z": 50}}, {"type": "gather", "target": "300"}]
    assert entities(runner, 1)["101"]["rally"] == {"position": {"x": 30, "z": 30}}
    script(runner, 1, 'AoE4AI_SetUnitOrders(things(101), {{"gather", things(300)}})')
    assert entities(runner, 2)["101"] == {"unit_orders": [{"type": "gather", "target": "300"}]}
    script(runner, 2, 'AoE4AI_SetUnitOrders(things(101), {})')
    assert entities(runner, 3)["101"] == {"unit_orders": None}
    script(runner, 3, 'AoE4AI_SetUnitOrders(things(101), {{"gather", things(300)}})')
    runner.sim.destroy_entity(101)
    runner.step()
    assert runner.env.lua.eval('next(AOE4AI_ORDERS)') is None


def finish(runner: Runner, *made: tuple) -> None:
    """Each (squad, building) comes out on one tick: every queue is shorter by the first event, as in game_0092."""
    world = runner.world
    for _, building in made:
        world.entities[building].queue.pop(0)
    for squad, building in made:
        x, _, z = world.entities[building].pos
        world.add_squad(id=squad, owner=1, bp="unit_spearman_2_eng", pos=(x + 6, 0, z))
    for squad, _ in made:
        runner.fire_event("GE_BuildItemComplete", {'pbg': ('blueprint', 'squad', "unit_spearman_2_eng"),
                                                   'player': ('player', 1), 'spawnedSquad': ('squad', squad)})


def enqueue(runner: Runner, building: int, n: int = 1) -> None:
    runner.world.entities[building].queue.extend(QueueItem('squad', "unit_spearman_2_eng", remaining=99) for _ in range(n))


def sent_to(runner: Runner, squad: int) -> list:
    """The orders sent to a squad, (command or call, target, queued). The group is refilled for each unit, so take
    them before the next one's are sent."""
    out = []
    for c in runner.commands:
        if c.name == "LocalCommand_SquadMovePos":
            out.append(("move", c.args[2], c.args[3]))
        elif c.name == "LocalCommand_SquadEntity":
            out.append((c.args[2], None, c.args[4]))
    runner.commands.clear()
    assert not out or runner.env.lua.eval('Squad_GetID(SGroup_GetSpawnedSquadAt(SGroup_CreateIfNotFound("aoe4ai_new_unit"), 1))') == squad
    return out


def errors_of(runner: Runner) -> list:
    return [e for f in sorted(runner.scratch) if "errors_" in f for e in json.loads(runner.scratch[f])]


UNIT_ORDERS = 'AoE4AI_SetUnitOrders(things(101), {{"move", World_Pos(40, 0, 50)}, {"gather", things(300)}, {"garrison", things(100)}})'
MOVE, GATHER, GARRISON = ("move", (40, 0, 50), True), ("SCMD_Gather", None, True), ("SCMD_Load", None, True)


def test_a_building_gives_every_unit_the_orders_set_once(runner: Runner) -> None:
    runner.start()
    runner.sim.set_rally(101, (30, 0, 30))
    script(runner, 0, 'AoE4AI_NoteOrder(things(101), "rally", World_Pos(30, 0, 30))\n' + UNIT_ORDERS)
    runner.step(2400)  # 5 minutes with no word to the building
    for squad in (40, 41, 42):  # 42 comes out of a queue with one more in it
        enqueue(runner, 101, 1 if squad == 40 else 2)
        runner.step()
        finish(runner, (squad, 101))
        runner.sim.set_targets(squad, {}, (30, 0, 30))
        runner.step()
        n = max(json.loads(text)["tick"] for path, text in runner.scratch.items() if "tick_" in path)
        assert entities(runner, n)[str(squad)]["pending_orders"] == [
            {"type": "move", "position": {"x": 40, "z": 50}}, {"type": "gather", "target": "300"},
            {"type": "garrison", "target": "100"}]
        runner.step()
        assert sent_to(runner, squad) == []  # the walk to the rally point shows only now
        runner.step()
        assert sent_to(runner, squad) == [MOVE, GATHER, GARRISON]
        runner.step(20)
        assert sent_to(runner, squad) == []
    assert errors_of(runner) == []


def test_two_buildings_on_one_tick_each_give_their_own_orders(runner: Runner, world: World) -> None:
    world.add_entity(id=102, owner=1, bp="building_unit_infantry_control_eng", pos=(60, 0, 40))
    runner.start()
    script(runner, 0, """AoE4AI_SetUnitOrders(things(101), {{"move", World_Pos(40, 0, 50)}})
AoE4AI_SetUnitOrders(things(102), {{"move", World_Pos(80, 0, 90)}})""")
    for id in (101, 102):
        enqueue(runner, id)
    runner.step()
    finish(runner, (40, 101), (41, 102))
    runner.step()
    n = len(ticks_written(runner))
    assert [entities(runner, n)[s]["pending_orders"][0]["position"]["x"] for s in ("40", "41")] == [40, 80]
    runner.step(2)
    assert sorted(c.args[2] for c in runner.commands) == [(40, 0, 50), (80, 0, 90)]


@pytest.mark.parametrize("change, given", [("replace", [("move", (70, 0, 70), True)]), ("clear", []), ("script rally", []),
                                           ("hand rally", []), ("rally, then set", [MOVE])])
def test_new_orders_or_a_new_rally_replace_a_buildings_unit_orders(runner: Runner, change: str, given: list) -> None:
    runner.start()
    script(runner, 0, UNIT_ORDERS)
    rally = 'AoE4AI_NoteOrder(things(101), "rally", World_Pos(30, 0, 30))\n'
    if change == "hand rally":
        rally_order(runner, runner.ctx.h.position(50, 0, 30))
        runner.step()
    else:
        script(runner, 1, {
            "replace": 'AoE4AI_SetUnitOrders(things(101), {{"move", World_Pos(70, 0, 70)}})',
            "clear": 'AoE4AI_SetUnitOrders(things(101), {})', "script rally": rally,
            "rally, then set": rally + 'AoE4AI_SetUnitOrders(things(101), {{"move", World_Pos(40, 0, 50)}})'}[change])
    enqueue(runner, 101)
    runner.step()
    finish(runner, (40, 101))
    runner.step(4)
    assert sent_to(runner, 40) == given
    assert errors_of(runner) == []


def test_an_order_whose_target_is_gone_is_skipped_and_reported_once(runner: Runner) -> None:
    runner.start()
    script(runner, 0, UNIT_ORDERS)
    runner.sim.destroy_entity(300)
    for squad in (40, 41):
        enqueue(runner, 101)
        runner.step()
        finish(runner, (squad, 101))
        runner.step(3)
        assert sent_to(runner, squad) == [MOVE, GARRISON]
        assert [o["type"] for o in sent_values(runner, str(squad), "pending_orders", 1, len(ticks_written(runner)) + 1)[0]] == [
            "move", "garrison"]
    assert errors_of(runner) == ["unit_orders of player 1: skipped gather, its target 300 is gone"]


def test_a_unit_no_building_can_be_told_for_gets_no_orders_and_an_error(runner: Runner, world: World) -> None:
    runner.start()
    script(runner, 0, UNIT_ORDERS)
    world.add_squad(id=40, owner=1, bp="unit_spearman_2_eng", pos=(6, 0, 40))
    runner.fire_event("GE_BuildItemComplete", {'pbg': ('blueprint', 'squad', "unit_spearman_2_eng"),
                                               'player': ('player', 1), 'spawnedSquad': ('squad', 40)})
    runner.step(4)
    assert sent_to(runner, 40) == []
    assert errors_of(runner) == ["unit_orders of player 1: can't tell which building made 40, so it gets none"]


def test_an_order_to_a_new_unit_keeps_its_buildings_from_it(runner: Runner) -> None:
    runner.start()
    script(runner, 0, UNIT_ORDERS)
    enqueue(runner, 101)
    runner.step()
    finish(runner, (40, 101))
    runner.fire_event("GE_SquadCommandIssued", {'squad': ('squad', 40)})
    runner.step(4)
    assert sent_to(runner, 40) == []


@pytest.mark.parametrize("order, error", [
    ('{"attack_move", World_Pos(1, 0, 2)}', "can't be given attack_move"), ('{"gather", World_Pos(1, 0, 2)}', "needs a position"),
    ('{"move", things(300)}', "needs a position"), ('{"attack", World_Pos(1, 0, 2)}', "needs a position")])
def test_unit_orders_the_mod_cant_send_are_refused_when_set(runner: Runner, order: str, error: str) -> None:
    runner.start()
    runner.scratch[f"{GAME}cmd_0_1.scar"] = GROUPS + f"AoE4AI_SetUnitOrders(things(101), {{{order}}})"
    runner.step()
    [reported] = errors_of(runner)
    assert reported.startswith("cmd_0_1: order 1: ") and error in reported
    assert runner.env.lua.eval('next(AOE4AI_ORDERS)') is None


def test_unit_orders_are_refused_with_the_tick_export_off(runner: Runner) -> None:
    runner.datastores["aoe4ai_recorder"] = {"enable_tick_export": False}
    runner.start()
    runner.scratch[f"{GAME}cmd_0_1.scar"] = GROUPS + UNIT_ORDERS
    runner.step()
    assert "[AOE4AI] command error cmd_0_1: no unit would get these orders: enable_tick_export is off" in runner.prints
    assert runner.env.lua.eval('next(AOE4AI_ORDERS)') is None


def explored(runner: Runner, start: int, end: int, player: str = "1") -> dict:
    """The rows a reader of these ticks holds."""
    rows = {}
    for n in range(start, end):
        rows |= json.loads(runner.scratch[f"{GAME}tick_{n:03d}.json"]).get("players", {}).get(player, {}).get("explored", {})
    return rows


def test_a_team_keeps_the_ground_it_has_seen_and_a_late_reader_gets_all_of_it(runner: Runner, world: World) -> None:
    looks = []

    def sees(x0: float):
        def seen(player: int, x: float, z: float) -> bool:
            looks.append(player)
            return player == 1 and x0 <= x < x0 + 40 and z < -190
        return seen

    world.sees_ground = sees(-150)
    runner.start()
    runner.step(32)
    # 300 x 400 m in 8 m cells: 38 columns whose first middle is x -148, 50 rows from z -196
    assert explored(runner, 1, 33) == {"0": "11111" + "0" * 33}
    assert explored(runner, 1, 33, "2") == {}
    assert len(looks) == 2 * 38 * 50  # each team at each cell, once
    world.sees_ground = sees(-110)
    runner.step(32)
    assert explored(runner, 33, 65) == {"0": "1" * 10 + "0" * 28}
    # half a ring, with nothing new in it
    runner.step(192)
    assert explored(runner, 128, 256) == {"0": "1" * 10 + "0" * 28}


def test_a_wholly_explored_map_isnt_looked_at_again(runner: Runner, world: World) -> None:
    looks = []
    world.sees_ground = lambda player, x, z: looks.append(player) or True
    runner.start()
    runner.step(32)
    assert len(looks) == 2 * 38 * 50 and explored(runner, 1, 33) == {str(row): "1" * 38 for row in range(50)}
    runner.step(40)
    assert len(looks) == 2 * 38 * 50
