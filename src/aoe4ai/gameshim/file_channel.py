"""`FileStateChannel`: the State channel over the recorder's JSON files."""
from __future__ import annotations

import json
import os
import queue
import threading
from datetime import datetime
from pathlib import Path
from typing import Optional, Tuple

from watchdog.events import FileSystemEvent, FileSystemEventHandler
from watchdog.observers.polling import PollingObserver

from harness.gameshim.channel import RecordData, Sink, StateChannel, Record


# Well under the recorder's 0.125 s tick, so a tick is read about as soon as it's written
POLL_SECONDS = 0.05


def _read_json(path: Path) -> Optional[Tuple[RecordData, str]]:
    """The file's top-level object and its text, or None while it is missing, partly written or not
    an object."""
    try:
        text = path.read_text(encoding="utf-8")
        data = json.loads(text)
    except (OSError, ValueError):
        return None
    if not isinstance(data, dict):
        print(f"[StateChannel] Skipped non-object file={path.name}")
        return None
    return data, text


def _read_errors(path: Path) -> Optional[list]:
    """An errors file's list, or None when it's missing or not a list."""
    try:
        errors = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return None
    return errors if isinstance(errors, list) else None


def _is_tick(path: Path) -> bool:
    return path.name.startswith("tick_") and path.suffix == ".json" and path.stem[5:].isdigit()


def _slot(path: Path) -> int:
    """A tick file's number, tick_<n>.json."""
    return int(path.stem[5:])


def _path(game_dir: Path, slot: int) -> Path:
    return game_dir / f"tick_{slot:03d}.json"


class FileStateChannel(StateChannel):
    """Watches one game's folder, which the Watcher names and creates. Files last written before
    `started_at` are a reused folder's leftovers and are skipped. File names give the order ticks
    are read in; ticks are identified by their `tick` field, so the recorder is free to reuse files. Given
    `game_log`, appends each delivered Record to it as one JSON line."""

    def __init__(self, game_dir: Path, started_at: datetime, game_log: Optional[Path] = None):
        self._game_dir = game_dir
        self._started_at = started_at
        self._game_log = game_log
        # (file text, errors) per delivered Record, for the game log's writer; None once disabled
        self._log_lines: Optional[queue.SimpleQueue] = queue.SimpleQueue() if game_log else None
        self._log_writer: Optional[threading.Thread] = None
        self._lock = threading.Lock()
        self._observer: Optional[PollingObserver] = None
        self._sink: Optional[Sink] = None
        self._lobby_done = False
        self._pending: set[int] = set()  # file numbers (tick_<n>.json) written but not yet read
        self._delivered: set[int] = set()
        self._highest = 0
        self._slot = 0  # file of the highest delivered tick; the first tick is in tick_001.json
        self._slot_mtime = 0  # that file's mtime, in ns

    def start(self, sink: Sink) -> None:
        self._sink = sink
        if self._log_lines is not None:
            self._log_writer = threading.Thread(target=self._write_game_log, name="game-log", daemon=True)
            self._log_writer.start()
        handler = FileSystemEventHandler()
        handler.on_created = self._on_event
        handler.on_modified = self._on_event
        handler.on_moved = lambda e: self._on_path(Path(os.fsdecode(e.dest_path)))
        # Polling: watchdog 7's Windows emitter holds every event until 1 s passes without a change,
        # which the recorder's 8 writes a second never give it
        self._observer = PollingObserver(timeout=POLL_SECONDS)
        self._observer.schedule(handler, str(self._game_dir), recursive=False)
        self._observer.start()
        print(f"[StateChannel] Following game_dir={self._game_dir}")
        # Watch, then scan: files written before the watch started still arrive. Duplicates are
        # dropped by the tick rule.
        with self._lock:
            self._scan()

    def stop(self) -> None:
        with self._lock:
            self._sink = None
        if self._observer:
            self._observer.stop()
            self._observer.join()
        if self._log_writer:
            # A writer stuck on a slow disk loses its unwritten lines rather than hold up shutdown
            self._log(None)
            self._log_writer.join(timeout=1)

    def _on_event(self, event: FileSystemEvent) -> None:
        if not event.is_directory:
            self._on_path(Path(os.fsdecode(event.src_path)))

    def _on_path(self, path: Path) -> None:
        with self._lock:
            self._handle(path)

    def _scan(self) -> None:
        """Queues the tick files already in the folder, then reads the rest. A ring may have
        wrapped, so the file written first sets where the order starts."""
        paths = list(self._game_dir.iterdir())
        ticks = [p for p in paths if _is_tick(p) and self._fresh(p)]
        if ticks:
            self._pending.update(map(_slot, ticks))
            self._slot = _slot(min(ticks, key=lambda p: p.stat().st_mtime_ns)) - 1
        for path in paths:
            if not _is_tick(path):
                self._handle(path)
        self._drain()

    ###
    # Delivery
    ###

    def _fresh(self, path: Path) -> bool:
        """Written in this game: a reused folder still holds the last game's files until the
        recorder overwrites them."""
        try:
            return datetime.fromtimestamp(path.stat().st_mtime) >= self._started_at
        except OSError:
            return False

    def _handle(self, path: Path) -> None:
        if self._sink is None or not self._fresh(path):
            return
        if path.name in ("lobby.json", "errors_lobby.json"):
            self._on_lobby(path)
        elif _is_tick(path):
            self._pending.add(_slot(path))
            self._drain()

    def _drain(self) -> None:
        """Reads and delivers the queued files in write order, which file numbers give without
        opening them: the lowest number after the last delivered tick's file, or once none is
        left, the lowest number, where a ring wrapped. With no ring a file's number is its tick,
        so the reader needs no ring size. A file is opened only once it's next."""
        if not self._lobby_done:
            return
        self._queue_next()
        while self._pending:
            slot = min([s for s in self._pending if s > self._slot] or self._pending)
            self._pending.discard(slot)
            if self._deliver_slot(slot):
                self._queue_next()

    def _queue_next(self) -> None:
        """Queues the file the next tick goes to once it's been written over, even before its
        event arrives: a poll reports the files it saw change in no set order, so a tick never
        overtakes the one before it. That's the file after the last one's, or tick_000.json once
        a ring wraps; a ring file has been written over when it's newer than the last one read."""
        for slot in (self._slot + 1, 0):
            path = _path(self._game_dir, slot)
            try:
                newer = path.stat().st_mtime_ns >= self._slot_mtime
            except OSError:
                continue
            if newer and self._fresh(path):
                self._pending.add(slot)
                return

    def _on_lobby(self, path: Path) -> None:
        if self._lobby_done:
            return
        if path.name == "errors_lobby.json":
            # the recorder writes it instead of a lobby it failed to build
            errors = _read_errors(path)
            read = ({'errors': errors}, "{}") if errors is not None else None
        else:
            read = _read_json(path)
        # The recorder writes a {} placeholder before the real lobby
        if read is None or not read[0].keys() & {'local_player', 'map', 'errors'}:
            return
        data, text = read
        self._lobby_done = True
        self._log(text, data.get('errors'))
        self._sink(Record(data))
        self._drain()

    def _deliver_slot(self, slot: int) -> bool:
        """Reads a tick file and delivers its tick, with its errors attached. False when it can't
        be read, is partly written (its next write queues it again) or holds a tick already
        delivered."""
        path = _path(self._game_dir, slot)
        try:
            mtime = path.stat().st_mtime_ns
        except OSError:
            return False
        read = _read_json(path)
        if read is None:
            return False
        data, text = read
        number = data.get('tick')
        if not isinstance(number, int) or isinstance(number, bool):
            print(f"[StateChannel] Skipped tick without tick file={path.name}")
            return False
        if number in self._delivered:
            return False
        # written before its tick, so it's already there; named by the tick's number, not its ring slot
        errors = _read_errors(path.with_name(f"errors_{number:06d}.json"))
        if errors is not None:
            data['errors'] = errors
        if number > self._highest + 1:
            # The recorder overwrote these ring files before they were read, or they arrive late
            print(f"[StateChannel] Gap ticks={self._highest + 1}..{number - 1}")
        tick = Record(data)
        tick.late = number < self._highest
        self._delivered.add(number)
        if number > self._highest:
            self._highest, self._slot, self._slot_mtime = number, slot, mtime
        self._log(text, errors)
        self._sink(tick)
        return True

    ###
    # Game log
    ###

    def _log(self, text: Optional[str], errors: Optional[list] = None) -> None:
        """Queues a delivered Record's file text for the game log; None stops the writer. Delivery
        leads into the Agent's decisions, so it pays only for the put."""
        lines = self._log_lines
        if lines is not None:
            lines.put(None if text is None else (text, errors))

    def _write_game_log(self) -> None:
        """Appends each queued Record as one line. No error here reaches delivery or the Agent."""
        lines = self._log_lines
        try:
            out = open(self._game_log, "a", encoding="utf-8")
        except OSError as exc:
            self._log_lines = None
            print(f"[StateChannel] Game log disabled path={self._game_log} error={exc}")
            return
        with out:
            while (item := lines.get()) is not None:
                text, errors = item
                try:
                    data = json.loads(text)
                    if errors is not None:
                        data['errors'] = errors
                    out.write(json.dumps(data) + "\n")
                    out.flush()
                except (OSError, ValueError) as exc:
                    print(f"[StateChannel] Game log write failed path={self._game_log} error={exc}")
