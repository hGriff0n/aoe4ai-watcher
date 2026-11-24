"""`FileStateChannel`: the State channel over the recorder's JSON files."""
from __future__ import annotations

import json
import os
import queue
import threading
from datetime import datetime
from pathlib import Path
from typing import Dict, Optional, Tuple

from watchdog.events import FileSystemEvent, FileSystemEventHandler
from watchdog.observers import Observer

from harness.gameshim.channel import RecordData, Sink, StateChannel, Record


def _created(path: Path) -> datetime:
    st = path.stat()
    # Windows reports creation time as st_birthtime from 3.12; st_ctime there is the same value.
    return datetime.fromtimestamp(getattr(st, 'st_birthtime', st.st_ctime))


def _claimed(game_dir: Path) -> datetime:
    """When the recorder took this folder: its creation, or its lobby.json's when the recorder
    reused a folder whose lobby.json was deleted."""
    lobby = game_dir / "lobby.json"
    return max(_created(game_dir), _created(lobby)) if lobby.exists() else _created(game_dir)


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
    return path.name.startswith("tick_") and path.name.endswith(".json")


class FileStateChannel(StateChannel):
    """Watches the recorder's game folder: the first folder under `recorder_root` created, or given
    a new lobby.json, at or after `started_at`. Ticks are identified by their `tick` field, never by file name, so the
    recorder is free to reuse files. Given `game_log`, appends each delivered Record to it as one JSON line."""

    def __init__(self, recorder_root: Path, started_at: datetime, game_log: Optional[Path] = None):
        self._root = recorder_root
        self._started_at = started_at
        self._game_log = game_log
        # (file text, errors) per delivered Record, for the game log's writer; None once disabled
        self._log_lines: Optional[queue.SimpleQueue] = queue.SimpleQueue() if game_log else None
        self._log_writer: Optional[threading.Thread] = None
        self._lock = threading.Lock()
        self._observer: Optional[Observer] = None
        self._sink: Optional[Sink] = None
        self._game_dir: Optional[Path] = None
        self._lobby_done = False
        self._waiting: Dict[int, Tuple[Record, str]] = {}  # ticks parsed before the lobby was delivered
        self._delivered: set[int] = set()
        self._highest = 0

    def start(self, sink: Sink) -> None:
        self._sink = sink
        if self._log_lines is not None:
            self._log_writer = threading.Thread(target=self._write_game_log, name="game-log", daemon=True)
            self._log_writer.start()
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
        if self._log_writer:
            # A writer stuck on a slow disk loses its unwritten lines rather than hold up shutdown
            self._log(None)
            self._log_writer.join(timeout=1)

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
        # The recorder writes ticks to a ring of files, so name order isn't tick order: parse every
        # tick first, then deliver them by number
        paths = list(self._game_dir.iterdir())
        for path in paths:
            if not _is_tick(path):
                self._handle(path)
        found = [t for t in (self._read_tick(p) for p in paths if _is_tick(p) and self._fresh(p)) if t]
        for tick, text in sorted(found, key=lambda t: t[0].number):
            self._accept_tick(tick, text)
        return True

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
            tick = self._read_tick(path)
            if tick:
                self._accept_tick(*tick)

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
        for n in sorted(self._waiting):
            self._deliver_tick(*self._waiting[n])
        self._waiting.clear()

    def _read_tick(self, path: Path) -> Optional[Tuple[Record, str]]:
        """The tick in a tick file, with its errors attached, and the file's text."""
        read = _read_json(path)
        if read is None:
            return None
        data, text = read
        number = data.get('tick')
        if not isinstance(number, int) or isinstance(number, bool):
            print(f"[StateChannel] Skipped tick without tick file={path.name}")
            return None
        # written before its tick, so it's already there; named by the tick's number, not its ring slot
        errors = _read_errors(path.with_name(f"errors_{number:06d}.json"))
        if errors is not None:
            data['errors'] = errors
        return Record(data), text

    def _accept_tick(self, tick: Record, text: str) -> None:
        if tick.number in self._delivered or tick.number in self._waiting:
            return
        if not self._lobby_done:
            self._waiting[tick.number] = (tick, text)
            return
        self._deliver_tick(tick, text)

    def _deliver_tick(self, tick: Record, text: str) -> None:
        if tick.number > self._highest + 1:
            # The recorder overwrote these ring files before they were read, or they arrive late
            print(f"[StateChannel] Gap ticks={self._highest + 1}..{tick.number - 1}")
        tick.late = tick.number < self._highest
        self._delivered.add(tick.number)
        self._highest = max(self._highest, tick.number)
        self._log(text, tick.data.get('errors'))
        self._sink(tick)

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
