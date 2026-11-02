from modtest import dump


def test_data_file_loads_with_every_kind() -> None:
    data = dump.load_environment_data()
    assert set(data) == {"functions", "enums", "constants", "tables", "blueprints"}
    assert "Entity_GetID" in data["functions"]
    assert data["enums"]["ST_ENTITY"] == "ScarType(11)"
    assert data["constants"]["AGE_FEUDAL"] == 2
    assert ["PBG_SquadProperties", "unit_knight_3_eng"] in [b[:2] for b in data["blueprints"]]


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
