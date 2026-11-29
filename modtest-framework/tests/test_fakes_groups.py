import pytest

from modtest.fakes import ScarError


@pytest.fixture
def setup(world):
    world.add_player(id=1)
    world.add_squad(id=7, owner=1, bp="unit_knight_3_eng")
    world.add_squad(id=8, owner=1, bp="unit_knight_3_eng", spawned=False)
    world.add_entity(id=100, owner=1, bp="building_house_eng")


def test_sgroup_lists_what_was_added_until_cleared(lua, setup) -> None:
    lua("G = SGroup_Create('army')")
    assert lua("SGroup_GetName(G)") == "army"
    assert lua("SGroup_Count(G)") == 0
    lua("SGroup_Add(G, Squad_FromID(7)); SGroup_Add(G, Squad_FromID(8)); SGroup_Add(G, Squad_FromID(7))")
    assert lua("SGroup_Count(G)") == 2
    assert lua("SGroup_CountSpawned(G)") == 1
    assert lua("Squad_GetID(SGroup_GetSpawnedSquadAt(G, 1))") == 7
    assert lua("Squad_GetID(SGroup_GetSquadAt(G, 2))") == 8
    assert lua("SGroup_ContainsSquad(G, Squad_FromID(8))") is True
    lua("SGroup_Remove(G, Squad_FromID(8))")
    assert lua("SGroup_Count(G)") == 1
    lua("SGroup_Clear(G)")
    assert lua("SGroup_Count(G)") == 0


def test_group_names_resolve_to_the_same_group(lua, setup) -> None:
    assert lua("SGroup_Create('a') == SGroup_Create('a')") is True
    assert lua("SGroup_Exists('a')") is True
    assert lua("SGroup_Exists('b')") is False
    assert lua("SGroup_FromName('a') == SGroup_Create('a')") is True
    assert lua("SGroup_Create('a') == SGroup_Create('c')") is False


def test_destroyed_group_is_unusable(lua, setup) -> None:
    lua("G = EGroup_Create('tmp'); EGroup_Destroy(G)")
    assert lua("EGroup_Exists('tmp')") is False
    with pytest.raises(ScarError, match="EGroup_Count: argument 1 is egroup"):
        lua("EGroup_Count(G)")


def test_world_get_all_entities_fills_an_egroup(lua, setup) -> None:
    lua("G = EGroup_Create('all'); EGroup_Add(G, Entity_FromID(100)); World_GetAllEntities(G)")
    assert lua("EGroup_Count(G)") == 3
    ids = lua("(function() local t = {} for i = 1, EGroup_Count(G) do t[i] = Entity_GetID(EGroup_GetEntityAt(G, i)) end return table.concat(t, ',') end)()")
    assert "100" in ids


def test_destroying_a_member_drops_it_from_groups(world, ctx, lua, setup) -> None:
    lua("G = SGroup_Create('army'); SGroup_Add(G, Squad_FromID(7)); Squad_Destroy(Squad_FromID(7))")
    assert lua("SGroup_Count(G)") == 0
    lua("E = EGroup_Create('b'); EGroup_Add(E, Entity_FromID(100))")
    ctx.sim.destroy_entity(100)
    assert lua("EGroup_Count(E)") == 0


def test_index_out_of_range_raises(lua, setup) -> None:
    with pytest.raises(ScarError, match=r"SGroup_GetSquadAt: index 3 out of range 1\.\.0"):
        lua("SGroup_GetSquadAt(SGroup_Create('x'), 3)")


def test_for_each_visits_members_and_stops_on_true(lua, setup) -> None:
    lua("G = SGroup_Create('army'); SGroup_Add(G, Squad_FromID(7)); SGroup_Add(G, Squad_FromID(8))")
    assert lua("(function() local n = 0; SGroup_ForEach(G, function(g, i, s) n = n + Squad_GetID(s); return false end); return n end)()") == 15
    assert lua("(function() local n = 0; SGroup_ForEach(G, function(g, i, s) n = n + 1; return true end); return n end)()") == 1


def ids(lua, g: str) -> list:
    return [lua(f"Entity_GetID(EGroup_GetEntityAt({g}, {i}))") for i in range(1, lua(f"EGroup_Count({g})") + 1)]


def test_egroup_filter_by_type_name_or_blueprint(world, lua, setup) -> None:
    world.add_entity(id=101, owner=1, bp="building_town_center_eng")
    world.add_entity(id=102, owner=1, bp="building_town_center_capital_eng")
    lua("G = EGroup_Create('all'); for _, id in ipairs({100, 101, 102}) do EGroup_Add(G, Entity_FromID(id)) end")
    lua("EGroup_Filter(G, 'town_center', FILTER_KEEP)")
    assert ids(lua, "G") == [101, 102]
    lua("S = EGroup_Create('split'); EGroup_Filter(G, BP_GetEntityBlueprint('building_town_center_eng'), FILTER_REMOVE, S)")
    assert ids(lua, "G") == [102]
    assert ids(lua, "S") == [101]
    with pytest.raises(ScarError, match="FILTER_KEEP or FILTER_REMOVE"):
        lua("EGroup_Filter(G, 'town_center', 3)")


def test_egroup_filter_under_construction(world, lua, setup) -> None:
    world.add_entity(id=101, owner=1, bp="building_house_eng", complete=False)
    lua("G = EGroup_Create('all'); EGroup_Add(G, Entity_FromID(100)); EGroup_Add(G, Entity_FromID(101))")
    lua("EGroup_FilterUnderConstruction(G, FILTER_REMOVE)")
    assert ids(lua, "G") == [100]
    with pytest.raises(ScarError, match="argument 2 expected FILTER_KEEP"):
        lua("EGroup_FilterUnderConstruction(G, 3)")
