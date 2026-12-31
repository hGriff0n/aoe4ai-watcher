"""commands.py's scripts in the Mod test runner, through the recorder's own commands.scar: each one loads, and a read
reports what it can when a getter is missing or fails. Run with
`uv run --with-editable ./modtest-framework pytest docs/research/command-probe/code`; skipped without modtest."""
import json
from pathlib import Path
from typing import Any, Iterator, List

import pytest

import commands as cmdlib
from aoe4ai.gameshim.command_scripts import _script
from aoe4ai.gameshim.commands import Aoe4Command, Move, Rally, SetUnitOrders

modtest = pytest.importorskip("modtest")

MOD_ROOT = Path(__file__).resolve().parents[4] / "gamemod" / "aoe4ai2" / "assets" / "scar"
GAME = "aoe4ai/game_0001/"
SQUAD, BUILDING = 5, 100

READS = [cmdlib.ReadSquad(SQUAD, what) for what in ("held", "carried", "orders", "inside", "holds")]
READS += [cmdlib.ReadEntity(BUILDING, what) for what in ("queue", "rally", "aim", "site", "holds")]
READS += [cmdlib.ReadLine(SQUAD, 0, 0, 5, 5), cmdlib.ReadMap(0, 2), cmdlib.Watched()]
SENDS = [cmdlib.Watch(), cmdlib.MoveOnUnload(SQUAD, 1, 2), cmdlib.CancelProduction(BUILDING, 1),
         cmdlib.WatchBuilds([BUILDING]), *map(cmdlib.SurrenderBy, cmdlib.SURRENDERS)]


@pytest.fixture
def runner() -> Iterator[Any]:
    world = modtest.World(width=40, length=40)
    world.add_player(id=1, name="Me", race="english", team=1, local=True, start=(10, 0, 10))
    world.add_squad(id=SQUAD, owner=1, bp="unit_villager_1_eng", pos=(12, 0, 12), health=50)
    world.add_entity(id=BUILDING, owner=1, bp="building_town_center_eng", pos=(10, 0, 10), health=2500)
    world.add_entity(id=101, owner=None, bp="resource_gold_deposit", pos=(20, 0, 10), resources={'gold': 900})
    runner = modtest.Runner(MOD_ROOT, "winconditions/aoe4ai2.scar", world)
    runner.start()
    yield runner


def run(runner: Any, command: Aoe4Command) -> List[str]:
    runner.scratch[f"{GAME}cmd_0_1.scar"] = _script("cmd_0_1", [command])
    runner.step()
    assert json.loads(runner.scratch[f"{GAME}tick_001.json"])['executed_script'] == ["cmd_0_1"]
    return json.loads(runner.scratch.get(f"{GAME}errors_000001.json", "[]"))


@pytest.mark.parametrize('command', READS + SENDS, ids=str)
def test_every_script_loads(runner: Any, command: Aoe4Command) -> None:
    script = _script("cmd_0_1", [command])
    runner.env.compile(script, "cmd_0_1")


@pytest.mark.parametrize('command', READS, ids=str)
def test_a_read_reports_every_line(runner: Any, command: Aoe4Command) -> None:
    [report] = run(runner, command)
    assert report.startswith(f"cmd_0_1: #1 {type(command).__name__}: ")
    for expression in cmdlib.READS.get(getattr(command, 'what', None), []):
        assert f"{expression[:60]} = " in report


def test_a_missing_function_leaves_the_other_reads(runner: Any) -> None:
    cmdlib.READS['mixed'] = ["No_SuchFunction(e)", "nil", "e", "Entity_GetPosition(e)", "Entity_GetHealth(e)"]
    try:
        [report] = run(runner, cmdlib.ReadEntity(BUILDING, "mixed"))
    finally:
        del cmdlib.READS['mixed']
    assert "No_SuchFunction(e) = failed: " in report
    assert "; nil = nil; e = entity 100 building_town_center_eng; Entity_GetPosition(e) = (10.00, 0.00, 10.00)" in report
    assert report.endswith("Entity_GetHealth(e) = 2500")


def test_the_ground_is_drawn_from_its_type_and_height(runner: Any) -> None:
    # Water to the west of x = -10, a cliff at x = 10
    runner.env.install("World_GetTerrainCellType", lambda x, z: 2 if x < -10 else 1)
    runner.env.install("World_GetHeightAt", lambda x, z: 9.0 if x > 10 else 1.0)
    [report] = run(runner, cmdlib.ReadMap(9, 5))
    assert "ReadMap: 9:~~......#.; map 40 x 40, " in report  # the map ends at row 9


def test_a_line_shows_how_far_the_spawn_point_moves(runner: Any) -> None:
    runner.env.install("World_GetTerrainCellType", lambda x, z: 1)
    runner.env.install("World_GetHeightAt", lambda x, z: 2.0)
    runner.env.install("World_GetSpawnablePosition", lambda pos, entity: pos)
    [report] = run(runner, cmdlib.ReadLine(SQUAD, 0, 0, 3, 4, step=5))
    assert "ReadLine: (0.0, 0.0) type 1 height 2 moved 0; (3.0, 4.0) type 1 height 2 moved 0" in report


def test_watched_reports_an_event_once(runner: Any) -> None:
    runner.scratch[f"{GAME}cmd_0_1.scar"] = _script("cmd_0_1", [cmdlib.Watch()])
    runner.step()
    runner.fire_event("GE_StrategicPointChanged", {'changeType': 2})
    for seq in (1, 2):
        runner.scratch[f"{GAME}cmd_{seq}_1.scar"] = _script(f"cmd_{seq}_1", [cmdlib.Watched()])
        runner.step()
    first, second = (json.loads(runner.scratch[f"{GAME}errors_{n:06d}.json"])[0] for n in (2, 3))
    assert "GE_StrategicPointChanged: " in first and "changeType=2" in first
    assert "changeType" not in second


def test_a_built_unit_is_reported_with_each_building_watched(runner: Any) -> None:
    for seq, command in enumerate([SetUnitOrders(BUILDING, [Move([], 1, 2)]), cmdlib.WatchBuilds([BUILDING])]):
        runner.scratch[f"{GAME}cmd_{seq}_1.scar"] = _script(f"cmd_{seq}_1", [command])
        runner.step()
    runner.fire_event("GE_BuildItemComplete", {'spawnedSquad': ('squad', SQUAD)})
    runner.scratch[f"{GAME}cmd_2_1.scar"] = _script("cmd_2_1", [cmdlib.Watched()])
    runner.step()
    [report] = json.loads(runner.scratch[f"{GAME}errors_000003.json"])
    assert "squad 5 unit_villager_1_eng" in report and "at (12.00, 0.00, 12.00)" in report
    assert "entity 100 building_town_center_eng away 2.828427125 queue {} orders {unit_orders=" in report
    assert "type=move" in report


def send(runner: Any, seq: int, *commands: Aoe4Command) -> List[str]:
    """Runs the commands as script `seq`, counted from 0, and returns the errors of its tick."""
    before = set(runner.scratch)
    runner.scratch[f"{GAME}cmd_{seq}_1.scar"] = _script(f"cmd_{seq}_1", list(commands))
    runner.step()
    return [error for path in set(runner.scratch) - before if "/errors_" in path for error in json.loads(runner.scratch[path])]


@pytest.mark.parametrize('queued', [False, True])
@pytest.mark.parametrize('payload', [{'squad': ('squad', SQUAD)}, {'unit': {'SquadID': SQUAD}}], ids=["handle", "ID table"])
def test_an_unload_sends_the_waiting_move_once(runner: Any, payload: Any, queued: bool) -> None:
    runner.world.squads[SQUAD].hold_entity = BUILDING
    runner.step()  # the recorder's first tick has no player to pass its number for
    assert send(runner, 0, cmdlib.Watch(), cmdlib.MoveOnUnload(SQUAD, 1, 2, queued=queued)) == []
    runner.fire_event("GE_SquadUnloaded", {'other': 3})
    assert not runner.commands
    runner.fire_event("GE_SquadUnloaded", payload)
    runner.fire_event("GE_SquadUnloaded", payload)
    [call] = runner.commands
    assert call.name == "LocalCommand_SquadMovePos"
    assert call.args[2:4] == ((1, 0, 2), queued) and [*call.members.values()] == [(SQUAD,)]
    [report] = send(runner, 1, cmdlib.Watched())
    assert " tick 3 {other=3}; no squad found" in report
    assert ("; squad 5 unit_villager_1_eng in entity true, in squad false, at (12.00, 0.00, 12.00), idle true") in report
    assert f"squad 5 unit_villager_1_eng {'queued' if queued else 'unqueued'} move: sent" in report


def test_a_move_that_raises_or_still_waits_is_reported(runner: Any) -> None:
    def refuse(*args: Any) -> None:
        raise RuntimeError("not from an event")

    assert "send Watch first" in send(runner, 0, cmdlib.MoveOnUnload(SQUAD, 1, 2))[0]
    send(runner, 1, cmdlib.Watch(), cmdlib.MoveOnUnload(SQUAD, 1, 2))
    assert "MoveOnUnload still waits for squad 5" in send(runner, 2, cmdlib.Watched())[0]
    runner.env.install("LocalCommand_SquadMovePos", refuse)
    runner.fire_event("GE_SquadUnloaded", {'squad': ('squad', SQUAD)})
    [report] = send(runner, 3, cmdlib.Watched())
    assert "unqueued move: failed: " in report and "still waits" not in report


@pytest.mark.parametrize('expression, name, target', [
    ("order(s, SCMD_Move, World_Pos(1, 0, 2))", "LocalCommand_SquadMovePos", None),
    ("order(s, SCMD_Gather, 101)", "LocalCommand_SquadEntity", (101,)),
    ("order(s, SCMD_Attack, 6)", "LocalCommand_SquadSquad", (6,)),
])
def test_a_unit_inside_gets_a_direct_order_after_an_unload(runner: Any, expression: str, name: str, target: Any) -> None:
    runner.world.add_squad(id=6, owner=1, bp="unit_villager_1_eng", pos=(5, 0, 5), health=50)
    runner.world.squads[SQUAD].hold_entity = BUILDING
    runner.step()  # the recorder has to know the gold before it can be a rally's target
    errors = send(runner, 0, Rally(BUILDING, 101), cmdlib.ReadEntity(BUILDING, "unload(e, World_Pos(30, 0, 40))"),
                  cmdlib.ReadSquad(SQUAD, expression))
    assert len(errors) == 2 and all(error.endswith(" = nil") for error in errors)
    *_, unload, call = runner.commands
    assert unload.name == "LocalCommand_EntityPos" and call.name == name
    assert call.args[-1 if target else 3] is False
    assert [*call.members.values()] == [(SQUAD,)] + ([target] if target else [])
    # The mod gives it nothing more once it is out: a rally on gold would have it gather
    runner.world.squads[SQUAD].hold_entity = None
    for _ in range(5):
        runner.step()
    assert runner.commands[-1] is call


def test_a_carrier_lets_out_too(runner: Any) -> None:
    [error] = send(runner, 0, cmdlib.ReadSquad(SQUAD, "unload(s, World_Pos(1, 0, 2))"))
    assert error.endswith(" = nil")
    [call] = runner.commands
    assert call.name == "LocalCommand_SquadPos" and [*call.members.values()] == [(SQUAD,)]
