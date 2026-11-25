"""`FileStateChannel`: the State channel over the recorder's JSON files."""
from __future__ import annotations

import json
import os
import queue
import threading
from datetime import datetime
from pathlib import Path
from typing import Dict, Optional, Tuple

from harness.gameshim.channel import RecordData, Sink, StateChannel, Record


# Well under the recorder's 0.125 s tick, so a tick is read about as soon as it's written
POLL_SECONDS = 0.05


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
    """Polls the recorder's game folder: the first folder under `recorder_root` created, or given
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
        self._stopping = threading.Event()
        self._poller: Optional[threading.Thread] = None
        self._seen: Dict[str, Tuple[int, int]] = {}  # file name -> (mtime_ns, size) when last read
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
        self._poller = threading.Thread(target=self._poll, name="state-channel", daemon=True)
        self._poller.start()

    def stop(self) -> None:
        with self._lock:
            self._sink = None
        self._stopping.set()
        if self._poller:
            self._poller.join()
        if self._log_writer:
            # A writer stuck on a slow disk loses its unwritten lines rather than hold up shutdown
            self._log(None)
            self._log_writer.join(timeout=1)

    def _poll(self) -> None:
        # ponytail: polling, as watchdog 7's Windows emitter holds every event until 1 s without a
        # change, which the recorder's 8 writes a second never give it
        while True:
            with self._lock:
                if self._sink is not None:
                    self._poll_once()
            if self._stopping.wait(POLL_SECONDS):
                return

    def _poll_once(self) -> None:
        """Reads every file in the game folder written since the last pass. Only that folder is
        listed, so old game folders and anything else under the root cost nothing."""
        if self._game_dir is None and not self._find_game_dir():
            return
        changed = []
        try:
            entries = list(os.scandir(self._game_dir))
        except OSError:
            return
        for entry in entries:
            try:
                st = entry.stat()
            except OSError:
                continue
            stamp = (st.st_mtime_ns, st.st_size)
            if self._seen.get(entry.name) == stamp:
                continue
            # A partly written file is read again once its size or mtime changes
            self._seen[entry.name] = stamp
            # A reused folder still holds the last game's files until the recorder overwrites them
            if datetime.fromtimestamp(st.st_mtime) >= self._started_at:
                changed.append(Path(entry.path))
        for path in changed:
            if path.name in ("lobby.json", "errors_lobby.json"):
                self._on_lobby(path)
        # The recorder writes ticks to a ring of files, so name order isn't tick order: parse every
        # changed tick first, then deliver them by number
        found = [t for t in (self._read_tick(p) for p in changed if _is_tick(p)) if t]
        for tick, text in sorted(found, key=lambda t: t[0].number):
            self._accept_tick(tick, text)

    def _find_game_dir(self) -> bool:
        """Picks the game folder once it exists."""
        try:
            candidates = [(_claimed(d), d) for d in self._root.iterdir() if d.is_dir()]
        except OSError:
            return False
        candidates = [c for c in candidates if c[0] >= self._started_at]
        if not candidates:
            return False
        self._game_dir = min(candidates)[1]
        print(f"[StateChannel] Following game_dir={self._game_dir}")
        return True

    ###
    # Delivery
    ###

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
