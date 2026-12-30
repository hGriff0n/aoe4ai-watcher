"""commands.py's scripts in the Mod test runner, through the recorder's own commands.scar: each one loads, and a read
reports what it can when a getter is missing or fails. Run with
`uv run --with-editable ./modtest-framework pytest docs/research/command-probe/code`; skipped without modtest."""
import json
from pathlib import Path
from typing import Any, Iterator, List

import pytest

import commands as cmdlib
from aoe4ai.gameshim.command_scripts import _script
from aoe4ai.gameshim.commands import Aoe4Command

modtest = pytest.importorskip("modtest")

MOD_ROOT = Path(__file__).resolve().parents[4] / "gamemod" / "aoe4ai2" / "assets" / "scar"
GAME = "aoe4ai/game_0001/"
SQUAD, BUILDING = 5, 100

READS = [cmdlib.ReadSquad(SQUAD, what) for what in ("held", "carried", "orders", "inside", "holds")]
READS += [cmdlib.ReadEntity(BUILDING, what) for what in ("queue", "rally", "aim", "site", "holds")]
READS += [cmdlib.ReadLine(SQUAD, 0, 0, 5, 5), cmdlib.ReadMap(0, 2), cmdlib.Watched()]
SENDS = [cmdlib.Watch(), cmdlib.CancelQueueItem(BUILDING, 1), cmdlib.CancelProduction(BUILDING, 1),
         cmdlib.WatchBuilds([BUILDING])]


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


@pytest.mark.parametrize('command, field, expected', [
    (cmdlib.Rally(BUILDING, 1, 2), 'rally', {'position': {'x': 1, 'z': 2}}),
    (cmdlib.RallyToEntity(BUILDING, 101), 'rally', {'position': {'x': 20, 'z': 10}, 'target': "101"}),
    (cmdlib.RallyToSquad(BUILDING, SQUAD), 'rally', {'position': {'x': 12, 'z': 12}, 'target': "5"}),
    (cmdlib.Garrison([SQUAD], BUILDING, queued=True), 'pending_orders', [{'type': "garrison", 'target': "100"}]),
    (cmdlib.Gather([SQUAD], 101, queued=True), 'pending_orders', [{'type': "gather", 'target': "101"}]),
], ids=str)
def test_an_order_reaches_the_recording(runner: Any, command: Aoe4Command, field: str, expected: Any) -> None:
    assert run(runner, command) == []
    runner.step(10)  # a town center's rally shows after a second
    sent = [json.loads(runner.scratch[f"{GAME}tick_{n:03d}.json"]).get('entities', {}) for n in range(1, 12)]
    owner = str(BUILDING if field == 'rally' else SQUAD)
    assert expected in [tick.get(owner, {}).get(field) for tick in sent]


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


def test_a_buildings_unit_orders_are_set_and_cleared(runner: Any) -> None:
    orders = [("move", 1, 2), ("garrison", BUILDING)]
    assert run(runner, cmdlib.SetUnitOrders(BUILDING, orders)) == []
    of = f"AOE4AI_ORDERS['{BUILDING}'].unit_orders"
    assert runner.env.lua.eval(f"{of}[1].position.z") == 2 and runner.env.lua.eval(f"{of}[2].target") == str(BUILDING)
    runner.scratch[f"{GAME}cmd_1_1.scar"] = _script("cmd_1_1", [cmdlib.SetUnitOrders(BUILDING, [])])
    runner.step()
    assert runner.env.lua.eval(of) is None


def test_a_built_unit_is_reported_with_each_building_watched(runner: Any) -> None:
    orders = "AoE4AI_SetUnitOrders(egroup([[b]], {100}), {{[[move]], World_Pos(1, 0, 2)}})"
    for seq, command in enumerate([cmdlib.ReadEntity(BUILDING, orders), cmdlib.WatchBuilds([BUILDING])]):
        runner.scratch[f"{GAME}cmd_{seq}_1.scar"] = _script(f"cmd_{seq}_1", [command])
        runner.step()
    runner.fire_event("GE_BuildItemComplete", {'spawnedSquad': ('squad', SQUAD)})
    runner.scratch[f"{GAME}cmd_2_1.scar"] = _script("cmd_2_1", [cmdlib.Watched()])
    runner.step()
    [report] = json.loads(runner.scratch[f"{GAME}errors_000003.json"])
    assert "squad 5 unit_villager_1_eng" in report and "at (12.00, 0.00, 12.00)" in report
    assert "entity 100 building_town_center_eng away 2.828427125 queue {} orders {unit_orders=" in report
    assert "type=move" in report
