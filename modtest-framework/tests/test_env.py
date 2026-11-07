from pathlib import Path

import lupa.lua53 as lua53
import pytest

from modtest.env import Env, ImportNotFound, NotFaked


@pytest.fixture(scope="module")
def env() -> Env:
    return Env()


def lua(env: Env, expr: str):
    return env.run_string("return " + expr, "test")


###
# Running files
###


def test_runs_a_scar_file_into_globals(tmp_path: Path) -> None:
    scar = tmp_path / "hello.scar"
    scar.write_text('answer = 6 * 7\nfunction Greet(name) return "hi " .. name end\n', encoding="utf-8")
    env = Env()
    env.run_file(scar)
    assert env.globals.answer == 42
    assert env.globals.Greet("mod") == "hi mod"


def test_runtime_is_lua_53(env: Env) -> None:
    assert env.globals._VERSION == "Lua 5.3"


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


###
# Stdlib per the spike
###


@pytest.mark.parametrize("name", ["io", "os", "debug", "package", "bit32", "require", "dofile",
                                  "loadstring", "setfenv", "getfenv", "python"])
def test_absent_stdlib_names_are_nil(env: Env, name: str) -> None:
    assert lua(env, name) is None


@pytest.mark.parametrize("name", ["string", "table", "math", "coroutine", "utf8", "load",
                                  "loadfile", "pairs", "setmetatable", "print", "_G"])
def test_present_stdlib_names_exist(env: Env, name: str) -> None:
    assert lua(env, name) is not None


def test_stdlib_tables_are_lupas_own(env: Env) -> None:
    assert lua(env, 'string.format("%d", 3)') == "3"
    assert lua(env, "math.floor(2.5)") == 2


###
# Globals per kind
###


def test_engine_function_without_fake_raises_not_faked(env: Env) -> None:
    with pytest.raises(NotFaked, match="Entity_GetID"):
        lua(env, "Entity_GetID(1)")


def test_library_function_without_fake_raises_not_faked(env: Env) -> None:
    with pytest.raises(NotFaked, match="Rule_AddInterval"):
        lua(env, "Rule_AddInterval(print, 1)")


def test_not_faked_is_a_lua_error_under_pcall(env: Env) -> None:
    ok, err = env.run_string("local ok, err = pcall(Entity_GetID, 1); return ok, tostring(err)", "t")
    assert ok is False
    assert "Entity_GetID" in err


def test_enum_is_opaque_userdata_equal_only_to_itself(env: Env) -> None:
    assert lua(env, "type(ST_ENTITY)") == "userdata"
    assert lua(env, "tostring(ST_ENTITY)") == "ScarType(11)"
    assert lua(env, "tostring(ABORTED)") == "PlayerState(1)"
    assert lua(env, "ST_ENTITY == ST_ENTITY") is True
    assert lua(env, "ST_ENTITY == ST_SQUAD") is False
    assert lua(env, "CMD_Move ~= nil") is True


def test_constants_have_dumped_values(env: Env) -> None:
    assert lua(env, "AGE_FEUDAL") == 2
    assert lua(env, "AT_CIRCLE") == "icons/minimap/area_circle"
    assert lua(env, "RT_Food") == 2


def test_nil_constant_and_absent_names_are_nil(env: Env) -> None:
    assert lua(env, "TIMER_PAUSED") is None
    assert lua(env, "getmapname") is None
    assert lua(env, "Sim_Something") is None


def test_blueprint_tables_hold_blueprint_handles(env: Env) -> None:
    assert lua(env, "SBP.ABBASID.UNIT_ARCHER_2_ABB.PropertyBagGroupID") == 199706
    assert lua(env, "tostring(SBP.ABBASID.UNIT_ARCHER_2_ABB)").startswith("pbg _mt: ")
    assert env.handles.kind(lua(env, "SBP.ABBASID.UNIT_ARCHER_2_ABB")) == "blueprint"


def test_state_tables_have_dumped_keys(env: Env) -> None:
    assert lua(env, "t_registeredScriptModules[1].name") == "ReplayStatViewer"
    assert lua(env, "_vision.entity_type") == "trade_post"
    assert lua(env, "type(sg_allsquads)") == "table"


def test_function_inside_table_is_a_named_stub(env: Env) -> None:
    with pytest.raises(NotFaked, match=r"Event\.GetNumWaits"):
        lua(env, "Event.GetNumWaits()")


@pytest.mark.parametrize("name", ["_mod", "DynImport", "Import_UseAbsoluteDir", "Mod_OnInit", "AoE4Dump_Start"])
def test_dump_mods_own_names_are_left_out(env: Env, name: str) -> None:
    assert lua(env, name) is None


###
# import
###


@pytest.fixture
def mod(tmp_path: Path) -> Path:
    (tmp_path / "utils").mkdir()
    (tmp_path / "utils" / "Counter.scar").write_text("count = (count or 0) + 1\n", encoding="utf-8")
    (tmp_path / "broken.scar").write_text("\n\nerror('bad file')\n", encoding="utf-8")
    return tmp_path


def test_import_runs_a_mod_file_once_per_normalized_path(mod: Path) -> None:
    env = Env(mod_root=mod)
    env.run_string('import("utils/Counter.scar")', "t")
    env.run_string('import("utils/counter.scar")', "t")
    env.run_string('import("Utils\\\\COUNTER.scar")', "t")
    assert env.globals.count == 1
    assert env.imported == ["utils/counter.scar"]


def test_import_error_points_at_the_mod_file(mod: Path) -> None:
    with pytest.raises(lua53.LuaError, match=r"broken\.scar:3: bad file"):
        Env(mod_root=mod).run_string('import("broken.scar")', "t")


def test_import_of_a_game_script_is_recorded_and_runs_nothing(mod: Path) -> None:
    env = Env(mod_root=mod)
    env.run_string('import("Cardinal.scar")\nimport("gamemodes/standard_mode.scar")', "t")
    assert env.game_imports == ["cardinal.scar", "gamemodes/standard_mode.scar"]
    assert env.imported == []


def test_import_of_an_unknown_path_raises_naming_it(mod: Path) -> None:
    with pytest.raises(ImportNotFound, match="missing/file.scar"):
        Env(mod_root=mod).run_string('import("missing/file.scar")', "t")


def test_import_prefers_the_mod_file_over_a_game_script(mod: Path) -> None:
    (mod / "cardinal.scar").write_text("mine = true\n", encoding="utf-8")
    env = Env(mod_root=mod)
    env.run_string('import("Cardinal.scar")', "t")
    assert env.globals.mine is True
    assert env.game_imports == []


###
# loadfile
###


def test_loadfile_maps_an_absolute_prefix_to_the_mod_root(mod: Path) -> None:
    env = Env(mod_root=mod, prefixes={"C:/Users/someone/mod/assets/scar/": mod})
    env.run_string('assert(loadfile("C:/Users/Someone/Mod/assets/scar/utils/counter.scar"))()', "t")
    assert env.globals.count == 1


def test_loadfile_returns_nil_and_message_for_a_missing_file(mod: Path) -> None:
    env = Env(mod_root=mod, prefixes={"C:/mod/": mod})
    assert env.run_string('return loadfile("C:/mod/nope.scar")', "t") == (None, "cannot open C:/mod/nope.scar")


def test_loadfile_error_points_at_the_mod_file(mod: Path) -> None:
    env = Env(mod_root=mod, prefixes={"C:/mod/": mod})
    with pytest.raises(lua53.LuaError, match=r"broken\.scar:3: bad file"):
        env.run_string('assert(loadfile("C:/mod/broken.scar"))()', "t")


def test_loadfile_reads_a_host_path_without_a_prefix(mod: Path) -> None:
    env = Env(mod_root=mod)
    env.run_string(f'assert(loadfile("{(mod / "utils" / "Counter.scar").as_posix()}"))()', "t")
    assert env.globals.count == 1
