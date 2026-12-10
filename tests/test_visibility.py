from aoe4ai.gameshim.visibility import VisibilityFilter
from tests.recorder import LOBBY, check, tick

PLAYERS = {
    "1000": {'name': "me", 'team': 0, 'age': 1, 'resources': {'food': 200}},
    "1001": {'name': "ally", 'team': 0, 'age': 1, 'resources': {'food': 100}},
    "1002": {'name': "enemy", 'team': 1, 'age': 1, 'resources': {'food': 50}},
}


def _seen(*players: bool) -> dict:
    return {'visible': dict(zip(("1000", "1001", "1002"), players))}


def test_each_delta_keeps_only_what_it_shows_the_seat_sees() -> None:
    f = VisibilityFilter(seat=1)
    assert f.filter(LOBBY) == LOBBY
    steps = [
        # the seat's team in full, the enemy's public fields; only items the delta shows in sight
        (tick(1, players=PLAYERS, entities={
            "1": {'owner': "1000", 'position': {'x': 1, 'z': 1}, **_seen(True, True, False)},
            "2": {'owner': "1002", 'position': {'x': 9, 'z': 9}, **_seen(False, False, True)}}),
         {'tick': 1, 'players': {"1000": PLAYERS["1000"], "1001": PLAYERS["1001"],
                                 "1002": {'name': "enemy", 'team': 1, 'age': 1}},
          'entities': {"1": {'owner': "1000", 'position': {'x': 1, 'z': 1}, 'visible': {"1000": True}},
                       "2": {'owner': "1002", 'position': {'x': 9, 'z': 9}, 'visible': {"1000": False}}}}),
        # the enemy comes into sight, and leaves it: the delta carries the seat's key both times
        (tick(2, entities={"2": {'position': {'x': 5}, **_seen(True, True, True)}}),
         {'tick': 2, 'entities': {"2": {'position': {'x': 5}, 'visible': {"1000": True}}}}),
        (tick(3, entities={"2": _seen(False, False, True)}),
         {'tick': 3, 'entities': {"2": {'visible': {"1000": False}}}}),
        # no visible key in the delta: dropped, even my own unit's move and removal
        (tick(4, players={"1002": {'resources': {'food': 0}}}, entities={"1": {'position': {'x': 3}}, "2": None}),
         {'tick': 4}),
        (tick(5, players={"1002": {'age': 2}}, executed_script=["cmd_0_1", "cmd_0_2"]),
         {'tick': 5, 'players': {"1002": {'age': 2}}, 'executed_script': ["cmd_0_1"]}),
    ]
    for delta, expected in steps:
        assert f.filter(check("tick", delta)) == expected


def test_remembering_last_ticks_sight_keeps_changes_to_items_still_in_sight() -> None:
    f = VisibilityFilter(seat=1, remember_visible=True)
    f.filter(LOBBY)
    f.filter(check("tick", tick(1, players=PLAYERS, entities={
        "1": {'owner': "1000", 'position': {'x': 1, 'z': 1}, **_seen(True, True, False)},
        "2": {'owner': "1002", 'position': {'x': 9, 'z': 9}, **_seen(True, True, True)},
        "3": {'owner': "1002", 'position': {'x': 9, 'z': 9}, **_seen(False, False, True)}})))
    steps = [
        # moves of items seen last tick are kept; one never seen is not
        (tick(2, entities={"1": {'position': {'x': 3}}, "2": {'position': {'x': 8}}, "3": {'position': {'x': 7}}}),
         {'tick': 2, 'entities': {"1": {'position': {'x': 3}}, "2": {'position': {'x': 8}}}}),
        # ticks where nothing changes leave the memory as it was: a unit standing still is still in sight
        (tick(3), {'tick': 3}),
        (tick(4), {'tick': 4}),
        (tick(5, entities={"2": {'hp': {'current': 5}}}), {'tick': 5, 'entities': {"2": {'hp': {'current': 5}}}}),
        # 2 leaves sight, so its removal is dropped, while my unit's removal is kept
        (tick(6, entities={"2": _seen(False, False, True)}), {'tick': 6, 'entities': {"2": {'visible': {"1000": False}}}}),
        (tick(7, entities={"1": None, "2": None}), {'tick': 7, 'entities': {"1": None}}),
    ]
    for delta, expected in steps:
        assert f.filter(check("tick", delta)) == expected
