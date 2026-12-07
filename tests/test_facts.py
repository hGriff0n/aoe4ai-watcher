import argparse

import pytest

from aoe4ai.watcher import facts as factlib
from aoe4ai.watcher.facts import Player

FACTS = {
    'player': [Player(id=1, name="2 A.I. Intermediate", civ="japanese_ha_sen", team=2),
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
    factlib.add_fact_arguments(parser)
    return factlib.facts_from_args(parser.parse_args(argv))


def test_every_fact_parses_the_same_from_args_and_a_message() -> None:
    from_args = parse_args(factlib.to_args(FACTS))
    from_message = factlib.parse_facts_message({'type': 'facts'} | factlib.to_message(FACTS))
    assert from_args == FACTS
    assert from_message == FACTS


def test_player_checks_its_fields() -> None:
    with pytest.raises(argparse.ArgumentTypeError):
        Player.parse_arg('{"id": "1", "name": "x", "civ": "y", "team": 1}')
    with pytest.raises(argparse.ArgumentTypeError):
        Player.parse_arg('{"id": 1, "name": "x", "team": 1}')
    with pytest.raises(argparse.ArgumentTypeError):
        factlib.parse_facts_message({'player': [{'id': True, 'name': "x", 'civ': "y", 'team': 1}]})


def test_disable_command_send_is_a_bare_flag_or_a_value() -> None:
    assert parse_args(["--disable-command-send"]) == {'disable_command_send': True}
    assert parse_args(["--disable-command-send", "false"]) == {'disable_command_send': False}
    assert factlib.parse_facts_message({'disable_command_send': False}) == {'disable_command_send': False}


def test_unknown_fact_is_skipped() -> None:
    assert factlib.parse_facts_message({'type': 'facts', 'weather': "rain", 'game_speed': 2}) == {'game_speed': 2}
