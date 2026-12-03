"""gamemod/aoe4ai2's wait for the harness's Agent: pause at the start unless agent_<n>.json is
in the game folder, n the local player's number in World_GetPlayerAt order."""

from pathlib import Path

from modtest import Runner, World

MOD_ROOT = Path(__file__).resolve().parents[2] / "gamemod" / "aoe4ai2" / "assets" / "scar"
READY = "aoe4ai/game_0001/agent_2.json"
UI = "AoE4AIAgentWait"


def runner() -> Runner:
    world = World()
    world.add_player(id=1, name="Bot", team=1)
    world.add_player(id=2, name="Me", team=2, local=True)
    r = Runner(MOD_ROOT, "winconditions/aoe4ai2.scar", world)
    r.start(until="OnInit")
    return r


def test_a_ready_agent_lets_the_game_run() -> None:
    r = runner()
    r.scratch[READY] = '{"agent": "agent_1"}'
    r.start()
    r.step(3)
    assert r.capture.ui == {}
    assert r.capture.sim_rate == 8


def test_no_agent_shows_the_message_then_pauses_until_continue() -> None:
    r = runner()
    r.start()
    r.step()
    assert UI in r.capture.ui
    assert r.capture.sim_rate == 8  # the UI loads a tick before the pause
    r.step()
    assert r.capture.sim_rate == 0
    r.ctx.env.globals.AoE4AIWait_Continue()
    assert r.capture.ui == {}
    assert r.capture.sim_rate == 8


def test_an_agent_ready_before_the_pause_lets_the_game_run() -> None:
    r = runner()
    r.start()
    r.step()
    r.scratch[READY] = '{"agent": "agent_1"}'
    r.step()
    assert r.capture.ui == {}
    assert r.capture.sim_rate == 8


def test_continue_before_the_pause_cancels_it() -> None:
    r = runner()
    r.start()
    r.step()
    r.ctx.env.globals.AoE4AIWait_Continue()
    r.step()
    assert r.capture.ui == {}
    assert r.capture.sim_rate == 8
