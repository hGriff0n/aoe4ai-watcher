"""`TickFileReader`: the `TickProvider` over the recorder mod's JSON files."""
from __future__ import annotations

import json
import os
import threading
from datetime import datetime
from pathlib import Path
from typing import Callable, Optional, Tuple, Union

from watchdog.utils.dirsnapshot import DirectorySnapshot, DirectorySnapshotDiff, EmptyDirectorySnapshot

from aoe4ai.gameshim.provider import SnapshotData, TickProvider, TickSnapshot
from aoe4ai.observability.writers.trace import TraceWriter


# Well under the recorder's 0.125 s tick, so a tick is read about as soon as it's written
POLL_SECONDS = 0.05


def _read_json(path: Path) -> Optional[Tuple[SnapshotData, str]]:
    """The file's top-level object and its text, or None while it is missing, partly written or not
    an object."""
    try:
        text = path.read_text(encoding="utf-8")
        data = json.loads(text)
    except (OSError, ValueError):
        return None
    if not isinstance(data, dict):
        print(f"[TickFileReader] Skipped non-object file={path.name}")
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


class TickFileReader(TickProvider):
    """Watches one game's folder, which the Watcher names and creates. Given `started_at`, files
    last written before it are a reused folder's leftovers and are skipped. File names give the
    order ticks are read in; ticks are identified by their `tick` field, so the recorder is free to
    reuse files. Given `game_log`, a path or an `ObservabilityManager`'s `TraceWriter` encoding with
    `game_log_line`, appends each delivered snapshot to it as one JSON line.

    Given `transform`, each snapshot's data goes through it before it is logged and delivered, on
    the reader's thread; a snapshot it raises on is logged and dropped, not delivered unchanged."""

    def __init__(self, game_dir: Path, game_log: Union[Path, TraceWriter, None] = None, started_at: Optional[datetime] = None,
                 transform: Optional[Callable[[SnapshotData], SnapshotData]] = None):
        super().__init__()
        self._game_dir = game_dir
        self._started_at = started_at
        self._owns_log = isinstance(game_log, Path)
        self._game_log = game_log
        self._transform = transform
        self._log_writer: Optional[TraceWriter] = None if self._owns_log else game_log
        self._poller: Optional[threading.Thread] = None
        self._stopping = threading.Event()
        self._lobby_done = False
        self._pending: set[int] = set()  # file numbers (tick_<n>.json) written but not yet read
        self._delivered: set[int] = set()
        self._highest = 0
        self._slot = 0  # file of the highest delivered tick; the first tick is in tick_001.json
        self._fast_forwarding = True  # until the first poll's files are handled

    @property
    def fast_forwarding(self) -> bool:
        """True until the files there at the first poll are delivered."""
        return self._fast_forwarding

    def start(self) -> None:
        if self._owns_log:
            self._log_writer = TraceWriter(self._game_log, "[TickFileReader] Game log", game_log_line)
        self._poller = threading.Thread(target=self._poll, name="state-poll", daemon=True)
        self._poller.start()
        print(f"[TickFileReader] Following game_dir={self._game_dir}")

    def stop(self) -> None:
        self._stopping.set()
        if self._poller:
            self._poller.join()
        if self._owns_log and self._log_writer:
            self._log_writer.stop()

    def _poll(self) -> None:
        """Snapshots the game folder, not its subfolders, every POLL_SECONDS and handles each
        poll's changed files together. The first poll compares with an empty folder, so files
        written before the start arrive too. Polling, not watchdog's Windows observer, which holds
        every event until 1 s passes without a change, and the recorder's 8 writes a second never
        give it that."""
        before = EmptyDirectorySnapshot()
        while not self._stopping.is_set():
            try:
                now = DirectorySnapshot(str(self._game_dir), recursive=False)
            except OSError:
                now = before  # the folder is missing for now; try again next poll
            if now is not before:
                diff = DirectorySnapshotDiff(before, now)
                changed = diff.files_created + diff.files_modified + [dest for _, dest in diff.files_moved]
                self._handle([Path(os.fsdecode(p)) for p in changed])
                before = now
                if self._fast_forwarding:
                    self._fast_forwarding = False
                    self._caught_up()
            self._stopping.wait(POLL_SECONDS)

    ###
    # Delivery
    ###

    def _fresh(self, path: Path) -> bool:
        """Written in this game: a reused folder still holds the last game's files until the
        recorder overwrites them."""
        try:
            return self._started_at is None or datetime.fromtimestamp(path.stat().st_mtime) >= self._started_at
        except OSError:
            return False

    def _handle(self, paths: list[Path]) -> None:
        """Queues one poll's tick files, then reads the lobby and the queued ticks, so a poll's
        ticks are ordered among themselves before any is opened."""
        fresh = [p for p in paths if self._fresh(p)]
        self._pending.update(_slot(p) for p in fresh if _is_tick(p))
        for path in fresh:
            if path.name in ("lobby.json", "errors_lobby.json"):
                self._on_lobby(path)
        self._drain()

    def _drain(self) -> None:
        """Reads and delivers the queued files in write order, which file numbers give without
        opening them: the lowest number after the last delivered tick's file, or once none is
        left, the lowest number, where a ring wrapped. With no ring a file's number is its tick,
        so the reader needs no ring size. A file is opened only once it's next."""
        if not self._lobby_done:
            return
        while self._pending:
            slot = min([s for s in self._pending if s > self._slot] or self._pending)
            self._pending.discard(slot)
            self._deliver_slot(slot)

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
        self._publish(data, text, data.get('errors'))

    def _deliver_slot(self, slot: int) -> None:
        """Reads a tick file and delivers its tick, with its errors attached, unless it can't be
        read, is partly written (its next write queues it again) or holds a tick already
        delivered."""
        path = _path(self._game_dir, slot)
        read = _read_json(path)
        if read is None:
            return
        data, text = read
        number = data.get('tick')
        if not isinstance(number, int) or isinstance(number, bool):
            print(f"[TickFileReader] Skipped tick without tick file={path.name}")
            return
        if number in self._delivered:
            return
        # written before its tick, so it's already there; named by the tick's number, not its ring slot
        errors = _read_errors(path.with_name(f"errors_{number:06d}.json"))
        if errors is not None:
            data['errors'] = errors
        if number > self._highest + 1:
            # The recorder overwrote these ring files before they were read, or they arrive late
            print(f"[TickFileReader] Gap ticks={self._highest + 1}..{number - 1}")
        late = number < self._highest
        self._delivered.add(number)
        if number > self._highest:
            self._highest, self._slot = number, slot
        self._publish(data, text, errors, late)

    def _publish(self, data: SnapshotData, text: str, errors: Optional[list], late: bool = False) -> None:
        """Transforms, logs and delivers one snapshot. A transformed one is logged as it is
        delivered, serialized here so a callback changing it can't race the writer."""
        if self._transform is not None:
            try:
                data = self._transform(data)
            except Exception as exc:
                print(f"[TickFileReader] Dropped snapshot the transform failed on tick={data.get('tick')} error={exc!r}")
                return
            text, errors = json.dumps(data), None
        self._log(text, errors)
        self._deliver(TickSnapshot(data, late=late, fast_forwarding=self._fast_forwarding))

    ###
    # Game log
    ###

    def _log(self, text: str, errors: Optional[list] = None) -> None:
        """Queues a delivered snapshot's file text for the game log. Delivery leads into the Agent's
        decisions, so it pays only for the put; the writer re-serializes the text."""
        if self._log_writer:
            self._log_writer.record_trace((text, errors))


def game_log_line(item: Tuple[str, Optional[list]]) -> str:
    """A snapshot's game log line: its file text re-serialized, with the tick's errors attached."""
    text, errors = item
    data = json.loads(text)
    if errors is not None:
        data['errors'] = errors
    return json.dumps(data)
