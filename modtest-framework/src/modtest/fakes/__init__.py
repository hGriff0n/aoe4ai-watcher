"""SCAR API fakes over the World, one module per family. Each module's `fakes(ctx)` returns
`{global name: callable}`; `install_all` installs every family into the Env."""

from __future__ import annotations

from types import ModuleType
from typing import Callable, Dict, List

from modtest.fakes import ai, blueprint, core, entity, groups, misc, player, setup, squad, ui
from modtest.fakes import world as world_fakes
from modtest.fakes.context import Context, ScarError

FAMILIES: List[ModuleType] = [player, squad, entity, groups, world_fakes, misc, blueprint, core, ui, setup, ai]


def all_fakes(ctx: Context) -> Dict[str, Callable]:
    out: Dict[str, Callable] = {}
    for family in FAMILIES:
        out.update(family.fakes(ctx))
    return out


def install_all(ctx: Context) -> None:
    known = set(ctx.env.data['functions'])
    for name, fn in all_fakes(ctx).items():
        # a fake for a name the game doesn't have would hide a mod bug
        if name not in known:
            raise ValueError(f"fake {name} is not a function in the game's environment dump")
        ctx.env.install(name, fn)
        ctx.installed.add(name)


__all__ = ["Context", "ScarError", "FAMILIES", "all_fakes", "install_all"]
