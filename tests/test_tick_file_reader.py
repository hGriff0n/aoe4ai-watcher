import json
import threading
import time
from datetime import datetime, timedelta
from pathlib import Path
from typing import List

import pytest

from aoe4ai.gameshim.provider import TickSnapshot
from aoe4ai.gameshim.tick_file_reader import TickFileReader, game_log_line
from aoe4ai.observability.writers.trace import TraceWriter
from tests.recorder import LOBBY, tick, write


class Sink:
    def __init__(self):
        self.records: List[TickSnapshot] = []
        self._changed = threading.Condition()

    def __call__(self, record: TickSnapshot) -> None:
        with self._changed:
            self.records.append(record)
            self._changed.notify_all()

    def wait_for(self, count: int) -> List[TickSnapshot]:
        with self._changed:
            assert self._changed.wait_for(lambda: len(self.records) >= count, timeout=5), self.records
        time.sleep(0.3)  # let any extra (wrong) deliveries land
        return self.records


@pytest.fixture
def channel(tmp_path: Path):
    (tmp_path / "game_0001").mkdir()  # the Watcher creates the game's folder before launch
    started = TickFileReader(tmp_path / "game_0001", started_at=datetime.now() - timedelta(seconds=1))
    yield started
    started.stop()


def ticks(records: List[TickSnapshot]) -> List[tuple]:
    return [(r.tick, r.late) for r in records if r.tick is not None]


def test_lobby_then_ticks_in_order(tmp_path: Path, channel: TickFileReader) -> None:
    sink = Sink()
    channel.on_new_tick(sink)
    channel.start()
    game = tmp_path / "game_0001"
    write(game / "lobby.json", LOBBY)
    for n in (1, 2, 3):
        write(game / f"tick_{n:03d}.json", tick(n))
    records = sink.wait_for(4)
    assert records[0].data == LOBBY
    assert ticks(records) == [(1, False), (2, False), (3, False)]


def test_ticks_wait_on_the_lobby_and_arrive_in_order(tmp_path: Path, channel: TickFileReader) -> None:
    sink = Sink()
    channel.on_new_tick(sink)
    channel.start()
    game = tmp_path / "game_0001"
    for n in (2, 1, 3):
        write(game / f"tick_{n:03d}.json", tick(n))
    time.sleep(0.3)
    assert sink.records == []
    write(game / "lobby.json", LOBBY)
    records = sink.wait_for(4)
    assert records[0].tick is None
    assert ticks(records) == [(1, False), (2, False), (3, False)]


def test_files_already_there_are_scanned(tmp_path: Path, channel: TickFileReader) -> None:
    game = tmp_path / "game_0001"
    write(game / "tick_001.json", tick(1))
    write(game / "lobby.json", LOBBY)
    sink = Sink()
    channel.on_new_tick(sink)
    channel.start()
    assert [r.tick for r in sink.wait_for(2)] == [None, 1]


def test_late_tick_is_marked(tmp_path: Path, channel: TickFileReader) -> None:
    sink = Sink()
    channel.on_new_tick(sink)
    channel.start()
    game = tmp_path / "game_0001"
    write(game / "lobby.json", LOBBY)
    sink.wait_for(1)
    for n in (1, 3, 2):
        write(game / f"tick_{n:03d}.json", tick(n))
        time.sleep(0.2)
    assert ticks(sink.wait_for(4)) == [(1, False), (3, False), (2, True)]


def test_tick_identity_is_its_number_not_its_file(tmp_path: Path, channel: TickFileReader) -> None:
    sink = Sink()
    channel.on_new_tick(sink)
    channel.start()
    game = tmp_path / "game_0001"
    write(game / "lobby.json", LOBBY)
    for n in (1, 2, 3, 4):
        write(game / f"tick_{n:03d}.json", tick(n))
    sink.wait_for(5)
    write(game / "tick_001.json", tick(5))
    sink.wait_for(6)
    write(game / "tick_001.json", tick(2))
    assert ticks(sink.wait_for(6)) == [(1, False), (2, False), (3, False), (4, False), (5, False)]


def test_partial_write_is_retried(tmp_path: Path, channel: TickFileReader) -> None:
    sink = Sink()
    channel.on_new_tick(sink)
    channel.start()
    game = tmp_path / "game_0001"
    write(game / "lobby.json", LOBBY)
    sink.wait_for(1)
    (game / "tick_001.json").write_text('{"tick": 1, "entities"', encoding="utf-8")
    time.sleep(0.2)
    write(game / "tick_001.json", tick(1))
    assert ticks(sink.wait_for(2)) == [(1, False)]


def test_lobby_placeholder_waits_for_the_real_lobby(tmp_path: Path, channel: TickFileReader) -> None:
    sink = Sink()
    channel.on_new_tick(sink)
    channel.start()
    game = tmp_path / "game_0001"
    (game / "lobby.json").write_text("{}", encoding="utf-8")
    write(game / "tick_001.json", tick(1))
    time.sleep(0.3)
    assert sink.records == []
    write(game / "errors_lobby.json", ["boom"])
    records = sink.wait_for(2)
    assert [r.tick for r in records] == [None, 1]
    assert records[0].data == {'errors': ["boom"]}


def test_a_ticks_errors_file_is_attached_to_it(tmp_path: Path, channel: TickFileReader) -> None:
    sink = Sink()
    channel.on_new_tick(sink)
    channel.start()
    game = tmp_path / "game_0001"
    write(game / "lobby.json", LOBBY)
    write(game / "errors_000001.json", ["unknown currency silver"])
    write(game / "tick_001.json", tick(1))
    assert sink.wait_for(2)[1].data['errors'] == ["unknown currency silver"]


def test_tick_without_tick_number_is_skipped(tmp_path: Path, channel: TickFileReader) -> None:
    sink = Sink()
    channel.on_new_tick(sink)
    channel.start()
    game = tmp_path / "game_0001"
    write(game / "lobby.json", LOBBY)
    (game / "tick_001.json").write_text('{"tick": "1"}', encoding="utf-8")
    (game / "tick_002.json").write_text('[1]', encoding="utf-8")
    write(game / "tick_003.json", tick(3))
    assert ticks(sink.wait_for(2)) == [(3, False)]



def test_a_reused_folders_leftover_files_are_skipped(tmp_path: Path) -> None:
    game = tmp_path / "game_0001"
    game.mkdir()
    write(game / "tick_009.json", tick(9))
    time.sleep(0.05)
    channel = TickFileReader(game, started_at=datetime.now())
    sink = Sink()
    channel.on_new_tick(sink)
    channel.start()
    try:
        write(game / "lobby.json", LOBBY)
        write(game / "tick_001.json", tick(1))
        assert ticks(sink.wait_for(2)) == [(1, False)]
    finally:
        channel.stop()


###
# Ring files and the game log
###


def test_a_ring_file_overwritten_delivers_both_ticks(tmp_path: Path, channel: TickFileReader) -> None:
    sink = Sink()
    channel.on_new_tick(sink)
    channel.start()
    game = tmp_path / "game_0001"
    write(game / "lobby.json", LOBBY)
    write(game / "tick_001.json", tick(1))
    sink.wait_for(2)
    write(game / "tick_001.json", tick(2))
    assert ticks(sink.wait_for(3)) == [(1, False), (2, False)]


def test_with_no_ring_one_polls_ticks_arrive_in_order(tmp_path: Path) -> None:
    game = tmp_path / "game_0001"
    game.mkdir()
    write(game / "lobby.json", LOBBY)
    write(game / "tick_299.json", tick(299))
    channel = TickFileReader(game, started_at=datetime.now() - timedelta(seconds=1))
    sink = Sink()
    channel.on_new_tick(sink)
    channel.start()
    sink.wait_for(2)
    # one poll sees both; tick_300.json is lowest, so 300 is read first
    write(game / "tick_300.json", tick(300))
    write(game / "tick_301.json", tick(301))
    try:
        assert ticks(sink.wait_for(4)) == [(299, False), (300, False), (301, False)]
    finally:
        channel.stop()


def test_a_wrapped_rings_ticks_from_one_poll_arrive_in_order(tmp_path: Path, channel: TickFileReader) -> None:
    game = tmp_path / "game_0001"
    write(game / "lobby.json", LOBBY)
    write(game / "tick_255.json", tick(255))
    sink = Sink()
    channel.on_new_tick(sink)
    channel.start()
    sink.wait_for(2)
    # one poll sees both; none is past tick_255.json, so the ring wrapped and tick_000.json is first
    write(game / "tick_000.json", tick(256))
    write(game / "tick_001.json", tick(257))
    assert ticks(sink.wait_for(4)) == [(255, False), (256, False), (257, False)]


def test_a_gap_is_logged(tmp_path: Path, channel: TickFileReader, capsys: pytest.CaptureFixture) -> None:
    sink = Sink()
    channel.on_new_tick(sink)
    channel.start()
    game = tmp_path / "game_0001"
    write(game / "lobby.json", LOBBY)
    write(game / "tick_001.json", tick(1))
    sink.wait_for(2)
    write(game / "tick_004.json", tick(4))
    sink.wait_for(3)
    assert "[TickFileReader] Gap ticks=2..3" in capsys.readouterr().out


def test_the_game_log_holds_the_lobby_then_ticks_in_delivery_order(tmp_path: Path) -> None:
    log = tmp_path / "runs" / "agent_1.jsonl"
    log.parent.mkdir()
    game = tmp_path / "game_0001"
    game.mkdir()
    writer = TraceWriter(log, "[Test] Game log", game_log_line)
    channel = TickFileReader(game, writer, started_at=datetime.now() - timedelta(seconds=1))
    sink = Sink()
    channel.on_new_tick(sink)
    channel.start()
    write(game / "lobby.json", LOBBY)
    sink.wait_for(1)
    write(game / "errors_000001.json", ["boom"])
    for n in (1, 3, 2):
        write(game / f"tick_{n:03d}.json", tick(n))
        time.sleep(0.2)
    sink.wait_for(4)
    channel.stop()
    writer.stop()
    lines = [json.loads(line) for line in log.read_text(encoding="utf-8").splitlines()]
    assert lines == [LOBBY, tick(1, errors=["boom"]), tick(3), tick(2)]


def test_an_unwritable_game_log_still_delivers_every_record(tmp_path: Path) -> None:
    log = tmp_path / "agent_1.jsonl"
    log.mkdir()  # a directory can't be opened for append
    game = tmp_path / "game_0001"
    game.mkdir()
    writer = TraceWriter(log, "[Test] Game log", game_log_line)
    channel = TickFileReader(game, writer, started_at=datetime.now() - timedelta(seconds=1))
    sink = Sink()
    channel.on_new_tick(sink)
    channel.start()
    try:
        write(game / "lobby.json", LOBBY)
        for n in (1, 2, 3):
            write(game / f"tick_{n:03d}.json", tick(n))
        assert ticks(sink.wait_for(4)) == [(1, False), (2, False), (3, False)]
    finally:
        channel.stop()


def test_ticks_arrive_while_the_recorder_keeps_writing(tmp_path: Path, channel: TickFileReader) -> None:
    sink = Sink()
    channel.on_new_tick(sink)
    channel.start()
    game = tmp_path / "game_0001"
    write(game / "lobby.json", LOBBY)
    # the recorder never pauses: 8 ticks a second, all game
    for n in range(1, 25):
        write(game / f"tick_{n:03d}.json", tick(n))
        time.sleep(0.125)
        if n == 16:
            assert len(ticks(sink.records)) >= 12


def test_only_files_there_at_the_start_are_fast_forwarding_then_it_is_caught_up(
        tmp_path: Path, channel: TickFileReader) -> None:
    game = tmp_path / "game_0001"
    write(game / "lobby.json", LOBBY)
    write(game / "tick_001.json", tick(1))
    sink = Sink()
    delivered_when_caught_up = []
    channel.on_new_tick(sink)
    channel.on_caught_up(lambda: delivered_when_caught_up.append(len(sink.records)))
    channel.start()
    sink.wait_for(2)
    write(game / "tick_002.json", tick(2))
    assert [(r.tick, r.fast_forwarding) for r in sink.wait_for(3)] == [(None, True), (1, True), (2, False)]
    assert delivered_when_caught_up == [2]


def test_an_empty_folder_is_caught_up_at_once(channel: TickFileReader) -> None:
    caught_up = threading.Event()
    channel.on_new_tick(Sink())
    channel.on_caught_up(caught_up.set)
    channel.start()
    assert caught_up.wait(5)
