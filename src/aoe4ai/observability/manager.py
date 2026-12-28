"""`ObservabilityManager`: hands out an agent's trace writers and stamps each file with the
component that writes it.

Every trace file starts with a `$component` header line; a config change appends a `$config` line
to every file of that component. Readers skip any line with a `$`-prefixed top-level key.
"""
from __future__ import annotations

import argparse
import copy
import importlib.metadata
import json
import os
import shutil
import threading
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Callable, Dict, List, Optional

from aoe4ai.observability.component import ComponentConfig, ComponentDetails
from aoe4ai.observability.lock import locked_fingerprint
from aoe4ai.observability.writers.trace import TraceWriter


def _library_version() -> Optional[str]:
    try:
        return importlib.metadata.version("aoe4ai")
    except importlib.metadata.PackageNotFoundError:
        return None


def _stamp(details: ComponentDetails) -> Dict[str, Any]:
    """The header's `$component` value: the component with its locked fingerprint, children nested.
    The config is copied, so a caller changing its own dict in place still counts as a change."""
    return {'name': details.name, 'implementation': details.implementation, 'version': details.version,
            'fingerprint': locked_fingerprint(details.name, details.implementation, details.version, details.module),
            'config': copy.deepcopy(details.config), 'children': [_stamp(c) for c in details.children]}


@dataclass
class _Owner:
    """A component seen by this manager and the trace files it writes."""
    stamp: Dict[str, Any]  # its last header; replaced, never changed, since a writer may still hold it
    traces: List[str] = field(default_factory=list)


class ObservabilityManager:
    """Owns one agent's trace folder. Writers come only from here, so every file gets its header."""

    def __init__(self, trace_dir: Path):
        self._trace_dir = trace_dir
        self._lock = threading.Lock()  # the shim's reader thread and the agent's thread both call in
        self._writers: Dict[str, TraceWriter] = {}
        self._owners: Dict[str, _Owner] = {}
        self._library = _library_version()

    @staticmethod
    def from_args(args: argparse.Namespace) -> ObservabilityManager:
        """The manager for arguments parsed with `aoe4ai.client.add_watcher_args`: `--trace-dir`, or
        `<game-dir>/agent_<seat>/` without one."""
        if args.trace_dir is not None:
            return ObservabilityManager(args.trace_dir)
        if args.game_dir is None:
            raise ValueError("ObservabilityManager needs --trace-dir or --game-dir")
        return ObservabilityManager(args.game_dir / f"agent_{args.seat}")

    def get_trace_writer(self, details: ComponentDetails, trace: str,
                         encode: Callable[[Any], str] = json.dumps) -> TraceWriter:
        """The writer for `<trace_dir>/<trace>.jsonl`. The same `trace` always gets the same writer;
        a new one writes the component's header first. Raises `ValueError` for a `trace` that another
        component name already writes.

        A component name seen before with another implementation, version or sub-components is a
        swap: the new header is appended to every file the name owns. With only another config, it
        records the config as `record_config` does. Nothing stops the replaced implementation from
        writing on, under the new header. `encode` counts only when the writer is new."""
        with self._lock:
            for name, other in self._owners.items():
                if trace in other.traces and name != details.name:
                    raise ValueError(f"Trace {trace} belongs to component {name}; "
                                     f"component {details.name} can't write it")
            owner = self._owner(details)
            writer = self._writers.get(trace)
            if writer is not None:
                return writer
            self._trace_dir.mkdir(parents=True, exist_ok=True)
            writer = TraceWriter(self._trace_dir / f"{trace}.jsonl", f"[ObservabilityManager] Trace trace={trace}", encode)
            self._writers[trace] = writer
            owner.traces.append(trace)
            self._record_header(owner, trace)
            return writer

    def save_copy(self, path: Path) -> None:
        """Copies a file into the trace folder under its own name, whole or not at all. Raises `OSError`."""
        self._trace_dir.mkdir(parents=True, exist_ok=True)
        tmp = self._trace_dir / f"{path.name}.tmp"
        shutil.copyfile(path, tmp)
        os.replace(tmp, self._trace_dir / path.name)

    def record_config(self, name: str, config: ComponentConfig, tick: Optional[int] = None) -> None:
        """Appends `{"$config", "component", "tick"}` to every trace file of component `name`, when
        `config` differs from its last one."""
        with self._lock:
            owner = self._owners.get(name)
            if owner is None:
                print(f"[ObservabilityManager] Skipped config of a component without traces component={name}")
                return
            self._record_config(owner, config, tick)

    def stop(self) -> None:
        """Flushes and stops every writer."""
        with self._lock:
            writers = list(self._writers.values())
        for writer in writers:
            writer.stop()

    def _owner(self, details: ComponentDetails) -> _Owner:
        """The owner of `details.name`, with a swap or config change written to its files."""
        stamp = _stamp(details)
        owner = self._owners.get(details.name)
        if owner is None:
            owner = _Owner(stamp)
            self._owners[details.name] = owner
            return owner
        if stamp | {'config': None} == owner.stamp | {'config': None}:
            self._record_config(owner, details.config, None)
            return owner
        owner.stamp = stamp
        for trace in owner.traces:
            self._record_header(owner, trace)
        print(f"[ObservabilityManager] Swapped component={details.name} implementation={details.implementation} "
              f"version={details.version}")
        return owner

    def _record_header(self, owner: _Owner, trace: str) -> None:
        self._writers[trace].record_meta({'$component': owner.stamp, '$library': self._library})

    def _record_config(self, owner: _Owner, config: ComponentConfig, tick: Optional[int]) -> None:
        if config == owner.stamp['config']:
            return
        config = copy.deepcopy(config)
        owner.stamp = owner.stamp | {'config': config}
        for trace in owner.traces:
            self._writers[trace].record_meta({'$config': config, 'component': owner.stamp['name'], 'tick': tick})
