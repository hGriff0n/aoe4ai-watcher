from pathlib import Path

import lupa.lua53 as lua53
import pytest

from modtest.capture import Capture
from modtest.env import Env
from modtest.fakes import Context, install_all
from modtest.world import World


@pytest.fixture
def world() -> World:
    return World()


@pytest.fixture
def ctx(world: World, tmp_path: Path) -> Context:
    """An Env with every fake installed over `world`, with `tmp_path` as the mod root."""
    context = Context(Env(mod_root=tmp_path), world, Capture())
    install_all(context)
    return context


@pytest.fixture
def lua(ctx: Context):
    """Evaluates a Lua expression or runs statements; `lua("Player_GetID(P)", P=handle)` binds
    globals first."""

    def run(code: str, **bindings):
        for name, value in bindings.items():
            ctx.env.globals[name] = value
        try:
            chunk = ctx.env.compile("return " + code, "test")
        except lua53.LuaError:
            chunk = ctx.env.compile(code, "test")
        return chunk()

    return run
