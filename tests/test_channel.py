import threading
import time
from datetime import datetime, timedelta
from pathlib import Path
from typing import List

import pytest

from harness.gameshim.channel import Init, Lobby, Record, Tick
from harness.gameshim.file_channel import FileStateChannel
from tests.gameshim.recorder import INIT, LOBBY, tick, write


class Sink:
    def __init__(self):
        self.records: List[Record] = []
        self._changed = threading.Condition()

    def __call__(self, record: Record) -> None:
        with self._changed:
            self.records.append(record)
            self._changed.notify_all()

    def wait_for(self, count: int) -> List[Record]:
        with self._changed:
            assert self._changed.wait_for(lambda: len(self.records) >= count, timeout=5), self.records
        time.sleep(0.3)  # let any extra (wrong) deliveries land
        return self.records


@pytest.fixture
def channel(tmp_path: Path):
    started = FileStateChannel(tmp_path, datetime.now() - timedelta(seconds=1))
    yield started
    started.stop()


def ticks(records: List[Record]) -> List[tuple]:
    return [(r.number, r.late) for r in records if isinstance(r, Tick)]


def test_lobby_init_then_ticks_in_order(tmp_path: Path, channel: FileStateChannel) -> None:
    sink = Sink()
    channel.start(sink)
    game = tmp_path / "game_0001"
    game.mkdir()
    write(game / "lobby.json", LOBBY)
    write(game / "init.json", INIT)
    for n in (1, 2, 3):
        write(game / f"tick_{n:06d}.json", tick(n))
    records = sink.wait_for(5)
    assert [type(r) for r in records] == [Lobby, Init, Tick, Tick, Tick]
    assert ticks(records) == [(1, False), (2, False), (3, False)]


def test_files_already_there_are_scanned(tmp_path: Path, channel: FileStateChannel) -> None:
    game = tmp_path / "game_0001"
    game.mkdir()
    write(game / "tick_000001.json", tick(1))
    write(game / "init.json", INIT)
    write(game / "lobby.json", LOBBY)
    sink = Sink()
    channel.start(sink)
    assert [type(r) for r in sink.wait_for(3)] == [Lobby, Init, Tick]


def test_game_folder_is_the_first_created_after_start(tmp_path: Path) -> None:
    old = tmp_path / "game_0001"
    old.mkdir()
    write(old / "lobby.json", LOBBY | {'local_player': 9})
    time.sleep(0.05)
    channel = FileStateChannel(tmp_path, datetime.now())
    sink = Sink()
    channel.start(sink)
    try:
        game = tmp_path / "game_0002"
        game.mkdir()
        write(game / "lobby.json", LOBBY)
        assert sink.wait_for(1)[0].data['local_player'] == 1
    finally:
        channel.stop()


def test_late_tick_is_marked(tmp_path: Path, channel: FileStateChannel) -> None:
    sink = Sink()
    channel.start(sink)
    game = tmp_path / "game_0001"
    game.mkdir()
    write(game / "lobby.json", LOBBY)
    write(game / "init.json", INIT)
    sink.wait_for(2)
    for n in (1, 3, 2):
        write(game / f"tick_{n:06d}.json", tick(n))
        time.sleep(0.2)
    assert ticks(sink.wait_for(5)) == [(1, False), (3, False), (2, True)]


def test_tick_identity_is_its_number_not_its_file(tmp_path: Path, channel: FileStateChannel) -> None:
    sink = Sink()
    channel.start(sink)
    game = tmp_path / "game_0001"
    game.mkdir()
    write(game / "lobby.json", LOBBY)
    write(game / "init.json", INIT)
    for n in (1, 2, 3, 4):
        write(game / f"tick_{n:06d}.json", tick(n))
    sink.wait_for(6)
    write(game / "tick_000001.json", tick(5))
    sink.wait_for(7)
    write(game / "tick_000001.json", tick(2))
    assert ticks(sink.wait_for(7)) == [(1, False), (2, False), (3, False), (4, False), (5, False)]


def test_partial_write_is_retried(tmp_path: Path, channel: FileStateChannel) -> None:
    sink = Sink()
    channel.start(sink)
    game = tmp_path / "game_0001"
    game.mkdir()
    write(game / "lobby.json", LOBBY)
    write(game / "init.json", INIT)
    sink.wait_for(2)
    (game / "tick_000001.json").write_text('{"tick": 1, "gt"', encoding="utf-8")
    time.sleep(0.2)
    write(game / "tick_000001.json", tick(1))
    assert ticks(sink.wait_for(3)) == [(1, False)]


def test_lobby_placeholder_waits_for_the_real_lobby(tmp_path: Path, channel: FileStateChannel) -> None:
    sink = Sink()
    channel.start(sink)
    game = tmp_path / "game_0001"
    game.mkdir()
    (game / "lobby.json").write_text("{}", encoding="utf-8")
    write(game / "init.json", INIT)
    time.sleep(0.3)
    assert sink.records == []
    write(game / "lobby.json", {'error': "boom"})
    assert [type(r) for r in sink.wait_for(2)] == [Lobby, Init]


def test_tick_without_tick_number_is_skipped(tmp_path: Path, channel: FileStateChannel) -> None:
    sink = Sink()
    channel.start(sink)
    game = tmp_path / "game_0001"
    game.mkdir()
    write(game / "lobby.json", LOBBY)
    write(game / "init.json", INIT)
    (game / "tick_000001.json").write_text('{"tick": "1", "gt": 0.125}', encoding="utf-8")
    (game / "tick_000002.json").write_text('[1]', encoding="utf-8")
    write(game / "tick_000003.json", tick(3))
    assert ticks(sink.wait_for(3)) == [(3, False)]


def test_reused_folder_with_a_new_lobby_is_found(tmp_path: Path) -> None:
    old = tmp_path / "game_0001"
    old.mkdir()
    write(old / "init.json", INIT)
    write(old / "tick_000009.json", tick(9))
    time.sleep(0.05)
    channel = FileStateChannel(tmp_path, datetime.now())
    sink = Sink()
    channel.start(sink)
    try:
        write(old / "lobby.json", LOBBY)
        write(old / "init.json", INIT)
        write(old / "tick_000001.json", tick(1))
        assert ticks(sink.wait_for(3)) == [(1, False)]
    finally:
        channel.stop()
