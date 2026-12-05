"""gamemod/aoe4ai2's wait for the harness's Agents: pause at the start until agent_<n>.json is in the
game folder for every agent seat n, the players the lobby's Agent Seats section turns on."""

from pathlib import Path
from typing import Iterable

from modtest import Runner, World

MOD_ROOT = Path(__file__).resolve().parents[2] / "gamemod" / "aoe4ai2" / "assets" / "scar"
UI = "AoE4AIAgentWait"


def ready(seat: int) -> str:
    return f"aoe4ai/game_0001/agent_{seat}.json"


def runner(seats: Iterable[int] = (2,)) -> Runner:
    world = World()
    world.add_player(id=1, name="Bot", team=1)
    world.add_player(id=2, name="Me", team=2, local=True)
    world.win_condition_options = {'section_agent_seats': {f"option_agent_seat_{i}": i in seats for i in range(1, 9)}}
    r = Runner(MOD_ROOT, "winconditions/aoe4ai2.scar", world)
    r.start(until="OnInit")
    return r


def press_continue(r: Runner) -> None:
    r.ctx.env.globals.AoE4AIWait_Continue()


def test_ready_agents_let_the_game_run() -> None:
    r = runner(seats=(1, 2))
    r.scratch[ready(1)] = '{"agent": "agent_1"}'
    r.scratch[ready(2)] = '{"agent": "agent_2"}'
    r.start()
    r.step(3)
    assert r.capture.ui == {}
    assert r.capture.sim_rate == 8


def test_no_agent_seats_lets_the_game_run() -> None:
    r = runner(seats=())
    r.start()
    r.step(3)
    assert r.capture.ui == {}
    assert r.capture.sim_rate == 8


def test_a_seat_past_the_player_count_is_not_waited_for() -> None:
    r = runner(seats=(2, 3))
    r.scratch[ready(2)] = '{"agent": "agent_1"}'
    r.start()
    r.step(3)
    assert r.capture.ui == {}


def test_a_missing_agent_pauses_until_continue_finds_every_one() -> None:
    r = runner(seats=(1, 2))
    r.scratch[ready(1)] = '{"agent": "agent_1"}'
    r.start()
    r.step()
    assert "player 2." in r.capture.ui[UI]
    assert r.capture.sim_rate == 8  # the UI loads a tick before the pause
    r.step()
    assert r.capture.sim_rate == 0
    press_continue(r)
    assert UI in r.capture.ui
    assert r.capture.sim_rate == 0
    r.scratch[ready(2)] = '{"agent": "agent_2"}'
    press_continue(r)
    assert r.capture.ui == {}
    assert r.capture.sim_rate == 8


def test_an_agent_ready_before_the_pause_lets_the_game_run() -> None:
    r = runner()
    r.start()
    r.step()
    r.scratch[ready(2)] = '{"agent": "agent_1"}'
    r.step()
    assert r.capture.ui == {}
    assert r.capture.sim_rate == 8


def test_continue_before_the_pause_without_an_agent_still_pauses() -> None:
    r = runner()
    r.start()
    r.step()
    press_continue(r)
    r.step()
    assert UI in r.capture.ui
    assert r.capture.sim_rate == 0
