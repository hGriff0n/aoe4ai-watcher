"""The recorder's settings: the game text datastore `Users/<profile>/datastore/aoe4ai_recorder.rlt`,
which recorder.scar re-reads at each game's start."""
from pathlib import Path
from typing import Any, Dict, List

import luadata

NAME = "aoe4ai_recorder"  # recorder.scar's _DATASTORE
# The game writes this before the table; luadata expects the table's `{` first
_PREFIX = "LuaDataStore = "


def paths(documents_root: Path) -> List[Path]:
    """The datastore file of every profile under the game's Documents folder. The game reads the
    signed-in profile's, so each one gets the same settings."""
    return [p / "datastore" / f"{NAME}.rlt" for p in sorted((documents_root / "Users").glob("*")) if p.is_dir()]


def load_datastore(path: Path) -> Dict[str, Any]:
    """The datastore's table, or {} when the file doesn't exist yet. Inverse of `save_datastore`."""
    try:
        text = path.read_text(encoding="utf-8")
    except FileNotFoundError:
        return {}
    data = luadata.unserialize(text[len(_PREFIX):])
    return data.get(path.stem, {}) if isinstance(data, dict) else {}


def save_datastore(data: Dict[str, Any], path: Path) -> None:
    """Writes the table in the game's layout, `LuaDataStore = {<name> = {...}}`."""
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(_PREFIX + luadata.serialize({path.stem: data}, indent="\t"), encoding="utf-8")
