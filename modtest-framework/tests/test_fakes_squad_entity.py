import pytest

from modtest.fakes import Context, ScarError


@pytest.fixture
def setup(world, ctx: Context):
    world.add_player(id=1)
    world.add_player(id=2)
    squad = world.add_squad(id=7, owner=2, bp="unit_knight_3_eng", pos=(10, 0, 10), health=180)
    node = world.add_entity(id=300, owner=None, bp="resource_gold_deposit", pos=(5, 1, 5), resources={'gold': 900})
    return squad, node


def test_squad_round_trips_through_ids(lua, setup) -> None:
    assert lua("Squad_GetID(Squad_FromID(7))") == 7
    assert lua("Squad_FromID(7) == Squad_FromID(7)") is True
    assert lua("Squad_IsValid(7)") is True
    assert lua("Squad_IsValid(8)") is False
    assert lua("tostring(Squad_FromID(7))").startswith("sqd _mt: ")


def test_squad_blueprint_health_and_position(lua, setup) -> None:
    assert lua("BP_GetName(Squad_GetBlueprint(Squad_FromID(7)))") == "unit_knight_3_eng"
    assert lua("Squad_GetBlueprint(Squad_FromID(7)).PropertyBagGroupID") == 166401
    assert lua("Squad_GetHealth(Squad_FromID(7))") == 180
    pos = lua("Squad_GetPosition(Squad_FromID(7))")
    assert (pos.x, pos.y, pos.z) == (10, 0, 10)
    assert lua("Player_GetID(Squad_GetPlayerOwner(Squad_FromID(7)))") == 2


def test_squad_members_are_entities(lua, setup) -> None:
    squad, _ = setup
    assert lua("Squad_Count(Squad_FromID(7))") == 1
    assert lua("Entity_GetID(Squad_GetFirstEntity(Squad_FromID(7)))") == squad.entities[0]
    assert lua("Entity_GetHealth(Squad_GetFirstEntity(Squad_FromID(7)))") == 180
    assert lua("BP_GetName(Entity_GetBlueprint(Squad_GetFirstEntity(Squad_FromID(7))))") == "unit_knight_3_eng"
    assert lua("Squad_GetID(Entity_GetSquad(Squad_GetFirstEntity(Squad_FromID(7))))") == 7


def test_a_squad_names_the_building_or_squad_it_is_held_in(lua, world, setup) -> None:
    squad, _ = setup
    world.add_entity(id=100, owner=2, bp="building_house_control_eng")
    world.add_squad(id=8, owner=2, bp="unit_ram_3_eng")

    def held() -> tuple:
        return lua("Squad_IsInHoldEntity(Squad_FromID(7))"), lua("Squad_IsInHoldSquad(Squad_FromID(7))")

    assert held() == (False, False)
    squad.hold_entity = 100
    assert held() == (True, False)
    assert lua("Entity_GetID(Squad_GetHoldEntity(Squad_FromID(7)))") == 100
    squad.hold_entity, squad.hold_squad = None, 8
    assert held() == (False, True)
    assert lua("Squad_GetID(Squad_GetHoldSquad(Squad_FromID(7)))") == 8


def test_entity_round_trips_and_world_ownership(lua, setup) -> None:
    assert lua("Entity_GetID(Entity_FromID(300))") == 300
    assert lua("Entity_FromID(300) == Entity_FromID(300)") is True
    assert lua("Entity_IsValid(300)") is True
    assert lua("World_OwnsEntity(Entity_FromID(300))") is True
    assert lua("Entity_IsSpawned(Entity_FromID(300))") is True
    assert lua("Entity_GetResource(Entity_FromID(300), RT_Gold)") == 900
    assert lua("Entity_GetResource(Entity_FromID(300), RT_Food)") == 0
    assert lua("Entity_GetPosition(Entity_FromID(300)).y") == 1


def test_world_owned_entity_has_no_player_owner(lua, setup) -> None:
    with pytest.raises(ScarError, match="Entity_GetPlayerOwner"):
        lua("Entity_GetPlayerOwner(Entity_FromID(300))")


def test_destroyed_objects_keep_their_handles_but_are_invalid(lua, setup) -> None:
    squad, _ = setup
    member = squad.entities[0]
    lua("S = Squad_FromID(7); E = Entity_FromID(300); Squad_Destroy(S); Entity_Destroy(E)")
    assert lua("Squad_IsValid(7)") is False
    assert lua("Entity_IsValid(300)") is False
    assert lua("Entity_IsValid(M)", M=member) is False
    assert lua("S.SquadID") == 7
    with pytest.raises(ScarError, match="Squad_GetID: argument 1 is squad 7, which is destroyed"):
        lua("Squad_GetID(S)")
    with pytest.raises(ScarError, match="Entity_FromID: no entity with id 300"):
        lua("Entity_FromID(300)")


def test_mod_created_squads_are_seen_everywhere(world, lua, setup) -> None:
    sid = lua("Squad_GetID(Squad_CreateAndSpawnToward(SBP.ENGLISH.UNIT_VILLAGER_1_ENG, Player_FromId(1), 3, World_Pos(1, 0, 2), World_Pos(0, 0, 0)))")
    assert sid in world.squads
    assert world.squads[sid].bp == "unit_villager_1_eng"
    assert world.squads[sid].owner == 1
    assert lua("Squad_Count(Squad_FromID(S))", S=sid) == 3
    assert lua("SGroup_CountSpawned(Player_GetSquads(Player_FromId(1)))") == 1
    assert lua("BP_GetName(Squad_GetBlueprint(Squad_FromID(S)))", S=sid) == "unit_villager_1_eng"


def test_entity_create_then_spawn(world, lua, setup) -> None:
    eid = lua("Entity_GetID(Entity_Create(BP_GetEntityBlueprint('building_house_eng'), Player_FromId(1), World_Pos(3, 0, 3), true))")
    assert lua("Entity_IsSpawned(Entity_FromID(E))", E=eid) is False
    assert lua("EGroup_CountSpawned(Player_GetEntities(Player_FromId(1)))") == 0
    lua("Entity_Spawn(Entity_FromID(E))", E=eid)
    assert lua("Entity_IsSpawned(Entity_FromID(E))", E=eid) is True
    assert world.entities[eid].bp == "building_house_eng"


def test_set_health_is_a_fraction_of_max(world, lua, setup) -> None:
    lua("Squad_SetHealth(Squad_FromID(7), 0.5)")
    assert lua("Squad_GetHealth(Squad_FromID(7))") == 90
    lua("Entity_SetHealth(Entity_FromID(300), 0)")
    assert lua("Entity_IsAlive(Entity_FromID(300))") is False


@pytest.mark.parametrize("call", ["Squad_SetHealth(Squad_FromID(7), 'x')", "Entity_SetHealth(Entity_FromID(300), 'x')",
                                  "World_Pos(1, 'x', 2)"])
def test_a_non_number_is_a_scar_error(lua, setup, call) -> None:
    with pytest.raises(ScarError, match="expected a number"):
        lua(call)


def test_deposit_amount_is_what_the_node_holds(lua, setup) -> None:
    assert lua("Entity_GetRemainingResourceDepositAmount(Entity_FromID(300))") == 900
    squad, _ = setup
    assert lua("Entity_GetRemainingResourceDepositAmount(Entity_FromID(E))", E=squad.entities[0]) == 0


def test_committed_deposit_is_the_node_the_squad_gathers(lua, setup) -> None:
    squad, _ = setup
    target = 'Entity_GetStateTreeTargeting_EntityTarget(Entity_FromID(E), "statetree_commited_target_type", "COMMITTED_RESOURCE_DEPOSIT")'
    assert lua(target, E=squad.entities[0]) is None
    squad.gathering = 300
    assert lua(f"Entity_GetID({target})", E=squad.entities[0]) == 300
    physical = 'Entity_GetStateTreeTargeting_EntityTarget(Entity_FromID(E), "statetree_physical_target_type", "PHYSICAL_RESOURCE_DEPOSIT")'
    assert lua(f"Entity_GetID({physical})", E=squad.entities[0]) == 300
    combat = 'Entity_GetStateTreeTargeting_EntityTarget(Entity_FromID(E), "statetree_entity_target_type", "COMBAT_TARGET")'
    assert lua(combat, E=squad.entities[0]) is None


def test_a_squads_slots_hold_what_its_order_works_on(lua, world, setup) -> None:
    """The slots game_0091 read for a move, a build and a walk to a drop-off."""
    squad, _ = setup
    world.add_entity(id=100, owner=2, bp="building_house_control_eng", pos=(8, 0, 8))
    member = f'Entity_FromID({squad.entities[0]}), "statetree_commited_target_type"'

    def slots() -> dict:
        names = ("ABILITY", "CONSTRUCT", "RESOURCE_DEPOSIT", "RESOURCE_DROPOFF", "ENTITY_MOVE_TARGET")
        read = {name: f'Entity_GetStateTreeTargeting_EntityTarget({member}, "COMMITTED_{name}")' for name in names}
        return {name: lua(f"{call} and Entity_GetID({call})") for name, call in read.items() if lua(f"{call} ~= nil")}

    def moving_to() -> tuple:
        p = lua(f'Entity_GetStateTreeTargeting_Vector3f({member}, "COMMITTED_ENTITY_MOVE_TARGET")')
        return p.x, p.z

    assert slots() == {} and moving_to() == (0, 0)
    assert lua("Squad_IsIdle(Squad_FromID(7))") is True
    squad.destination, squad.attack_moving = (3, 0, 4), True
    assert slots() == {} and moving_to() == (3, 4)
    assert (lua("Squad_IsIdle(Squad_FromID(7))"), lua("Squad_IsAttackMoving(Squad_FromID(7))")) == (False, True)
    squad.building = 100
    assert slots() == {'ABILITY': 100, 'CONSTRUCT': 100}
    squad.building, squad.gathering, squad.dropoff = None, 300, 100
    assert slots() == {'RESOURCE_DROPOFF': 100, 'ENTITY_MOVE_TARGET': 100}
    assert moving_to() == (8, 8)


def test_a_gatherers_member_holds_its_load(lua, setup) -> None:
    squad, _ = setup
    squad.carried = {'wood': 5}
    member = f"Entity_FromID({squad.entities[0]})"
    assert (lua(f"Entity_GetResource({member}, RT_Wood)"), lua(f"Entity_GetResource({member}, RT_Food)")) == (5, 0)


def test_a_state_model_key_can_hold_an_entity(lua, world, setup) -> None:
    member = setup[0].entities[0]
    read = f'Entity_GetStateModelEntityTarget(Entity_FromID({member}), "held_ability_target")'
    assert lua(read) is None
    world.entities[member].state_model['held_ability_target'] = 300
    assert lua(f"Entity_GetID({read})") == 300


def test_a_rally_reads_as_an_empty_table_without_one_and_at_a_town_center(lua, world, setup) -> None:
    world.add_entity(id=100, owner=2, bp="building_house_control_eng").rally = (3, 0, 4)
    world.add_entity(id=101, owner=2, bp="building_house_control_eng")
    world.add_entity(id=102, owner=2, bp="building_town_center_capital_eng").rally = (3, 0, 4)
    assert lua("Entity_GetRallyPointPositions(Entity_FromID(100)).position1.x") == 3
    assert lua("next(Entity_GetRallyPointPositions(Entity_FromID(101)))") is None
    assert lua("next(Entity_GetRallyPointPositions(Entity_FromID(102)))") is None


def test_a_holy_sites_capture_progress_is_per_player(lua, world, setup) -> None:
    world.add_entity(id=304, owner=None, bp="holy_site").capture[2] = 0.5
    read = "Player_GetStrategicPointCaptureProgress(World_GetPlayerAt({}), Entity_FromID(304))"
    assert (lua(read.format(1)), lua(read.format(2))) == (0, 0.5)
