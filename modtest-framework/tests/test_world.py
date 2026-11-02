from modtest.world import BlueprintCatalogue, World, resource_names


def test_ids_follow_the_games_numbering_unless_given() -> None:
    world = World()
    assert world.add_player().id == 1001
    assert world.add_player(id=5).id == 5
    assert world.add_player().id == 1002
    assert world.add_squad(owner=1001, bp="unit_villager_1_eng").id == 50001
    assert world.add_entity(owner=1001, bp="building_house_eng").id == 1000000002


def test_squad_members_are_entities() -> None:
    world = World()
    squad = world.add_squad(owner=1, bp="unit_knight_3_eng", pos=(1, 0, 2), health=180, count=2)
    assert len(squad.entities) == 2
    member = world.entities[squad.entities[0]]
    assert member.squad == squad.id
    assert member.pos == (1, 0, 2)
    assert world.squad_health(squad) == 360


def test_destroying_a_squad_removes_its_members_and_group_entries() -> None:
    world = World()
    squad = world.add_squad(id=7, owner=1, bp="unit_knight_3_eng")
    member = squad.entities[0]
    group = world.add_group('sgroup', "army", [7])
    world.destroy_squad(7)
    assert 7 not in world.squads
    assert member not in world.entities
    assert 7 in world.destroyed_squads
    assert group.members == []


def test_visibility_defaults_to_visible_and_covers_squad_members() -> None:
    world = World()
    squad = world.add_squad(id=7, owner=2, bp="unit_knight_3_eng")
    assert world.is_visible('squad', 7, 1)
    world.set_visible(player=1, squad=7, visible=False)
    assert not world.is_visible('squad', 7, 1)
    assert not world.is_visible('entity', squad.entities[0], 1)
    assert world.is_visible('squad', 7, 2)


def test_player_entities_exclude_squad_members() -> None:
    world = World()
    world.add_squad(owner=1, bp="unit_knight_3_eng")
    tc = world.add_entity(owner=1, bp="building_town_center_eng")
    assert world.player_entities(1) == [tc.id]


def test_blueprint_catalogue_knows_the_dump_and_invents_the_rest() -> None:
    cat = BlueprintCatalogue()
    knight = cat.get('squad', "unit_knight_3_eng")
    assert knight.pbgid == 166401
    assert cat.get('entity', "unit_knight_3_eng").pbgid != knight.pbgid
    made_up = cat.get('squad', "unit_made_up")
    assert made_up.pbgid >= 9_000_000
    assert cat.get('squad', "unit_made_up") is made_up
    assert cat.from_id(166401) is knight


def test_resource_names_come_from_rt_constants() -> None:
    names = resource_names({"RT_Food": 2, "RT_Wood": 8, "RT_Begin": 0, "RT_Count": 9})
    assert names == {2: "food", 8: "wood"}
