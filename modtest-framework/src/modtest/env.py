"""The Lua 5.3 host a mod runs in.

Builds a lupa runtime, trims its stdlib to what the game exposes, installs every global the
game's environment dump lists per its kind, and provides `import` and `loadfile`.
"""

from __future__ import annotations

from pathlib import Path
from typing import Any, Callable, Dict, List, Mapping, Optional

import lupa.lua53 as lua53

from modtest import dump
from modtest.handles import Handles


class NotFaked(Exception):
    """A mod called a SCAR function the runner has no fake for yet."""

    def __init__(self, name: str) -> None:
        super().__init__(f"NotFaked: no fake for SCAR function {name}")
        self.name = name


class ImportNotFound(Exception):
    """`import` got a path that is neither a mod file nor a game script."""


class Enum:
    """An opaque enum userdata, equal only to itself; `tostring` gives the dumped text."""

    def __init__(self, name: str, text: str) -> None:
        self.name = name
        self.text = text

    def __str__(self) -> str:
        return self.text

    def __repr__(self) -> str:
        return f"Enum({self.name}: {self.text})"


# Names lupa defines that the game's environment doesn't have (mod_comms.md).
_TRIMMED = ("io", "os", "debug", "package", "require", "dofile", "python", "bit32",
            "loadstring", "setfenv", "getfenv")


class Env:
    """A Lua 5.3 runtime set up like the game's wincondition environment.

    Args:
        mod_root: the mod's `assets/scar/` directory, where `import` finds mod files.
        prefixes: absolute path prefixes (as the mod's `loadfile` calls spell them) mapped
            to the directory they stand for on this machine.
        data: the environment data (`dump.load_environment_data()`), for tests that
            want to install something else.
    """

    def __init__(
        self,
        mod_root: Optional[Path] = None,
        prefixes: Optional[Mapping[str, Path]] = None,
        data: Optional[Dict[str, Any]] = None,
    ) -> None:
        self.mod_root = Path(mod_root) if mod_root else None
        self.prefixes = {dump.normalize_script_path(k): Path(v) for k, v in (prefixes or {}).items()}
        self.lua = lua53.LuaRuntime(
            unpack_returned_tuples=True,
            register_eval=False,
            register_builtins=False,
        )
        self.globals = self.lua.globals()
        # Lua's own `load` is kept aside so files get a chunk name; lupa's execute() has none.
        self._load: Callable[..., Any] = self.globals.load
        self.handles = Handles(self.lua)
        self.imported: List[str] = []  # normalized mod-local paths run by `import`
        self.game_imports: List[str] = []  # game script paths `import` was asked for
        self._game_scripts = dump.load_game_scripts()
        self.data = data if data is not None else dump.load_environment_data()
        self.enums: Dict[str, Enum] = {}
        self._install_dump()
        self._trim_stdlib()
        self.install("import", self._import)
        self.install("loadfile", self._loadfile)

    ###
    # Running code
    ###

    def run_string(self, code: str, chunk_name: str) -> Any:
        """Compiles and runs `code` as chunk `chunk_name`; raises LuaError on failure."""
        return self.compile(code, chunk_name)()

    def run_file(self, path: Path, chunk_name: Optional[str] = None) -> Any:
        """Runs the file at `path`; the chunk name defaults to the path as given."""
        return self.run_string(path.read_text(encoding="utf-8"), chunk_name or str(path))

    def compile(self, code: str, chunk_name: str) -> Any:
        """Compiles `code` into a Lua function named `chunk_name`."""
        chunk, err = _pair(self._load(code, "@" + chunk_name, "t"))
        if chunk is None:
            raise lua53.LuaError(err)
        return chunk

    def install(self, name: str, fn: Callable[..., Any]) -> None:
        """Sets global `name` to the Python callable `fn` (a fake over the World)."""
        self.globals[name] = fn

    ###
    # Globals from the dump
    ###

    def _install_dump(self) -> None:
        g = self.globals
        for name in self.data['functions']:
            # Lua base functions (pairs, setmetatable, print, ...) are in the dump too;
            # lupa's own stay.
            if g[name] is None:
                g[name] = _not_faked(name)
        for name, text in self.data['enums'].items():
            self.enums[name] = Enum(name, text)
            g[name] = self.enums[name]
        for name, value in self.data['constants'].items():
            g[name] = value
        for name, shape in self.data['tables'].items():
            g[name] = self._table(name, shape)

    def _table(self, path: str, shape: Dict[str, Any]) -> Any:
        t = self.lua.table()
        for key, value in shape.items():
            t[_lua_key(key)] = self._value(f"{path}.{key}", value)
        return t

    def _value(self, path: str, shape: Any) -> Any:
        if not isinstance(shape, dict):
            return shape
        if '$fn' in shape:
            return _not_faked(path)
        if '$ud' in shape:
            return Enum(path, shape['$ud'])
        if '$pbg' in shape:
            pbgid, pbg_type = shape['$pbg']
            return self.handles.blueprint(pbgid, pbg_type)
        if '$loc' in shape:
            return self.handles.locstring(shape['$loc'])
        return self._table(path, shape)

    def _trim_stdlib(self) -> None:
        for name in _TRIMMED:
            self.globals[name] = None

    ###
    # import and loadfile
    ###

    def _import(self, path: str) -> None:
        if not isinstance(path, str):
            raise TypeError(f"import: expected a path string, got {path!r}")
        normalized = dump.normalize_script_path(path)
        found = self._find_mod_file(normalized)
        if found is not None:
            if normalized in self.imported:
                return
            self.imported.append(normalized)
            self.run_file(found, found.relative_to(self.mod_root).as_posix())
            return
        if normalized in self._game_scripts:
            self.game_imports.append(normalized)
            return
        raise ImportNotFound(f"import: no mod file or game script named {path!r}")

    def _loadfile(self, path: Any) -> Any:
        if not isinstance(path, str):
            return None, f"cannot open {path!r}"
        found = self._map_prefix(path)
        if found is None:
            raw = Path(path)
            found = raw if raw.is_file() else None
        if found is None:
            return None, f"cannot open {path}"
        chunk_name = found.relative_to(self.mod_root).as_posix() if self._under_root(found) else str(found)
        try:
            return self.compile(found.read_text(encoding="utf-8"), chunk_name)
        except lua53.LuaError as exc:
            return None, str(exc)

    def _map_prefix(self, path: str) -> Optional[Path]:
        normalized = dump.normalize_script_path(path)
        for prefix, root in self.prefixes.items():
            if normalized.startswith(prefix):
                return _find_case_insensitive(root, normalized[len(prefix):])
        return None

    def _find_mod_file(self, normalized: str) -> Optional[Path]:
        if self.mod_root is None:
            return None
        return _find_case_insensitive(self.mod_root, normalized)

    def _under_root(self, path: Path) -> bool:
        return self.mod_root is not None and self.mod_root in path.parents


###
# Helpers
###


def _not_faked(name: str) -> Callable[..., Any]:
    def stub(*_args: Any) -> Any:
        raise NotFaked(name)

    return stub


def _lua_key(key: str) -> Any:
    """Dump keys are JSON strings; integer-looking ones were Lua integers."""
    if key.lstrip("-").isdigit():
        return int(key)
    return key


def _pair(result: Any) -> tuple:
    """Normalizes a Lua multi-return into (first, second)."""
    if isinstance(result, tuple):
        return (result + (None, None))[:2]
    return result, None


def _find_case_insensitive(root: Path, relative: str) -> Optional[Path]:
    """Resolves `relative` (lower case, '/'-separated) under `root` as Windows would."""
    current = root
    for part in relative.strip("/").split("/"):
        if not current.is_dir():
            return None
        matches = [p for p in current.iterdir() if p.name.lower() == part]
        if not matches:
            return None
        current = matches[0]
    return current if current.is_file() else None
