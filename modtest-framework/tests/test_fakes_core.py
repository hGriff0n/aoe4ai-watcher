import pytest

from modtest.capture import CommandCall


@pytest.fixture
def setup(world, lua):
    world.add_player(id=1)
    world.add_player(id=2)
    lua("""(function()
        log = {}
        Core_RegisterModule("Alpha")
        Core_RegisterModule("Beta")
        Core_RegisterModule("Alpha")
        function Alpha_OnPlayerDefeated(p, reason) log[#log + 1] = "alpha " .. Player_GetID(p) .. " " .. tostring(reason) end
        function Beta_OnPlayerDefeated(p, reason) log[#log + 1] = "beta" end
        function Beta_OnGameOver() log[#log + 1] = "over" end
    end)()""")


def test_register_module_once_and_mirror_the_registry(ctx, lua, setup) -> None:
    assert ctx.modules == ["Alpha", "Beta"]
    assert lua("t_registeredScriptModules[#t_registeredScriptModules].name") == "Beta"
    assert lua("Core_IsModuleRegistered('Alpha')") is True
    assert lua("Core_IsModuleRegistered('Gamma')") is None


def test_set_player_defeated_calls_every_module(ctx, world, lua, setup) -> None:
    lua("Core_SetPlayerDefeated(World_GetPlayerAt(2), nil, WR_CONQUEST)")
    # module order is shuffled per call, so compare as a set
    assert sorted(lua("log").values()) == ["alpha 2 1", "beta"]
    assert world.players[2].alive is False
    assert lua("Core_IsPlayerEliminated(World_GetPlayerAt(2))") is True
    assert ctx.capture.commands == [CommandCall("Core_SetPlayerDefeated", (2, 1), 0.0)]


def test_on_game_over_calls_delegates(ctx, lua, setup) -> None:
    lua("Core_OnGameOver()")
    assert list(lua("log").values()) == ["over"]
    assert ctx.capture.commands_named("Core_OnGameOver")


def test_call_delegate_functions_passes_arguments(lua, setup) -> None:
    lua("function Alpha_Custom(a, b) log[#log + 1] = a .. b end; Core_CallDelegateFunctions('Custom', 'x', 'y')")
    assert list(lua("log").values()) == ["xy"]


def test_core_commands_reach_the_command_hook(ctx, lua, setup) -> None:
    seen = []
    ctx.capture.on_command = seen.append
    lua("Core_SetPlayerDefeated(World_GetPlayerAt(2), nil, WR_CONQUEST)")
    lua("Core_OnGameOver()")
    assert [c.name for c in seen] == ["Core_SetPlayerDefeated", "Core_OnGameOver"]


def test_unregister_module_leaves_the_registry(ctx, lua, setup) -> None:
    lua("Core_UnregisterModule('Alpha')")
    assert ctx.modules == ["Beta"]
    names = [m.name for m in lua("t_registeredScriptModules").values()]
    assert "Alpha" not in names and "Beta" in names
