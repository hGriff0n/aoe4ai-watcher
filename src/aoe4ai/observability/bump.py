"""Bumps one component's `VERSION` and its entry in the project's version lock:

    python -m aoe4ai.observability.bump <component name, class name or source file> <major|minor|patch>

Leave the level out to record a component new to the lock, or changed code under a `VERSION` that isn't
on main yet. `lock_errors` is the check a project's
version lock test runs. The rules are in docs/component-versions.md.
"""
import argparse
import ast
import importlib
import json
import re
import subprocess
import sys
from dataclasses import dataclass
from pathlib import Path
from typing import List, Optional

from aoe4ai.observability.component import Component
from aoe4ai.observability.fingerprint import fingerprint, source_file
from aoe4ai.observability.lock import find_project, load_lock, lock_path, save_lock

LEVELS = ["major", "minor", "patch"]
_COMMAND = "uv run python -m aoe4ai.observability.bump"
_MAIN = "refs/remotes/origin/main"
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

def _project_of(start: Path) -> Path:
    project = find_project(start)
    if project is None:
        raise BumpError(f"No pyproject.toml in or above {start}")
    return project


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


def _select(target: str, project: Path, components: List[_Source]) -> _Source:
    """The one component class `target` names, by source file, component name or class name."""
    path = Path(target).resolve() if target.endswith(".py") else None
    found = [c for c in components if c.path == path or target in (c.name, c.implementation)]
    if not found:
        raise BumpError(f"No component {target} in {project}")
    if len(found) > 1:
        listed = ", ".join(f"{c.implementation} (component {c.name}, {c.path})" for c in found)
        raise BumpError(f"Several components match {target}; give a class name: {listed}")
    return found[0]


###
# Fingerprint and lock
###

def _fingerprint(path: Path) -> str:
    """The fingerprint of `path` as it is on disk now."""
    fingerprint.cache_clear()
    return fingerprint(_import_name(path))


def _git(project: Path, *args: str) -> str:
    return subprocess.run(["git", "-C", str(project), *args], capture_output=True, encoding="utf-8", check=True).stdout


def _is_on_main(project: Path, component: _Source) -> bool:
    """Whether the project's lock on `origin/main`, as last fetched, has the component's `VERSION`."""
    file = lock_path(project).name
    try:
        # lists nothing for a missing file, where `git show` fails as it does without origin/main
        has_lock = _git(project, "ls-tree", "--name-only", _MAIN, "--", file)
        lock = json.loads(_git(project, "show", f"{_MAIN}:./{file}")) if has_lock else {}
    except (OSError, subprocess.CalledProcessError, ValueError) as exc:
        reason = (getattr(exc, 'stderr', None) or str(exc)).strip()
        raise BumpError(f"Can't tell whether {component.name} ({component.implementation}) {component.version_text()} "
                        f"is on main: reading {file} from origin/main in {project} failed: {reason}") from exc
    return component.version_text() in lock.get(component.name, {}).get(component.implementation, {})


def lock_errors(project: Path) -> List[str]:
    """One message per component class of `project` whose version and fingerprint aren't the locked
    ones, with the command that fixes it, and per locked class that no longer exists."""
    path = lock_path(project)
    lock = load_lock(path)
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
                          f"its code or VERSION changed. Run: {command} <{'|'.join(LEVELS)}> if {version} is on main, "
                          f"or without a level if it isn't: {command}")
    existing = {(c.name, c.implementation) for c in components}
    errors += [f"{name} ({implementation}) is in the version lock but not in the project: "
               f"remove its entry from {path}, or bump any component, which drops it"
               for name, implementations in lock.items()
               for implementation in implementations if (name, implementation) not in existing]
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


def bump(target: str, level: Optional[str] = None, dry_run: bool = False) -> List[str]:
    """Bumps component `target` by `level` in its source and lock. Without a level, records its code
    under its current version, for a component the lock doesn't have or a version that isn't on main.
    Lock entries of classes that no longer exist are dropped. Returns what it did, a line each."""
    project = _project_of(Path(target).resolve().parent if target.endswith(".py") else Path.cwd())
    components = _components(project)
    component = _select(target, project, components)
    lock = load_lock(lock_path(project))
    is_locked = component.implementation in lock.get(component.name, {})
    label = f"{component.name} ({component.implementation})"
    old = component.version_text()
    new = _next_version(old, level) if level else old
    locked = _fingerprint(component.path)  # before writing, so a component that can't be hashed changes nothing
    if level is None and is_locked:
        if lock[component.name][component.implementation] == {old: locked}:
            raise BumpError(f"{label} {old} matches the version lock already: to bump it, give a level, {', '.join(LEVELS)}")
        if _is_on_main(project, component):
            raise BumpError(f"{label} {old} is on main: give a level, {', '.join(LEVELS)}")
    if level and not dry_run:
        _write_version(component, new)
        locked = _fingerprint(component.path)  # differs only for a `VERSION` that `fingerprint` doesn't leave out
    done = [f"{'(*)' if is_locked else '(+)'} {label} {f'{old} -> {new}' if level else new}"]

    lock.setdefault(component.name, {})[component.implementation] = {new: locked}
    existing = {(c.name, c.implementation) for c in components}
    for name, implementations in list(lock.items()):
        for implementation in list(implementations):
            if (name, implementation) not in existing:
                del implementations[implementation]
                done.append(f"(-) {name} ({implementation}) no longer exists")
        if not implementations:
            del lock[name]
    if not dry_run:
        save_lock(lock, lock_path(project))
    return done


def main() -> None:
    parser = argparse.ArgumentParser(prog="python -m aoe4ai.observability.bump",
                                     description="Bump a component's VERSION and its version lock entry.")
    parser.add_argument("component", help="component or class name, looked up in the current project, or its .py file")
    parser.add_argument("level", nargs="?", choices=LEVELS,
                        help="leave out to record a component new to the lock, or a VERSION that isn't on main yet")
    parser.add_argument("--dry-run", action="store_true", help="print the change without writing it")
    args = parser.parse_args()
    try:
        done = bump(args.component, args.level, args.dry_run)
    except BumpError as exc:
        sys.exit(f"[Bump] {exc}")
    print("\n".join(done))


if __name__ == "__main__":
    main()
