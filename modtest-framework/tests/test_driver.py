from pathlib import Path

import pytest

from modtest import Runner, ScarError, World

MOD = """
Core_RegisterModule("T")
Core_RegisterModule("U")
log = {}
local function note(s) log[#log + 1] = s end
function T_OnGameSetup() note("setup") end
function T_PreInit() note("preinit") end
function T_OnInit() note("init") end
function U_OnInit() note("u-init") end
function T_Start()
    note("start")
    Rule_Add(T_EveryTick)
    Rule_AddInterval(T_Half, 0.5)
    Rule_AddInterval(T_Counted, {delay = 0.25, interval = 0.125, count = 2}, {tag = "c"})
    Rule_AddOneShot(T_Once, 0.375)
    Rule_AddGlobalEvent(T_OnKill, GE_PlayerKilled)
end
ticks, halves, counted, once, kills = 0, {}, {}, nil, {}
function T_EveryTick() ticks = ticks + 1 end
function T_Half() halves[#halves + 1] = World_GetGameTime() end
function T_Counted(context, data) counted[#counted + 1] = data.tag .. World_GetGameTime() end
function T_Once() once = World_GetGameTime() end
function T_OnKill(context) kills[#kills + 1] = context.victim end
function T_RemovesItself() ticks = ticks + 100; Rule_RemoveMe() end
function T_OnKillOnce(context) kills[#kills + 1] = context.victim; Rule_RemoveMe() end
"""


@pytest.fixture
def runner(tmp_path: Path) -> Runner:
    (tmp_path / "mod.scar").write_text(MOD, encoding="utf-8")
    world = World()
    world.add_player(id=1, local=True)
    return Runner(tmp_path, "mod.scar", world)


def lua(runner: Runner, expr: str):
    return runner.env.run_string("return " + expr, "t")


def test_start_runs_hooks_in_core_order(runner: Runner) -> None:
    runner.start()
    log = list(lua(runner, "log").values())
    assert log[:2] == ["setup", "preinit"]
    assert sorted(log[2:4]) == ["init", "u-init"]
    assert log[4:] == ["start"]
    assert runner.modules == ["T", "U"]


def test_start_until_stops_after_a_hook_and_resumes_later(runner: Runner) -> None:
    runner.start(until="PreInit")
    assert list(lua(runner, "log").values()) == ["setup", "preinit"]
    assert runner.driver.hooks_run == ["OnGameSetup", "PreInit"]
    assert runner.driver.started is False
    runner.start(until="OnInit")
    assert sorted(lua(runner, "log").values()) == ["init", "preinit", "setup", "u-init"]
    runner.start()
    assert list(lua(runner, "log").values())[-1] == "start"
    assert runner.driver.started is True
    runner.start()
    assert len(lua(runner, "log")) == 5


def test_start_until_rejects_an_unknown_hook(runner: Runner) -> None:
    with pytest.raises(ValueError, match="Nope"):
        runner.start(until="Nope")


def init_order(tmp_path: Path) -> tuple:
    (tmp_path / "mod.scar").write_text(MOD, encoding="utf-8")
    runner = Runner(tmp_path, "mod.scar", World())
    runner.start(until="OnInit")
    return tuple(lua(runner, "log").values())[-2:]


def test_module_order_is_shuffled_so_no_test_can_depend_on_it(tmp_path: Path) -> None:
    # fresh seeds every run; both orders turn up within a few draws
    orders = set()
    for _ in range(60):
        orders.add(init_order(tmp_path))
        if len(orders) == 2:
            break
    assert orders == {("init", "u-init"), ("u-init", "init")}


def test_seed_replays_the_same_module_order(tmp_path: Path, capsys) -> None:
    # the one place a test passes seed=: it tests the replay itself. Never do this in a mod test.
    (tmp_path / "mod.scar").write_text(MOD, encoding="utf-8")
    first = Runner(tmp_path, "mod.scar", World())
    assert f"seed={first.seed}" in capsys.readouterr().out
    first.start(until="OnInit")
    replay = Runner(tmp_path, "mod.scar", World(), seed=first.seed)
    replay.start(until="OnInit")
    assert list(lua(first, "log").values()) == list(lua(replay, "log").values())


def test_step_advances_game_time_by_an_eighth(runner: Runner) -> None:
    runner.start()
    assert runner.game_time == 0
    runner.step()
    assert runner.game_time == 0.125
    runner.step(7)
    assert runner.game_time == 1.0


def test_rules_fire_when_due(runner: Runner) -> None:
    runner.start()
    runner.step(8)
    assert lua(runner, "ticks") == 8
    assert list(lua(runner, "halves").values()) == [0.5, 1.0]
    assert list(lua(runner, "counted").values()) == ["c0.25", "c0.375"]
    assert lua(runner, "once") == 0.375
    runner.step(8)
    assert lua(runner, "once") == 0.375
    assert len(lua(runner, "counted")) == 2
    assert len(lua(runner, "halves")) == 4


def test_rule_remove_and_remove_me(runner: Runner) -> None:
    runner.start()
    lua(runner, "Rule_Remove(T_EveryTick) or Rule_Add(T_RemovesItself)")
    runner.step(3)
    assert lua(runner, "ticks") == 100
    assert lua(runner, "Rule_Exists(T_RemovesItself)") is False
    assert lua(runner, "Rule_Exists(T_Half)") is True


def test_nothing_fires_before_time_moves(runner: Runner) -> None:
    runner.start()
    assert lua(runner, "ticks") == 0


def test_rule_callbacks_must_be_named_globals(runner: Runner) -> None:
    runner.start()
    with pytest.raises(ScarError, match="named global function"):
        lua(runner, "Rule_Add(function() end)")


def test_fire_event_delivers_a_table_payload(runner: Runner) -> None:
    runner.start()
    runner.fire_event("GE_PlayerKilled", {'victim': 2})
    runner.fire_event(runner.env.globals.GE_PlayerKilled, {'victim': 3})
    runner.fire_event("GE_SquadKilled", {'victim': 9})
    assert list(lua(runner, "kills").values()) == [2, 3]


def test_event_registration_needs_a_ge_enum(runner: Runner) -> None:
    runner.start()
    with pytest.raises(ScarError, match="GE_\\* event"):
        lua(runner, "Rule_AddGlobalEvent(T_OnKill, -5)")
    with pytest.raises(ScarError, match="argument 3 expected a GE_"):
        lua(runner, "Rule_AddPlayerEvent(T_OnKill, Player_FromId(1), -5)")


def test_remove_me_in_an_event_callback_removes_its_event_rule(runner: Runner) -> None:
    runner.start()
    lua(runner, "Rule_RemoveGlobalEvent(T_OnKill)")
    lua(runner, "Rule_AddGlobalEvent(T_OnKillOnce, GE_PlayerKilled)")
    runner.fire_event("GE_PlayerKilled", {'victim': 2})
    runner.fire_event("GE_PlayerKilled", {'victim': 3})
    assert list(lua(runner, "kills").values()) == [2]
    assert lua(runner, "Rule_Exists(T_OnKillOnce)") is False


@pytest.mark.parametrize("call", ["Rule_AddOneShot(T_Once, 'soon')", "Rule_ChangeInterval(T_Half, 'often')"])
def test_rule_times_must_be_numbers(runner: Runner, call: str) -> None:
    runner.start()
    with pytest.raises(ScarError, match="argument 2 expected a number"):
        lua(runner, call)


def test_prints_and_commands_are_captured(runner: Runner) -> None:
    runner.start()
    lua(runner, 'print("hello", 7)')
    lua(runner, "LocalCommand_SquadMovePos(World_GetPlayerAt(1), SGroup_Create('a'), World_Pos(1, 2, 3))")
    assert runner.prints == ["hello\t7"]
    assert runner.commands[0].name == "LocalCommand_SquadMovePos"
    assert runner.commands[0].args == (('player', 1), ('sgroup', 1), (1, 2, 3))
    assert runner.commands[0].game_time == 0


def test_command_changes_nothing(runner: Runner) -> None:
    runner.start()
    squad = runner.world.add_squad(id=7, owner=1, bp="unit_knight_3_eng", pos=(0, 0, 0))
    lua(runner, "LocalCommand_SquadAttackMovePos(World_GetPlayerAt(1), SGroup_Create('a'), World_Pos(50, 0, 50))")
    assert squad.pos == (0, 0, 0)
    assert runner.commands[-1].name == "LocalCommand_SquadAttackMovePos"
