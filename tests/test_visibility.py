from typing import Optional

from aoe4ai.gameshim.visibility import VisibilityFilter, merge_patch
from tests.recorder import LOBBY, check, tick

PLAYERS = {
    "1000": {'name': "me", 'team': 0, 'age': 1, 'resources': {'food': 200}},
    "1001": {'name': "ally", 'team': 0, 'age': 1, 'resources': {'food': 100}},
    "1002": {'name': "enemy", 'team': 1, 'age': 1, 'resources': {'food': 50}},
}


def _seen(*players: bool) -> dict:
    return {'visible': dict(zip(("1000", "1001", "1002"), players))}


def test_the_seat_gets_only_what_it_sees() -> None:
    f = VisibilityFilter(seat=1)
    assert f.filter(LOBBY) == LOBBY
    steps = [
        # the seat's team in full, the enemy's public fields; an item first reported unseen sends nothing
        (tick(1, players=PLAYERS, entities={
            "1": {'owner': "1000", 'position': {'x': 1, 'z': 1}, **_seen(True, True, False)},
            "2": {'owner': "1002", 'position': {'x': 9, 'z': 9}, **_seen(True, True, True)},
            "3": {'owner': "1002", 'position': {'x': 9, 'z': 9}, **_seen(False, False, True)}}),
         {'tick': 1, 'players': {"1000": PLAYERS["1000"], "1001": PLAYERS["1001"],
                                 "1002": {'name': "enemy", 'team': 1, 'age': 1}},
          'entities': {"1": {'owner': "1000", 'position': {'x': 1, 'z': 1}, 'visible': {"1000": True}},
                       "2": {'owner': "1002", 'position': {'x': 9, 'z': 9}, 'visible': {"1000": True}}}}),
        # changes of items in sight are kept without a visible key; the unseen item's are not
        (tick(2, players={"1002": {'resources': {'food': 0}}},
              entities={"1": {'position': {'x': 3}}, "2": {'position': {'x': 8}}, "3": {'position': {'x': 7}}}),
         {'tick': 2, 'entities': {"1": {'position': {'x': 3}}, "2": {'position': {'x': 8}}}}),
        # ticks where an item doesn't change leave it in sight: a unit standing still is still seen
        (tick(3), {'tick': 3}),
        (tick(4, entities={"2": {'hp': {'current': 5}}}), {'tick': 4, 'entities': {"2": {'hp': {'current': 5}}}}),
        # 2 leaves sight: only that is sent, and nothing after it; 3 comes into sight: sent whole,
        # with its move from tick 2 folded in while it was unseen
        (tick(5, entities={"2": {'position': {'x': 6}, **_seen(False, False, True)}, "3": _seen(True, True, True)}),
         {'tick': 5, 'entities': {"2": {'visible': {"1000": False}},
                                  "3": {'owner': "1002", 'position': {'x': 7, 'z': 9}, 'visible': {"1000": True}}}}),
        (tick(6, entities={"2": {'position': {'x': 5}}}), {'tick': 6}),
        # 2 comes back into sight: whole again, with what changed while it was unseen
        (tick(7, entities={"2": _seen(True, True, True)}),
         {'tick': 7, 'entities': {"2": {'owner': "1002", 'position': {'x': 5, 'z': 9}, 'hp': {'current': 5},
                                        'visible': {"1000": True}}}}),
        (tick(8, entities={"2": _seen(False, False, True)}), {'tick': 8, 'entities': {"2": {'visible': {"1000": False}}}}),
        # removals: kept for an item in sight, dropped for one out of sight
        (tick(9, players={"1002": {'age': 2}}, entities={"1": None, "2": None}, executed_script=["cmd_0_1", "cmd_0_2"]),
         {'tick': 9, 'players': {"1002": {'age': 2}}, 'entities': {"1": None}, 'executed_script': ["cmd_0_1"]}),
    ]
    for delta, expected in steps:
        assert f.filter(check("tick", delta)) == expected


def test_an_item_back_in_sight_replaces_what_the_agent_held() -> None:
    f = VisibilityFilter(seat=1)
    f.filter(LOBBY)
    agent = {}

    def fold(n: int, item: Optional[dict]) -> dict:
        out = f.filter(check("tick", tick(n, entities={"1": item})))
        merge_patch(agent, out)
        return out

    first = {'owner': "1002", 'held_item': 1, 'gather_target': "50",
             'capture': {"1000": 0.2, "1001": 0.3}}
    assert fold(1, first | _seen(True, False, True))['entities'] == {"1": first | {'visible': {"1000": True}}}
    # the tick it leaves sight deletes a field too; the agent keeps what it last saw
    fold(2, {'held_item': None} | _seen(False, False, True))
    fold(3, {'gather_target': None, 'capture': {"1001": None}})
    assert agent['entities'] == {"1": first | {'visible': {"1000": False}}}
    # back in sight: a null for each field gone meanwhile, nested ones too
    assert fold(4, _seen(True, False, True))['entities'] == {
        "1": {'owner': "1002", 'held_item': None, 'gather_target': None,
              'capture': {"1000": 0.2, "1001": None}, 'visible': {"1000": True}}}
    assert agent['entities'] == {"1": {'owner': "1002", 'capture': {"1000": 0.2}, 'visible': {"1000": True}}}
    # removed while hidden and its ID reused: nothing of the old item is left
    fold(5, _seen(False, False, True))
    fold(6, None)
    fold(7, {'owner': "1001"} | _seen(True, False, True))
    assert agent['entities'] == {"1": {'owner': "1001", 'visible': {"1000": True}}}


def test_a_first_tick_without_every_player_still_gives_the_seat_its_own_view() -> None:
    f = VisibilityFilter(seat=2)
    f.filter(LOBBY)
    # 1000 is missing, and no team is known: the seat's own player in full, the rest's public fields
    assert f.filter(check("tick", tick(1, players={"1001": {'resources': {'food': 90}},
                                                   "1002": {'age': 2, 'resources': {'food': 40}}},
                                       entities={"1": _seen(False, True, False), "2": _seen(True, False, True)}))) == \
        {'tick': 1, 'players': {"1001": {'resources': {'food': 90}}, "1002": {'age': 2}},
         'entities': {"1": {'visible': {"1001": True}}}}
    # teams arrive with a later tick; from it on the ally comes in full, also in ticks without `team`
    f.filter(check("tick", tick(2, players=PLAYERS)))
    assert f.filter(check("tick", tick(3, players={p: {'resources': {'food': 1}} for p in PLAYERS}))) == \
        {'tick': 3, 'players': {"1000": {'resources': {'food': 1}}, "1001": {'resources': {'food': 1}}}}


def test_a_lobby_without_the_seat_gives_no_item_no_view_and_only_public_player_fields(capsys) -> None:
    f = VisibilityFilter(seat=1)
    f.filter(check("lobby", {'map': LOBBY['map']}))  # a mod build that writes no seats
    assert "No player ID in the lobby for seat=1" in capsys.readouterr().out
    assert f.filter(check("tick", tick(1, players=PLAYERS, view={'zoom': 1}, entities={"1": _seen(True, True, True)}))) == \
        {'tick': 1, 'players': {p: {'name': v['name'], 'team': v['team'], 'age': 1} for p, v in PLAYERS.items()}}


def test_the_seats_player_is_the_lobbys_whatever_the_id_order() -> None:
    f = VisibilityFilter(seat=1)
    f.filter(check("lobby", LOBBY | {'seats': {"1": "1002", "2": "1000", "3": "1001"}}))
    assert f.filter(check("tick", tick(1, entities={"1": _seen(True, True, False), "2": _seen(False, False, True)}))) == \
        {'tick': 1, 'entities': {"2": {'visible': {"1002": True}}}}


def _filtered(f: VisibilityFilter, n: int, entities: dict) -> dict:
    return f.filter(check("tick", tick(n, entities=entities))).get('entities', {})


def _playing() -> VisibilityFilter:
    f = VisibilityFilter(seat=1)
    f.filter(LOBBY)
    f.filter(check("tick", tick(1, players=PLAYERS)))
    return f


def test_only_an_items_own_team_gets_its_queue_rally_orders_and_load() -> None:
    f = _playing()
    secret = {'queue': ["unit_villager_1_eng"], 'rally': {'position': {'x': 1, 'z': 1}},
              'order': {'type': "move", 'position': {'x': 1, 'z': 1}}, 'carried_resources': {'food': 5},
              'pending_orders': [{'type': "gather", 'target': "50"}], 'unit_orders': [{'type': "gather", 'target': "50"}]}
    mine = {'owner': "1000"} | secret | _seen(True, True, True)
    ally = {'owner': "1001"} | secret | _seen(True, True, True)
    enemy = {'owner': "1002"} | secret | _seen(True, True, True)
    out = _filtered(f, 2, {"1": mine, "2": ally, "3": enemy})
    assert out == {"1": {'owner': "1000", **secret, 'visible': {"1000": True}},
                   "2": {'owner': "1001", **secret, 'visible': {"1000": True}},
                   "3": {'owner': "1002", 'visible': {"1000": True}}}
    # not even that something changed
    change = {'queue': None, 'rally': None, 'order': None,
              'carried_resources': None, 'pending_orders': None, 'unit_orders': None}
    assert _filtered(f, 3, {"1": change, "3": change}) == {"1": change}
    # taken over: whole for its new team, and gone for its old one
    _filtered(f, 4, {"1": {'queue': ["unit_scout_1_eng"]}, "3": {'queue': ["unit_scout_1_eng"]}})
    assert _filtered(f, 5, {"1": {'owner': "1002"}, "3": {'owner': "1000"}}) == {
        "1": {'owner': "1002", 'queue': None, 'visible': {"1000": True}},
        "3": {'owner': "1000", 'queue': ["unit_scout_1_eng"], 'visible': {"1000": True}}}


def test_an_enemys_holder_in_sight_shows_what_is_inside() -> None:
    """A building as in game_0092 (villagers in the enemy town center), a ram, and a monk with a relic."""
    f = _playing()
    villager = {'owner': "1002", 'blueprint': "unit_villager_1_eng", 'garrison': "70", 'order': None}
    assert _filtered(f, 2, {"70": {'owner': "1002", 'contents': {"50075": True}} | _seen(False, False, True),
                            "50075": villager | _seen(False, False, True)}) == {}
    # the recorder has a passenger visible to whoever sees its holder, so its type comes with its ID
    out = _filtered(f, 3, {"70": _seen(True, True, True), "50075": _seen(True, True, True)})
    assert out["70"] == {'owner': "1002", 'contents': {"50075": True}, 'visible': {"1000": True}}
    assert out["50075"] == {'owner': "1002", 'blueprint': "unit_villager_1_eng", 'garrison': "70", 'visible': {"1000": True}}
    # another goes in and out of sight with it, and what it held stays the last known
    assert _filtered(f, 4, {"70": {'contents': {"50076": True}}}) == {"70": {'contents': {"50076": True}}}
    hidden = {'visible': {"1000": False}}
    assert _filtered(f, 5, {"70": _seen(False, False, True), "50075": _seen(False, False, True)}) == {"70": hidden, "50075": hidden}
    assert _filtered(f, 6, {"70": {'contents': None}, "50075": {'garrison': None}}) == {}
    assert _filtered(f, 7, {"70": _seen(True, True, True)}) == {
        "70": {'owner': "1002", 'contents': None, 'visible': {"1000": True}}}
    for holder, inside in (("20", "21"), ("30", "300")):
        assert _filtered(f, 8, {holder: {'owner': "1002", 'contents': {inside: True}} | _seen(True, True, True)}) == {
            holder: {'owner': "1002", 'contents': {inside: True}, 'visible': {"1000": True}}}
        assert _filtered(f, 9, {holder: {'contents': None}}) == {holder: {'contents': None}}


def _events(f: VisibilityFilter, n: int, events: dict, **fields) -> dict:
    return f.filter(check("tick", tick(n, events=events, **fields))).get('events', {})


def _team_events(player: str, building: str, squad: str) -> dict:
    """What a player's own economy fires, in game_0092's shapes."""
    unit, upgrade = {'bp': "unit_villager_1_eng"}, {'bp': "upgrade_econ_villager_hunting_gear_1"}
    move = {'scartype': "ENUM", 'str': "SquadCommandType(62)"}
    return {
        'GE_BuildItemComplete': [{'pbg': unit, 'player': {'player': player}, 'spawnedSquad': unit | {'squad': squad}}],
        'GE_UpgradeStart': [{'executer': {'bp': "building_econ_food_control_eng", 'entity': building}, 'upgrade': upgrade}],
        'GE_UpgradeCancelled': [{'executer': {'player': player}, 'upgrade': upgrade}],
        'GE_UpgradeComplete': [{'executer': {'bp': "building_econ_food_control_eng", 'entity': building}, 'upgrade': upgrade}],
        'GE_SquadCommandIssued': [{'command': move, 'squad': unit | {'squad': squad}, 'target': {'x': 1, 'y': 0, 'z': 1}}],
        'GE_EntityCommandIssued': [{'command': move, 'entity': {'bp': "building_econ_food_control_eng", 'entity': building}}],
        'GE_PlayerCommandIssued': [{'command': move, 'executer': {'player': player}}],
        'GE_PlayerAddResource': [{'player': {'player': player}, 'resources': {'food': 100}}],
    }


def test_another_teams_production_research_orders_and_income_events_are_dropped() -> None:
    f = _playing()
    # the enemy's are in sight: its queue is hidden then too
    _filtered(f, 2, {"100": {'owner': "1000"} | _seen(True, True, True), "101": {'owner': "1001"} | _seen(True, True, True),
                     "102": {'owner': "1002"} | _seen(True, True, True), "5": {'owner': "1000"} | _seen(True, True, True),
                     "6": {'owner': "1001"} | _seen(True, True, True), "7": {'owner': "1002"} | _seen(True, True, True)})
    for player, building, squad in (("1000", "100", "5"), ("1001", "101", "6")):
        events = _team_events(player, building, squad)
        assert _events(f, 3, events) == events
    assert _events(f, 4, _team_events("1002", "102", "7")) == {}
    # its orders on the tick it is gone, too
    assert _events(f, 5, {'GE_SquadCommandIssued': _team_events("1002", "102", "7")['GE_SquadCommandIssued']}, entities={"7": None}) == {}
    # nobody can tell whose this is
    unknown = {'GE_SquadCommandIssued': [{'squad': {'squad': "999"}}], 'GE_Ping': [{}]}
    assert _events(f, 6, unknown) == unknown


def test_an_error_about_unit_orders_reaches_only_its_player() -> None:
    mine, theirs = (f"unit_orders of player {p}: skipped gather, its target 300 is gone" for p in ("1000", "1002"))
    f = _playing()
    assert f.filter(check("tick", tick(2)) | {'errors': [mine, theirs]})['errors'] == [mine]


def test_a_command_scripts_error_reaches_only_its_seat() -> None:
    f = _playing()
    errors = ["cmd_0_1: no such squad", "cmd_0_2: squad 55 is gone", "cmd_3_11: squad 56 is gone", "Step: boom"]
    assert f.filter(check("tick", tick(2)) | {'errors': errors})['errors'] == [errors[0], errors[3]]


def test_seats_of_an_older_mod_build_give_the_seat_no_player(capsys) -> None:
    f = VisibilityFilter(1)
    f.filter({k: v for k, v in LOBBY.items() if k != 'seat_numbering'})
    assert "older mod build" in capsys.readouterr().out
    assert f.filter(tick(1, entities={"5": {'owner': "1000"} | _seen(True, True, True)})) == {'tick': 1}


def test_an_age_up_reaches_everyone_but_the_landmark_only_who_sees_it() -> None:
    f = _playing()
    landmark = {'bp': "building_landmark_age1_westminster_abbey_eng", 'entity': "80"}
    built = {'entity': landmark, 'pbg': {'bp': landmark['bp']}, 'player': {'player': "1002"}}
    aged = {'executer': landmark, 'upgrade': {'bp': "feudal_age"}}
    assert _events(f, 2, {'GE_ConstructionStart': [built]}, entities={"80": {'owner': "1002"} | _seen(False, False, True)}) == {}
    age = {"1002": {'age': 2}}
    out = f.filter(check("tick", tick(3, players=age, events={'GE_ConstructionComplete': [built], 'GE_UpgradeComplete': [aged]}))
                   | {'errors': [f"unknown landmark {landmark['bp']}", "cmd_0_1: no such squad"]})
    assert out == {'tick': 3, 'players': age, 'errors': ["cmd_0_1: no such squad"],
                   'events': {'GE_UpgradeComplete': [{'executer': {'player': "1002"}, 'upgrade': {'bp': "feudal_age"}}]}}
    in_sight = {'GE_ConstructionComplete': [built], 'GE_UpgradeComplete': [aged]}
    assert _events(f, 4, in_sight, entities={"80": _seen(True, True, True)}) == in_sight


def test_another_teams_abilities_and_deaths_reach_the_seat_only_in_sight() -> None:
    f = _playing()
    _filtered(f, 2, {"7": {'owner': "1002"} | _seen(False, False, True), "8": {'owner': "1002"} | _seen(True, True, True),
                     "9": {'blueprint': "gaia_huntable_deer"} | _seen(False, False, True), "5": {'owner': "1000"} | _seen(True, True, True)})

    def events(squad: str, member: str) -> dict:
        unit = {'bp': "unit_spearman_2_eng", 'entity': member, 'squad': squad}
        return {'GE_AbilityExecuted': [{'ability': {'bp': "spearman_spearwall"}, 'executer': unit, 'target': unit}],
                'GE_SquadKilled': [{'victim': {'squad': squad}, 'lastMember': {'entity': member}}],
                'GE_EntityKilled': [{'victim': {'entity': member}, 'victimSquad': {'squad': squad}}]}

    assert _events(f, 3, events("7", "1007")) == {}
    assert _events(f, 4, events("50002", "9")) == {'GE_SquadKilled': events("50002", "9")['GE_SquadKilled']}  # only its squad is named
    for squad in ("8", "5"):  # seen until the tick they die
        assert _events(f, 5, events(squad, "1008"), entities={squad: None}) == events(squad, "1008")
