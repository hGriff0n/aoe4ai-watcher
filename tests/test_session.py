from pathlib import Path
from typing import Any, Dict, List, Optional

from aoe4ai.watcher.backend import RecorderModBackend
from aoe4ai.watcher.session_state import Player
from aoe4ai.watcher.session import Session, read_datacrc

DATACRC = """\
moddllsetup:
{
  option_gamespeed: [ 2 ]
  option_winconditionoptions:
  {
    sectionkey: [ section_inner_win_conditions ]
    section:
    {
      optionkey: [ option_win_condition_conquest ]
      optionvalue: [ 1 ]
      optionkey: [ option_win_condition_regicide ]
      optionvalue: [ 0 ]
      optionkey: [ option_win_condition_religious ]
      optionvalue: [ 1 ]
    }
    sectionkey: [ section_agent_seats ]
    section:
    {
      optionkey: [ option_agent_seat_1 ]
      optionvalue: [ 0 ]
      optionkey: [ option_agent_seat_2 ]
      optionvalue: [ 1 ]
      optionkey: [ option_agent_seat_3 ]
      optionvalue: [ 1 ]
    }
    sectionkey: [ section_starting_conditions ]
    section:
    {
      optionkey: [ option_fow ]
      optionvalue: [ 0 ]
    }
  }
  playersetuparray:
  {
    index: [ 0 ]
    human: [ true <1> ]
    team: [ 0 ]
    slotindex: [ 0 ]
    index: [ 1 ]
    human: [ false <0> ]
    team: [ 1 ]
    slotindex: [ 1 ]
  }
  playermap:
  {
    index: [ 0 ]
    setupindex: [ 0 ]
    simid: [ 1004 ]
    index: [ 1 ]
    setupindex: [ 1 ]
    simid: [ 1003 ]
  }
}
"""

HEAD = """\
10:36:46.366   GAME -- Current Steam name is [hGriff0n]
"""

LOAD = """\
07:28:12.641   GAME -- Win Condition Name: aoe4ai2
07:28:18.265   MapGen -- Generating with biome subtropical_eastern
07:28:18.265   MapGen -- Generating with layout dry_arabia
07:28:18.265   MapGen -- Generating with size map_size_416
07:28:18.265   MapGen -- Generating with seed 409556019 (0x18695433)
07:28:18.265   MapGen -- Generating with player count 2
07:28:18.265   MapGen -- Generating with players locations: Random
07:28:21.433   Player [] killed on game tick [0] due to [unused player]
07:28:22.647   Player 1 (team 2): 2 A.I. Intermediate, japanese_ha_sen
07:28:22.647   Player 2 (team 1): hGriff0n, english
07:28:27.656   GAME -- Starting mission:
"""

LOSS = """\
(I) [07:30:00.000] [000051572]: GAME -- SimulationController::Pause 1
(I) [07:30:05.000] [000051572]: GAME -- SimulationController::Pause 0
07:43:46.862   Core_SetPlayerDefeated() - Player 1 defeated. Reason = 1
07:43:46.863   World_KillPlayer - Player [2] killed on game tick [7353] due to [7]
07:43:46.863   Player [2 A.I. Intermediate] killed on game tick [7353] due to [loss]
07:43:46.863   Core_SetPlayerVictorious() - Player 2 wins. Reason = 1
07:43:55.372   GAME OVER
07:44:04.705   GameObj::ShutdownGameObj
"""

QUIT = """\
07:35:00.000   Player [hGriff0n] killed on game tick [2000] due to [network abort]
07:35:01.000   GameObj::ShutdownGameObj
"""


class Recorder:
    def __init__(self, datacrc: Optional[str] = DATACRC):
        self.launches: List[tuple] = []
        self.messages: List[Dict[str, Any]] = []
        self.session = Session(launch=lambda f, at, seats: self.launches.append((f, at, seats)),
                               emit=self.messages.append, datacrc=lambda at: datacrc,
                               seats=RecorderModBackend(Path(), 0).seats)

    def feed(self, text: str) -> None:
        for line in text.splitlines():
            self.session.feed(line)


# By lobby slot: the human is in the top one, though the log's Player 2
PLAYERS = [Player(id=2, name="2 A.I. Intermediate", civ="japanese_ha_sen", team=2),
           Player(id=1, name="hGriff0n", civ="english", team=1)]


def with_roster(slots: List[int], simids: List[int]) -> str:
    """DATACRC with a player in each of `slots` (from 0), whose ID is the one at the same place in `simids`."""
    setup = "".join(f"    index: [ {i} ]\n    team: [ {i} ]\n    slotindex: [ {s} ]\n" for i, s in enumerate(slots))
    players = "".join(f"    index: [ {i} ]\n    setupindex: [ {i} ]\n    simid: [ {n} ]\n" for i, n in enumerate(simids))
    head = DATACRC[:DATACRC.index("  playersetuparray:")]
    return f"{head}  playersetuparray:\n  {{\n{setup}  }}\n  playermap:\n  {{\n{players}  }}\n}}\n"


def load(players: int) -> str:
    """LOAD with AIs added up to `players`."""
    lines = "".join(f"07:28:22.647   Player {n} (team {n}): AI {n}, english\n" for n in range(3, players + 1))
    return (LOAD.replace("player count 2", f"player count {players}")
            .replace("07:28:27.656   GAME", lines + "07:28:27.656   GAME"))


def test_launches_the_agent_seats_on_starting_mission_with_its_session_state() -> None:
    # Seat 3 is on in the lobby, but nobody is in slot 3
    r = Recorder()
    r.feed(HEAD + LOAD.split("GAME -- Starting mission")[0])
    assert r.launches == []
    r.feed("07:28:27.656   GAME -- Starting mission: ")
    state, at, seats = r.launches[0]
    assert at == "07:28:18.265"
    assert seats == [2]
    assert state == {'map_biome': "subtropical_eastern", 'map_layout': "dry_arabia", 'map_size': "map_size_416",
                     'player': PLAYERS, 'local_player': 1,
                     'game_speed': 2, 'fog_of_war': 0, 'win_conditions': ["conquest", "religious"]}
    assert len(r.launches) == 1
    assert r.messages == []


def test_no_agent_seat_or_no_datacrc_still_launches_for_the_null_agent() -> None:
    no_seats = DATACRC.replace("option_agent_seat_", "option_other_")
    for datacrc in (no_seats, None):
        r = Recorder(datacrc)
        r.feed(HEAD + LOAD + LOSS)
        assert [seats for _, _, seats in r.launches] == [[]]
        assert r.messages != []  # the game is live: its messages reach the null agent


def test_an_empty_slot_between_players_shifts_no_seat() -> None:
    r = Recorder(with_roster([0, 2], [1005, 1001]))  # the human in slot 1, the AI in slot 3
    r.feed(HEAD + LOAD)
    state, _, seats = r.launches[0]
    assert seats == [3]  # the options have seats 2 and 3 on
    assert [p.id for p in state['player']] == [3, 1]
    assert state['local_player'] == 1


def test_six_players_get_their_slots() -> None:
    r = Recorder(with_roster([0, 1, 2, 3, 4, 5], [1005, 1000, 1003, 1001, 1007, 1002]))
    r.feed(HEAD + load(6))
    state, _, seats = r.launches[0]
    assert seats == [2, 3]
    assert [p.id for p in state['player']] == [2, 4, 6, 3, 1, 5]
    assert state['local_player'] == 4


def test_unknown_slots_launch_only_the_null_agent_and_say_so(capsys) -> None:
    cut_off = DATACRC[:DATACRC.index("  playermap:")]
    for datacrc, why in ((None, "No DataCRC"), (cut_off, "Can't tell the players' lobby slots"),
                         (with_roster([0], [1000]), "Can't tell the players' lobby slots")):
        for start in (Recorder.feed, lambda r, text: r.session.prime(text)):  # also a Watcher started mid-game
            r = Recorder(datacrc)
            start(r, HEAD + LOAD)
            state, _, seats = r.launches[0]
            assert seats == []
            assert ([p.id for p in state['player']], state['local_player']) == ([1, 2], 2)  # as in the log
            assert capsys.readouterr().out.count(why) == 1

def test_loss_relays_pause_kill_by_slot_and_match_end() -> None:
    r = Recorder()
    r.feed(HEAD + LOAD)
    del r.messages[:]
    r.feed(LOSS)
    assert r.messages == [
        {'type': 'paused', 'at': "07:30:00.000"},
        {'type': 'resumed', 'at': "07:30:05.000"},
        {'type': 'player_killed', 'at': "07:43:46.863", 'player': 2, 'game_tick': 7353, 'reason': "loss"},
        {'type': 'game_over', 'at': "07:43:55.372", 'reason': 'match_end', 'winners': [1], 'losers': [2]},
    ]


def test_quit_relays_kill_by_name_and_shutdown() -> None:
    r = Recorder()
    r.feed(HEAD + LOAD)
    del r.messages[:]
    r.feed(QUIT)
    assert r.messages == [
        {'type': 'player_killed', 'at': "07:35:00.000", 'player': 1, 'game_tick': 2000, 'reason': "network abort"},
        {'type': 'game_over', 'at': "07:35:01.000", 'reason': 'shutdown'},
    ]


def test_next_mapgen_block_launches_again() -> None:
    # Closing the earlier game's Agent is the Watcher's job
    r = Recorder()
    r.feed(HEAD + LOAD + LOAD)
    assert len(r.launches) == 2
    assert not [m for m in r.messages if m['type'] == 'game_over']


def test_game_without_the_recorder_launches_no_agent() -> None:
    r = Recorder()
    r.feed(HEAD + LOAD.replace("aoe4ai2", "standard_mode") + LOSS)
    assert r.launches == []
    assert r.messages == []
    r.feed(LOAD)
    assert len(r.launches) == 1


def test_restart_ends_the_running_game() -> None:
    r = Recorder()
    r.feed(HEAD + LOAD)
    r.session.restart()
    assert r.messages[-1] == {'type': 'game_over', 'at': None, 'reason': 'shutdown'}


def test_prime_reads_the_steam_name_from_a_running_log() -> None:
    r = Recorder()
    r.session.prime(HEAD + "10:36:47.000   Loading step: [Render Window]\n")
    r.feed(LOAD)
    assert r.launches[0][0]['local_player'] == 1


def test_prime_launches_the_running_game_with_its_session_state() -> None:
    r = Recorder()
    r.session.prime(HEAD + LOAD)
    assert len(r.launches) == 1
    state, at, seats = r.launches[0]
    assert at == "07:28:18.265"
    assert seats == [2]
    assert state['local_player'] == 1
    assert state['map_layout'] == "dry_arabia"
    assert state['game_speed'] == 2
    assert r.messages == []
    r.feed(LOSS)
    assert r.messages[-1]['type'] == 'game_over'


def test_prime_launches_nothing_for_an_ended_or_non_recorder_game() -> None:
    for log in (HEAD + LOAD + LOSS, HEAD + LOAD.replace("aoe4ai2", "standard_mode")):
        r = Recorder()
        r.session.prime(log)
        assert r.launches == []
        assert r.messages == []


def test_prime_logs_no_game_start_for_a_game_that_ended_in_the_replay(capsys) -> None:
    r = Recorder()
    r.session.prime(HEAD + LOAD + QUIT)
    assert r.launches == []
    out = capsys.readouterr().out
    assert "Game started" not in out
    assert "Search done: no active game" in out


def test_prime_reports_the_active_game_it_launches(capsys) -> None:
    r = Recorder()
    r.session.prime(HEAD + LOAD)
    assert len(r.launches) == 1
    assert "Search done: active game at=07:28:18.265 layout=dry_arabia seats=[2]" in capsys.readouterr().out


def test_game_with_no_win_condition_seen_launches_no_agent() -> None:
    r = Recorder()
    r.feed(HEAD + LOAD.replace("07:28:12.641   GAME -- Win Condition Name: aoe4ai2", ""))
    assert r.launches == []


def test_read_datacrc() -> None:
    crc = read_datacrc(DATACRC)
    assert crc.state == {'game_speed': 2, 'fog_of_war': 0, 'win_conditions': ["conquest", "religious"]}
    assert crc.player_slots == [2, 1]
    assert RecorderModBackend(Path(), 0).seats(crc.options) == [2, 3]


def test_start_time_before_midnight_keeps_its_date() -> None:
    from datetime import datetime
    from aoe4ai.watcher.watcher import started_at_from
    assert started_at_from("23:59:58.500", now=datetime(2026, 11, 12, 0, 0, 3)) == datetime(2026, 11, 11, 23, 59, 58, 500000)
    assert started_at_from("07:28:18.265", now=datetime(2026, 11, 12, 7, 30)) == datetime(2026, 11, 12, 7, 28, 18, 265000)
