import json
import threading
from pathlib import Path

import pytest

from aoe4ai.gameshim.commands import Move
from aoe4ai.gameshim.shim import FileBasedGameShim
from tests.recorder import LOBBY, tick, write
from tests.test_tick_file_reader import Sink


def test_ready_writes_the_ready_file_once(tmp_path: Path) -> None:
    shim = FileBasedGameShim(tmp_path, 2, "agent_2")
    ready = tmp_path / "agent_2.json"
    shim.ready()
    assert json.loads(ready.read_text(encoding="utf-8")) == {'agent': "agent_2"}
    ready.unlink()  # the mod doesn't delete it; this shows a second call writes nothing
    shim.ready()
    assert not ready.exists()


def test_traces_default_into_the_game_folder_and_an_executed_script_is_confirmed_first(tmp_path: Path) -> None:
    shim = FileBasedGameShim(tmp_path, 1)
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
    # the mod left the script; confirm deleted it before the agent saw tick 1
    assert seen == [(None, True), (1, False)]
    trace = tmp_path / "agent_1"
    assert [json.loads(line) for line in (trace / "gamestate.jsonl").read_text(encoding="utf-8").splitlines()] == \
        [LOBBY, tick(1, executed_script=["cmd_0_1"])]
    for filtered in ("gamestate_filtered.jsonl", "gamestate_filtered_memory.jsonl"):
        assert [json.loads(line) for line in (trace / filtered).read_text(encoding="utf-8").splitlines()] == \
            [LOBBY, tick(1, executed_script=["cmd_0_1"])]
    assert json.loads((trace / "commands.jsonl").read_text(encoding="utf-8"))['file'] == "cmd_0_1"


def test_commands_disabled_are_traced_with_no_script_written(tmp_path: Path) -> None:
    trace = tmp_path / "runs" / "agent_1"
    shim = FileBasedGameShim(tmp_path, 1, trace_dir=trace, disable_command_send=True)
    with shim.new_batch() as cmds:
        cmds.add(Move([5], 0, 0))
    shim.stop()
    assert list(tmp_path.glob("cmd_*")) == []
    line = json.loads((trace / "commands.jsonl").read_text(encoding="utf-8"))
    assert (line['file'], line['send_disabled']) == (None, True)


def test_no_game_folder_is_a_clear_error() -> None:
    with pytest.raises(ValueError, match="--game-dir"):
        FileBasedGameShim(None, 1)
