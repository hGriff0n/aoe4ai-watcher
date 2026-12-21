"""Version lock: a library Component's code can't change without a `VERSION` bump."""
import json
from pathlib import Path
from typing import Dict, List

import aoe4ai.gameshim.shim as _  # registers FileBasedGameShim as a Component subclass
from aoe4ai.observability.component import Component, fingerprint

LOCK = Path(__file__).with_name("component_versions.json")


def _components(base: type = Component) -> List[type]:
    """The library's components: named subclasses defined in `aoe4ai`."""
    found = []
    for sub in base.__subclasses__():
        found += [sub] if sub.NAME and sub.__module__.startswith("aoe4ai.") else []
        found += _components(sub)
    return found


def lock_errors(components: List[type], lock: Dict[str, dict]) -> List[str]:
    """One message per component whose (version, fingerprint) isn't the locked one."""
    errors = []
    for component in components:
        entry = {'version': component.VERSION, 'fingerprint': fingerprint(component.__module__)}
        locked = lock.get(component.NAME)
        if locked == entry:
            continue
        if locked is not None and locked['version'] == component.VERSION:
            errors.append(f"{component.NAME}'s code changed without a version bump: bump {component.__name__}.VERSION "
                          f"past {component.VERSION}; this test then prints the entry to paste")
            continue
        errors.append(f"Paste into {LOCK.name}: {json.dumps({component.NAME: entry})}")
    return errors


def test_every_library_component_matches_the_lock() -> None:
    lock = json.loads(LOCK.read_text(encoding="utf-8"))
    errors = lock_errors(_components(), lock)
    assert not errors, "\n".join(errors)


class _Probe(Component):
    NAME = "probe"
    VERSION = "1.0.0"


def test_a_code_change_without_a_bump_fails() -> None:
    errors = lock_errors([_Probe], {'probe': {'version': "1.0.0", 'fingerprint': "old"}})
    assert errors == ["probe's code changed without a version bump: bump _Probe.VERSION past 1.0.0; "
                      "this test then prints the entry to paste"]
