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


def test_only_an_items_own_team_gets_its_queue_contents_rally_order_and_load() -> None:
    f = _playing()
    secret = {'queue': ["unit_villager_1_eng"], 'contents': {"7": True}, 'rally': {'position': {'x': 1, 'z': 1}},
              'order': {'type': "move", 'position': {'x': 1, 'z': 1}}, 'carried_resources': {'food': 5},
              'pending_orders': [{'type': "gather", 'target': "50"}], 'unit_orders': [{'type': "gather", 'target': "50"}]}
    mine = {'owner': "1000"} | secret | _seen(True, True, True)
    ally = {'owner': "1001"} | secret | _seen(True, True, True)
    enemy = {'owner': "1002"} | secret | _seen(True, True, True)
    # the passengers come after their holder, and none is in the seat's sight
    out = _filtered(f, 2, {"1": mine, "2": ally, "3": enemy, "7": {'owner': "1002"}, "8": {'owner': "1002"}})
    assert out == {"1": {'owner': "1000", **secret, 'visible': {"1000": True}},
                   "2": {'owner': "1001", **secret, 'visible': {"1000": True}},
                   "3": {'owner': "1002", 'visible': {"1000": True}}}
    # not even that something changed
    change = {'queue': None, 'contents': {"7": None, "8": True}, 'rally': None, 'order': None,
              'carried_resources': None, 'pending_orders': None, 'unit_orders': None}
    assert _filtered(f, 3, {"1": change, "3": change}) == {"1": change}
    # taken over: whole for its new team, and gone for its old one
    assert _filtered(f, 4, {"1": {'owner': "1002"}, "3": {'owner': "1000"}}) == {
        "1": {'owner': "1002", 'contents': None, 'visible': {"1000": True}},
        "3": {'owner': "1000", 'contents': {"8": True}, 'visible': {"1000": True}}}


def test_an_enemy_squad_is_out_of_sight_while_garrisoned() -> None:
    f = _playing()
    assert _filtered(f, 2, {"1": {'owner': "1000", 'garrison': "70"} | _seen(True, True, True),
                            "2": {'owner': "1002", 'position': {'x': 1, 'z': 1}} | _seen(True, True, True)}) == {
        "1": {'owner': "1000", 'garrison': "70", 'visible': {"1000": True}},
        "2": {'owner': "1002", 'position': {'x': 1, 'z': 1}, 'visible': {"1000": True}}}
    assert _filtered(f, 3, {"2": {'garrison': "80", 'position': {'x': 5}}}) == {"2": {'visible': {"1000": False}}}
    assert _filtered(f, 4, {"2": {'hp': {'current': 5}}}) == {}
    # still inside when its holder comes back into sight
    assert _filtered(f, 5, {"2": _seen(False, False, True)}) == {}
    assert _filtered(f, 6, {"2": _seen(True, True, True)}) == {}
    assert _filtered(f, 7, {"2": {'garrison': None}}) == {
        "2": {'owner': "1002", 'position': {'x': 5, 'z': 1}, 'hp': {'current': 5}, 'visible': {"1000": True}}}


def test_an_enemys_carried_relic_shows_while_its_carrier_does() -> None:
    f = _playing()
    out = _filtered(f, 2, {"1": {'owner': "1002", 'contents': {"300": True}} | _seen(True, True, True),
                           "2": {'owner': "1002", 'contents': {"9": True}} | _seen(True, True, True),
                           "9": {'owner': "1002"}, "300": {'blueprint': "relic"} | _seen(True, True, True)})
    assert out["1"] == {'owner': "1002", 'contents': {"300": True}, 'visible': {"1000": True}}
    assert out["2"] == {'owner': "1002", 'visible': {"1000": True}}
    # the monk's drop shows, the ram's emptying doesn't, also when its passenger dies inside
    assert _filtered(f, 3, {"1": {'contents': None}, "2": {'contents': None}, "9": None}) == {"1": {'contents': None}}
    # dropped out of sight: gone once the monk is seen again
    _filtered(f, 4, {"1": {'contents': {"300": True}}})
    _filtered(f, 5, {"1": _seen(False, False, True)})
    _filtered(f, 6, {"1": {'contents': None}})
    assert _filtered(f, 7, {"1": _seen(True, True, True)})["1"] == {'owner': "1002", 'contents': None, 'visible': {"1000": True}}
