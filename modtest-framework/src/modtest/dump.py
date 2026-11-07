"""Reads the game's global-environment dump (`docs/research/globals/`) and the compact data
file the runner ships (`modtest/data/environment.json.gz`).

`build_environment_data` turns the dump into the data file once; `blueprint_attributes` adds
the base data the Simulator's mechanics read, from the aoe4 MCP's index DB; `load_environment_data`
reads the data file at test time. Neither the dump nor the DB is needed to run tests.

Data file shape (all JSON):

    functions: [name, ...]                 every dumped function global
    enums:     {name: tostring}            userdata globals, e.g. "ST_ENTITY": "ScarType(11)"
    constants: {name: value}               number, string, boolean globals
    tables:    {name: shape}               dumped tables, values encoded by `_shape`
    blueprints: [[pbg_type, name, pbgid, path], ...]
    attributes: {kind: {name: record}}      base data per blueprint, see `blueprint_attributes`

A table shape is a dict of key -> shape; a leaf is a real number, string or boolean, or a
one-key tag: {"$fn": 1} function, {"$ud": tostring} userdata, {"$pbg": [pbgid, type]}
blueprint, {"$loc": text} loc string.
"""

from __future__ import annotations

import functools
import gzip
import json
from pathlib import Path
import sqlite3
from typing import Any, Dict, Iterable, List, Set

DATA_FILE = Path(__file__).parent / "data" / "environment.json.gz"
GAME_SCRIPTS_FILE = Path(__file__).parent / "data" / "game_scripts.txt"
# Where scripts/fetch-aoe4-db.sh puts the aoe4 MCP's index (aoe4-mcp.toml)
DB_FILE = Path.home() / ".aoe4-mcp" / "index.sanitized.sqlite3"

# base_data_entries.category -> the blueprint kind (world.BLUEPRINT_KINDS) its records describe.
# A unit record's pbgid is the squad blueprint's, a building's the entity blueprint's.
ATTRIBUTE_CATEGORIES = {
    'units': 'squad',
    'buildings': 'entity',
    'technologies': 'upgrade',
    'upgrades': 'upgrade',
}
# The base-data fields kept per blueprint, by stage of the Simulator spec. Add a field here
# when a mechanic starts reading it, then regenerate the data file.
ATTRIBUTE_FIELDS = {
    # stage 1: production, research, accounting
    'baseId': 'base_id',  # aoe4world's id, what producedBy and effect selectors name
    'age': 'age',
    'civs': 'civs',
    'classes': 'classes',  # what effect selectors name by class
    'producedBy': 'produced_by',
    'costs': 'costs',  # food, wood, stone, gold, other civ resources, popcap, time (seconds)
    'hitpoints': 'hitpoints',
    'effects': 'effects',
    # stage 2: movement (construction, gathering and age-up read stage-1 fields)
    'movement': 'movement',  # {'speed': units per second}, squads only
}
# Effect properties a stage-1 mechanic can apply (cost, time, HP). Others are dropped from the
# data file, so an owned upgrade whose effect isn't here has no effect yet.
EFFECT_PROPERTIES = {"hitpoints", "foodCost", "woodCost", "stoneCost", "goldCost", "productionSpeed"}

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


def build_environment_data(dump_dir: Path, db_path: Path | None = None) -> Dict[str, Any]:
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
    blueprints = _blueprints(dump_dir / "blueprints")
    return {
        'functions': functions,
        'enums': enums,
        'constants': constants,
        'tables': tables,
        'blueprints': blueprints,
        'attributes': blueprint_attributes(db_path, blueprints) if db_path is not None else {},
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


###
# Blueprint attributes from the aoe4 MCP's index DB
###


def blueprint_attributes(db_path: Path, blueprints: Iterable[List[Any]]) -> Dict[str, Dict[str, Any]]:
    """`{kind: {blueprint name: record}}` for every blueprint with a base-data record.

    The DB's `base_data_entries` holds aoe4world-style records (`details_json`) keyed by
    `attrib_name`, one per civ variant. Variants are merged: `civs` and `produced_by` are the
    union, every other field comes from the lowest-age row (the base building or unit; a
    town center's age-2 row only differs in stone cost). A record keeps the `ATTRIBUTE_FIELDS`
    only, with `effects` cut to `EFFECT_PROPERTIES`.
    """
    kinds_by_type_name = {v: k for k, v in _blueprint_kinds().items()}
    known = {(kinds_by_type_name.get(pbg_type), name) for pbg_type, name, _, _ in blueprints}
    rows = _read_base_data(db_path)
    out: Dict[str, Dict[str, Any]] = {}
    for (category, name), details in rows.items():
        kind = ATTRIBUTE_CATEGORIES[category]
        if (kind, name) not in known:
            continue
        out.setdefault(kind, {})[name] = _attribute_record(details)
    return out


def _blueprint_kinds() -> Dict[str, str]:
    from modtest.world import BLUEPRINT_KINDS  # local: world imports dump

    return BLUEPRINT_KINDS


def _read_base_data(db_path: Path) -> Dict[tuple, List[Dict[str, Any]]]:
    """(category, attrib name) -> its rows' details, lowest age first."""
    categories = ", ".join("?" * len(ATTRIBUTE_CATEGORIES))
    query = f"SELECT category, attrib_name, details_json FROM base_data_entries WHERE category IN ({categories}) ORDER BY id"
    rows: Dict[tuple, List[Dict[str, Any]]] = {}
    with sqlite3.connect(db_path) as db:
        for category, name, details in db.execute(query, list(ATTRIBUTE_CATEGORIES)):
            rows.setdefault((category, name), []).append(json.loads(details))
    for variants in rows.values():
        variants.sort(key=lambda d: d.get('age', 0))
    return rows


def _attribute_record(variants: List[Dict[str, Any]]) -> Dict[str, Any]:
    base = variants[0]
    record = {out: base[field] for field, out in ATTRIBUTE_FIELDS.items() if field in base}
    for field in ('civs', 'produced_by'):
        if field in record:
            record[field] = sorted({v for d in variants for v in d.get(_source_field(field), [])})
    if 'costs' in record:
        record['costs'] = {k: v for k, v in record['costs'].items() if k != "total"}
    if 'effects' in record:
        record['effects'] = [
            {k: e[k] for k in ('property', 'select', 'effect', 'value') if k in e}
            for e in record['effects']
            if e.get('property') in EFFECT_PROPERTIES
        ]
    return record


def _source_field(out: str) -> str:
    return next(field for field, name in ATTRIBUTE_FIELDS.items() if name == out)


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(description="Rebuild the committed data file from the dump and the DB.")
    parser.add_argument("dump", nargs="?", type=Path, default=Path(__file__).parents[3] / "docs/research/globals")
    parser.add_argument("--db", type=Path, default=DB_FILE, help="the aoe4 MCP index DB")
    args = parser.parse_args()
    save_environment_data(build_environment_data(args.dump, args.db))
    print(f"wrote {DATA_FILE} ({DATA_FILE.stat().st_size} bytes)")
