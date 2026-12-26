import json
import subprocess
import sys
import types
from pathlib import Path

import pytest

from aoe4ai.observability.component import Component, ComponentDetails
from aoe4ai.observability.fingerprint import fingerprint
from aoe4ai.observability.manager import ObservabilityManager

PLANNER = ComponentDetails("planner", "1.0.0", __name__, {'model': "small"})


def _lines(path: Path) -> list:
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines()]


def test_a_trace_gets_one_writer_and_one_header_first(tmp_path: Path) -> None:
    manager = ObservabilityManager(tmp_path)
    writer = manager.get_trace_writer(PLANNER, "plans")
    assert manager.get_trace_writer(PLANNER, "plans") is writer
    writer.record_trace({'step': 1})
    manager.stop()
    header, line = _lines(tmp_path / "plans.jsonl")
    assert header['$component'] | {'fingerprint': None} == \
        {'name': "planner", 'implementation': __name__, 'version': "1.0.0", 'fingerprint': None, 'config': {'model': "small"}, 'children': []}
    assert line == {'step': 1}


def test_a_new_config_under_the_same_name_lands_in_every_file_of_the_component(tmp_path: Path) -> None:
    manager = ObservabilityManager(tmp_path)
    manager.get_trace_writer(PLANNER, "plans")
    manager.get_trace_writer(ComponentDetails("planner", "1.0.0", __name__, {'model': "big"}), "prompts")
    manager.record_config("planner", {'model': "huge"}, tick=4)
    manager.stop()
    assert [line.get('$config') for line in _lines(tmp_path / "plans.jsonl")] == [None, {'model': "big"}, {'model': "huge"}]
    assert _lines(tmp_path / "prompts.jsonl")[0]['$component']['config'] == {'model': "big"}
    assert _lines(tmp_path / "prompts.jsonl")[1] == {'$config': {'model': "huge"}, 'component': "planner", 'tick': 4}


class _Rules(Component):
    NAME = "planner"
    VERSION = "1.0.0"


class _Model(_Rules):
    def config(self) -> dict:
        return {'model': "big"}


@pytest.mark.parametrize("a, b", [
    (_Rules().details(), _Model().details()),
    (PLANNER, ComponentDetails("planner", "2.0.0", __name__, {'model': "small"})),
    (PLANNER, ComponentDetails("planner", "1.0.0", __name__, {'model': "small"}, [ComponentDetails("prompt", "1.0.0", __name__)])),
])
def test_a_swapped_implementation_gets_one_header_in_every_file_of_the_component(
        tmp_path: Path, a: ComponentDetails, b: ComponentDetails) -> None:
    manager = ObservabilityManager(tmp_path)
    writer = manager.get_trace_writer(a, "plans")
    manager.get_trace_writer(a, "prompts")
    manager.get_trace_writer(b, "scores")  # a file `a` never opened
    assert manager.get_trace_writer(b, "plans") is writer
    manager.get_trace_writer(a, "plans")
    manager.stop()

    def headers(trace: str) -> list:
        return [(c['implementation'], c['version'], c['config'], len(c['children']))
                for c in (line['$component'] for line in _lines(tmp_path / f"{trace}.jsonl"))]

    header_a, header_b = [(d.implementation, d.version, d.config, len(d.children)) for d in (a, b)]
    assert headers("plans") == headers("prompts") == [header_a, header_b, header_a]
    assert headers("scores") == [header_b, header_a]


def test_a_config_changed_in_place_is_recorded(tmp_path: Path) -> None:
    manager = ObservabilityManager(tmp_path)
    config = {'model': "small"}
    manager.get_trace_writer(ComponentDetails("planner", "1.0.0", __name__, config), "plans")
    for model in ("big", "huge"):
        config['model'] = model
        manager.record_config("planner", config)
    manager.stop()
    header, *changes = _lines(tmp_path / "plans.jsonl")
    assert header['$component']['config'] == {'model': "small"}
    assert [line['$config'] for line in changes] == [{'model': "big"}, {'model': "huge"}]


def test_another_component_asking_for_an_owned_trace_raises(tmp_path: Path) -> None:
    manager = ObservabilityManager(tmp_path)
    manager.get_trace_writer(PLANNER, "plans")
    with pytest.raises(ValueError, match="planner.*critic"):
        manager.get_trace_writer(ComponentDetails("critic", "1.0.0", __name__), "plans")
    manager.stop()


def test_the_header_takes_its_fingerprint_from_the_components_own_lock(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    (tmp_path / "pyproject.toml").write_text("", encoding="utf-8")
    (tmp_path / "component_versions.json").write_text('{"planner": {"Rules": {"1.0.0": "abc"}}}', encoding="utf-8")
    module = types.ModuleType("locked_planner")
    module.__file__ = str(tmp_path / "locked_planner.py")
    monkeypatch.setitem(sys.modules, "locked_planner", module)

    def details(version: str, implementation: str) -> ComponentDetails:
        return ComponentDetails("planner", version, "locked_planner", implementation=implementation)

    unbumped = details("1.1.0", "Rules")
    unbumped.children = [details("1.0.0", "Rules"), ComponentDetails("nowhere", "1.0.0", "no_such_module")]
    manager = ObservabilityManager(tmp_path)
    manager.get_trace_writer(details("1.0.0", "Rules"), "plans")
    manager.get_trace_writer(unbumped, "plans")
    manager.stop()
    locked, missing = [line['$component'] for line in _lines(tmp_path / "plans.jsonl")]
    assert locked['fingerprint'] == "abc"
    assert missing['fingerprint'] is None
    assert [child['fingerprint'] for child in missing['children']] == ["abc", None]


def test_a_shim_and_its_manager_scan_no_source() -> None:
    code = ("import sys, tempfile, pathlib\n"
            "from aoe4ai.gameshim.shim import FileBasedGameShim\n"
            "from aoe4ai.observability import ObservabilityManager\n"
            "folder = pathlib.Path(tempfile.mkdtemp())\n"
            "manager = ObservabilityManager(folder)\n"
            "FileBasedGameShim(folder, 1, manager)\n"
            "manager.stop()\n"
            "assert 'modulefinder' not in sys.modules\n")
    subprocess.run([sys.executable, "-c", code], check=True)


def test_the_fingerprint_follows_a_locally_imported_helper(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    package = tmp_path / "fp_pkg"
    package.mkdir()
    (package / "__init__.py").write_text("", encoding="utf-8")
    (package / "main.py").write_text("import json\nfrom fp_pkg import helper\n", encoding="utf-8")
    (package / "helper.py").write_text("X = 1\n", encoding="utf-8")
    monkeypatch.syspath_prepend(str(tmp_path))
    before = fingerprint("fp_pkg.main")
    (package / "helper.py").write_text("X = 2\n", encoding="utf-8")
    fingerprint.cache_clear()
    assert fingerprint("fp_pkg.main") != before
