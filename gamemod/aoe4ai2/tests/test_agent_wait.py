"""gamemod/aoe4ai2's wait for the harness's Agents: pause at the start until agent_<n>.json is in the
game folder for every agent seat n, the lobby slots the Agent Seats section turns on."""

import json
from pathlib import Path
from typing import Iterable

from modtest import Runner, World

MOD_ROOT = Path(__file__).resolve().parents[1] / "assets" / "scar"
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


def test_a_seat_without_a_player_is_not_waited_for() -> None:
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


def ai_runner(seats: Iterable[int]) -> Runner:
    """Player 1 is an AI, player 2 a human."""
    r = runner(seats)
    r.world.players[1].ai = True
    return r


def test_the_ai_on_an_agent_seat_is_disabled() -> None:
    r = ai_runner(seats=(1,))
    r.start()
    assert r.world.players[1].ai_enabled is False
    assert "[AOE4AI] AI disabled for player=1" in r.prints


def test_the_ai_on_another_seat_and_a_human_on_an_agent_seat_are_left_alone() -> None:
    r = ai_runner(seats=(2,))
    r.start()  # the AI_Enable fake raises for a human
    assert r.world.players[1].ai_enabled is True
    assert not any("AI disabled" in line for line in r.prints)


def test_the_ai_is_disabled_without_a_recorder() -> None:
    r = ai_runner(seats=(1,))
    r.env.run_string("function AoE4AI_GetGameDir() return nil end", "test")
    r.start()
    assert r.world.players[1].ai_enabled is False
    assert r.capture.ui == {}


def test_every_seat_is_the_lobby_slot() -> None:
    """The AI has the lowest player ID and so comes first in the game's order, but sits in slot 4 under the
    human in slot 2; slots 1 and 3 are empty."""
    world = World()
    world.add_player(id=1000, slot=4, name="Bot", team=1, ai=True)
    world.add_player(id=1006, slot=2, name="Me", team=2, local=True)
    world.win_condition_options = {'section_agent_seats': {f"option_agent_seat_{i}": i in (1, 4) for i in range(1, 9)}}
    r = Runner(MOD_ROOT, "winconditions/aoe4ai2.scar", world)
    game = "aoe4ai/game_0001/"
    r.start(until="OnInit")
    assert json.loads(r.scratch[game + "lobby.json"])['seats'] == {"2": "1006", "4": "1000"}
    r.scratch[game + "agent_4.json"] = "{}"
    r.scratch[game + "cmd_0_4.scar"] = "return {tostring(Player_GetID(P))}"
    r.scratch[game + "cmd_0_1.scar"] = "return {'nobody'}"
    r.start()
    assert world.players[1000].ai_enabled is False
    assert "[AOE4AI] agent seats=4" in r.prints
    r.step(3)
    assert r.capture.ui == {}
    ticks = [json.loads(t) for name, t in r.scratch.items() if name.startswith(game + "tick_")]
    assert [t['executed_script'] for t in ticks if 'executed_script' in t] == [["cmd_0_4"]]
    errors = [json.loads(t) for name, t in r.scratch.items() if name.startswith(game + "errors_")]
    assert ["cmd_0_4: 1000"] in errors
