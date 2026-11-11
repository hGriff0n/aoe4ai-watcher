import subprocess
import sys
import time
from pathlib import Path
from typing import List

import pytest

from harness.gameshim import ipc
from harness.gameshim.ipc import AgentClient, AgentHandle, AgentServer, Registry
from harness.gameshim.session import Watcher


def wait(condition, timeout: float = 5) -> None:
    end = time.monotonic() + timeout
    while not condition():
        assert time.monotonic() < end, "timed out"
        time.sleep(0.02)


@pytest.fixture(autouse=True)
def quick_reconnect(monkeypatch) -> None:
    monkeypatch.setattr(ipc, 'RECONNECT_DELAY', 0.05)


def test_unknown_message_type_is_ignored(capsys) -> None:
    Registry("Test").dispatch({'type': 'weather'})
    assert "Ignored unknown message type=weather" in capsys.readouterr().out


def test_messages_sent_while_disconnected_arrive_in_order_after_hello() -> None:
    server = AgentServer(Registry("Watcher"))
    agent = AgentHandle(started_at="2026-11-11T07:28:18.265000")
    server.track(agent)
    server.send({'type': 'paused', 'at': "1"})          # before the Agent ever connects
    got: List[dict] = []
    registry = Registry("Agent")
    for kind in ('paused', 'resumed', 'facts'):
        registry.on(kind, got.append)
    client = AgentClient(server.address, agent.started_at, registry)
    client.start()
    try:
        wait(lambda: len(got) == 1)
        agent.conn.close()                               # the connection drops
        server.send({'type': 'resumed', 'at': "2"})
        server.send({'type': 'facts', 'game_speed': 2})
        wait(lambda: len(got) == 3)
        assert [m['type'] for m in got] == ['paused', 'resumed', 'facts']
    finally:
        client.stop()


def test_agent_game_over_reaches_the_watcher() -> None:
    got: List[dict] = []
    registry = Registry("Watcher")
    registry.on('game_over', got.append)
    server = AgentServer(registry)
    server.track(AgentHandle(started_at="a"))
    client = AgentClient(server.address, "a", Registry("Agent"))
    client.start()
    try:
        wait(lambda: client.send({'type': 'game_over', 'reason': 'silence'}))
        wait(lambda: got)
        assert got[0]['reason'] == 'silence'
    finally:
        client.stop()


def test_hello_for_another_game_is_refused() -> None:
    server = AgentServer(Registry("Watcher"))
    agent = AgentHandle(started_at="new")
    server.track(agent)
    client = AgentClient(server.address, "old", Registry("Agent"))
    client.start()
    try:
        time.sleep(0.3)
        assert agent.conn is None
    finally:
        client.stop()


def test_agent_exiting_before_game_over_is_agent_exit(tmp_path: Path, capsys) -> None:
    watcher = Watcher(tmp_path, tmp_path / "runs")
    process = subprocess.Popen([sys.executable, "-c", "pass"])
    process.wait()
    agent = AgentHandle(started_at="a", process=process)
    watcher._server.track(agent)
    watcher._check_agent()
    assert agent.over
    assert "game_over reason=agent_exit" in capsys.readouterr().out


def test_agent_exit_after_game_over_is_not_agent_exit(tmp_path: Path, capsys) -> None:
    watcher = Watcher(tmp_path, tmp_path / "runs")
    process = subprocess.Popen([sys.executable, "-c", "pass"])
    process.wait()
    watcher._server.track(AgentHandle(started_at="a", process=process))
    watcher._send({'type': 'game_over', 'at': None, 'reason': 'match_end', 'winners': [], 'losers': []})
    watcher._check_agent()
    assert "agent_exit" not in capsys.readouterr().out
