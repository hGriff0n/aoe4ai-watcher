"""End-to-end tests of gamemod/aoe4ai2 (the recorder) over several ticks: start, change the
World, step, assert on what the mod wrote to scratch. This is the model for mod tests."""

import json
from pathlib import Path

import pytest

from modtest import Runner, World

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
    world.add_entity(id=301, owner=None, bp="tree_ponytail", pos=(30, 0, 30))
    return world


@pytest.fixture
def runner(world: World) -> Runner:
    return Runner(MOD_ROOT, "winconditions/aoe4ai2.scar", world, prefixes={DYNIMPORT_PREFIX: MOD_ROOT})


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
    assert first["squads"]["7"] == {"owner": 2, "bp": "unit_knight_3_eng", "x": 60, "z": 60, "hp": 180, "vis": True}
    assert first["entities"]["300"]["res"] == 900
    assert first["trees"] == {"301": {"bp": "tree_ponytail", "x": 30, "z": 30}}


def test_hidden_squad_sends_vis_false_once(runner: Runner, world: World) -> None:
    runner.start()
    runner.step()
    world.set_visible(player=1, squad=7, visible=False)
    runner.step()
    assert tick(runner, 2)["squads"] == {"7": {"vis": False}}
    world.squads[7].pos = (61, 0, 61)
    runner.step()
    assert "squads" not in tick(runner, 3)
    assert tick(runner, 3) == {"gt": 0.375, "tick": 3}


def test_moved_squad_sends_only_changed_fields(runner: Runner, world: World) -> None:
    runner.start()
    runner.step()
    world.squads[7].pos = (62.3, 0, 60)
    runner.step()
    assert tick(runner, 2)["squads"] == {"7": {"x": 62.5}}


def test_destroyed_squad_in_sight_is_null(runner: Runner, world: World) -> None:
    runner.start()
    runner.step()
    world.destroy_squad(7)
    runner.step()
    assert tick(runner, 2)["squads"] == {"7": None}


def test_squad_spawned_by_the_world_appears_with_all_fields(runner: Runner, world: World) -> None:
    runner.start()
    runner.step(2)
    world.add_squad(id=9, owner=1, bp="unit_archer_2_eng", pos=(14, 0, 14), health=70)
    runner.step()
    assert tick(runner, 3)["squads"] == {"9": {"owner": 1, "bp": "unit_archer_2_eng", "x": 14, "z": 14, "hp": 70, "vis": True}}


def test_events_fired_by_the_test_land_in_the_next_tick(runner: Runner) -> None:
    runner.start()
    runner.step()
    runner.fire_event("GE_PlayerKilled", {'victim': 2})
    runner.fire_event("GE_Ping", {'sender': 1})
    runner.step()
    second = tick(runner, 2)
    payloads = second["events"]["GE_PlayerKilled"]
    assert {p["via"] for p in payloads} == {"global", "player", "squad", "entity"}
    assert payloads[0]["victim"] == 2
    assert second["pings"] == [{"sender": 1}]
    assert "events" not in tick(runner, 1)


def test_eight_ticks_are_one_game_second(runner: Runner) -> None:
    runner.start()
    runner.step(8)
    assert tick(runner, 8)["gt"] == 1.0
    assert len([k for k in runner.scratch if k.startswith(f"{GAME}tick_")]) == 8
