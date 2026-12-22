"""Bumps one component's `VERSION` and its entry in the project's version lock:

    python -m aoe4ai.observability.bump <component name, class name or source file> <major|minor|patch>

A project is the folder of the nearest `pyproject.toml`; its lock is `tests/component_versions.json`,
`{name: {implementation: {version: fingerprint}}}`, an implementation being a class name. An
implementation is a top-level `Component` subclass with a `NAME`, usually inherited from its
component's interface, and a `VERSION`, a string literal of its own. A class with a `NAME` and no
`VERSION` is an interface. `NAME`s come from importing the project's modules, so every file that
defines a subclass of anything is run, without its `if __name__ == "__main__":` part.
`lock_errors` is the check a project's version lock test runs.
"""
import argparse
import ast
import importlib
import json
import re
import sys
from dataclasses import dataclass
from pathlib import Path
from typing import Dict, List, Optional

from aoe4ai.observability.component import Component, fingerprint, source_file

Lock = Dict[str, Dict[str, Dict[str, str]]]  # {name: {implementation: {version: fingerprint}}}

LEVELS = ["major", "minor", "patch"]
_COMMAND = "uv run python -m aoe4ai.observability.bump"
_SKIPPED_DIRS = {"tests", "venv", "node_modules", "__pycache__"}


class BumpError(Exception):
    """A component that can't be bumped or recorded; nothing was written."""


@dataclass
class _Source:
    """A component class as its source file states it."""
    name: str
    implementation: str  # the class name
    path: Path
    version: Optional[ast.Constant]  # None without a string literal `VERSION` in its own body

    def version_text(self) -> str:
        if self.version is None:
            raise BumpError(f"{self.name} ({self.implementation}) needs a VERSION string literal in its own class body "
                            f"path={self.path}")
        return self.version.value


###
# Finding components
###

def _find_project(start: Path) -> Path:
    for folder in [start, *start.parents]:
        if (folder / "pyproject.toml").exists():
            return folder
    raise BumpError(f"No pyproject.toml in or above {start}")


def _literal(cls: ast.ClassDef, attribute: str) -> Optional[ast.Constant]:
    """The string literal `cls`'s body assigns to `attribute`."""
    for node in cls.body:
        targets = node.targets if isinstance(node, ast.Assign) else [getattr(node, 'target', None)]
        value = getattr(node, 'value', None)
        if (any(isinstance(t, ast.Name) and t.id == attribute for t in targets)
                and isinstance(value, ast.Constant)
                and isinstance(value.value, str)):
            return value
    return None


def _import_name(path: Path) -> str:
    """The module name `path` is imported by, made importable."""
    root = path.parent
    while (root / "__init__.py").exists():
        root = root.parent
    if str(root) not in sys.path:
        sys.path.insert(0, str(root))
    module = ".".join(path.relative_to(root).with_suffix("").parts)
    importlib.invalidate_caches()
    imported = source_file(module)
    if Path(imported).resolve() != path.resolve():
        raise BumpError(f"{module} is imported from {imported}, not {path}: run this in that file's own project")
    return module


def _components_in(path: Path) -> List[_Source]:
    """The implementations `path` defines. One that only inherits a `VERSION` is among them, without one."""
    classes = [node for node in ast.parse(path.read_bytes()).body if isinstance(node, ast.ClassDef) and node.bases]
    if not classes:
        return []
    try:
        module = importlib.import_module(_import_name(path))
    except (Exception, SystemExit) as exc:
        raise BumpError(f"Can't look for components in {path}: importing it failed: {exc!r}") from exc
    found = []
    for node in classes:
        cls = getattr(module, node.name, None)
        if isinstance(cls, type) and issubclass(cls, Component) and cls.NAME and cls.VERSION:
            found.append(_Source(cls.NAME, node.name, path, _literal(node, "VERSION")))
    return found


def _components(project: Path) -> List[_Source]:
    """Every component of `project`, without its tests' and those of projects nested in it."""
    found = []
    for folder, dirs, files in project.walk():
        dirs[:] = [d for d in dirs
                   if d not in _SKIPPED_DIRS
                   and not d.startswith(".")
                   and not (folder / d / "pyproject.toml").exists()]
        for file in files:
            if file.endswith(".py") and file != "__main__.py":  # importing one may run it
                found += _components_in(folder / file)
    return found


def _select(target: str) -> _Source:
    """The one component class `target` names, by source file, component name or class name."""
    if target.endswith(".py"):
        path = Path(target).resolve()
        if not path.is_file():
            raise BumpError(f"No file {path}")
        found = _components_in(path)
        where = str(path)
    else:
        project = _find_project(Path.cwd())
        found = [c for c in _components(project) if target in (c.name, c.implementation)]
        where = f"{project} for name={target}"
    if not found:
        raise BumpError(f"No component in {where}")
    if len(found) > 1:
        listed = ", ".join(f"{c.implementation} (component {c.name}, {c.path})" for c in found)
        raise BumpError(f"Several components in {where}; give a class name: {listed}")
    return found[0]


###
# Fingerprint and lock
###

def _fingerprint(path: Path) -> str:
    """The fingerprint of `path` as it is on disk now."""
    fingerprint.cache_clear()
    return fingerprint(_import_name(path))


def _lock_path(project: Path) -> Path:
    return project / "tests" / "component_versions.json"


def _load_lock(path: Path) -> Lock:
    return json.loads(path.read_text(encoding="utf-8")) if path.exists() else {}


def _save_lock(lock: Lock, path: Path) -> None:
    """Inverse of `_load_lock`, one line per component."""
    newline = "\r\n" if path.exists() and b"\r\n" in path.read_bytes() else "\n"
    entries = ",\n".join(f"  {json.dumps(name)}: {json.dumps(entry)}" for name, entry in lock.items())
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(f"{{\n{entries}\n}}\n", encoding="utf-8", newline=newline)


def lock_errors(project: Path) -> List[str]:
    """One message per component class of `project` whose version and fingerprint aren't the locked
    ones, with the command that fixes it."""
    lock = _load_lock(_lock_path(project))
    components = _components(project)
    names = [c.name for c in components]
    errors = []
    for component in components:
        try:
            version = component.version_text()
        except BumpError as exc:
            errors.append(str(exc))
            continue
        locked = lock.get(component.name, {}).get(component.implementation)
        if locked == {version: _fingerprint(component.path)}:
            continue
        label = f"{component.name} ({component.implementation})"
        command = f"{_COMMAND} {component.name if names.count(component.name) == 1 else component.implementation}"
        if locked is None:
            errors.append(f"{label} isn't in the version lock. Run: {command}")
        else:
            errors.append(f"{label} {version} doesn't match the version lock ({', '.join(locked)}): "
                          f"its code or VERSION changed. Run: {command} <{'|'.join(LEVELS)}>")
    return errors


###
# Bumping
###

def _next_version(version: str, level: str) -> str:
    if not re.fullmatch(r"\d+\.\d+\.\d+", version):
        raise BumpError(f"VERSION {version!r} isn't <major>.<minor>.<patch>")
    parts = [int(part) for part in version.split(".")]
    at = LEVELS.index(level)
    return ".".join(map(str, parts[:at] + [parts[at] + 1] + [0] * (2 - at)))


def _write_version(component: _Source, version: str) -> None:
    """Replaces the `VERSION` literal's text; every other byte of the file stays."""
    node = component.version
    lines = component.path.read_bytes().splitlines(keepends=True)
    line = lines[node.lineno - 1]
    literal = line[node.col_offset:node.end_col_offset].replace(node.value.encode(), version.encode())
    lines[node.lineno - 1] = line[:node.col_offset] + literal + line[node.end_col_offset:]
    component.path.write_bytes(b"".join(lines))


def bump(target: str, level: Optional[str] = None, dry_run: bool = False) -> str:
    """Bumps component `target` by `level` in its source and lock, or records a component the lock
    doesn't have at its current version without one. Returns what it did."""
    component = _select(target)
    lock_path = _lock_path(_find_project(component.path.parent))
    lock = _load_lock(lock_path)
    implementations = lock.setdefault(component.name, {})
    is_locked = component.implementation in implementations
    label = f"{component.name} ({component.implementation})"
    old = component.version_text()
    if level is None and is_locked:
        raise BumpError(f"{label} is in the version lock already: give a level, {', '.join(LEVELS)}")
    new = _next_version(old, level) if level else old
    locked = _fingerprint(component.path)  # before writing, so a component that can't be hashed changes nothing
    if not dry_run:
        if level:
            _write_version(component, new)
            locked = _fingerprint(component.path)  # differs only for a `VERSION` that `fingerprint` doesn't leave out
        implementations[component.implementation] = {new: locked}
        _save_lock(lock, lock_path)
    return f"{'(*)' if is_locked else '(+)'} {label} {f'{old} -> {new}' if level else new}"


def main() -> None:
    parser = argparse.ArgumentParser(prog="python -m aoe4ai.observability.bump",
                                     description="Bump a component's VERSION and its version lock entry.")
    parser.add_argument("component", help="component or class name, looked up in the current project, or its .py file")
    parser.add_argument("level", nargs="?", choices=LEVELS, help="leave out to record a component new to the lock")
    parser.add_argument("--dry-run", action="store_true", help="print the change without writing it")
    args = parser.parse_args()
    try:
        done = bump(args.component, args.level, args.dry_run)
    except BumpError as exc:
        sys.exit(f"[Bump] {exc}")
    print(done)


if __name__ == "__main__":
    main()
