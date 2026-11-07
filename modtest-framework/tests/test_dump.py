import json
import sqlite3

from modtest import dump


def test_data_file_loads_with_every_kind() -> None:
    data = dump.load_environment_data()
    assert set(data) == {"functions", "enums", "constants", "tables", "blueprints", "attributes"}
    assert "Entity_GetID" in data["functions"]
    assert data["enums"]["ST_ENTITY"] == "ScarType(11)"
    assert data["constants"]["AGE_FEUDAL"] == 2
    assert ["PBG_SquadProperties", "unit_knight_3_eng"] in [b[:2] for b in data["blueprints"]]


def test_attributes_are_joined_on_name_and_kind(tmp_path) -> None:
    db = tmp_path / "index.sqlite3"
    with sqlite3.connect(db) as conn:
        conn.execute("CREATE TABLE base_data_entries (id INTEGER PRIMARY KEY, category TEXT, attrib_name TEXT, details_json TEXT)")
        rows = [
            ("units", "unit_x", {"baseId": "x", "age": 1, "civs": ["en"], "producedBy": ["barracks"],
                                 "costs": {"food": 60, "total": 60, "popcap": 1, "time": 15}, "hitpoints": 90}),
            ("units", "unit_x", {"baseId": "x", "age": 2, "civs": ["fr"], "producedBy": ["keep"],
                                 "costs": {"food": 99, "total": 99, "popcap": 1, "time": 15}, "hitpoints": 99}),
            ("technologies", "upgrade_y", {"baseId": "y", "age": 2, "civs": ["en"], "producedBy": ["mill"],
                                           "costs": {"gold": 10, "total": 10, "time": 5},
                                           "effects": [{"property": "hitpoints", "select": {"id": ["x"]}, "effect": "change", "value": 5, "type": "passive"},
                                                       {"property": "moveSpeed", "effect": "multiply", "value": 1.1}]}),
            ("buildings", "unit_x", {"baseId": "x-building", "age": 1, "civs": ["en"], "producedBy": ["villager"], "costs": {"wood": 1, "total": 1}}),
        ]
        conn.executemany("INSERT INTO base_data_entries (category, attrib_name, details_json) VALUES (?, ?, ?)",
                         [(c, n, json.dumps(d)) for c, n, d in rows])
    blueprints = [["PBG_SquadProperties", "unit_x", 1, ""], ["PBG_Upgrade", "upgrade_y", 2, ""], ["PBG_Upgrade", "unit_x", 3, ""]]
    attributes = dump.blueprint_attributes(db, blueprints)
    assert attributes == {
        'squad': {"unit_x": {'base_id': "x", 'age': 1, 'civs': ["en", "fr"], 'produced_by': ["barracks", "keep"],
                             'costs': {'food': 60, 'popcap': 1, 'time': 15}, 'hitpoints': 90}},
        'upgrade': {"upgrade_y": {'base_id': "y", 'age': 2, 'civs': ["en"], 'produced_by': ["mill"], 'costs': {'gold': 10, 'time': 5},
                                  'effects': [{'property': "hitpoints", 'select': {'id': ["x"]}, 'effect': "change", 'value': 5}]}},
    }


def test_mod_own_names_are_filtered() -> None:
    assert dump.is_mod_own("Mod_OnInit")
    assert dump.is_mod_own("_mod")
    assert not dump.is_mod_own("Modifier_InitGame")


def test_game_scripts_are_normalized() -> None:
    scripts = dump.load_game_scripts()
    assert "cardinal.scar" in scripts
    assert "gamemodes/standard_mode.scar" in scripts
    assert not any(s.startswith("#") for s in scripts)


def test_shape_encodes_dump_records() -> None:
    assert dump._shape("function: 0x1") == {"$fn": 1}
    assert dump._shape(3) == 3
    rec = {"type": "table", "scartype": "PBG", "entries": {"PropertyBagGroupID": 7, "PropertyBagGroupType": 9}}
    assert dump._shape(rec) == {"$pbg": [7, 9]}
    assert dump._shape({"type": "table", "scartype": "TABLE", "entries": {"a": True}}) == {"a": True}
