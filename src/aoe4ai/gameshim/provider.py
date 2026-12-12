"""`TickProvider`: delivers the game's lobby and ticks to an agent, in order.

`TickProvider` is the interface. `tick_file_reader.TickFileReader` reads the recorder mod's files;
a shared-memory or API provider can replace it behind the same interface.
"""
from __future__ import annotations

import threading
from abc import ABC, abstractmethod
from dataclasses import dataclass
from typing import Any, Callable, Dict, List, Optional

SnapshotData = Dict[str, Any]


@dataclass
class TickSnapshot:
    """A lobby or a tick, as `schemas/tick.schema.json` describes it. A lobby has no `tick`, so its
    number is None.

    `late` marks a tick whose number is below one already delivered. `fast_forwarding` marks one
    already written when the provider started, by a game that ran before its agent was up: history
    to catch up on, not a moment to decide in."""
    data: SnapshotData
    late: bool = False
    fast_forwarding: bool = False

    @property
    def tick(self) -> Optional[int]:
        return self.data.get('tick')


TickCallback = Callable[[TickSnapshot], None]


class TickProvider(ABC):
    """Delivers the lobby first, then each tick once, as it arrives, to every `on_new_tick`
    callback in the order they were registered. Callbacks run on the provider's own thread.

    An `observer` callback only watches the stream, as the client's silence timer does: it runs
    even where the agent's own callbacks are held back (a `Gameshim` in `AgentMode.SHIM_ONLY`)."""

    def __init__(self):
        self._on_tick: List[TickCallback] = []
        self._on_caught_up: List[Callable[[], None]] = []
        self._lock = threading.Lock()

    def on_new_tick(self, callback: TickCallback, observer: bool = False) -> None:
        with self._lock:
            self._on_tick.append(callback)

    def on_caught_up(self, callback: Callable[[], None]) -> None:
        """Registers a callback called once, after every snapshot already written when the
        provider started (the `fast_forwarding` ones) is delivered."""
        with self._lock:
            self._on_caught_up.append(callback)

    @abstractmethod
    def start(self) -> None:
        """Begins delivering snapshots."""
        pass

    @abstractmethod
    def stop(self) -> None:
        """Stops delivery; no callback starts after this returns."""
        pass

    def _deliver(self, snapshot: TickSnapshot) -> None:
        with self._lock:
            callbacks = list(self._on_tick)
        for callback in callbacks:
            callback(snapshot)

    def _caught_up(self) -> None:
        with self._lock:
            callbacks = list(self._on_caught_up)
        for callback in callbacks:
            callback()
