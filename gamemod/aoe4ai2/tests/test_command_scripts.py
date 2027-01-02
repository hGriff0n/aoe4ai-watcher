"""The recorder running the harness's command scripts (gamemod/aoe4ai2/assets/scar/commands.scar).
The scripts are the harness's own output: tests/test_commands.py checks that its
CommandScriptWriter writes the fixture these tests run."""

import json
from pathlib import Path

import pytest
from jsonschema import Draft202012Validator

from aoe4ai.gameshim.command_scripts import _HELPERS_VERSION, _script
from aoe4ai.gameshim.commands import Garrison, Move, Train
from modtest import Runner, World
from modtest.sim import Simulator

REPO = Path(__file__).resolve().parents[3]
MOD_ROOT = REPO / "gamemod" / "aoe4ai2" / "assets" / "scar"
MOVE = (REPO / "tests" / "fixtures" / "cmd_0_1.scar").read_text(encoding="utf-8")
GAME = "aoe4ai/game_0001/"
SCHEMA = json.loads((REPO / "schemas" / "tick.schema.json").read_text(encoding="utf-8"))


@pytest.fixture
def world() -> World:
    world = World(width=300, length=400)
    world.add_player(id=1, name="Me", race="english", team=1, local=True, start=(10, 0, 10))
    world.add_player(id=2, name="Bot", race="french", team=2)
    world.add_squad(id=5, owner=1, bp="unit_villager_1_eng", pos=(12, 0, 12), health=50)
    world.blueprints.override('squad', "unit_villager_1_eng", movement={'speed': 4})
    return world


@pytest.fixture
def runner(world: World):
    runner = Runner(MOD_ROOT, "winconditions/aoe4ai2.scar", world, simulator=Simulator(world, ["movement"]))
    runner.start()
    yield runner
    # executed_script is part of the tick's contract with the harness
    validator = Draft202012Validator({"$ref": "#/$defs/tick", **SCHEMA})
    ticks = [json.loads(text) for path, text in runner.scratch.items() if path.startswith(f"{GAME}tick_")]
    assert [e.message for t in ticks for e in validator.iter_errors(t)] == []


def tick(runner: Runner, n: int) -> dict:
    return json.loads(runner.scratch[f"{GAME}tick_{n:03d}.json"])


def errors(runner: Runner, n: int) -> list:
    return json.loads(runner.scratch.get(f"{GAME}errors_{n:06d}.json", "[]"))


def test_a_script_runs_once_on_the_next_tick_and_is_deleted(runner: Runner) -> None:
    runner.scratch[f"{GAME}cmd_0_1.scar"] = MOVE
    runner.step()
    assert tick(runner, 1)["executed_script"] == ["cmd_0_1"]
    assert f"{GAME}cmd_0_1.scar" not in runner.scratch
    assert errors(runner, 1) == []
    assert [c.name for c in runner.commands] == ["LocalCommand_SquadMovePos"]
    runner.step()
    assert runner.world.squads[5].destination == (40, 0, 50)
    assert "executed_script" not in tick(runner, 2)


def test_scripts_run_in_seq_order_one_per_tick(runner: Runner) -> None:
    runner.scratch[f"{GAME}cmd_1_1.scar"] = MOVE.replace("World_Pos(40.0", "World_Pos(80.0")
    runner.step()
    assert "executed_script" not in tick(runner, 1)
    runner.scratch[f"{GAME}cmd_0_1.scar"] = MOVE
    runner.step(2)
    assert tick(runner, 2)["executed_script"] == ["cmd_0_1"]
    assert tick(runner, 3)["executed_script"] == ["cmd_1_1"]


def test_a_command_on_a_squad_that_is_gone_is_skipped(runner: Runner) -> None:
    runner.sim.destroy_squad(5)
    runner.scratch[f"{GAME}cmd_0_1.scar"] = MOVE
    runner.step()
    assert tick(runner, 1)["executed_script"] == ["cmd_0_1"]
    assert errors(runner, 1) == ["cmd_0_1: skipped #1 Move: no squad or entity 5"]
    assert runner.commands == []


def test_a_script_that_fails_reports_and_the_next_seq_still_runs(runner: Runner) -> None:
    runner.scratch[f"{GAME}cmd_0_1.scar"] = "this is not lua"
    runner.scratch[f"{GAME}cmd_0_2.scar"] = "error('boom')"
    runner.step()
    assert tick(runner, 1)["executed_script"] == ["cmd_0_1", "cmd_0_2"]
    assert [e.split(":")[0] for e in errors(runner, 1)] == ["cmd_0_1", "cmd_0_2"]
    assert "boom" in errors(runner, 1)[1]
    runner.scratch[f"{GAME}cmd_1_1.scar"] = MOVE
    runner.step()
    assert tick(runner, 2)["executed_script"] == ["cmd_1_1"]


def test_a_script_sees_its_player_as_P_and_keeps_its_globals_to_itself(runner: Runner) -> None:
    runner.scratch[f"{GAME}cmd_0_2.scar"] = "leaked = true\nreturn {tostring(Player_GetID(P))}"
    runner.step()
    assert errors(runner, 1) == ["cmd_0_2: 2"]
    assert runner.env.lua.globals().leaked is None


def test_nothing_of_a_script_is_left_for_another_seat_or_the_next_script(runner: Runner) -> None:
    """Two seats' scripts on one tick, then the first seat's next one."""
    runner.world.add_squad(id=6, owner=2, bp="unit_villager_1_fre", pos=(12, 0, 12), health=50)
    runner.world.add_entity(id=100, owner=1, bp="building_town_center_eng", pos=(30, 0, 40), health=100)
    runner.world.players[1].resources.update(food=1000, wood=1000)
    train = Train(100, "unit_spearman_2_eng")
    # Seat 1's script leaves a unit on its way in, a full queue, and an error
    runner.scratch[f"{GAME}cmd_0_1.scar"] = _script("cmd_0_1", [Garrison([5], 100), *[train] * 16, Move([6], 40, 50)])
    runner.scratch[f"{GAME}cmd_0_2.scar"] = _script("cmd_0_2", [Move([5, 6], 40, 50, queued=True), train])
    runner.step()
    assert tick(runner, 1)["executed_script"] == ["cmd_0_1", "cmd_0_2"]
    assert errors(runner, 1) == [
        "cmd_0_1: skipped #18 Move: not the player's: 6",
        "cmd_0_1: #17 Train: unit_spearman_2_eng not queued: building 100 already has 15 in its queue",
        "cmd_0_2: #1 Move: not the player's: 5",
        "cmd_0_2: skipped #2 Train: not the player's: 100"]
    assert runner.commands[-1].args[0] == ('player', 2)
    runner.world.entities[100].queue.clear()
    runner.scratch[f"{GAME}cmd_1_1.scar"] = _script("cmd_1_1", [Move([5], 40, 50, queued=True), train])
    runner.step()
    assert errors(runner, 2) == [  # known from the orders, not from the script before
        "cmd_1_1: warning: #1 Move: done only by units that don't get in, as it is queued behind going inside: 5"]
    assert runner.commands[-1].args[0] == ('player', 1)


def test_a_script_that_breaks_off_keeps_the_errors_before_it(runner: Runner) -> None:
    runner.scratch[f"{GAME}cmd_0_1.scar"] = _script("cmd_0_1", [Move([9], 40, 50)]) + "error('boom', 0)"
    runner.step()
    assert errors(runner, 1) == ["cmd_0_1: skipped #1 Move: no squad or entity 9", "cmd_0_1: boom"]


@pytest.mark.parametrize('ending', ["", "error('boom', 0)"])
def test_a_scripts_groups_are_gone_after_it(runner: Runner, ending: str) -> None:
    before = {g.name for g in runner.world.groups.values()}
    runner.world.add_entity(id=100, owner=1, bp="building_town_center_eng", pos=(30, 0, 40), health=100)
    batch = [Garrison([5], 100), Move([5], 40, 50, queued=True), Train(100, "unit_spearman_2_eng")]
    runner.scratch[f"{GAME}cmd_0_1.scar"] = _script("cmd_0_1", batch) + ending
    runner.step()
    assert len(runner.commands) == 2  # the move is held
    assert not [g.name for g in runner.world.groups.values() if g.name not in before and "script" in g.name]


def test_a_mod_older_than_the_library_says_so(runner: Runner) -> None:
    helpers = runner.env.lua.globals()
    assert helpers.AOE4AI_SCRIPT_HELPERS == _HELPERS_VERSION
    helpers.AOE4AI_SCRIPT_HELPERS = None  # as in a build without them
    runner.scratch[f"{GAME}cmd_0_1.scar"] = MOVE
    runner.step()
    assert errors(runner, 1) == [
        "cmd_0_1: nothing was sent: the installed aoe4ai2 mod is older than the aoe4ai library, so update the mod"]
    assert runner.commands == []


def test_queued_moves_are_recorded_until_they_are_walked(runner: Runner) -> None:
    """The library's own scripts, walked by the Simulator."""
    for seq, x in enumerate((20.0, 30.0, 40.0)):
        runner.scratch[f"{GAME}cmd_{seq}_1.scar"] = _script(f"cmd_{seq}_1", [Move([5], x, 12, queued=seq > 0)])
    runner.step(120)
    lists = [e["5"]["pending_orders"] for e in (tick(runner, n).get("entities", {}) for n in range(1, 121)) if "pending_orders" in e.get("5", {})]
    assert [[o["position"]["x"] for o in orders] for orders in lists][-3:] == [[30, 40], [40], []]
    assert runner.world.squads[5].pos == (40, 0, 12)
