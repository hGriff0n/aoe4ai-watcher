"""Setup_* fakes: the lobby's options, from `World.win_condition_options`."""

from __future__ import annotations

from typing import Any, Callable, Dict

from modtest.fakes.context import Context


def fakes(ctx: Context) -> Dict[str, Callable]:
    def Setup_GetWinConditionOptions(options: Any) -> None:
        # The game fills the table it is given, a subtable per section
        for section, values in ctx.world.win_condition_options.items():
            options[section] = ctx.env.lua.table_from(dict(values))

    return {'Setup_GetWinConditionOptions': Setup_GetWinConditionOptions}
