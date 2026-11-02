import pytest

from modtest.fakes import ScarError


@pytest.fixture
def setup(world):
    world.add_player(id=1, name="first")
    world.add_player(id=2, name="second", local=True)


def test_world_players_in_order(lua, setup) -> None:
    assert lua("World_GetPlayerCount()") == 2
    assert lua("Player_GetID(World_GetPlayerAt(1))") == 1
    assert lua("Player_GetID(World_GetPlayerAt(2))") == 2
    with pytest.raises(ScarError, match="World_GetPlayerAt: index 3 out of range"):
        lua("World_GetPlayerAt(3)")


def test_local_player_is_the_flagged_one(lua, setup) -> None:
    assert lua("Player_GetID(Game_GetLocalPlayer())") == 2


def test_world_size_and_time(world, lua, setup) -> None:
    world.width, world.length = 300, 400
    world.game_time = 2.5
    assert lua("World_GetWidth()") == 300
    assert lua("World_GetLength()") == 400
    assert lua("World_GetGameTime()") == 2.5


def test_write_file_only_lands_under_scratch(ctx, lua, setup) -> None:
    assert lua("Misc_WriteFile('scratch:aoe4ai/out.txt', 'héllo')") == 6
    assert lua("Misc_WriteFile('SCRATCH:upper.txt', 'x')") == 1
    assert lua("Misc_WriteFile('data:nope.txt', 'x')") == 0
    assert lua("Misc_WriteFile('C:/abs/nope.txt', 'x')") == 0
    assert ctx.capture.scratch == {"aoe4ai/out.txt": "héllo", "upper.txt": "x"}


def test_read_file_sees_scratch_and_nothing_else(lua, setup) -> None:
    lua("Misc_WriteFile('scratch:counter.txt', '3')")
    assert lua("Misc_ReadFile('scratch:counter.txt')") == "3"
    assert lua("Misc_ReadFile('scratch:missing.txt')") == ""
    assert lua("Misc_ReadFile('C:/counter.txt')") == ""


@pytest.mark.parametrize("expr, name", [
    ("nil", "NIL"), ("true", "BOOLEAN"), ("3", "NUMBER"), ("'s'", "STRING"), ("{}", "TABLE"),
    ("print", "FUNCTION"), ("World_Pos(0,0,0)", "SCARPOS"), ("World_GetPlayerAt(1)", "PLAYER"),
    ("SGroup_Create('g')", "SGROUP"), ("EGroup_Create('g')", "EGROUP"),
    ("SBP.ENGLISH.UNIT_VILLAGER_1_ENG", "PBG"), ("Player_GetDisplayName(World_GetPlayerAt(1))", "LOCSTRING"),
    ("CMD_Move", "ENUM"),
])
def test_scartype_and_its_name(lua, setup, expr: str, name: str) -> None:
    assert lua(f"scartype_tostring({expr})") == name
    assert lua(f"scartype({expr}) == ST_{name}") is True


def test_scartype_of_squad_and_entity(world, lua, setup) -> None:
    world.add_squad(id=7, owner=1, bp="unit_knight_3_eng")
    assert lua("scartype(Squad_FromID(7)) == ST_SQUAD") is True
    assert lua("scartype(Squad_GetFirstEntity(Squad_FromID(7))) == ST_ENTITY") is True


def test_fatal_raises(lua, setup) -> None:
    with pytest.raises(ScarError, match="fatal: boom"):
        lua("fatal('boom')")


def test_blueprints_compare_structurally(lua, setup) -> None:
    assert lua("BP_GetSquadBlueprint('unit_knight_3_eng').PropertyBagGroupID == SBP.ENGLISH.UNIT_KNIGHT_3_ENG.PropertyBagGroupID") is True
    assert lua("BP_GetName(SBP.ENGLISH.UNIT_KNIGHT_3_ENG)") == "unit_knight_3_eng"
    assert lua("BP_GetName(BP_GetSquadBlueprint('unit_made_up'))") == "unit_made_up"
    assert lua("BP_GetSquadBlueprint('unit_knight_3_eng') == BP_GetEntityBlueprint('unit_knight_3_eng')") is False
