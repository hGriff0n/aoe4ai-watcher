import pytest

from modtest.fakes import ScarError


def test_enable_switches_an_ai_player(world, lua) -> None:
    world.add_player(id=1, ai=True)
    assert lua("AI_IsAIPlayer(Player_FromId(1))") is True
    lua("AI_Enable(Player_FromId(1), false)")
    assert world.players[1].ai_enabled is False
    assert lua("AI_IsAIPlayer(Player_FromId(1))") is True
    lua("AI_Enable(Player_FromId(1), true)")
    assert world.players[1].ai_enabled is True


def test_enable_refuses_a_human(world, lua) -> None:
    world.add_player(id=1)
    assert lua("AI_IsAIPlayer(Player_FromId(1))") is False
    with pytest.raises(ScarError, match="AI_Enable: argument 1 is player 1, which is not an AI player"):
        lua("AI_Enable(Player_FromId(1), false)")
