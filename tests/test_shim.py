import argparse
import json
import threading
from pathlib import Path
from typing import Iterator

import pytest

from aoe4ai.gameshim.commands import Move
from aoe4ai.client import add_watcher_args
from aoe4ai.gameshim.terrain import Ground, add_explored, load_terrain
from aoe4ai.gameshim.shim import NULL_SEAT, AgentMode, FileBasedGameShim
from aoe4ai.observability.manager import ObservabilityManager
from tests.recorder import LOBBY, tick, write
from tests.test_tick_file_reader import Sink


@pytest.fixture
def traces(tmp_path: Path) -> Iterator[ObservabilityManager]:
    """The manager on `agent_1/`, which a test stops before reading its files."""
    manager = ObservabilityManager(tmp_path / "agent_1")
    yield manager
    manager.stop()


def _trace(path: Path) -> list:
    """The file's trace lines, without the `$`-keyed header and config lines."""
    lines = [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines()]
    return [line for line in lines if not any(key.startswith("$") for key in line)]


def test_ready_writes_the_ready_file_once(tmp_path: Path, traces: ObservabilityManager) -> None:
    shim = FileBasedGameShim(tmp_path, 2, traces, "agent_2")
    ready = tmp_path / "agent_2.json"
    shim.ready()
    assert json.loads(ready.read_text(encoding="utf-8")) == {'agent': "agent_2"}
    ready.unlink()  # the mod doesn't delete it; this shows a second call writes nothing
    shim.ready()
    assert not ready.exists()


def test_an_executed_script_is_confirmed_before_the_agent_sees_its_tick(tmp_path: Path, traces: ObservabilityManager) -> None:
    shim = FileBasedGameShim(tmp_path, 1, traces)
    with shim.new_batch() as cmds:
        cmds.add(Move([5], 0, 0))
    seen = []
    sink = Sink()
    shim.on_new_tick(lambda s: seen.append((s.tick, (tmp_path / "cmd_0_1.scar").exists())))
    shim.on_new_tick(sink)
    caught_up = threading.Event()
    shim.on_caught_up(caught_up.set)
    shim.start()
    try:
        assert caught_up.wait(5)
        write(tmp_path / "lobby.json", LOBBY)
        write(tmp_path / "tick_001.json", tick(1, executed_script=["cmd_0_1"]))
        sink.wait_for(2)
    finally:
        shim.stop()
        traces.stop()
    # the mod left the script; confirm deleted it before the agent saw tick 1
    assert seen == [(None, True), (1, False)]
    trace = tmp_path / "agent_1"
    assert _trace(trace / "gamestate.jsonl") == [LOBBY, tick(1, executed_script=["cmd_0_1"])]
    assert _trace(trace / "commands.jsonl")[0]['file'] == "cmd_0_1"


def test_commands_disabled_are_traced_with_no_script_written(tmp_path: Path, traces: ObservabilityManager) -> None:
    trace = tmp_path / "agent_1"
    shim = FileBasedGameShim(tmp_path, 1, traces, disable_command_send=True)
    with shim.new_batch() as cmds:
        cmds.add(Move([5], 0, 0))
    shim.stop()
    traces.stop()
    assert list(tmp_path.glob("cmd_*")) == []
    line = _trace(trace / "commands.jsonl")[0]
    assert (line['file'], line['send_disabled']) == (None, True)


def test_no_game_folder_is_a_clear_error(traces: ObservabilityManager) -> None:
    with pytest.raises(ValueError, match="--game-dir"):
        FileBasedGameShim(None, 1, traces)


PLAYERS = {"1000": {'name': "me", 'team': 0}, "1001": {'name': "enemy", 'team': 1}}
UNSEEN = {'owner': "1001", 'blueprint': "unit_spearman", 'position': {'x': 9, 'z': 9},
          'visible': {"1000": False, "1001": True}}


def _game_log(trace: Path) -> list:
    return _trace(trace / "gamestate.jsonl")


def _play(shim: FileBasedGameShim, traces: ObservabilityManager, game: Path, ticks: list, sink: Sink, count: int) -> None:
    caught_up = threading.Event()
    shim.on_caught_up(caught_up.set)
    shim.on_new_tick(sink, observer=True)
    shim.start()
    try:
        write(game / "lobby.json", LOBBY)
        for t in ticks:
            write(game / f"tick_{t['tick']:03d}.json", t)
        sink.wait_for(count)
    finally:
        shim.stop()
        traces.stop()


def test_a_seated_agent_and_its_game_log_get_the_seats_view_with_an_item_whole_at_first_sight(tmp_path: Path, traces: ObservabilityManager) -> None:
    shim = FileBasedGameShim(tmp_path, 1, traces)
    seen = []
    shim.on_new_tick(lambda s: seen.append(s.data))
    ticks = [tick(1, players=PLAYERS, entities={"5": UNSEEN}),
             tick(2, entities={"5": {'position': {'x': 7}}}),
             tick(3, entities={"5": {'visible': {"1000": True}}})]
    _play(shim, traces, tmp_path, ticks, Sink(), 4)
    assert _game_log(tmp_path / "agent_1") == seen == [
        LOBBY,
        tick(1, players={"1000": PLAYERS["1000"], "1001": {'name': "enemy", 'team': 1}}),
        tick(2),
        tick(3, entities={"5": {'owner': "1001", 'blueprint': "unit_spearman", 'position': {'x': 7, 'z': 9},
                                'visible': {"1000": True}}}),
    ]


def test_the_null_agent_logs_the_whole_game_and_runs_none_of_the_agents_code(tmp_path: Path, traces: ObservabilityManager) -> None:
    shim = FileBasedGameShim(tmp_path, NULL_SEAT, traces, "agent_null")
    assert shim.mode == AgentMode.SHIM_ONLY  # seat 0 is the null agent's, whatever mode is passed
    called = []
    shim.on_new_tick(lambda s: called.append(s))
    shim.on_caught_up(lambda: called.append("caught up"))
    with shim.new_batch() as cmds:
        cmds.add(Move([5], 0, 0))
    ticks = [tick(1, players=PLAYERS, entities={"5": UNSEEN})]
    observed = Sink()
    _play(shim, traces, tmp_path, ticks, observed, 2)
    assert called == []
    assert [s.data for s in observed.records] == _game_log(tmp_path / "agent_1") == [LOBBY] + ticks
    assert list(tmp_path.glob("cmd_*")) == []
    assert _trace(tmp_path / "agent_1" / "commands.jsonl") == []


def test_the_mode_is_fixed_once_given_and_separate_from_disabling_command_send(tmp_path: Path) -> None:
    parser = argparse.ArgumentParser()
    add_watcher_args(parser)
    common = ["--ipc", "127.0.0.1:1", "--started-at", "2026-12-12T07:28:18", "--game-dir", str(tmp_path),
              "--seat", "1", "--agent-id", "agent_1"]
    args = parser.parse_args(common + ["--agent-mode", "full", "--disable-command-send"])
    traces = ObservabilityManager.from_args(args)
    given = FileBasedGameShim.from_args(args, traces)
    assert (given.mode, given.disable_command_send) == (AgentMode.FULL, True)
    given.mode = AgentMode.SHIM_ONLY
    assert given.mode == AgentMode.FULL
    unset = FileBasedGameShim.from_args(parser.parse_args(common), traces)
    assert (unset.mode, unset.disable_command_send) == (AgentMode.UNSPECIFIED, False)
    unset.mode = AgentMode.SEND_DISABLED  # not given at launch: taken once
    unset.mode = AgentMode.FULL
    assert unset.mode == AgentMode.SEND_DISABLED
    traces.stop()
    assert (tmp_path / "agent_1" / "commands.jsonl").exists()  # no --trace-dir: under the game folder


def test_send_disabled_runs_the_agent_and_traces_its_batches_unsent(tmp_path: Path, traces: ObservabilityManager) -> None:
    trace = tmp_path / "agent_1"
    shim = FileBasedGameShim(tmp_path, 1, traces, mode=AgentMode.SEND_DISABLED)
    assert not shim.disable_command_send  # the mod's switch stays as it was
    with shim.new_batch() as cmds:
        cmds.add(Move([5], 0, 0))
    shim.stop()
    traces.stop()
    assert list(tmp_path.glob("cmd_*")) == []
    line = _trace(trace / "commands.jsonl")[0]
    assert (line['file'], line['send_disabled']) == (None, True)


def test_a_mode_change_is_recorded_in_every_trace_file(tmp_path: Path, traces: ObservabilityManager) -> None:
    shim = FileBasedGameShim(tmp_path, 1, traces)
    shim.disable_command_send = True
    shim.stop()
    traces.stop()
    for name in ("commands", "gamestate"):
        header, change = [json.loads(line) for line in (tmp_path / "agent_1" / f"{name}.jsonl").read_text(encoding="utf-8").splitlines()]
        assert header['$component']['config'] == {'seat': 1, 'mode': "unspecified", 'disable_command_send': False}
        assert change == {'$config': {'seat': 1, 'mode': "unspecified", 'disable_command_send': True},
                          'component': "gameshim", 'tick': None}


def test_the_null_agents_terrain_is_the_whole_map_once_the_recorder_wrote_it(tmp_path: Path, traces: ObservabilityManager) -> None:
    shim = FileBasedGameShim(tmp_path, NULL_SEAT, traces)
    assert shim.terrain() is None
    write(tmp_path / "terrain.json", {})
    assert shim.terrain() is None
    # three columns, so the map's centre is the middle of a cell
    write(tmp_path / "terrain.json", {'cell': 4, 'explored_cell': 8, 'ground': [".~=", "..#"], 'height': [[8, 7, 5], [8, 9, 20]]})
    terrain = shim.terrain()
    assert terrain.at(-6, -4) == (Ground.LAND, 8)
    assert terrain.at(1.9, -0.1) == (Ground.SHALLOW_WATER, 7)
    assert terrain.at(2, -0.1) == (Ground.DEEP_WATER, 5)
    assert terrain.at(5.9, 0) == (Ground.IMPASSABLE, 20)
    assert terrain.at(6, 0) is None and terrain.at(0, -4.1) is None


def test_an_agents_terrain_is_what_its_team_has_explored(tmp_path: Path, traces: ObservabilityManager) -> None:
    write(tmp_path / "terrain.json", {'cell': 4, 'explored_cell': 8, 'ground': ["....", "....", "~~==", "~~=="],
                                      'height': [[1] * 4, [2] * 4, [3] * 4, [4] * 4]})
    shim = FileBasedGameShim(tmp_path, 1, traces)
    ticks = [tick(1, players={"1000": {'team': 0, 'explored': {"0": "10"}}, "1001": {'team': 1, 'explored': {"0": "11"}},
                              "1002": {'team': 0}}),
             tick(2, players={"1001": {'explored': {"1": "11"}}, "1002": {'explored': {"1": "01"}}})]
    sink = Sink()
    _play(shim, traces, tmp_path, ticks, sink, 3)
    terrain = shim.terrain()
    assert terrain.ground == ["..??", "..??", "??==", "??=="]
    assert terrain.height == [[1, 1, None, None], [2, 2, None, None], [None, None, 3, 3], [None, None, 4, 4]]
    assert terrain.at(5, 5) == (Ground.DEEP_WATER, 4) and terrain.at(5, -5) == (Ground.UNKNOWN, None)
    assert [p for s in sink.records for p, f in s.data.get('players', {}).items() if 'explored' in f] == ["1000", "1002"]


TERRAIN = {'cell': 4, 'explored_cell': 8, 'ground': ["....", "....", "~~==", "~~=="],
           'height': [[1] * 4, [2] * 4, [3] * 4, [4] * 4]}


def test_the_null_agent_saves_the_games_terrain_once_the_mod_has_written_it(tmp_path: Path, traces: ObservabilityManager) -> None:
    source, saved = tmp_path / "terrain.json", tmp_path / "agent_1" / "terrain.json"
    write(source, TERRAIN | {'cell': 2})  # the last game's, in a reused folder
    shim = FileBasedGameShim(tmp_path, NULL_SEAT, traces)
    seen = []  # whether it was saved, after each tick
    # what the mod has written by the time tick n + 1 arrives
    stages = {0: "{}", 1: json.dumps(TERRAIN)[:40], 2: json.dumps(TERRAIN)}

    def on_tick(snapshot) -> None:
        if snapshot.tick is not None:
            seen.append(saved.exists())
        if len(seen) in stages:
            source.write_text(stages[len(seen)], encoding="utf-8")

    shim.on_new_tick(on_tick, observer=True)
    ticks = [tick(1, players={"1000": {'explored': {"0": "10"}}}), tick(2), tick(3, players={"1000": {'explored': {"1": "01"}}})]
    _play(shim, traces, tmp_path, ticks, Sink(), 4)
    assert seen == [False, False, True]
    assert saved.read_bytes() == source.read_bytes()
    # the saved run alone gives what a player had explored
    explored = {}
    for line in _game_log(tmp_path / "agent_1"):
        add_explored(explored, line.get('players', {}).get("1000", {}).get('explored', {}))
    assert load_terrain(saved).only(explored).ground == ["..??", "..??", "??==", "??=="]


def test_no_terrain_is_saved_for_a_seated_agent_or_a_game_that_ends_without_one(tmp_path: Path) -> None:
    for seat, terrain in ((1, TERRAIN), (NULL_SEAT, {})):
        game = tmp_path / str(seat)
        game.mkdir()
        write(game / "terrain.json", terrain)
        manager = ObservabilityManager(game / "traces")
        _play(FileBasedGameShim(game, seat, manager), manager, game, [tick(1), tick(2)], Sink(), 3)
        assert (game / "traces" / "gamestate.jsonl").exists()
        assert not (game / "traces" / "terrain.json").exists()


def test_a_terrain_copy_that_fails_is_tried_again(tmp_path: Path, traces: ObservabilityManager, monkeypatch, capsys) -> None:
    write(tmp_path / "terrain.json", TERRAIN)
    copy, calls = traces.save_copy, []

    def flaky(path: Path) -> None:
        calls.append(path)
        if len(calls) == 1:
            (tmp_path / "agent_1" / path.name).write_text("{", encoding="utf-8")  # part of it
            raise OSError("locked")
        copy(path)

    monkeypatch.setattr(traces, 'save_copy', flaky)
    _play(FileBasedGameShim(tmp_path, NULL_SEAT, traces), traces, tmp_path, [tick(1), tick(2), tick(3)], Sink(), 4)
    assert len(calls) == 2 and load_terrain(tmp_path / "agent_1" / "terrain.json") is not None
    assert "Terrain not saved error=locked" in capsys.readouterr().out
