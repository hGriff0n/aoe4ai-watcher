"""State channel: delivers the recorder's lobby, initial state and ticks to the Agent in order.

`StateChannel` is the interface; `FileStateChannel` reads the recorder's files. A shared-memory or
API channel can replace it behind the same interface.
"""
from __future__ import annotations

import json
import os
import threading
from abc import ABC, abstractmethod
from dataclasses import dataclass
from datetime import datetime
from pathlib import Path
from typing import Any, Callable, Dict, Optional, Union

from watchdog.events import FileSystemEvent, FileSystemEventHandler
from watchdog.observers import Observer

RecordData = Dict[str, Any]


@dataclass
class Lobby:
    data: RecordData


@dataclass
class Init:
    data: RecordData


@dataclass
class Tick:
    data: RecordData
    late: bool = False

    @property
    def number(self) -> int:
        return self.data['tick']


Record = Union[Lobby, Init, Tick]
Sink = Callable[[Record], None]


class StateChannel(ABC):
    """Delivers `Lobby` first, then `Init`, then each `Tick` once, as it arrives. A `Tick` whose
    number is below one already delivered carries `late=True`."""

    @abstractmethod
    def start(self, sink: Sink) -> None:
        """Begins delivering Records to sink, from any thread."""
        pass

    @abstractmethod
    def stop(self) -> None:
        """Stops delivery; no sink call starts after this returns."""
        pass


###
# File channel
###

def _created(path: Path) -> datetime:
    st = path.stat()
    # Windows reports creation time as st_birthtime from 3.12; st_ctime there is the same value.
    return datetime.fromtimestamp(getattr(st, 'st_birthtime', st.st_ctime))


def _claimed(game_dir: Path) -> datetime:
    """When the recorder took this folder: its creation, or its lobby.json's when the recorder
    reused a folder whose lobby.json was deleted."""
    lobby = game_dir / "lobby.json"
    return max(_created(game_dir), _created(lobby)) if lobby.exists() else _created(game_dir)


def _read_json(path: Path) -> Optional[RecordData]:
    """The file's top-level object, or None while it is missing, partly written or not an object."""
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return None
    if not isinstance(data, dict):
        print(f"[StateChannel] Skipped non-object file={path.name}")
        return None
    return data


def _is_number(v: Any) -> bool:
    return isinstance(v, (int, float)) and not isinstance(v, bool)


class FileStateChannel(StateChannel):
    """Watches the recorder's game folder: the first folder under `recorder_root` created, or given
    a new lobby.json, at or after `started_at`. Ticks are identified by their `tick` field, never by file name, so the
    recorder is free to reuse files."""

    def __init__(self, recorder_root: Path, started_at: datetime):
        self._root = recorder_root
        self._started_at = started_at
        self._lock = threading.Lock()
        self._observer: Optional[Observer] = None
        self._sink: Optional[Sink] = None
        self._game_dir: Optional[Path] = None
        self._lobby_done = False
        self._init: Optional[Init] = None
        self._init_done = False
        self._waiting: Dict[int, Tick] = {}  # ticks parsed before the init was delivered
        self._delivered: set[int] = set()
        self._highest = 0

    def start(self, sink: Sink) -> None:
        self._sink = sink
        self._root.mkdir(parents=True, exist_ok=True)
        handler = FileSystemEventHandler()
        handler.on_created = self._on_event
        handler.on_modified = self._on_event
        handler.on_moved = lambda e: self._on_path(Path(os.fsdecode(e.dest_path)))
        self._observer = Observer()
        self._observer.schedule(handler, str(self._root), recursive=True)
        self._observer.start()
        # Watch, then scan: files written before the watch started still arrive. Duplicates are
        # dropped by the tick rule.
        with self._lock:
            if self._game_dir is None:
                self._find_game_dir()

    def stop(self) -> None:
        with self._lock:
            self._sink = None
        if self._observer:
            self._observer.stop()
            self._observer.join()

    def _on_event(self, event: FileSystemEvent) -> None:
        if not event.is_directory:
            self._on_path(Path(os.fsdecode(event.src_path)))

    def _on_path(self, path: Path) -> None:
        with self._lock:
            if self._game_dir is None and not self._find_game_dir():
                return
            if path.parent == self._game_dir:
                self._handle(path)

    def _find_game_dir(self) -> bool:
        """Picks the game folder once it exists. Scans its files on discovery."""
        candidates = [(_claimed(d), d) for d in self._root.iterdir() if d.is_dir()]
        candidates = [c for c in candidates if c[0] >= self._started_at]
        if not candidates:
            return False
        self._game_dir = min(candidates)[1]
        print(f"[StateChannel] Following game_dir={self._game_dir}")
        for path in sorted(self._game_dir.iterdir()):
            self._handle(path)
        return True

    ###
    # Delivery
    ###

    def _handle(self, path: Path) -> None:
        if self._sink is None:
            return
        # A reused folder still holds the last game's files until the recorder overwrites them
        try:
            if datetime.fromtimestamp(path.stat().st_mtime) < self._started_at:
                return
        except OSError:
            return
        name = path.name
        if name == "lobby.json":
            self._on_lobby(path)
        elif name == "init.json":
            self._on_init(path)
        elif name.startswith("tick_") and name.endswith(".json"):
            self._on_tick(path)

    def _on_lobby(self, path: Path) -> None:
        if self._lobby_done:
            return
        data = _read_json(path)
        # The recorder writes a {} placeholder before the real lobby
        if data is None or ('players' not in data and 'error' not in data):
            return
        self._lobby_done = True
        self._sink(Lobby(data))
        if self._init:
            self._deliver_init()

    def _on_init(self, path: Path) -> None:
        if self._init or self._init_done:
            return
        data = _read_json(path)
        if data is None:
            return
        self._init = Init(data)
        if self._lobby_done:
            self._deliver_init()

    def _deliver_init(self) -> None:
        self._init_done = True
        self._sink(self._init)
        for n in sorted(self._waiting):
            self._deliver_tick(self._waiting[n])
        self._waiting.clear()

    def _on_tick(self, path: Path) -> None:
        data = _read_json(path)
        if data is None:
            return
        number = data.get('tick')
        if not isinstance(number, int) or isinstance(number, bool) or not _is_number(data.get('gt')):
            print(f"[StateChannel] Skipped tick without tick/gt file={path.name}")
            return
        if number in self._delivered or number in self._waiting:
            return
        if not self._init_done:
            self._waiting[number] = Tick(data)
            return
        self._deliver_tick(Tick(data))

    def _deliver_tick(self, tick: Tick) -> None:
        tick.late = tick.number < self._highest
        self._delivered.add(tick.number)
        self._highest = max(self._highest, tick.number)
        self._sink(tick)
