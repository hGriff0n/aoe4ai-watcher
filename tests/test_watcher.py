import subprocess
import sys
from pathlib import Path

from harness.gameshim.ipc_server import AgentHandle
from harness.gameshim.watcher import Watcher


def exited() -> subprocess.Popen:
    process = subprocess.Popen([sys.executable, "-c", "pass"])
    process.wait()
    return process


def test_new_game_closes_agents_still_playing(tmp_path: Path) -> None:
    watcher = Watcher(tmp_path, tmp_path / "runs")
    playing = AgentHandle(started_at="a")
    finished = AgentHandle(started_at="b", over=True)
    watcher._server.add(playing)
    watcher._server.add(finished)
    watcher._close_agents("07:28:18.265")
    assert playing.over
    assert playing.queue == [{'type': 'game_over', 'at': "07:28:18.265", 'reason': 'superseded'}]
    assert finished.queue == []


def test_agent_exiting_before_game_over_is_agent_exit(tmp_path: Path, capsys) -> None:
    watcher = Watcher(tmp_path, tmp_path / "runs")
    watcher._server.add(AgentHandle(started_at="a", process=exited()))
    watcher._check_agents()
    assert "game_over reason=agent_exit" in capsys.readouterr().out
    assert watcher._server.agents == {}


def test_agent_exit_after_game_over_is_not_agent_exit(tmp_path: Path, capsys) -> None:
    watcher = Watcher(tmp_path, tmp_path / "runs")
    watcher._server.add(AgentHandle(started_at="a", process=exited()))
    watcher._current = "a"
    watcher._send({'type': 'game_over', 'at': None, 'reason': 'match_end', 'winners': [], 'losers': []})
    watcher._check_agents()
    assert "agent_exit" not in capsys.readouterr().out
    assert watcher._server.agents == {}
