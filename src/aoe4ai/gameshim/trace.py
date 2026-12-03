"""`TraceWriter`: appends an Agent's trace lines to a JSONL file off the caller's thread."""
from __future__ import annotations

import json
import queue
import threading
from pathlib import Path
from typing import Any, Callable, Optional


class TraceWriter:
    """Appends one line per `put` item, encoded by `encode`, from a daemon thread, so a caller pays
    only for the queue put. No error reaches the caller: a file that can't be opened disables the
    trace, and a line that fails to encode or write is skipped. Both are logged under `label`."""

    def __init__(self, path: Path, label: str, encode: Callable[[Any], str] = json.dumps):
        self._path = path
        self._label = label
        self._encode = encode
        self._items: Optional[queue.SimpleQueue] = queue.SimpleQueue()
        self._thread = threading.Thread(target=self._write, name=path.stem, daemon=True)
        self._thread.start()

    def put(self, item: Any) -> None:
        items = self._items
        if items is not None:
            items.put(item)

    def stop(self) -> None:
        """Waits up to 1 s for the queued lines: a writer stuck on a slow disk loses its unwritten
        lines rather than hold up shutdown."""
        items = self._items
        if items is not None:
            items.put(None)
        self._thread.join(timeout=1)

    def _write(self) -> None:
        items = self._items
        try:
            out = open(self._path, "a", encoding="utf-8")
        except OSError as exc:
            self._items = None
            print(f"{self._label} disabled path={self._path} error={exc}")
            return
        with out:
            while (item := items.get()) is not None:
                try:
                    out.write(self._encode(item) + "\n")
                    out.flush()
                except (OSError, ValueError, TypeError) as exc:
                    print(f"{self._label} write failed path={self._path} error={exc}")
