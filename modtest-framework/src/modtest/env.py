"""The Lua 5.3 host a mod runs in.

Builds a lupa runtime and loads SCAR files into its global environment with chunk names
that make Lua errors point at the right file and line.
"""

from __future__ import annotations

from pathlib import Path
from typing import Any, Callable

import lupa.lua53 as lua53


class Env:
    """A Lua 5.3 runtime that runs `.scar` files in one shared global environment."""

    def __init__(self) -> None:
        # register_eval/register_builtins off: the game has no `python` global either way,
        # and a mod must not see one.
        self.lua = lua53.LuaRuntime(
            unpack_returned_tuples=True,
            register_eval=False,
            register_builtins=False,
        )
        self.globals = self.lua.globals()
        # Lua's own `load` is kept aside so files get a chunk name; lupa's execute() has none.
        self._load: Callable[..., Any] = self.globals.load
        self.globals.python = None

    def run_string(self, code: str, chunk_name: str) -> Any:
        """Compiles and runs `code` as chunk `chunk_name`; raises LuaError on failure."""
        chunk, err = _pair(self._load(code, "@" + chunk_name, "t"))
        if chunk is None:
            raise lua53.LuaError(err)
        return chunk()

    def run_file(self, path: Path, chunk_name: str | None = None) -> Any:
        """Runs the file at `path`; the chunk name defaults to the path as given."""
        return self.run_string(path.read_text(encoding="utf-8"), chunk_name or str(path))


def _pair(result: Any) -> tuple[Any, Any]:
    """Normalizes a Lua multi-return into (first, second)."""
    if isinstance(result, tuple):
        return (result + (None, None))[:2]
    return result, None
