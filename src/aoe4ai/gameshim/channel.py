"""State channel: delivers the recorder's lobby and ticks to the Agent in order.

`StateChannel` is the interface. `file_channel.FileStateChannel` reads the recorder's files; a
shared-memory or API channel can replace it behind the same interface.
"""
from __future__ import annotations

from abc import ABC, abstractmethod
from dataclasses import dataclass
from typing import Any, Callable, Dict, Optional

RecordData = Dict[str, Any]


@dataclass
class Record:
    """A lobby or a tick, as the recorder wrote it. A lobby has no `tick`, so its number is None.
    `fast_forwarding` marks one already written when the channel started: a game the Agent joined
    late, whose Records are history to catch up on, not moments to decide in. It travels the same
    path as any other Record; only the Agent's decision step looks at it."""
    data: RecordData
    late: bool = False
    fast_forwarding: bool = False

    @property
    def number(self) -> Optional[int]:
        return self.data.get('tick')


Sink = Callable[[Record], None]


class StateChannel(ABC):
    """Delivers the lobby first, then each tick once, as it arrives. A tick whose number is below
    one already delivered carries `late=True`."""

    @abstractmethod
    def start(self, sink: Sink, caught_up: Optional[Callable[[], None]] = None) -> None:
        """Begins delivering Records to sink, from any thread. `caught_up` is called once, after
        the Records already written at the start (the `fast_forwarding` ones) are delivered."""
        pass

    @abstractmethod
    def stop(self) -> None:
        """Stops delivery; no sink call starts after this returns."""
        pass
