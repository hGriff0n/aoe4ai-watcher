"""`Component`: what produced a trace file, as its header records it.

A component states its name and semantic version by hand; `fingerprint` hashes its code, so a code
change without a version bump still shows in the header, and the version lock test catches it.
"""
from __future__ import annotations

import functools
import hashlib
import importlib.util
import modulefinder
import re
import sys
import sysconfig
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Dict, List

ComponentConfig = Dict[str, Any]


@dataclass
class ComponentDetails:
    """A component as plain data, for callers without a `Component` class. `module` is the dotted
    name `fingerprint` starts from; `children` are sub-components, each with its own version.
    `implementation` tells apart the implementations of one component name: a `Component`'s class
    name, `module` when not given."""
    name: str
    version: str
    module: str
    config: ComponentConfig = field(default_factory=dict)
    children: List[ComponentDetails] = field(default_factory=list)
    implementation: str = ""

    def __post_init__(self) -> None:
        self.implementation = self.implementation or self.module


class Component:
    """Base for a class that writes traces. A component's interface sets `NAME` once; each
    implementation inherits it, sets its own `VERSION` (semver) and bumps that with every code
    change, which the version lock test enforces. The class name is its `implementation`."""
    NAME: str = ""
    VERSION: str = ""

    def config(self) -> ComponentConfig:
        """The settings that change what this component produces (seat, model, prompt, ...)."""
        return {}

    def children(self) -> List[ComponentDetails]:
        """Sub-components versioned on their own."""
        return []

    def details(self) -> ComponentDetails:
        return ComponentDetails(self.NAME, self.VERSION, type(self).__module__, self.config(), self.children(),
                                type(self).__name__)


###
# Fingerprint
###

# ponytail: third-party packages aren't fingerprinted, only stdlib/site-packages are skipped by path;
# add a uv.lock hash to the header if a dependency upgrade needs to show in traces.
_SKIPPED_ROOTS = [Path(p).resolve() for k, p in sysconfig.get_paths().items()
                  if k in ('stdlib', 'platstdlib', 'purelib', 'platlib')]


# A class's semver `VERSION` literal
_VERSION = re.compile(rb"""^([ \t]+VERSION\b[^=\n]*=[ \t]*)(["'])\d+\.\d+\.\d+\2""", re.MULTILINE)


def _skipped(path: str) -> bool:
    return any(Path(path).resolve().is_relative_to(root) for root in _SKIPPED_ROOTS)


class _LocalFinder(modulefinder.ModuleFinder):
    """Doesn't scan stdlib or site-packages modules: they aren't hashed, and scanning the stdlib's
    imports takes seconds."""

    def load_module(self, fqname, fp, pathname, file_info):
        if pathname and _skipped(pathname):
            module = self.add_module(fqname)
            module.__file__ = None
            return module
        return super().load_module(fqname, fp, pathname, file_info)


def source_file(module: str) -> str:
    """The file `module` is imported from."""
    loaded = sys.modules.get(module)
    return getattr(loaded, '__file__', None) or importlib.util.find_spec(module).origin


@functools.cache
def fingerprint(module: str) -> str:
    """sha256 of `module`'s source and of every module it imports, transitively, from outside the
    stdlib and site-packages: local helpers and a path-installed `aoe4ai` count. Line endings are
    normalized, so a CRLF checkout hashes the same. `VERSION` literals are left out: bumping one
    component mustn't change the fingerprint of another in its file, or of one that imports it."""
    finder = _LocalFinder()
    finder.run_script(source_file(module))
    files = {module if name == "__main__" else name: m.__file__
             for name, m in finder.modules.items() if m.__file__}
    digest = hashlib.sha256()
    for name in sorted(files):
        digest.update(name.encode() + b"\0")
        source = Path(files[name]).read_bytes().replace(b"\r\n", b"\n")
        digest.update(_VERSION.sub(rb"\1", source))
    return digest.hexdigest()
