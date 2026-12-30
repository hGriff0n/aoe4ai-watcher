import pytest

from modtest.fakes import Context, ScarError


@pytest.fixture
def players(world, ctx: Context):
    p1 = world.add_player(id=1, name="Alice", race="english", team=1, local=True, age=2,
                          start=(10, 0, 20), resources={'food': 300, 'wood': 150}, population=12, max_population=120)
    p2 = world.add_player(id=2, name="Bob", race="french", team=2)
    return ctx.player_handle(p1), ctx.player_handle(p2)


def test_player_getters_read_the_world(lua, players) -> None:
    p1, _ = players
    assert lua("Player_GetID(P)", P=p1) == 1
    assert lua("Player_GetRaceName(P)", P=p1) == "english"
    assert lua("Player_GetTeam(P)", P=p1) == 1
    assert lua("Player_IsAlive(P)", P=p1) is True
    assert lua("Player_GetCurrentAge(P)", P=p1) == 2
    assert lua("Player_GetCurrentPopulation(P, CT_Personnel)", P=p1) == 12
    assert lua("Player_GetMaxPopulationCap(P)", P=p1) == 120


def test_display_name_is_a_loc_string(lua, players) -> None:
    p1, _ = players
    assert lua("Player_GetDisplayName(P).LocString", P=p1) == "Alice"
    assert lua("scartype_tostring(Player_GetDisplayName(P))", P=p1) == "LOCSTRING"
    assert lua("tostring(Player_GetDisplayName(P))", P=p1).startswith("utf8_mt: ")


def test_resources_by_rt_constant(lua, players) -> None:
    p1, _ = players
    assert lua("Player_GetResource(P, RT_Food)", P=p1) == 300
    assert lua("Player_GetResource(P, RT_Gold)", P=p1) == 0
    lua("Player_SetResource(P, RT_Gold, 50)", P=p1)
    assert lua("Player_GetResource(P, RT_Gold)", P=p1) == 50


def test_starting_position_is_a_position_handle(lua, players) -> None:
    p1, _ = players
    assert lua("Player_GetStartingPosition(P).x", P=p1) == 10
    assert lua("scartype(Player_GetStartingPosition(P)) == ST_SCARPOS", P=p1) is True


def test_player_squads_and_entities_are_groups_over_the_world(world, lua, players) -> None:
    p1, _ = players
    world.add_squad(id=7, owner=1, bp="unit_knight_3_eng")
    world.add_entity(id=100, owner=1, bp="building_town_center_eng")
    world.add_entity(id=200, owner=2, bp="building_house_fre")
    assert lua("SGroup_CountSpawned(Player_GetSquads(P))", P=p1) == 1
    assert lua("Squad_GetID(SGroup_GetSpawnedSquadAt(Player_GetSquads(P), 1))", P=p1) == 7
    assert lua("EGroup_Count(Player_GetEntities(P))", P=p1) == 1
    assert lua("Entity_GetID(EGroup_GetEntityAt(Player_GetEntities(P), 1))", P=p1) == 100
    world.add_squad(id=8, owner=1, bp="unit_villager_1_eng")
    assert lua("SGroup_Count(Player_GetSquads(P))", P=p1) == 2


def test_visibility_uses_the_world_and_own_units_are_always_seen(world, ctx, lua, players) -> None:
    p1, p2 = players
    squad = world.add_squad(id=7, owner=2, bp="unit_knight_3_eng")
    assert lua("Player_CanSeeSquad(P, SGroup_GetSpawnedSquadAt(Player_GetSquads(Q), 1), false)", P=p1, Q=p2) is True
    ctx.sim.set_visible(7, player=1, visible=False)
    assert lua("Player_CanSeeSquad(P, SGroup_GetSpawnedSquadAt(Player_GetSquads(Q), 1), false)", P=p1, Q=p2) is False
    assert lua("Player_CanSeeSquad(Q, SGroup_GetSpawnedSquadAt(Player_GetSquads(Q), 1), false)", P=p1, Q=p2) is True
    assert lua("Player_CanSeeEntity(P, Entity_FromID(E))", P=p1, E=squad.entities[0]) is False


def test_wrong_argument_type_raises_naming_function_and_argument(lua, players) -> None:
    with pytest.raises(ScarError, match=r"Player_GetID: argument 1 expected a player"):
        lua("Player_GetID(7)")


def test_unknown_player_raises(lua, players) -> None:
    with pytest.raises(ScarError, match="Player_FromId"):
        lua("Player_FromId(99)")
    assert lua("Player_GetID(Player_FromId(2))") == 2


def test_every_position_is_in_sight(lua, players) -> None:
    p1, _ = players
    assert lua("Player_CanSeePosition(P, World_Pos(100, 0, -100))", P=p1) is True
    with pytest.raises(Exception, match="Player_CanSeePosition: argument 2 expected a position"):
        lua("Player_CanSeePosition(P, 5)", P=p1)


def test_player_entities_load_into_a_group(world, lua, players) -> None:
    p1, _ = players
    world.add_entity(id=100, owner=1, bp="building_house_eng")
    world.add_entity(id=101, owner=2, bp="building_house_fre")
    world.add_squad(id=7, owner=1, bp="unit_villager_1_eng")
    lua("G = EGroup_Create('mine'); Player_GetEntitiesEGroup(P, G)", P=p1)
    assert lua("EGroup_Count(G)") == 1
    assert lua("Entity_GetID(EGroup_GetEntityAt(G, 1))") == 100


def test_squad_cost_gives_the_four_resources(world, lua, players) -> None:
    p1, _ = players
    world.blueprints.override('squad', "unit_villager_1_eng", costs={'food': 50, 'popcap': 1, 'time': 20})
    cost = "Player_GetSquadBPCost(P, BP_GetSquadBlueprint('unit_villager_1_eng'))"
    assert [lua(f"{cost}.{r}", P=p1) for r in ("food", "wood", "gold", "stone")] == [50, 0, 0, 0]
    assert lua(f"{cost}.popcap", P=p1) is None


def test_upgrade_cost_gives_the_four_resources(world, lua, players) -> None:
    p1, _ = players
    cost = "Player_GetUpgradeBPCost(P, BP_GetUpgradeBlueprint('upgrade_unit_spearman_2'))"
    assert [lua(f"{cost}.{r}", P=p1) for r in ("food", "wood", "gold", "stone")] == [15, 0, 35, 0]


def test_type_to_squad_blueprint_follows_the_race(world, lua, players) -> None:
    p1, p2 = players
    convert = "BP_GetName(Cardinal_ConvertTypeToSquadBlueprint('villager', P))"
    assert lua(convert, P=p1) == "unit_villager_1_eng"
    assert lua(convert, P=p2) == "unit_villager_1_fre"
    world.players[2].race = "french_ha_01"
    assert lua(convert, P=p2) == "unit_villager_1_fre_ha_01"
    assert lua("Cardinal_ConvertTypeToSquadBlueprint({'villager'}, P)", P=p1) is not None
    assert lua("Cardinal_ConvertTypeToSquadBlueprint('dragon', P)", P=p1) is None


def test_set_resource_needs_a_number(world, lua) -> None:
    world.add_player(id=1)
    with pytest.raises(ScarError, match="Player_SetResource: argument 3 expected a number"):
        lua("Player_SetResource(Player_FromId(1), RT_Food, 'lots')")
