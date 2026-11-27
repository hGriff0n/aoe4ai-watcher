from pathlib import Path

from harness.gameshim import datastore
from harness.gameshim.watcher import Watcher

# As the game writes a text datastore
GAME_FILE = 'LuaDataStore = \n{\n\taoe4ai_recorder = \n\t{\n\t\tring = 256,\n\t\tother = "kept",\n\t},\n}\n'


def store(tmp_path: Path) -> Path:
    return tmp_path / "Users" / "123" / "datastore" / "aoe4ai_recorder.rlt"


def test_a_saved_datastore_loads_back(tmp_path: Path) -> None:
    path = store(tmp_path)
    datastore.save_datastore({'ring': 0}, path)
    assert datastore.load_datastore(path) == {'ring': 0}


def test_a_missing_datastore_is_empty(tmp_path: Path) -> None:
    assert datastore.load_datastore(store(tmp_path)) == {}


def test_the_watcher_writes_a_changed_ring_and_keeps_other_keys(tmp_path: Path) -> None:
    path = store(tmp_path)
    path.parent.mkdir(parents=True)
    path.write_text(GAME_FILE, encoding="utf-8")
    Watcher(tmp_path, tmp_path / "runs", ring_size=0)._write_settings()
    assert datastore.load_datastore(path) == {'ring': 0, 'other': "kept"}


def test_the_watcher_leaves_a_matching_ring_alone(tmp_path: Path) -> None:
    path = store(tmp_path)
    path.parent.mkdir(parents=True)
    path.write_text(GAME_FILE, encoding="utf-8")
    Watcher(tmp_path, tmp_path / "runs", ring_size=256)._write_settings()
    assert path.read_text(encoding="utf-8") == GAME_FILE
