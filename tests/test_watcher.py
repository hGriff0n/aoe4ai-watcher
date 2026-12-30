import subprocess
import sys
import time
from datetime import datetime, timedelta
from pathlib import Path

from aoe4ai.watcher.ipc_server import AgentHandle
from aoe4ai.watcher.session import Session
from aoe4ai.watcher.watcher import AGENT_EXIT_GRACE, Watcher, _detached


GAME_START = ["07:28:12.641   GAME -- Win Condition Name: aoe4ai2"] + [
    f"07:28:18.265   MapGen -- Generating with {key} {value}"
    for key, value in [("biome", "b"), ("layout", "l"), ("size", "s"), ("player count", "2")]] + [
    "07:28:27.656   GAME -- Starting mission: "]
# A DataCRC with the first seat's Agent turned on
SEAT_1 = "      optionkey: [ option_agent_seat_1 ]\n      optionvalue: [ 1 ]\n"


def exited() -> subprocess.Popen:
    process = subprocess.Popen([sys.executable, "-c", "pass"])
    process.wait()
    return process


def test_new_game_closes_agents_still_playing(tmp_path: Path) -> None:
    watcher = Watcher(tmp_path, tmp_path / "runs")
    playing = AgentHandle(game="a")
    finished = AgentHandle(game="b", over=True)
    watcher._server.add(playing)
    watcher._server.add(finished)
    watcher._close_agents("07:28:18.265")
    assert playing.over
    assert playing.queue == [{'type': 'game_over', 'at': "07:28:18.265", 'reason': 'superseded'}]
    assert finished.queue == []


def test_agent_exiting_before_game_over_is_agent_exit(tmp_path: Path, capsys) -> None:
    watcher = Watcher(tmp_path, tmp_path / "runs")
    watcher._server.add(AgentHandle(game="a", process=exited()))
    watcher._drop_finished_agents()
    assert "game_over reason=agent_exit" in capsys.readouterr().out
    assert watcher._server.games == {}


def test_agent_exit_after_game_over_is_not_agent_exit(tmp_path: Path, capsys) -> None:
    watcher = Watcher(tmp_path, tmp_path / "runs")
    watcher._server.add(AgentHandle(game="a", process=exited()))
    watcher._current = "a"
    watcher._send({'type': 'game_over', 'at': None, 'reason': 'match_end', 'winners': [], 'losers': []})
    watcher._drop_finished_agents()
    assert "agent_exit" not in capsys.readouterr().out
    assert watcher._server.games == {}


def test_new_session_folder_ends_the_game_and_is_tailed_from_its_start(tmp_path: Path) -> None:
    logfiles = tmp_path / "LogFiles"
    old = logfiles / "AoE4_11_09_06h-13m-40s"
    old.mkdir(parents=True)
    (old / "warnings.2026-11-09.06-13-40.txt").write_text("\n".join(GAME_START) + "\n", encoding="utf-8")
    watcher = Watcher(tmp_path, tmp_path / "runs")
    watcher.session = Session(launch=lambda state, at, seats: None, emit=watcher._send, datacrc=lambda at: SEAT_1,
                              seats=watcher.backend.seats)
    assert watcher._read_lines() == []  # the first read tails from the end
    for line in GAME_START:
        watcher.session.feed(line)
    agent = AgentHandle(game="a")
    watcher._server.add(agent)
    watcher._current = "a"
    new = logfiles / "AoE4_11_09_07h-26m-49s"
    new.mkdir()
    (new / "warnings.2026-11-09.07-26-49.txt").write_text("07:26:59.463   first line\n", encoding="utf-8")
    assert watcher._read_lines() == ["07:26:59.463   first line"]
    assert agent.queue == [{'type': 'game_over', 'at': None, 'reason': 'shutdown'}]


def test_the_game_folder_is_the_one_after_the_recorders_counter(tmp_path: Path) -> None:
    watcher = Watcher(tmp_path, tmp_path / "runs")
    root = tmp_path / "Scratch" / "aoe4ai"
    later = datetime.now() + timedelta(minutes=1)  # a counter from before this game started
    assert watcher.backend.claim_game_dir(later) == root / "game_0001"  # no counter yet
    root.mkdir(parents=True, exist_ok=True)
    (root / "last_game.txt").write_text("45", encoding="utf-8")
    assert watcher.backend.claim_game_dir(later) == root / "game_0046"
    assert (root / "game_0046").is_dir()


def test_a_running_game_keeps_the_folder_its_recorder_already_took(tmp_path: Path) -> None:
    watcher = Watcher(tmp_path, tmp_path / "runs")
    root = tmp_path / "Scratch" / "aoe4ai"
    root.mkdir(parents=True)
    (root / "last_game.txt").write_text("45", encoding="utf-8")
    assert watcher.backend.claim_game_dir(datetime.now() - timedelta(minutes=1)) == root / "game_0045"
    assert watcher.backend.claim_game_dir(datetime.now() + timedelta(minutes=1)) == root / "game_0046"


def test_agent_still_running_after_its_grace_is_killed_with_its_children(tmp_path: Path) -> None:
    child = "import subprocess, sys, time; subprocess.Popen([sys.executable, '-c', 'import time; time.sleep(60)']); time.sleep(60)"
    process = subprocess.Popen([sys.executable, "-c", child], **_detached())
    watcher = Watcher(tmp_path, tmp_path / "runs")
    agent = AgentHandle(game="a", process=process, over=True, over_at=time.monotonic() - AGENT_EXIT_GRACE - 1)
    watcher._server.add(agent)
    watcher._drop_finished_agents()
    process.wait(timeout=10)
    watcher._drop_finished_agents()
    assert watcher._server.agents() == []


def test_stopping_sends_shutdown_then_kills_agents_that_stay(tmp_path: Path, monkeypatch) -> None:
    monkeypatch.setattr("aoe4ai.watcher.watcher.AGENT_EXIT_GRACE", 0.5)
    process = subprocess.Popen([sys.executable, "-c", "import time; time.sleep(60)"], **_detached())
    watcher = Watcher(tmp_path, tmp_path / "runs")
    agent = AgentHandle(game="a", process=process)
    watcher._server.add(agent)
    watcher._stop_agents()
    assert agent.queue == [{'type': 'game_over', 'at': None, 'reason': 'shutdown'}]
    assert process.wait(timeout=10) is not None


def test_a_watcher_started_mid_game_seats_the_agent_by_lobby_slot(tmp_path: Path) -> None:
    folder = tmp_path / "LogFiles" / "AoE4_a"
    folder.mkdir(parents=True)
    at = datetime.now() - timedelta(minutes=1)
    log = [f"{at:%H:%M:%S}.000   {line[15:]}" for line in GAME_START]
    log[-1:-1] = [f"{at:%H:%M:%S}.000   Player 1 (team 1): 2 A.I. Easy, rus", f"{at:%H:%M:%S}.000   Player 2 (team 2): Me, english"]
    (folder / "warnings.txt").write_text("\n".join([f"{at:%H:%M:%S}.000   GAME -- Current Steam name is [Me]"] + log) + "\n",
                                         encoding="utf-8")
    roster = ["slotindex: [ 0 ]", "slotindex: [ 1 ]", "setupindex: [ 1 ]", "simid: [ 1000 ]", "setupindex: [ 0 ]", "simid: [ 1006 ]"]
    (folder / "DataCRC000.txt").write_text(SEAT_1 + "\n".join(roster) + "\n", encoding="utf-8")
    watcher = Watcher(tmp_path, tmp_path / "runs")
    launches = []
    watcher.session._launch = lambda state, at, seats: launches.append((state, seats))
    watcher._read_lines()
    [(state, seats)] = launches
    assert seats == [1]
    assert (state['local_player'], [(p.id, p.name) for p in state['player']]) == (1, [(2, "2 A.I. Easy"), (1, "Me")])
