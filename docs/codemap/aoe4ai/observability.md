# Observability

`src/aoe4ai/observability/` hands out an Agent's trace writers and stamps each trace file with the component that writes it. The public API and the meta lines readers see are in [interface.md](../../interface.md#observabilitymanager-aoe4aiobservabilitymanager); this file covers internals.

| Module | Contents |
|---|---|
| `manager.py` | `ObservabilityManager`: the writers by trace name, the components by name, the header and `$config` lines |
| `component.py` | `Component` and `ComponentDetails` |
| `lock.py` | The version lock: finding a project, reading and writing its `component_versions.json`, and `locked_fingerprint`, the header's lookup |
| `fingerprint.py` | `fingerprint`, the hash of a component's code, for `bump.py` only |
| `bump.py` | The version bump script and `lock_errors`, the version lock's check |
| `writers/trace.py` | `TraceWriter`, which appends trace lines to a JSONL file off the caller's thread |

## Manager

The manager keeps one `TraceWriter` per trace name and, per component name, its last header and trace names. One lock covers both: `FileBasedGameShim`'s reader thread and the Agent's own thread both call in. Details and configs are compared with that header, so a call that changes nothing writes nothing. Replace the header's dict, never change it: a writer's queue may still hold it.

Meta lines go through the writer's `_record_meta`, always encoded with `json.dumps`, whatever `encode` the trace has: `gamestate.jsonl`'s `game_log_line` takes a `(text, errors)` pair, not a dict.

The component name alone is a trace file's identity ([ADR 0001](../../adr/0001-component-versioning.md)), so don't compare anything else when deciding who may write a file: other differences under the same name are a [swap](../../interface.md#swapping-an-implementation). The manager doesn't track which implementation holds a writer, so a replaced one can still write ([ideas.md](../../plans/ideas.md#watcher--library) has the ownership idea).

## Traces

`TraceWriter` appends one line per item from a daemon thread, so the caller pays only for a queue put and disk speed never delays the Agent. A line that fails to encode or write is logged (`<label> write failed`) and skipped. A file that can't be opened logs `<label> disabled` and turns that trace off; the Agent is unaffected. `stop` waits up to 1 s, so lines still queued behind a slow disk are lost, and the last line can be cut short. The file is opened for append, so a second process on the same trace folder adds its header and lines after the first's.

## Component versions

A component's header carries a hand-set semver `VERSION` and the fingerprint the version lock has for it. Why it isn't hashed at startup is in [ADR 0001](../../adr/0001-component-versioning.md).

Nothing the manager or the shim imports may import `fingerprint.py` or `bump.py`: hashing would delay an Agent's start while the game waits paused. `test_a_shim_and_its_manager_scan_no_source` in `tests/test_observability.py` checks that `modulefinder` isn't loaded.

`locked_fingerprint` must never raise: any problem with the lock is logged and gives `None`, so the Agent plays on. When a header has a `null` fingerprint is in [interface.md](../../interface.md#component-versions-aoe4aiobservabilitybump).

### Fingerprint

`fingerprint(module)` runs `modulefinder.ModuleFinder` on the module's source file and hashes every module found that has a file, sorted by name, CRLF turned to LF. `_LocalFinder` doesn't scan a module under the stdlib or site-packages paths (`sysconfig.get_paths()`): those aren't hashed, and following the stdlib's own imports makes each fingerprint take seconds. So the hash covers the module and every local module it reaches, including an editable `aoe4ai` install, and no third-party package ([ideas.md](../../plans/ideas.md#watcher--library) has the upgrade path). Results are cached per process.

The `_VERSION` pattern leaves every indented semver `VERSION` literal out of the hash, in all hashed files. Without that, bumping a component would make those that import it stale, and two that import each other could never both match the lock.

`gameshim`'s fingerprint starts at `aoe4ai.gameshim.shim`, so it covers every `aoe4ai` module that one imports, transitively: the reader, the command writer, the visibility filter and this package, without `fingerprint.py` and `bump.py`. A change to any of them needs a `FileBasedGameShim.VERSION` bump.

### Version lock

`tests/test_component_versions.py` runs `bump.py`'s `lock_errors` on this repo, so it fails when a library component doesn't match `component_versions.json` at the repo root. `bump.py` parses each file first and imports only those with a top-level class that has a base, so the search doesn't run a project's other scripts. `NAME` comes from the imported class, `VERSION` from the parsed source, because the script rewrites that literal in place. `save_lock`'s layout must stay what the `pretty-format-json` commit hook produces, or the hook rewrites the lock after each bump. The commands, the lock and what counts as an implementation are in [interface.md](../../interface.md#component-versions-aoe4aiobservabilitybump).
