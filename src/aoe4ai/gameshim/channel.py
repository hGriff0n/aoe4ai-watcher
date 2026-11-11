"""State channel: delivers the recorder's lobby, initial state and ticks to the Agent in order.

`StateChannel` is the interface. `file_channel.FileStateChannel` reads the recorder's files; a
shared-memory or API channel can replace it behind the same interface.
"""
from __future__ import annotations

from abc import ABC, abstractmethod
from dataclasses import dataclass
from typing import Any, Callable, Dict, Union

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
