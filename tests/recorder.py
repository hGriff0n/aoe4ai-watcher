"""Small recorder files for tests, each checked against recorder.schema.json."""
import json
from pathlib import Path
from typing import Any, Dict

from jsonschema import Draft202012Validator

SCHEMA = json.loads((Path(__file__).resolve().parents[3] / "gamemod" / "aoe4ai2" / "recorder.schema.json")
                    .read_text(encoding="utf-8"))

LOBBY = {'local_player': 1, 'map': {'width': 416, 'length': 416},
         'players': [{'id': 1, 'name': "Me", 'race': "english", 'team': 1}]}
INIT = {'gt': 0, 'players': [{'id': 1, 'name': "Me", 'race': "english", 'team': 1}]}


def tick(n: int, **fields: Any) -> Dict[str, Any]:
    return {'tick': n, 'gt': n * 0.125} | fields


def check(kind: str, data: Dict[str, Any]) -> Dict[str, Any]:
    """Fails if data breaks the schema's $defs/<kind>."""
    errors = list(Draft202012Validator({"$ref": f"#/$defs/{kind}", **SCHEMA}).iter_errors(data))
    assert errors == [], errors
    return data


def write(path: Path, data: Any) -> None:
    kind = "tick" if path.name.startswith("tick_") else path.stem
    path.write_text(json.dumps(check(kind, data)), encoding="utf-8")
