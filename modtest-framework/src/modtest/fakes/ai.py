"""AI_* fakes: the game's built-in AI players."""

from __future__ import annotations

from typing import Any, Callable, Dict

from modtest.fakes.context import Context, ScarError
from modtest.handles import describe


def fakes(ctx: Context) -> Dict[str, Callable]:
    def AI_IsAIPlayer(p: Any) -> bool:
        return ctx.player("AI_IsAIPlayer", p).ai

    def AI_Enable(p: Any, enable: Any) -> None:
        player = ctx.player("AI_Enable", p)
        if not isinstance(enable, bool):
            raise ScarError(f"AI_Enable: argument 2 expected a boolean, got {describe(enable)}")
        # what the game does with a human is unknown, so a mod has to check first
        if not player.ai:
            raise ScarError(f"AI_Enable: argument 1 is player {player.id}, which is not an AI player")
        player.ai_enabled = enable

    return {k: v for k, v in locals().items() if k.startswith("AI_")}
