from pathlib import Path

import lupa.lua53 as lua53
import pytest

from modtest.env import Env


def test_runs_a_scar_file_into_globals(tmp_path: Path) -> None:
    scar = tmp_path / "hello.scar"
    scar.write_text('answer = 6 * 7\nfunction Greet(name) return "hi " .. name end\n', encoding="utf-8")
    env = Env()
    env.run_file(scar)
    assert env.globals.answer == 42
    assert env.globals.Greet("mod") == "hi mod"


def test_runtime_is_lua_53() -> None:
    assert Env().globals._VERSION == "Lua 5.3"


def test_error_names_file_and_line(tmp_path: Path) -> None:
    scar = tmp_path / "broken.scar"
    scar.write_text("local x = 1\nerror('boom')\n", encoding="utf-8")
    with pytest.raises(lua53.LuaError, match=r"broken\.scar:2: boom"):
        Env().run_file(scar, "broken.scar")


def test_syntax_error_names_file(tmp_path: Path) -> None:
    scar = tmp_path / "bad.scar"
    scar.write_text("function (\n", encoding="utf-8")
    with pytest.raises(lua53.LuaError, match=r"bad\.scar:1:"):
        Env().run_file(scar, "bad.scar")
