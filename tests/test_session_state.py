import argparse

import pytest

from aoe4ai.watcher import session_state as statelib
from aoe4ai.watcher.session_state import Player

STATE = {
    'player': [Player(id=1, name="2 A.I. Intermediate", civ="japanese_ha_sen", team=2, player_id="1003"),
               Player(id=2, name="hGriff0n", civ="english", team=1)],
    'local_player': 2,
    'map_layout': "dry_arabia",
    'map_biome': "subtropical_eastern",
    'map_size': "map_size_416",
    'game_speed': 2,
    'win_conditions': ["conquest", "religious", "wonder"],
    'fog_of_war': 0,
    'disable_command_send': True,
}


def parse_args(argv: list) -> dict:
    parser = argparse.ArgumentParser()
    statelib.add_session_state_args(parser)
    return statelib.session_state_from_args(parser.parse_args(argv))


def test_session_state_parses_the_same_from_args_and_a_message() -> None:
    from_args = parse_args(statelib.to_args(STATE))
    from_message = statelib.parse_session_state_message({'type': 'session_state'} | statelib.to_message(STATE))
    assert from_args == STATE
    assert from_message == STATE


def test_player_checks_its_fields() -> None:
    with pytest.raises(argparse.ArgumentTypeError):
        Player.parse_arg('{"id": "1", "name": "x", "civ": "y", "team": 1}')
    with pytest.raises(argparse.ArgumentTypeError):
        Player.parse_arg('{"id": 1, "name": "x", "civ": "y", "team": 1, "player_id": 1003}')
    with pytest.raises(argparse.ArgumentTypeError):
        Player.parse_arg('{"id": 1, "name": "x", "team": 1}')
    with pytest.raises(argparse.ArgumentTypeError):
        statelib.parse_session_state_message({'player': [{'id': True, 'name': "x", 'civ': "y", 'team': 1}]})


def test_disable_command_send_is_a_bare_flag_or_a_value() -> None:
    assert parse_args(["--disable-command-send"]) == {'disable_command_send': True}
    assert parse_args(["--disable-command-send", "false"]) == {'disable_command_send': False}
    assert statelib.parse_session_state_message({'disable_command_send': False}) == {'disable_command_send': False}


def test_unknown_session_state_key_is_skipped() -> None:
    assert statelib.parse_session_state_message({'type': 'session_state', 'weather': "rain", 'game_speed': 2}) == {'game_speed': 2}
