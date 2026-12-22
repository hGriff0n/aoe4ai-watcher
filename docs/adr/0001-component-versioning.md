# 0001: Component versioning in trace files

## Context

Improving or fixing a component from its traces needs the exact version and settings that produced them. A trace file held only data lines, with nothing about the code that wrote it.

## Decision

The formats and the API are in [interface.md](../interface.md#trace-files).

- **Hand-written semver plus an automatic source fingerprint.** The fingerprint covers the component's module and every local module it imports, transitively, and a test fails until a changed component is bumped. Semver alone drifts silently from the code. A fingerprint alone doesn't say whether a change is breaking. Nothing can pick the level automatically, so a human or agent picks it: major when existing readers of the component's traces break, minor when its behaviour or trace output changes compatibly, patch when neither changes.
- **The header's fingerprint comes from the committed version lock**, `component_versions.json` next to the `pyproject.toml` of the project that defines the component, not from hashing at startup. Hashing scans every local module a component imports, about 0.2 s per component, while the game waits paused, and the lock already holds the result.
- **A component's interface names it, its implementations version themselves.** The interface, a base class subclassing `Component`, sets `NAME` once; each implementation inherits it and sets only its own `VERSION`. The class name is the `implementation`, so nobody writes it by hand and it can't disagree with the code.
- **The stamp is a header line in each trace file**, not a separate manifest per agent, so a trace file carries its own version wherever it is copied. Meta lines use keys starting with `$`, so a reader skips them all with one check.
- **Config is recorded too, changes during a game included.** A change is recorded through the manager by component name, so code that holds no writer can record it.
- **Sub-components nest in their parent's entry**, each with its own version, fingerprint and config.
- **A trace file belongs to one component name.** Implementation A must be replaceable by implementation B of the same component, so the name alone is the identity: another name can't write the file, and another implementation, version or set of sub-components under the same name is a swap, recorded by a new header.
- **The caller builds the `ObservabilityManager` and passes it in.** `FileBasedGameShim` keeps to the game's files, and the agent's own components trace through the same manager.

## Consequences

- A header applies only to the lines up to the next one, so a reader can't take line 1 for the whole file.
- The header's fingerprint is the one recorded at the last bump, so a run on code edited since then carries the previous fingerprint. The lock test catches the missing bump before merge.
- The lock is runtime data. Without an entry for the component's version the header's fingerprint is `null`, and the agent plays on.
- Nothing stops a replaced implementation from still writing under the new header. [ideas.md](../plans/ideas.md#watcher--library) has an ownership idea.
- A change to a shared helper forces a bump of every component that imports it, directly or not. An editable `aoe4ai` install counts as local code, so a library change does this to an agent repo's components too.
- The bump script and the lock test import the project's modules to resolve an inherited `NAME`, so they need its dependencies installed and entry scripts that are safe to import.
- An implementation that forgot its `VERSION` looks like an interface, so the lock test doesn't report it unless the lock already has an entry for it.
- `VERSION` literals stay out of the fingerprint, so a bump never forces another.
- Third-party packages aren't covered: a dependency upgrade changes no fingerprint. [ideas.md](../plans/ideas.md#watcher--library) has the upgrade path.
