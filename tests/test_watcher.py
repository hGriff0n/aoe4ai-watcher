import subprocess
import sys
from datetime import datetime, timedelta
from pathlib import Path

from harness.gameshim.ipc_server import AgentHandle
from harness.gameshim.session import Session
from harness.gameshim.watcher import Watcher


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
    watcher.session = Session(launch=lambda facts, at, seats: None, emit=watcher._send, datacrc=lambda at: SEAT_1)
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
    assert watcher._claim_game_dir(later) == root / "game_0001"  # no counter yet
    root.mkdir(parents=True, exist_ok=True)
    (root / "last_game.txt").write_text("45", encoding="utf-8")
    assert watcher._claim_game_dir(later) == root / "game_0046"
    assert (root / "game_0046").is_dir()


def test_a_running_game_keeps_the_folder_its_recorder_already_took(tmp_path: Path) -> None:
    watcher = Watcher(tmp_path, tmp_path / "runs")
    root = tmp_path / "Scratch" / "aoe4ai"
    root.mkdir(parents=True)
    (root / "last_game.txt").write_text("45", encoding="utf-8")
    assert watcher._claim_game_dir(datetime.now() - timedelta(minutes=1)) == root / "game_0045"
    assert watcher._claim_game_dir(datetime.now() + timedelta(minutes=1)) == root / "game_0046"
