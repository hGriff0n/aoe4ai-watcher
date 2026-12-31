import json
from dataclasses import dataclass
from pathlib import Path
from typing import List

import pytest

from aoe4ai.gameshim.command_scripts import CommandScriptWriter, _script
from aoe4ai.gameshim.commands import (
    AgeUp, Aoe4Command, Attack, Build, Cancel, Garrison, Gather, Move, SetUnitOrders, Stop, Ungarrison, UseAbility,
)
from aoe4ai.observability.writers.trace import TraceWriter

# The script the mod test runs (gamemod/aoe4ai2/tests/test_command_scripts.py), so both sides
# test the same text
FIXTURE = Path(__file__).parent / "fixtures" / "cmd_0_1.scar"


@pytest.fixture
def trace(tmp_path: Path) -> TraceWriter:
    return TraceWriter(tmp_path / "commands.jsonl", "[Test] Command trace")


def stop(trace: TraceWriter) -> list:
    """Flushes the trace and returns its lines."""
    trace.stop()
    return [json.loads(line) for line in trace._path.read_text(encoding="utf-8").splitlines()]


def test_a_command_traces_as_its_type_and_fields() -> None:
    assert Move([5, 6], 1.5, 2).to_dict() == {'type': "Move", 'squads': [5, 6], 'x': 1.5, 'z': 2, 'y': 0.0, 'queued': False,
                                             'target': None}


def test_move_takes_every_call_of_the_move_it_replaces() -> None:
    move = Move([5], 1, 2, 3.0)
    assert (move.squads, move.x, move.z, move.y, move.queued) == ([5], 1, 2, 3.0, False)
    assert move == Move([5], 1, 2, y=3.0) == Move([5], x=1, z=2, y=3.0) == Move(squads=[5], x=1, z=2, y=3.0)
    assert Move([5], 1, 2) == Move([5], z=2, x=1) == Move([5], 1, 2, 0.0, False)
    assert Move([5], 1, 2, queued=True) == Move([5], 1, 2, 0.0, True)


def test_a_buildings_unit_orders_trace_with_their_types() -> None:
    assert SetUnitOrders(7, [Gather([], 8)]).to_dict() == {
        'type': "SetUnitOrders", 'building': 7,
        'orders': [{'type': "Gather", 'units': [], 'target': 8, 'queued': False}]}


@pytest.mark.parametrize('make', [
    lambda: Build([5]), lambda: Build([5], "building_house_eng", 1), lambda: Build([], target=7),
    lambda: Build([5], "building_house_eng", 1, 2, target=7), lambda: Build([], "building_house_eng", 1, 2, queued=True),
    lambda: Build([5], "building_house_eng", 1, 2, to=(3, 4)), lambda: Build([5], "building_defense_wall_chi", 1, 2),
    lambda: Build([5], "building_defense_palisade_gate_eng", 1, 2),
    lambda: Build([], "building_defense_palisade_gate_eng", target=7),
    lambda: AgeUp("upgrade_unit_spearman_2", building=7), lambda: AgeUp("upgrade_age_dark_com_1_tem"),
    lambda: AgeUp("building_landmark_age1_westminster_hall_eng", [5]),
    lambda: AgeUp("building_landmark_age1_westminster_hall_eng", building=7),
])
def test_a_building_or_age_up_that_isnt_clear_is_refused_at_once(make) -> None:
    with pytest.raises(ValueError):
        make()


@pytest.mark.parametrize('orders', [
    [Stop([])], [Garrison([], 8), Move([], 1, 2)], [Move([5], 1, 2)], [Move([], target=8)], [Garrison([])], [Gather([5], 8)],
], ids=str)
def test_orders_a_new_unit_cant_have_are_refused_at_once(orders: list) -> None:
    with pytest.raises(ValueError):
        SetUnitOrders(7, orders)


@pytest.mark.parametrize('command, args', [
    (Cancel, {'index': -1}), (UseAbility, {'ability': "pickup_relic"}),
    (UseAbility, {'ability': "monk_conversion", 'target': 7}),
    (Ungarrison, {'x': 1}), (Move, {}), (Move, {'x': 100}), (Move, {'x': 1, 'z': 2, 'target': 7}),
])
def test_arguments_that_say_nothing_clear_are_refused_at_once(command: type, args: dict) -> None:
    with pytest.raises(ValueError):
        command([5], **args)


def test_a_batch_is_written_as_the_players_next_script_and_traced(tmp_path: Path, trace: TraceWriter) -> None:
    writer = CommandScriptWriter(tmp_path, "1", trace, lambda: 7)
    with writer.new_batch() as cmds:
        cmds.add(Move([5], 40, 50))
    with writer.new_batch() as cmds:
        cmds.add(Move([6], 1, 2))
    assert (tmp_path / "cmd_0_1.scar").read_text(encoding="utf-8") == FIXTURE.read_text(encoding="utf-8")
    assert (tmp_path / "cmd_1_1.scar").exists()
    assert sorted(p.name for p in tmp_path.glob("*.tmp")) == []
    assert stop(trace) == [
        {'tick': 7, 'file': "cmd_0_1", 'send_disabled': False, 'commands': [Move([5], 40, 50).to_dict()]},
        {'tick': 7, 'file': "cmd_1_1", 'send_disabled': False, 'commands': [Move([6], 1, 2).to_dict()]},
    ]


def test_a_queued_move_is_sent_and_reported_as_queued(tmp_path: Path) -> None:
    with CommandScriptWriter(tmp_path, "1").new_batch() as cmds:
        cmds.add(Move([5], 40, 50, queued=True))
    script = (tmp_path / "cmd_0_1.scar").read_text(encoding="utf-8")
    assert 'c[1] = AoE4AIScript_Prepare("#1 Move", true, ' in script
    assert "LocalCommand_SquadMovePos(P, c.units, pos, c.queued, false, false, 0)" in script
    assert 'AoE4AIScript_Note(c.units, "move", {pos = pos}, c.queued)' in script


def test_the_same_batch_always_gives_the_same_script() -> None:
    def batch() -> List[Aoe4Command]:
        return [Move([5, 6, 7, 8], 1, 2), Attack([8, 7], 9), Stop([6]), Move([5], 3, 4, queued=True), Stop([6])]

    script = _script("cmd_0_1", batch())
    assert "AoE4AIScript_Warn(" in script and script == _script("cmd_0_1", batch())


def test_an_empty_or_failed_batch_writes_nothing_and_keeps_its_seq(tmp_path: Path, trace: TraceWriter) -> None:
    writer = CommandScriptWriter(tmp_path, "1", trace)
    with writer.new_batch():
        pass
    with pytest.raises(RuntimeError):
        with writer.new_batch() as cmds:
            cmds.add(Move([5], 0, 0))
            raise RuntimeError("driver bug")
    with writer.new_batch() as cmds:
        cmds.add(Move([5], 0, 0))
    assert [p.name for p in tmp_path.glob("cmd_*")] == ["cmd_0_1.scar"]
    assert [line['file'] for line in stop(trace)] == ["cmd_0_1"]


def test_a_command_without_a_translator_is_left_out(tmp_path: Path) -> None:
    @dataclass
    class Dance(Aoe4Command):
        squads: list

    writer = CommandScriptWriter(tmp_path, "1")
    with writer.new_batch() as cmds:
        cmds.add(Dance([5]))
    with writer.new_batch() as cmds:
        cmds.add(Dance([5]))
        cmds.add(Move([6], 0, 0))
    assert [p.name for p in tmp_path.glob("cmd_*")] == ["cmd_0_1.scar"]
    assert "Dance" not in (tmp_path / "cmd_0_1.scar").read_text(encoding="utf-8")


def test_an_executed_script_deletes_the_players_scripts_up_to_it(tmp_path: Path) -> None:
    writer = CommandScriptWriter(tmp_path, "1")
    for _ in range(3):
        with writer.new_batch() as cmds:
            cmds.add(Move([5], 0, 0))
    (tmp_path / "cmd_0_2.scar").write_text("other player's", encoding="utf-8")
    # cmd_0_1 is the mod's to delete; one it left behind goes too
    writer.confirm(["cmd_1_1", "cmd_0_2"])
    assert sorted(p.name for p in tmp_path.glob("cmd_*")) == ["cmd_0_2.scar", "cmd_2_1.scar"]


def test_a_batch_while_sending_is_disabled_is_traced_and_never_written(tmp_path: Path, trace: TraceWriter) -> None:
    writer = CommandScriptWriter(tmp_path, "1", trace, lambda: 7, disable_command_send=True)
    with writer.new_batch() as cmds:
        cmds.add(Move([5], 40, 50))
    writer.disable_command_send = False
    with writer.new_batch() as cmds:
        cmds.add(Move([6], 1, 2))
    # the first script sent is still seq 0: a disabled batch takes no seq
    assert [p.name for p in tmp_path.glob("cmd_*")] == ["cmd_0_1.scar"]
    assert [(line['file'], line['send_disabled']) for line in stop(trace)] == [(None, True), ("cmd_0_1", False)]
