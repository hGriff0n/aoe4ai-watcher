# Observability

`src/aoe4ai/observability/` hands out an Agent's trace writers and stamps each trace file with the component that writes it. The public API and the meta lines readers see are in [interface.md](../../interface.md#observabilitymanager-aoe4aiobservabilitymanager); this file covers internals.

| Module | Contents |
|---|---|
| `manager.py` | `ObservabilityManager`: the writers by trace name, the components by name, the header and `$config` lines |
| `component.py` | `Component`, `ComponentDetails` and `fingerprint` |
| `writers/trace.py` | `TraceWriter`, which appends trace lines to a JSONL file off the caller's thread |

## Manager

The manager keeps one `TraceWriter` per trace name and, per component name, its last `ComponentDetails`, fingerprint and trace names. One lock covers both: `FileBasedGameShim`'s reader thread and the Agent's own thread both call in. A component's config is compared with its last one, so `record_config` and `get_trace_writer` write a `$config` line only on a change.

Meta lines go through the writer's `_record_meta`, always encoded with `json.dumps`, whatever `encode` the trace has: `gamestate.jsonl`'s `game_log_line` takes a `(text, errors)` pair, not a dict.

A component name is one component per manager. Two `FileBasedGameShim`s sharing one passed-in manager would share component `gameshim` and its `gamestate`/`commands` files; one Agent per process never does.

## Traces

`TraceWriter` appends one line per item from a daemon thread, so the caller pays only for a queue put and disk speed never delays the Agent. A line that fails to encode or write is logged (`<label> write failed`) and skipped. A file that can't be opened logs `<label> disabled` and turns that trace off; the Agent is unaffected. `stop` waits up to 1 s, so lines still queued behind a slow disk are lost, and the last line can be cut short. The file is opened for append, so a second process on the same trace folder adds its header and lines after the first's.

## Component versions

A component's header carries a hand-set semver `VERSION` and a `fingerprint` of its code. The fingerprint shows a code change nobody versioned; the version lock test keeps the library's own components from shipping one.

### Fingerprint

`fingerprint(module)` runs `modulefinder.ModuleFinder` on the module's source file and hashes every module found that has a file, sorted by name, CRLF turned to LF. `_LocalFinder` doesn't scan a module under the stdlib or site-packages paths (`sysconfig.get_paths()`): those aren't hashed, and following the stdlib's own imports makes each fingerprint take seconds. So the hash covers the module and every local module it reaches, including an `aoe4ai` installed from a path, and no third-party package ([ideas.md](../../plans/ideas.md#watcher--library) has the upgrade path). Results are cached per process.

`gameshim`'s fingerprint starts at `aoe4ai.gameshim.shim`, so it covers every `aoe4ai` module that one imports, transitively: the reader, the command writer, the visibility filter and this package. A change to any of them needs a `FileBasedGameShim.VERSION` bump.

### Version lock

`tests/test_component_versions.py` checks every named `Component` subclass defined in `aoe4ai` against `tests/component_versions.json`, `{name: {"version", "fingerprint"}}`. It finds subclasses through `__subclasses__()`, so a new library component's module must be imported at the top of the test.

The test fails on any mismatch. Because `VERSION` is in the hashed source, a code change takes two runs:

1. The fingerprint changed and the version didn't: the test says to bump `VERSION`. Bump it.
2. The version is new: the test prints the entry to paste into `component_versions.json`. Paste it.

A new component skips step 1.
