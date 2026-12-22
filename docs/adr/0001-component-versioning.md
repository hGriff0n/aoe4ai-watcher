# 0001: Component versioning in trace files

## Context

Improving or fixing a component from its traces needs the exact version and settings that produced them. A trace file held only data lines, with nothing about the code that wrote it.

## Decision

The formats and the API are in [interface.md](../interface.md#trace-files), the versioning rules in [component-versions.md](../component-versions.md).

- **Hand-written semver plus an automatic source fingerprint.** Semver alone drifts silently from the code. A fingerprint alone doesn't say whether a change is breaking. Nothing can pick the level automatically, so a human or agent picks it, and a test fails until a changed component's lock entry matches its code.
- **One bump per branch.** A component's version goes up at most once between main and a merge; later edits on the branch [re-record its fingerprint](../component-versions.md#bump-a-component). Main only ever sees merged versions, so a bump for every edit would burn versions and levels no reader of main sees.
- **The header's fingerprint comes from the committed [version lock](../component-versions.md#version-lock)**, not from hashing at startup. Hashing scans every local module a component imports while the game waits paused, and the lock already holds the result.
- **`VERSION` literals stay out of the fingerprint**, so a bump never forces another.
- **A component's interface names it, its implementations version themselves.** The class name is the `implementation`, so nobody writes it by hand and it can't disagree with the code.
- **The stamp is a header line in each trace file**, not a separate manifest per agent, so a trace file carries its own version wherever it is copied. Meta lines use keys starting with `$`, so a reader skips them all with one check.
- **Config is recorded too, changes during a game included.** A change is recorded through the manager by component name, so code that holds no writer can record it.
- **Sub-components nest in their parent's entry**, each with its own version, fingerprint and config.
- **A trace file belongs to one component name.** Implementation A must be replaceable by implementation B of the same component, so the name alone is the identity, and anything else that differs under it is a [swap](../interface.md#swapping-an-implementation).
- **The caller builds the `ObservabilityManager` and passes it in.** `FileBasedGameShim` keeps to the game's files, and the agent's own components trace through the same manager.

## Consequences

- A header applies only to the lines up to the next one, so a reader can't take line 1 for the whole file.
- Traces from two builds on one branch share a version; only the fingerprint tells them apart.
- A run on code edited since its fingerprint was last recorded carries the previous one. The lock test catches the stale entry before merge.
- The lock is runtime data: without it the agent plays on, and nothing ties its traces to the exact code.
- Nothing stops a replaced implementation from still writing under the new header. [ideas.md](../plans/ideas.md#watcher--library) has an ownership idea.
- A change to a shared helper forces a bump or a re-record of every component that imports it, and a library change does this to the components of an agent repo with an editable `aoe4ai` install.
- Resolving an inherited `NAME` means importing the project's modules, so the bump script and the lock test need its dependencies installed and entry scripts that are safe to import.
- An implementation that forgot its `VERSION` looks like an interface, so the lock test can [miss it](../component-versions.md#what-the-bump-script-finds).
- A third-party upgrade changes no fingerprint. [ideas.md](../plans/ideas.md#watcher--library) has the upgrade path.
