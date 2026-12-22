"""`Component`: what produced a trace file, as its header records it.

A component states its name and semantic version by hand. The header adds the fingerprint its
project's version lock has for that version (`lock.py`).
"""
from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Dict, List

ComponentConfig = Dict[str, Any]


@dataclass
class ComponentDetails:
    """A component as plain data, for callers without a `Component` class. `module` is the dotted
    name of the module that defines it; `children` are sub-components, each with its own version.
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
    implementation inherits it and sets its own `VERSION` (semver), bumped once per branch that
    changes its code. The version lock test fails while the lock entry doesn't match the code. The
    class name is its `implementation`."""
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
