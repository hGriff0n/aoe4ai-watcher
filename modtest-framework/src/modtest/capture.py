"""What the mod emitted: files written through `Misc_WriteFile`, `print` lines, and every
call to a command-like function with its arguments."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Dict, List, Tuple

SCRATCH_ALIAS = "scratch:"


@dataclass
class CommandCall:
    name: str
    args: Tuple[Any, ...]
    game_time: float


@dataclass
class Capture:
    scratch: Dict[str, str] = field(default_factory=dict)  # path after "scratch:" -> last text written
    prints: List[str] = field(default_factory=list)
    commands: List[CommandCall] = field(default_factory=list)

    def scratch_key(self, path: str) -> str | None:
        """The scratch key of a `Misc_WriteFile` path, or None if the path isn't under scratch:."""
        if path[: len(SCRATCH_ALIAS)].lower() != SCRATCH_ALIAS:
            return None
        return path[len(SCRATCH_ALIAS):]

    def commands_named(self, name: str) -> List[CommandCall]:
        return [c for c in self.commands if c.name == name]
