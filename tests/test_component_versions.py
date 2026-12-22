"""Version lock: a library component's code can't change without a `VERSION` bump."""
import json
import sys
from pathlib import Path

import pytest

from aoe4ai.observability.bump import BumpError, bump, lock_errors

PLANNER = b"from bump_pkg import helper\r\n\r\n\r\nclass Planner:\r\n    NAME = 'planner'\r\n    VERSION: str = '1.2.3'  # caf\xc3\xa9\r\n"
CRITIC = b"import bump_pkg.planner\n\n\nclass Critic:\n    NAME = \"critic\"\n    VERSION = \"0.1.0\"\n"


def test_every_library_component_matches_the_lock() -> None:
    errors = lock_errors(Path(__file__).parents[1])
    assert not errors, "\n".join(errors)


@pytest.fixture
def project(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Path:
    """A project whose `critic` component imports its `planner`, which imports a helper."""
    package = tmp_path / "src" / "bump_pkg"
    package.mkdir(parents=True)
    (tmp_path / "pyproject.toml").write_text("", encoding="utf-8")
    (package / "__init__.py").write_bytes(b"")
    (package / "helper.py").write_bytes(b"import bump_pkg.critic\n")  # an import cycle
    (package / "planner.py").write_bytes(PLANNER)
    (package / "critic.py").write_bytes(CRITIC)
    monkeypatch.delitem(sys.modules, "bump_pkg", raising=False)  # an earlier test's copy
    monkeypatch.syspath_prepend(str(tmp_path / "src"))
    monkeypatch.chdir(tmp_path)
    return tmp_path


def _versions(project: Path) -> dict:
    lock = json.loads((project / "tests" / "component_versions.json").read_text(encoding="utf-8"))
    return {name: {cls: list(entry) for cls, entry in classes.items()} for name, classes in lock.items()}


def test_a_bump_rewrites_only_the_version_and_leaves_other_components_locked(project: Path) -> None:
    planner = project / "src" / "bump_pkg" / "planner.py"
    assert ["Run: uv run python -m aoe4ai.observability.bump" in e for e in lock_errors(project)] == [True, True]
    bump("planner")
    bump("critic")
    assert lock_errors(project) == []
    (planner.parent / "helper.py").write_bytes(b"import bump_pkg.critic\nX = 2\n")
    assert len(lock_errors(project)) == 2  # both reach the helper
    bump("critic", "patch")
    bump(str(planner), "minor")  # critic imports it, and stays locked
    assert planner.read_bytes() == PLANNER.replace(b"1.2.3", b"1.3.0")
    assert _versions(project) == {'planner': {'Planner': ["1.3.0"]}, 'critic': {'Critic': ["0.1.1"]}}
    assert lock_errors(project) == []


@pytest.mark.parametrize("file", ["planner.py", "other.py"])
def test_two_implementations_of_one_name_are_bumped_by_class_name(project: Path, file: str) -> None:
    second = b"\n\nclass FastPlanner:\n    NAME = 'planner'\n    VERSION = '0.1.0'\n"
    path = project / "src" / "bump_pkg" / file
    path.write_bytes((path.read_bytes() if path.exists() else b"") + second)
    with pytest.raises(BumpError, match="(?s)Several.*Planner.*planner.py"):
        bump("planner", "patch")
    bump("critic")
    commands = [error.split("bump ")[-1] for error in lock_errors(project)]
    assert sorted(commands) == ["FastPlanner", "Planner"]
    for command in commands:
        bump(command)
    bump("FastPlanner", "minor")
    assert _versions(project)['planner'] == {'Planner': ["1.2.3"], 'FastPlanner': ["0.2.0"]}
    assert lock_errors(project) == []


@pytest.mark.parametrize("source, target, level, match", [
    (PLANNER, "planner", None, "give a level"),
    (PLANNER, "nobody", "patch", "No component"),
    (PLANNER.replace(b"'1.2.3'", b"make()").replace(b"Planner:", b"Planner(Component):"), "planner", "patch", "no VERSION"),
    (PLANNER + CRITIC, "src/bump_pkg/planner.py", "patch", "Several components"),
])
def test_a_component_that_cant_be_bumped_changes_nothing(project: Path, source: bytes, target: str, level: str, match: str) -> None:
    bump("planner")
    planner = project / "src" / "bump_pkg" / "planner.py"
    planner.write_bytes(source)
    with pytest.raises(BumpError, match=match):
        bump(target, level)
    assert planner.read_bytes() == source
    assert _versions(project) == {'planner': {'Planner': ["1.2.3"]}}


def test_a_dry_run_writes_nothing(project: Path) -> None:
    assert bump("planner", "major", dry_run=True) == "(+) planner (Planner) 1.2.3 -> 2.0.0"
    assert (project / "src" / "bump_pkg" / "planner.py").read_bytes() == PLANNER
    assert not (project / "tests").exists()
