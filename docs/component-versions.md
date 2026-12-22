# Component versions

How a component's `VERSION` and the fingerprint of its code are recorded, bumped and checked, in any repo that installs `aoe4ai`. Defining a component is in [interface.md](interface.md#defining-a-component), the trace header that carries both in [Trace files](interface.md#trace-files).

## Version lock

A project's version lock, `component_versions.json` next to its `pyproject.toml`, is `{name: {implementation: {version: fingerprint}}}`, an implementation being a class name, with only the current version of each. Commit it: trace headers read their fingerprints from it, and the [lock test](#lock-test) compares the code with it.

## Fingerprint

The sha256 of the component's module and of every module it imports, transitively, from outside the stdlib and site-packages, with line endings normalized and `VERSION = "x.y.z"` literals in class bodies left out.

- **What changes it.** A change to the component's own code or to a local helper. A version bump alone or a third-party package upgrade doesn't. An editable `aoe4ai` install counts as local code, so a library change makes the components of an agent repo that import the changed code stale.
- **In the header.** The fingerprint is looked up by name, implementation and version in the lock of the project that defines the component, the nearest `pyproject.toml` above its module's file; each child is looked up in its own project. It is the one recorded at the last bump, not a hash of the running code: a run on code edited since then carries the previous fingerprint, which only the lock test catches. Each lock is read once per process.
- **`null` in the header.** The version was never recorded, the lock or the project is missing, or the component has no class. `[ObservabilityManager] No locked fingerprint` is logged once per component version, and the agent plays on. `aoe4ai`'s own components get `null` too unless it is an editable install: a wheel doesn't carry the lock.

## Bump a component

```
uv run python -m aoe4ai.observability.bump <component name | class name | source .py file> [major|minor|patch] [--dry-run]
```

This sets `VERSION` in the source and the component's lock entry together. Run it after the code change is done: any later edit needs another bump. Leave the level out to record a component the lock doesn't have at its current version. Either way, lock entries of implementations that no longer exist are dropped, each printed as a `(-)` line.

- **Level.** `major` when existing readers of the component's traces break; `minor` when its behaviour or trace output changes compatibly; `patch` when neither changes, such as a refactor or a helper change with no effect.
- **Several matches.** A name with several implementations, or a file with several components, is an error listing the classes and their files: give the class name instead. Two implementations of one name need different class names even in different files, or they share a lock entry.
- **Shared code.** A change to a helper makes every component that imports it, directly or not, stale, and each needs its own bump. Bumping a component never makes another stale.
- **Project.** The folder of the nearest `pyproject.toml` above the file, or above the current directory for a component or class name. The lock is in that folder.

## What the bump script finds

This holds for every bump, also one given a source file, and for the lock test.

- **What it finds.** An implementation is a `Component` subclass at a module's top level with a `NAME` and a `VERSION`. `NAME` is usually inherited from the component's interface and can come from any base, in another module or an installed library such as `aoe4ai`. `VERSION` must be a string literal in the class's own body, where the script rewrites it: an implementation that only inherits one from another implementation, or computes it, is reported as needing its own.
- **What it imports.** Every project file that defines a top-level class with a base, so the project's dependencies must be installed and an entry script needs the `if __name__ == "__main__":` guard. A file whose import fails raises a `BumpError` naming it, from `lock_errors` too. Skipped are `__main__.py`, `tests/`, `venv/`, `node_modules/`, folders starting with `.` and nested projects.
- **What it misses.** These pass without an error, unless the lock still has an entry for the class: a class with a `NAME` and no `VERSION` in it or its bases, which counts as an interface even if it's an implementation that forgot its `VERSION`; a class with a `VERSION` and no `NAME`; a class that isn't at a module's top level; a component that exists only as a `ComponentDetails`.

## Lock test

`lock_errors(project)` returns one message per implementation that doesn't match the lock and per lock entry whose implementation no longer exists, each with the fix. A repo's own test asserts there are none, so it fails when a component's code changes without a `VERSION` bump:

```python
from pathlib import Path

from aoe4ai.observability.bump import lock_errors


def test_every_component_matches_the_lock() -> None:
    errors = lock_errors(Path(__file__).parents[1])  # the folder holding pyproject.toml
    assert not errors, "\n".join(errors)
```
