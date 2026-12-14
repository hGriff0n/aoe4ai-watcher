import argparse
import re
import subprocess
from datetime import datetime
from pathlib import Path
from typing import List

import pytest

from aoe4ai import client as clientlib
from aoe4ai.client import WatcherIpcClient
from aoe4ai.gameshim.provider import TickProvider, TickSnapshot
from aoe4ai.gameshim.shim import AgentMode
from aoe4ai.watcher import ipc_client
from aoe4ai.watcher.session_state import Player
from aoe4ai.watcher.ipc import Registry
from aoe4ai.watcher.ipc_server import AgentHandle, AgentServer
from aoe4ai.watcher.watcher import Watcher
from tests.test_ipc import wait

GAME = "2026-11-11T07:28:18.265000"


class Ticks(TickProvider):
    """A provider the test delivers to by hand."""

    def start(self) -> None:
        pass

    def stop(self) -> None:
        pass

    def deliver(self, snapshot: TickSnapshot) -> None:
        self._deliver(snapshot)


@pytest.fixture(autouse=True)
def quick(monkeypatch) -> None:
    monkeypatch.setattr(ipc_client, 'RECONNECT_DELAY', 0.05)
    monkeypatch.setattr(clientlib, 'POLL_SECONDS', 0.05)


@pytest.fixture
def server():
    got: List[dict] = []
    registry = Registry("Watcher")
    registry.on('game_over', lambda msg, agent: got.append(msg))
    server = AgentServer(registry)
    server.add(AgentHandle(game=GAME))
    server.got = got
    return server


def test_watcher_messages_reach_their_callbacks_and_session_state_merges(server: AgentServer) -> None:
    client = WatcherIpcClient(server.address, GAME, "agent_1", {'map_size': "map_size_416"})
    seen: List[tuple] = []
    client.on_session_state(lambda found: seen.append(('session_state', found)))
    client.on_paused(lambda msg: seen.append(('paused', msg['at'])))
    client.on_resumed(lambda msg: seen.append(('resumed', msg['at'])))
    client.on_player_killed(lambda msg: seen.append(('player_killed', msg['player'])))
    client.on_game_over(lambda msg: seen.append(('game_over', msg['reason'])))
    for msg in ({'type': 'session_state', 'game_speed': "2"}, {'type': 'paused', 'at': "1"}, {'type': 'resumed', 'at': "2"},
                {'type': 'player_killed', 'at': "3", 'player': 2, 'game_tick': 9, 'reason': "conquered"},
                {'type': 'game_over', 'at': "4", 'reason': 'match_end', 'winners': [1], 'losers': [2]}):
        server.send(GAME, msg)
    client.start()
    try:
        assert client.wait(5)
        assert seen == [('session_state', {'game_speed': 2}), ('paused', "1"), ('resumed', "2"), ('player_killed', 2),
                        ('game_over', 'match_end')]
        assert client.session_state == {'map_size': "map_size_416", 'game_speed': 2}
    finally:
        client.stop()


def test_silence_counts_from_the_first_live_tick_and_ends_the_game(server: AgentServer) -> None:
    client = WatcherIpcClient(server.address, GAME, "agent_1", silence_timeout=0.3)
    ticks = Ticks()
    client.watch(ticks)
    over: List[str] = []
    client.on_game_over(lambda msg: over.append(msg['reason']))
    client.start()
    try:
        ticks.deliver(TickSnapshot({'tick': 1}, fast_forwarding=True))
        assert not client.wait(0.6)  # history doesn't start the timer
        ticks.deliver(TickSnapshot({'tick': 2}))
        assert client.wait(5)
        assert over == ['silence']
        wait(lambda: [m['reason'] for m in server.got] == ['silence'])
    finally:
        client.stop()


def test_the_argv_the_watcher_builds_parses_with_the_clients_parser(tmp_path: Path, monkeypatch) -> None:
    launched: List[List[str]] = []

    class Popen:
        pid = 1

        def __init__(self, argv, **kwargs):
            launched.append(argv)

    monkeypatch.setattr(subprocess, 'Popen', Popen)
    state = {'player': [Player(1, "a", "english", 1), Player(2, "b", "mongols", 2)], 'local_player': 2,
             'map_layout': "dry_arabia", 'map_biome': "b", 'map_size': "map_size_416", 'game_speed': 2,
             'win_conditions': ["conquest", "religious"], 'fog_of_war': 0}
    script = tmp_path / "agent.py"
    Watcher(tmp_path, tmp_path / "runs", agent_script=script, disable_command_send=True,
            config_file=tmp_path / "watcher.yaml")._launch(state, "07:28:18.265", [2])
    parser = argparse.ArgumentParser(exit_on_error=False)
    clientlib.add_watcher_args(parser)
    seated, null = (parser.parse_args(argv[argv.index(str(script.resolve())) + 1:]) for argv in launched)
    assert (seated.seat, seated.agent_id) == (2, "agent_2")
    assert (null.seat, null.agent_id) == (0, "agent_null")
    assert seated.game_dir == null.game_dir == tmp_path / "Scratch" / "aoe4ai" / "game_0001"
    assert WatcherIpcClient.from_args(seated).session_state == \
        state | {'disable_command_send': True, 'agent_mode': AgentMode.FULL}
    assert WatcherIpcClient.from_args(null).session_state == \
        state | {'disable_command_send': True, 'agent_mode': AgentMode.SHIM_ONLY}
    assert isinstance(seated.started_at, datetime)
    # interface.md's Arguments table lists exactly what the Watcher passes and the client parses
    passed = {arg for argv in launched for arg in argv[argv.index(str(script.resolve())) + 1:] if arg.startswith("--")}
    parsed = {opt for action in parser._actions for opt in action.option_strings} - {"-h", "--help"}
    assert documented_arguments() == passed == parsed


def documented_arguments() -> set:
    """The arguments in docs/interface.md's Arguments table, one or more per row's first cell."""
    text = (Path(__file__).resolve().parents[1] / "docs" / "interface.md").read_text(encoding="utf-8")
    table = text[text.index("### Arguments"):text.index("### IPC messages")]
    rows = [line.split("|")[1] for line in table.splitlines() if line.startswith("| `--")]
    return {flag for cell in rows for flag in re.findall(r"`(--[a-z-]+)", cell)}



def test_agent_config_is_the_config_files_agent_section(tmp_path: Path) -> None:
    cfg = tmp_path / "watcher.yaml"
    cfg.write_text("ring_size: 8\nagent:\n  model: small\n  depth: 3\n", encoding="utf-8")
    assert clientlib.get_agent_config(cfg) == {'model': "small", 'depth': 3}
    assert clientlib.get_agent_config(None) == {}


def test_agent_mode_is_fixed_once_given() -> None:
    msg = {'type': 'session_state', 'agent_mode': "shim_only", 'game_speed': "2"}
    given = WatcherIpcClient(("127.0.0.1", 1), "g", "agent_1", {'agent_mode': AgentMode.FULL})
    given._on_session_state(msg)
    assert given.session_state == {'agent_mode': AgentMode.FULL, 'game_speed': 2}
    for state in ({}, {'agent_mode': AgentMode.UNSPECIFIED}):
        unset = WatcherIpcClient(("127.0.0.1", 1), "g", "agent_1", state)
        unset._on_session_state(msg)
        assert unset.session_state == {'agent_mode': AgentMode.SHIM_ONLY, 'game_speed': 2}


def test_agent_config_fills_agent_id(tmp_path: Path) -> None:
    cfg = tmp_path / "watcher.yaml"
    cfg.write_text('agent:\n  log: "logs/{AGENT_ID}.txt"\n  depth: 3\n  peers: ["{AGENT_ID}", "x"]\n'
                   '  nested: {name: "{AGENT_ID}"}\n', encoding="utf-8")
    assert clientlib.get_agent_config(cfg, clientlib.AgentState(seat=1)) == {
        'log': "logs/1.txt", 'depth': 3, 'peers': [1, "x"], 'nested': {'name': 1}}
    assert clientlib.get_agent_config(cfg)['log'] == "logs/{AGENT_ID}.txt"  # a None value is left as written
    assert clientlib.get_agent_config(cfg, clientlib.AgentState(seat=0))['log'] == "logs/null.txt"  # agent_null


def test_agent_config_runs_only_used_templates_once(tmp_path: Path, monkeypatch) -> None:
    calls = []
    monkeypatch.setattr(clientlib, "TEMPLATES", {'USED': lambda s: calls.append('USED') or 7,
                                                 'UNUSED': lambda s: calls.append('UNUSED') or 8})
    cfg = tmp_path / "watcher.yaml"
    cfg.write_text('agent:\n  a: "{USED}-{USED}"\n  b: ["{USED}", "{OTHER}", "{x"]\n', encoding="utf-8")
    assert clientlib.get_agent_config(cfg) == {'a': "7-7", 'b': [7, "{OTHER}", "{x"]}
    assert calls == ['USED']
