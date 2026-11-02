"""Reads the game's global-environment dump (`docs/research/globals/`) and the compact data
file the runner ships (`modtest/data/environment.json.gz`).

`build_environment_data` turns the dump into the data file once; `load_environment_data`
reads the data file at test time. The dump itself is gitignored and not needed to run tests.

Data file shape (all JSON):

    functions: [name, ...]                 every dumped function global
    enums:     {name: tostring}            userdata globals, e.g. "ST_ENTITY": "ScarType(11)"
    constants: {name: value}               number, string, boolean globals
    tables:    {name: shape}               dumped tables, values encoded by `_shape`
    blueprints: [[pbg_type, name, pbgid, path], ...]

A table shape is a dict of key -> shape; a leaf is a real number, string or boolean, or a
one-key tag: {"$fn": 1} function, {"$ud": tostring} userdata, {"$pbg": [pbgid, type]}
blueprint, {"$loc": text} loc string.
"""

from __future__ import annotations

import functools
import gzip
import json
from pathlib import Path
from typing import Any, Dict, List, Set

DATA_FILE = Path(__file__).parent / "data" / "environment.json.gz"
GAME_SCRIPTS_FILE = Path(__file__).parent / "data" / "game_scripts.txt"

# The dump ran inside the aoe4dump mod, so it carries that mod's own names. A mod under test
# defines these itself.
MOD_OWN_NAMES = {"_mod", "DynImport", "Import_UseAbsoluteDir"}
MOD_OWN_PREFIXES = ("Mod_", "AoE4Dump_")
# Lupa provides these; the dump's own keys for them are not installed.
STDLIB_TABLES = {"string", "table", "math", "coroutine", "utf8"}


def is_mod_own(name: str) -> bool:
    return name in MOD_OWN_NAMES or name.startswith(MOD_OWN_PREFIXES)


###
# Reading the data file
###


@functools.lru_cache(maxsize=None)
def load_environment_data(path: Path = DATA_FILE) -> Dict[str, Any]:
    """The data file, cached: it is read-only and every Env installs the same globals."""
    with gzip.open(path, "rt", encoding="utf-8") as f:
        return json.load(f)


@functools.lru_cache(maxsize=None)
def load_game_scripts(path: Path = GAME_SCRIPTS_FILE) -> Set[str]:
    """Normalized paths of the game's own SCAR scripts (lower case, forward slashes)."""
    lines = path.read_text(encoding="utf-8").splitlines()
    return {normalize_script_path(line) for line in lines if line.strip() and not line.startswith("#")}


def normalize_script_path(path: str) -> str:
    return path.strip().replace("\\", "/").lower()


###
# Building the data file from the dump
###


def build_environment_data(dump_dir: Path) -> Dict[str, Any]:
    functions = [n for n in _read_json(dump_dir / "functions.json") if not is_mod_own(n)]
    enums = {n: v for n, v in _read_json(dump_dir / "enums.json").items() if not is_mod_own(n)}
    constants = {
        name: value[0]
        for name, value in _read_json(dump_dir / "globals.json").items()
        if value[0] is not None and not is_mod_own(name)
    }
    tables = {}
    for file in sorted((dump_dir / "tables").glob("*.json")):
        if file.stem in STDLIB_TABLES or is_mod_own(file.stem):
            continue
        tables[file.stem] = _shape(_read_json(file))
    return {
        'functions': functions,
        'enums': enums,
        'constants': constants,
        'tables': tables,
        'blueprints': _blueprints(dump_dir / "blueprints"),
    }


def save_environment_data(data: Dict[str, Any], path: Path = DATA_FILE) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with gzip.open(path, "wt", encoding="utf-8") as f:
        json.dump(data, f, separators=(",", ":"), sort_keys=True)


def _read_json(path: Path) -> Any:
    return json.loads(path.read_text(encoding="utf-8"))


def _shape(record: Any) -> Any:
    """Encodes one dump record (see the dump codemap) as a data-file shape."""
    if not isinstance(record, dict):
        # A primitive leaf is written as its value; functions and userdata as their tostring.
        if isinstance(record, str) and record.startswith("function:"):
            return {'$fn': 1}
        if isinstance(record, str) and record.startswith("userdata:"):
            return {'$ud': record}
        return record
    scartype = record.get('scartype')
    entries = record.get('entries')
    if scartype == "PBG" and isinstance(entries, dict):
        return {'$pbg': [entries.get('PropertyBagGroupID'), entries.get('PropertyBagGroupType')]}
    if scartype == "LOCSTRING" and isinstance(entries, dict):
        return {'$loc': entries.get('LocString')}
    if record.get('type') == "userdata":
        return {'$ud': record.get('str', "userdata")}
    if record.get('type') == "function":
        return {'$fn': 1}
    if not isinstance(entries, dict):
        # a cycle reference or a value the dump could not expand
        return {}
    return {key: _shape(value) for key, value in entries.items()}


def _blueprints(blueprint_dir: Path) -> List[List[Any]]:
    out = []
    for file in sorted(blueprint_dir.glob("*.json")):
        for rec in _read_json(file):
            if rec.get('pbgid') is None:
                continue
            out.append([rec['pbg_type'], rec.get('name', ""), rec['pbgid'], rec.get('path', "")])
    return out


if __name__ == "__main__":
    import sys

    dump = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).parents[3] / "docs/research/globals"
    save_environment_data(build_environment_data(dump))
    print(f"wrote {DATA_FILE} ({DATA_FILE.stat().st_size} bytes)")
