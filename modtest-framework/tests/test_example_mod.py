"""End-to-end tests of gamemod/aoe4ai2 (the recorder) over several ticks: start, change the
World, step, assert on what the mod wrote to scratch. This is the model for mod tests."""

import json
from pathlib import Path

import pytest

from jsonschema import Draft202012Validator

from modtest import Runner, World
from modtest.sim import Simulator

MOD_ROOT = Path(__file__).resolve().parents[2] / "gamemod" / "aoe4ai2" / "assets" / "scar"
# dynimport.scar loadfiles from this Windows directory; the runner maps it to the mod root
DYNIMPORT_PREFIX = "C:/Users/ghoop/Desktop/modwork/aoe4-ai/gamemod/aoe4ai2/assets/scar/"
GAME = "aoe4ai/game_0001/"


@pytest.fixture
def world() -> World:
    world = World(width=300, length=400)
    world.add_player(id=1, name="Me", race="english", team=1, local=True, start=(10, 0, 10),
                     resources={'food': 200, 'wood': 150, 'gold': 100, 'stone': 0, 'popcap': 20},
                     population=6, max_population=200, age=1)
    world.add_player(id=2, name="Bot", race="french", team=2)
    world.add_entity(id=100, owner=1, bp="building_town_center_eng", pos=(10, 0, 10), health=2500)
    world.add_squad(id=5, owner=1, bp="unit_villager_1_eng", pos=(12, 0, 12), health=50)
    world.add_squad(id=7, owner=2, bp="unit_knight_3_eng", pos=(60, 0, 60), health=180)
    world.add_entity(id=300, owner=None, bp="resource_gold_deposit", pos=(20, 0, 20), resources={'gold': 900})
    world.add_entity(id=301, owner=None, bp="tree_ponytail", pos=(30, 0, 30), resources={'wood': 100})
    return world


SCHEMA = json.loads((MOD_ROOT.parents[1] / "recorder.schema.json").read_text(encoding="utf-8"))


def schema_errors(name: str, text: str) -> list:
    """Where a recorder file breaks recorder.schema.json, the contract with the harness's game shim."""
    kind = "tick" if name.startswith("tick_") else name.removesuffix(".json")
    validator = Draft202012Validator({"$ref": f"#/$defs/{kind}", **SCHEMA})
    return [f"{name}: {e.json_path}: {e.message}" for e in validator.iter_errors(json.loads(text))]


@pytest.fixture
def runner(world: World):
    runner = Runner(MOD_ROOT, "winconditions/aoe4ai2.scar", world, prefixes={DYNIMPORT_PREFIX: MOD_ROOT})
    yield runner
    # every test also checks that what it made the recorder write fits the schema
    files = {path.removeprefix(GAME): text for path, text in runner.scratch.items() if path.startswith(GAME)}
    assert [e for name, text in files.items() for e in schema_errors(name, text)] == []


def tick(runner: Runner, n: int) -> dict:
    return json.loads(runner.scratch[f"{GAME}tick_{n:06d}.json"])


def test_entry_file_imports_and_registers_its_modules(runner: Runner) -> None:
    runner.start()
    assert runner.modules == ["AoE4AI", "Mod"]
    assert runner.env.imported == ["utils/dynimport.scar"]
    assert runner.env.game_imports == ["cardinal.scar", "scarutil.scar", "gamemodes/standard_mode.scar"]


def test_start_writes_lobby_and_initial_state(runner: Runner) -> None:
    runner.start()
    assert runner.scratch["aoe4ai/last_game.txt"] == "1"
    lobby = json.loads(runner.scratch[f"{GAME}lobby.json"])
    assert lobby["local_player"] == 1
    assert lobby["map"] == {"width": 300, "length": 400}
    assert [p["name"] for p in lobby["players"]] == ["Me", "Bot"]
    assert lobby["players"][1] == {"id": 2, "name": "Bot", "race": "french", "team": 2}
    init = json.loads(runner.scratch[f"{GAME}init.json"])
    me, bot = init["players"]
    assert me["resources"] == {"food": 200, "wood": 150, "gold": 100, "stone": 0, "popcap": 20}
    assert me["start"] == {"x": 10, "y": 0, "z": 10}
    assert me["squads"] == [{"id": 5, "bp": "unit_villager_1_eng", "pos": {"x": 12, "y": 0, "z": 12}, "health": 50}]
    assert me["entities"][0]["id"] == 100
    assert "resources" not in bot
    assert [w["id"] for w in init["world_entities"]] == [300, 301]
    assert runner.prints[0].startswith("[AOE4AI] recording to scratch:aoe4ai/game_0001/")


def test_first_tick_holds_every_visible_item(runner: Runner) -> None:
    runner.start()
    assert not any(k.startswith(f"{GAME}tick_") for k in runner.scratch)
    runner.step()
    first = tick(runner, 1)
    assert first["tick"] == 1
    assert first["gt"] == 0.125
    assert first["squads"]["7"] == {"owner": 2, "bp": "unit_knight_3_eng", "x": 60, "z": 60, "hp": 180,
                                    "gather_target": False, "res": 0, "vis": True}
    assert first["entities"]["300"]["res"] == 900
    assert first["trees"] == {"301": {"bp": "tree_ponytail", "x": 30, "z": 30, "res": 100}}


def test_hidden_squad_sends_vis_false_once(runner: Runner, world: World) -> None:
    runner.start()
    runner.step()
    runner.sim.set_visible(7, player=1, visible=False)
    runner.step()
    assert tick(runner, 2)["squads"] == {"7": {"vis": False}}
    runner.sim.set_pos(7, (61, 0, 61))
    runner.step()
    assert "squads" not in tick(runner, 3)
    assert tick(runner, 3) == {"gt": 0.375, "tick": 3}


def test_moved_squad_sends_only_changed_fields(runner: Runner, world: World) -> None:
    runner.start()
    runner.step()
    runner.sim.set_pos(7, (62.3, 0, 60))
    runner.step()
    assert tick(runner, 2)["squads"] == {"7": {"x": 62.5}}


def test_destroyed_squad_in_sight_is_null(runner: Runner, world: World) -> None:
    runner.start()
    runner.step()
    runner.sim.destroy_squad(7)
    runner.step()
    assert tick(runner, 2)["squads"] == {"7": None}


def test_squad_spawned_by_the_world_appears_with_all_fields(runner: Runner, world: World) -> None:
    runner.start()
    runner.step(2)
    world.add_squad(id=9, owner=1, bp="unit_archer_2_eng", pos=(14, 0, 14), health=70)
    runner.step()
    assert tick(runner, 3)["squads"] == {"9": {"owner": 1, "bp": "unit_archer_2_eng", "x": 14, "z": 14, "hp": 70,
                                              "gather_target": False, "res": 0, "vis": True}}


def test_events_fired_by_the_test_land_in_the_next_tick(runner: Runner) -> None:
    runner.start()
    runner.step()
    runner.fire_event("GE_SquadKilled", {'victim': ('squad', 7), 'killer': ('entity', 100)})
    runner.fire_event("GE_Ping", {'sender': 1})
    runner.step()
    second = tick(runner, 2)
    # handles become their IDs, with the blueprint of each one in sight
    assert second["events"]["GE_SquadKilled"] == [{
        "victim": {"squad": 7, "bp": "unit_knight_3_eng"},
        "killer": {"entity": 100, "bp": "building_town_center_eng"},
    }]
    assert second["pings"] == [{"sender": 1}]
    assert "events" not in tick(runner, 1)


def test_an_event_naming_items_by_bare_id_tables_is_resolved(runner: Runner) -> None:
    """Event payloads in the game name items as {EntityID = n} and the like (game_0027)."""
    runner.start()
    runner.step()
    runner.fire_event("GE_EntityKilled", {'victim': {'EntityID': 300}, 'killerOwner': {'PlayerID': 2}})
    runner.step()
    assert tick(runner, 2)["events"]["GE_EntityKilled"] == [{
        "victim": {"entity": 300, "bp": "resource_gold_deposit"}, "killerOwner": {"player": 2},
    }]


def test_a_table_with_an_id_field_and_more_keeps_its_fields(runner: Runner) -> None:
    runner.start()
    runner.step()
    runner.fire_event("GE_EntityKilled", {'victim': {'EntityID': 300}, 'info': {'EntityID': 300, 'n': 2}})
    runner.step()
    assert tick(runner, 2)["events"]["GE_EntityKilled"][0]["info"] == {"EntityID": 300, "n": 2}


def test_an_event_naming_only_hidden_or_gone_items_is_dropped(runner: Runner) -> None:
    runner.start()
    runner.step()
    runner.sim.set_visible(7, player=1, visible=False)
    runner.fire_event("GE_SquadKilled", {'victim': {'SquadID': 7}, 'killer': {'EntityID': 999}})
    runner.step()
    assert "events" not in tick(runner, 2)


def test_a_hidden_item_in_a_visible_event_gives_only_its_id(runner: Runner) -> None:
    runner.start()
    runner.step()
    runner.sim.set_visible(7, player=1, visible=False)
    runner.fire_event("GE_SquadKilled", {'victim': ('squad', 5), 'killer': ('squad', 7)})
    runner.step()
    assert tick(runner, 2)["events"]["GE_SquadKilled"] == [{
        "victim": {"squad": 5, "bp": "unit_villager_1_eng"}, "killer": {"squad": 7},
    }]


def test_eight_ticks_are_one_game_second(runner: Runner) -> None:
    runner.start()
    runner.step(8)
    assert tick(runner, 8)["gt"] == 1.0
    assert len([k for k in runner.scratch if k.startswith(f"{GAME}tick_")]) == 8


###
# With the Simulator
###


def test_a_queued_villager_shows_up_in_the_recording_when_trained(world: World) -> None:
    """End to end: queue a unit, step until it's done, and the recorder's tick files show
    the GE_BuildItemComplete event and the new squad with every field."""
    # the wincondition's auto-queue prices the English villager every 8 s; 50 food buys only the
    # one queued here, so the auto-queue never adds another
    world.blueprints.override('squad', "unit_villager_1_eng", costs={'food': 50, 'popcap': 1, 'time': 20})
    sim = Simulator(world, ["accounting", "production"])
    runner = Runner(MOD_ROOT, "winconditions/aoe4ai2.scar", world, prefixes={DYNIMPORT_PREFIX: MOD_ROOT}, simulator=sim)
    sim.set_resource(1, 'food', 50)
    runner.start()
    runner.step()
    # the Abbasid villager is produced by any town-center and has base data; the English one has none
    sim.command(1, "train", building=100, squad="unit_villager_1_abb")
    runner.step(159)  # 20 s of train time
    assert world.players[1].resources['food'] == 0
    assert not any("squads" in tick(runner, n) for n in range(2, 161))
    runner.step()
    squad = world.squads[world.player_squads(1)[-1]]
    last = tick(runner, 161)
    assert last["gt"] == 20.125
    assert last["events"]["GE_BuildItemComplete"] == [{
        "executer": {"entity": 100, "bp": "building_town_center_eng"},
        "spawnedSquad": {"squad": squad.id, "bp": "unit_villager_1_abb"},
        "pbg": {"bp": "unit_villager_1_abb"},
    }]
    assert last["squads"] == {str(squad.id): {"owner": 1, "bp": "unit_villager_1_abb", "x": 10, "z": 10, "hp": 50,
                                              "gather_target": False, "res": 0, "vis": True}}
    assert world.players[1].population == 7


def test_a_gathering_villager_names_its_node(world: World) -> None:
    world.blueprints.override('squad', "unit_villager_1_abb", movement={'speed': 8}, gather={'rate': 1, 'capacity': 10})
    world.add_squad(id=6, owner=1, bp="unit_villager_1_abb", pos=(20, 0, 20), health=50)
    sim = Simulator(world, ["gathering"])
    runner = Runner(MOD_ROOT, "winconditions/aoe4ai2.scar", world, prefixes={DYNIMPORT_PREFIX: MOD_ROOT}, simulator=sim)
    runner.start()
    runner.step()
    assert tick(runner, 1)["squads"]["6"]["gather_target"] is False
    sim.command(1, "gather", squad=6, node=300)
    runner.step()
    assert tick(runner, 2)["squads"]["6"]["gather_target"] == 300


def test_a_villager_on_a_carcass_names_the_carcass_squad(world: World) -> None:
    world.blueprints.override('squad', "unit_villager_1_abb", movement={'speed': 8}, gather={'rate': 1, 'capacity': 10})
    world.add_squad(id=6, owner=1, bp="unit_villager_1_abb", pos=(20, 0, 20), health=50)
    sheep = world.add_squad(id=8, owner=1, bp="gaia_herdable_sheep", pos=(22, 0, 22), health=0)
    sim = Simulator(world, ["gathering"])
    sim.set_entity_resource(sheep.entities[0], 'food', 100)
    runner = Runner(MOD_ROOT, "winconditions/aoe4ai2.scar", world, prefixes={DYNIMPORT_PREFIX: MOD_ROOT}, simulator=sim)
    runner.start()
    runner.step()
    sim.command(1, "gather", squad=6, node=sheep.entities[0])
    runner.step()
    assert tick(runner, 2)["squads"]["6"]["gather_target"] == 8


def test_a_villager_on_a_world_animal_names_the_node(world: World) -> None:
    """A deer stays world-owned when killed, so it is polled as a node under its entity ID (game_0031)."""
    world.blueprints.override('squad', "unit_villager_1_abb", movement={'speed': 8}, gather={'rate': 1, 'capacity': 10})
    world.add_squad(id=6, owner=1, bp="unit_villager_1_abb", pos=(20, 0, 20), health=50)
    deer = world.add_squad(id=8, owner=None, bp="gaia_food_deer_corpse", pos=(22, 0, 22), health=0)
    carcass = deer.entities[0]
    sim = Simulator(world, ["gathering"])
    sim.set_entity_resource(carcass, 'food', 350)
    runner = Runner(MOD_ROOT, "winconditions/aoe4ai2.scar", world, prefixes={DYNIMPORT_PREFIX: MOD_ROOT}, simulator=sim)
    runner.start()
    runner.step()
    sim.command(1, "gather", squad=6, node=carcass)
    runner.step(24)
    assert tick(runner, 2)["squads"]["6"]["gather_target"] == carcass
    sends = [tick(runner, n)["entities"][str(carcass)]["res"] for n in range(3, 26)
             if "res" in tick(runner, n).get("entities", {}).get(str(carcass), {})]
    assert sends and sends[-1] < 350


def gathering_runner(world: World) -> tuple[Runner, Simulator]:
    world.blueprints.override('squad', "unit_villager_1_abb", movement={'speed': 8}, gather={'rate': 1, 'capacity': 10})
    world.add_squad(id=6, owner=1, bp="unit_villager_1_abb", pos=(30, 0, 28), health=50)
    sim = Simulator(world, ["gathering"])
    runner = Runner(MOD_ROOT, "winconditions/aoe4ai2.scar", world, prefixes={DYNIMPORT_PREFIX: MOD_ROOT}, simulator=sim)
    runner.start()
    runner.step()
    return runner, sim


def tree_sends(runner: Runner, ticks: range) -> list:
    return [tick(runner, n)["trees"] for n in ticks if "trees" in tick(runner, n)]


def test_a_tree_out_of_sight_is_sent_when_first_seen(runner: Runner) -> None:
    runner.sim.set_visible(301, player=1, visible=False)
    runner.start()
    runner.step(8)
    assert not any("trees" in tick(runner, n) for n in range(1, 9))
    runner.sim.set_visible(301, player=1, visible=True)
    runner.step(8)
    assert tree_sends(runner, range(9, 17)) == [{"301": {"bp": "tree_ponytail", "x": 30, "z": 30, "res": 100}}]


def test_a_seen_tree_nobody_gathers_is_not_reread(runner: Runner) -> None:
    runner.start()
    runner.step()
    runner.sim.set_entity_resource(301, 'wood', 40)
    runner.step(16)
    assert tree_sends(runner, range(2, 18)) == []


def test_a_gathered_tree_sends_its_wood_and_is_felled_when_empty(world: World) -> None:
    runner, sim = gathering_runner(world)
    assert tick(runner, 1)["trees"]["301"]["res"] == 100
    sim.command(1, "gather", squad=6, node=301)
    runner.step()
    sim.set_entity_resource(301, 'wood', 40)
    runner.step(8)
    sends = tree_sends(runner, range(3, 11))
    assert len(sends) == 1 and 30 < sends[0]["301"]["res"] <= 40  # the villager keeps chopping
    sim.set_entity_resource(301, 'wood', 0)
    runner.step(16)
    assert tree_sends(runner, range(11, 27))[-1:] == [{"301": None}]
    runner.step(8)
    assert tree_sends(runner, range(27, 35)) == []


def test_a_gathered_tree_destroyed_is_felled(world: World) -> None:
    runner, sim = gathering_runner(world)
    sim.command(1, "gather", squad=6, node=301)
    runner.step()
    sim.destroy_entity(301)
    runner.step(8)
    assert tree_sends(runner, range(3, 11)) == [{"301": None}]


def test_a_civ_progress_bar_is_read_only_for_its_race(world: World) -> None:
    world.add_player(id=3, name="Other", race="ottoman", team=1)
    runner = Runner(MOD_ROOT, "winconditions/aoe4ai2.scar", world, prefixes={DYNIMPORT_PREFIX: MOD_ROOT})
    runner.sim.set_state_model(1, "imperial_council_exp_ott", 40)
    runner.start()
    runner.step()
    assert "imperial_council_exp_ott" not in tick(runner, 1)["player"]["1"]


def test_the_ottoman_vizier_bar_is_sent_when_it_changes() -> None:
    world = World()
    world.add_player(id=1, name="Me", race="ottoman", team=1, local=True)
    runner = Runner(MOD_ROOT, "winconditions/aoe4ai2.scar", world, prefixes={DYNIMPORT_PREFIX: MOD_ROOT})
    runner.start()
    runner.step()
    assert tick(runner, 1)["player"]["1"]["imperial_council_exp_ott"] == 0
    runner.sim.set_state_model(1, "imperial_council_exp_ott", 30.4)
    runner.step()
    assert tick(runner, 2)["player"] == {"1": {"imperial_council_exp_ott": 30}}


def test_the_keep_count_is_read_for_every_race(world: World) -> None:
    runner = Runner(MOD_ROOT, "winconditions/aoe4ai2.scar", world, prefixes={DYNIMPORT_PREFIX: MOD_ROOT})
    runner.sim.set_state_model(1, "total_keep_count", 2)
    runner.start()
    runner.step()
    assert tick(runner, 1)["player"]["1"]["total_keep_count"] == 2


def test_a_bool_key_is_sent_as_one_or_zero() -> None:
    world = World()
    world.add_player(id=1, name="Me", race="chinese", team=1, local=True)
    runner = Runner(MOD_ROOT, "winconditions/aoe4ai2.scar", world, prefixes={DYNIMPORT_PREFIX: MOD_ROOT})
    runner.sim.set_state_model(1, "dynasty_2_was_completed_chi", True)
    runner.start()
    runner.step()
    player = tick(runner, 1)["player"]["1"]
    assert player["dynasty_2_was_completed_chi"] == 1
    assert player["dynasty_3_was_completed_chi"] == 0


def test_an_entity_target_key_is_sent_as_the_entity_id() -> None:
    world = World()
    world.add_player(id=1, name="Me", race="mongol", team=1, local=True)
    world.add_entity(id=100, owner=1, bp="building_town_center_mon", pos=(10, 0, 10), health=2500)
    runner = Runner(MOD_ROOT, "winconditions/aoe4ai2.scar", world, prefixes={DYNIMPORT_PREFIX: MOD_ROOT})
    runner.sim.set_state_model(1, "khan_active_spawner_mon", 100)
    runner.start()
    runner.step()
    assert tick(runner, 1)["player"]["1"]["khan_active_spawner_mon"] == 100


def test_a_building_sends_its_blueprints_state_keys(world: World) -> None:
    runner = Runner(MOD_ROOT, "winconditions/aoe4ai2.scar", world, prefixes={DYNIMPORT_PREFIX: MOD_ROOT})
    runner.sim.set_entity_state_model(100, "Relic_Count", 2)
    runner.start()
    runner.step()
    town_center = tick(runner, 1)["entities"]["100"]
    assert town_center["Relic_Count"] == 2
    assert "cistern_network_level_byz" not in town_center  # only a cistern reads it
    runner.sim.set_entity_state_model(100, "UI_Progress", 0.25)
    runner.step()
    assert tick(runner, 2)["entities"]["100"] == {"UI_Progress": 0.25}


def test_a_unit_without_state_keys_sends_none(runner: Runner) -> None:
    runner.start()
    runner.step()
    assert "Relic_Count" not in tick(runner, 1)["squads"]["7"]


def test_a_squad_sends_its_first_members_state_keys() -> None:
    world = World()
    world.add_player(id=1, name="Me", race="japanese_ha_sen", team=1, local=True)
    yatai = world.add_squad(id=6, owner=1, bp="unit_yatai_1_jpn_ha_sen", pos=(20, 0, 20), health=100)
    runner = Runner(MOD_ROOT, "winconditions/aoe4ai2.scar", world, prefixes={DYNIMPORT_PREFIX: MOD_ROOT})
    runner.sim.set_entity_state_model(yatai.entities[0], "yatai_farm_count", 3)
    runner.start()
    runner.step()
    assert tick(runner, 1)["squads"]["6"]["yatai_farm_count"] == 3


def test_a_gather_target_spawned_after_start_is_polled_as_a_node(world: World) -> None:
    world.blueprints.override('squad', "unit_villager_1_abb", movement={'speed': 8}, gather={'rate': 1, 'capacity': 10})
    world.add_squad(id=6, owner=1, bp="unit_villager_1_abb", pos=(20, 0, 20), health=50)
    sim = Simulator(world, ["gathering"])
    runner = Runner(MOD_ROOT, "winconditions/aoe4ai2.scar", world, prefixes={DYNIMPORT_PREFIX: MOD_ROOT}, simulator=sim)
    runner.start()
    runner.step()
    # a landmark's orchard, which isn't in the start-of-game node list
    orchard = sim.create_entity(None, "resource_cifte_orchard_ott", (22, 0, 22), health=0, resources={'food': 300})
    sim.command(1, "gather", squad=6, node=orchard.id)
    runner.step()
    assert tick(runner, 2)["squads"]["6"]["gather_target"] == orchard.id
    assert str(orchard.id) not in tick(runner, 2).get("entities", {})
    runner.step()
    assert tick(runner, 3)["entities"][str(orchard.id)]["res"] == 300


def test_a_node_in_sight_sends_res_only_at_a_refresh_while_gathered(world: World) -> None:
    world.blueprints.override('squad', "unit_villager_1_abb", movement={'speed': 8}, gather={'rate': 1, 'capacity': 10})
    world.add_squad(id=6, owner=1, bp="unit_villager_1_abb", pos=(20, 0, 20), health=50)
    sim = Simulator(world, ["gathering"])
    runner = Runner(MOD_ROOT, "winconditions/aoe4ai2.scar", world, prefixes={DYNIMPORT_PREFIX: MOD_ROOT}, simulator=sim)
    runner.start()
    runner.step()
    sim.set_entity_resource(300, 'gold', 850)  # nobody gathers it yet
    runner.step(16)
    assert not any("300" in tick(runner, n).get("entities", {}) for n in range(2, 18))
    sim.command(1, "gather", squad=6, node=300)
    runner.step(24)
    sends = [n for n in range(18, 42) if "res" in tick(runner, n).get("entities", {}).get("300", {})]
    assert 2 <= len(sends) <= 3
    assert all(b - a == 8 for a, b in zip(sends, sends[1:]))
    assert tick(runner, sends[-1])["entities"]["300"]["res"] < 850


def test_a_node_back_in_sight_sends_its_res(runner: Runner, world: World) -> None:
    runner.start()
    runner.step()
    runner.sim.set_visible(300, player=1, visible=False)
    runner.step()
    runner.sim.set_entity_resource(300, 'gold', 700)
    runner.sim.set_visible(300, player=1, visible=True)
    runner.step()
    assert tick(runner, 3)["entities"]["300"] == {"res": 700, "vis": True}


def test_a_node_gone_in_fog_is_null_once_its_spot_is_seen(runner: Runner, world: World) -> None:
    runner.start()
    runner.step()
    runner.sim.set_visible(300, player=1, visible=False)
    runner.step()
    runner.sim.destroy_entity(300)
    runner.step()
    # Player_CanSeePosition's fake sees every spot, so the null follows on the next tick
    assert tick(runner, 3)["entities"]["300"] is None
