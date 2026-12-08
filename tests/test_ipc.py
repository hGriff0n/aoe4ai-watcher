import time
from typing import List

import pytest

from aoe4ai.watcher import ipc_client
from aoe4ai.watcher.ipc import Registry
from aoe4ai.watcher.ipc_client import AgentClient
from aoe4ai.watcher.ipc_server import AgentHandle, AgentServer


def wait(condition, timeout: float = 5) -> None:
    end = time.monotonic() + timeout
    while not condition():
        assert time.monotonic() < end, "timed out"
        time.sleep(0.02)


@pytest.fixture(autouse=True)
def quick_reconnect(monkeypatch) -> None:
    monkeypatch.setattr(ipc_client, 'RECONNECT_DELAY', 0.05)


def collector(*kinds: str) -> tuple:
    got: List[dict] = []
    registry = Registry("Agent")
    for kind in kinds:
        registry.on(kind, got.append)
    return got, registry


def test_unknown_message_type_is_ignored(capsys) -> None:
    Registry("Test").dispatch({'type': 'weather'})
    assert "Ignored unknown message type=weather" in capsys.readouterr().out


def test_messages_sent_while_disconnected_arrive_in_order_after_hello() -> None:
    server = AgentServer(Registry("Watcher"))
    agent = AgentHandle(game="2026-11-11T07:28:18.265000")
    server.add(agent)
    server.send(agent.game, {'type': 'paused', 'at': "1"})   # before the Agent ever connects
    got, registry = collector('paused', 'resumed', 'session_state')
    client = AgentClient(server.address, agent.game, "agent_1", registry)
    client.start()
    try:
        wait(lambda: len(got) == 1)
        agent.conn.close()                                          # the connection drops
        server.send(agent.game, {'type': 'resumed', 'at': "2"})
        server.send(agent.game, {'type': 'session_state', 'game_speed': 2})
        wait(lambda: len(got) == 3)
        assert [m['type'] for m in got] == ['paused', 'resumed', 'session_state']
    finally:
        client.stop()


def test_each_agent_gets_only_its_own_messages() -> None:
    server = AgentServer(Registry("Watcher"))
    server.add(AgentHandle(game="a"))
    server.add(AgentHandle(game="b"))
    got_a, reg_a = collector('session_state')
    got_b, reg_b = collector('session_state')
    clients = [AgentClient(server.address, "a", "agent_1", reg_a), AgentClient(server.address, "b", "agent_1", reg_b)]
    for client in clients:
        client.start()
    try:
        server.send("a", {'type': 'session_state', 'game_speed': 1})
        server.send("b", {'type': 'session_state', 'game_speed': 2})
        wait(lambda: got_a and got_b)
        time.sleep(0.1)
        assert got_a == [{'type': 'session_state', 'game_speed': 1}]
        assert got_b == [{'type': 'session_state', 'game_speed': 2}]
    finally:
        for client in clients:
            client.stop()


def test_agent_message_is_dispatched_with_its_sender() -> None:
    got: List[tuple] = []
    registry = Registry("Watcher")
    registry.on('game_over', lambda msg, agent: got.append((msg['reason'], agent.game)))
    server = AgentServer(registry)
    server.add(AgentHandle(game="a"))
    client = AgentClient(server.address, "a", "agent_1", Registry("Agent"))
    client.start()
    try:
        wait(lambda: client.send({'type': 'game_over', 'reason': 'silence'}))
        wait(lambda: got)
        assert got == [('silence', "a")]
    finally:
        client.stop()


def test_hello_for_an_unknown_agent_is_refused() -> None:
    server = AgentServer(Registry("Watcher"))
    agent = AgentHandle(game="new")
    server.add(agent)
    client = AgentClient(server.address, "old", "agent_1", Registry("Agent"))
    client.start()
    try:
        time.sleep(0.3)
        assert agent.conn is None
    finally:
        client.stop()


def test_hello_picks_the_agent_by_id_within_its_game() -> None:
    server = AgentServer(Registry("Watcher"))
    first, second = AgentHandle(game="g", id="agent_1"), AgentHandle(game="g", id="agent_2")
    server.add(first)
    server.add(second)
    client = AgentClient(server.address, "g", "agent_2", Registry("Agent"))
    client.start()
    try:
        wait(lambda: second.conn is not None)
        assert first.conn is None
    finally:
        client.stop()
