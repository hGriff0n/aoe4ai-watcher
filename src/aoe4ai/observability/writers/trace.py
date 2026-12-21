"""`TraceWriter`: appends an Agent's trace lines to a JSONL file off the caller's thread."""
from __future__ import annotations

import json
import queue
import threading
from pathlib import Path
from typing import Any, Callable, Dict, Optional


class TraceWriter:
    """Appends one line per `record_trace` item, encoded by `encode`, from a daemon thread, so a
    caller pays only for the queue put. No error reaches the caller: a file that can't be opened
    disables the trace, and a line that fails to encode or write is skipped. Both are logged under
    `label`. Library users get one from `ObservabilityManager.get_trace_writer`."""

    def __init__(self, path: Path, label: str, encode: Callable[[Any], str] = json.dumps):
        self._path = path
        self._label = label
        self._encode = encode
        self._items: Optional[queue.SimpleQueue] = queue.SimpleQueue()
        self._thread = threading.Thread(target=self._write, name=path.stem, daemon=True)
        self._thread.start()

    def record_trace(self, item: Any) -> None:
        """Queues one trace line."""
        self._put(self._encode, item)

    def _record_meta(self, line: Dict[str, Any]) -> None:
        """Queues a `$`-keyed meta line, which `ObservabilityManager` writes whatever `encode` is."""
        self._put(json.dumps, line)

    def _put(self, encode: Callable[[Any], str], item: Any) -> None:
        items = self._items
        if items is not None:
            items.put((encode, item))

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
            while (queued := items.get()) is not None:
                encode, item = queued
                try:
                    out.write(encode(item) + "\n")
                    out.flush()
                except (OSError, ValueError, TypeError) as exc:
                    print(f"{self._label} write failed path={self._path} error={exc}")
