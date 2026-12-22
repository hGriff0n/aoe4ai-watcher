"""The version lock: a project's `component_versions.json`, next to its `pyproject.toml`, with the
fingerprint of each component implementation's code at its last version bump.

`bump.py` writes it before merge; trace headers read it, so a run on code edited since the last bump
carries that bump's fingerprint.
"""
import functools
import json
import sys
from pathlib import Path
from typing import Dict, Optional

Lock = Dict[str, Dict[str, Dict[str, str]]]  # {name: {implementation: {version: fingerprint}}}


def find_project(start: Path) -> Optional[Path]:
    """The nearest folder with a `pyproject.toml`, from `start` up."""
    return next((folder for folder in [start, *start.parents] if (folder / "pyproject.toml").exists()), None)


def lock_path(project: Path) -> Path:
    return project / "component_versions.json"


def load_lock(path: Path) -> Lock:
    return json.loads(path.read_text(encoding="utf-8")) if path.exists() else {}


def save_lock(lock: Lock, path: Path) -> None:
    """Inverse of `load_lock`."""
    newline = "\r\n" if path.exists() and b"\r\n" in path.read_bytes() else "\n"
    path.write_text(json.dumps(lock, indent=4) + "\n", encoding="utf-8", newline=newline)


_load_once = functools.cache(load_lock)


@functools.cache
def locked_fingerprint(name: str, implementation: str, version: str, module: str) -> Optional[str]:
    """The fingerprint the lock of `module`'s project has for this version, or None, logged once."""
    try:
        project = find_project(Path(sys.modules[module].__file__).resolve().parent)
        return _load_once(lock_path(project))[name][implementation][version]
    except Exception as exc:  # whatever is wrong with the lock, the agent plays on
        print(f"[ObservabilityManager] No locked fingerprint component={name} implementation={implementation} "
              f"version={version} module={module} error={exc!r}")
        return None
