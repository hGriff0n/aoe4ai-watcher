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


def test_players_go_by_id_while_the_slot_is_the_lobbys(world, lua) -> None:
    world.add_player(id=1006)
    world.add_player(id=1001, slot=3)
    assert lua("Player_GetID(World_GetPlayerAt(1))") == 1001
    assert lua("Player_GetSlotIndex(World_GetPlayerAt(1))") == 3
    assert lua("Player_GetSlotIndex(World_GetPlayerAt(2))") == 1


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


def test_remove_file_deletes_a_scratch_file(ctx, lua, setup) -> None:
    lua("Misc_WriteFile('scratch:cmd.scar', 'x')")
    assert lua("Misc_RemoveFile('scratch:cmd.scar')") is True
    assert lua("Misc_RemoveFile('scratch:cmd.scar')") is True
    assert lua("Misc_RemoveFile('C:/cmd.scar')") is False
    assert ctx.capture.scratch == {}


def test_sim_rate_reads_back_what_was_set(ctx, lua, setup) -> None:
    assert lua("Misc_GetSimRate()") == 8
    lua("Misc_SetSimRate(0)")
    assert lua("Misc_GetSimRate()") == 0
    assert ctx.capture.sim_rate == 0
    with pytest.raises(ScarError, match="Misc_SetSimRate"):
        lua("Misc_SetSimRate('fast')")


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


def test_entities_near_a_point_by_owner_type(world, lua, setup) -> None:
    world.add_player(id=3, name="enemy", team=2)
    world.add_entity(id=10, owner=None, bp="resource_gold_deposit", pos=(3, 0, 4))
    world.add_entity(id=11, owner=2, bp="building_house_eng", pos=(0, 5, 0))
    world.add_entity(id=12, owner=1, bp="building_house_eng", pos=(1, 0, 1))
    world.add_entity(id=13, owner=3, bp="building_house_eng", pos=(-2, 0, 2))
    world.add_entity(id=14, owner=None, bp="resource_gold_deposit", pos=(6, 0, 0))
    world.add_entity(id=15, owner=None, bp="resource_gold_deposit", pos=(1, 0, 0), spawned=False)
    near = ("local eg = EGroup_CreateIfNotFound('near'); "
            "World_GetEntitiesNearPoint(Player_FromId(2), eg, World_Pos(0, 0, 0), 5, {t}); "
            "local ids = {{}}; for i = 1, EGroup_Count(eg) do ids[i] = Entity_GetID(EGroup_GetEntityAt(eg, i)) end; "
            "return table.concat(ids, ',')")
    assert lua(near.format(t="OT_Neutral")) == "10"  # 14 is out of range, 15 unspawned
    assert lua(near.format(t="OT_Player")) == "11"  # height doesn't count
    assert lua(near.format(t="OT_Ally")) == "12"
    assert lua(near.format(t="OT_Enemy")) == "13"


def test_the_ground_is_flat_land_unless_the_test_says_otherwise(world, lua, setup) -> None:
    world.add_entity(id=300, owner=None, bp="relic")
    moved = "World_GetSpawnablePosition(World_Pos({0}, 0, 2), Entity_FromID(300)).x - {0}"
    assert (lua("World_GetTerrainCellType(1, 2)"), lua("World_GetHeightAt(1, 2)")) == (1, 0)
    assert lua(moved.format(1)) == 0.5
    world.terrain = lambda x, z: (2, 7.5, x < 0)
    assert (lua("World_GetTerrainCellType(1, 2)"), lua("World_GetHeightAt(1, 2)")) == (2, 7.5)
    assert (lua(moved.format(-1)), lua(moved.format(1))) == (0.5, 4)
