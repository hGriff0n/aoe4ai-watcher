"""Version lock: a library component's code can't change without a `VERSION` bump."""
import json
import subprocess
import sys
from pathlib import Path

import pytest

from aoe4ai.observability.bump import BumpError, bump, lock_errors

BASE = b"""from aoe4ai.observability.component import Component


class Planner(Component):
    NAME = "planner"
"""
RULES = b"from bump_pkg import base, helper\r\n\r\n\r\nclass Rules(base.Planner):\r\n    VERSION: str = '1.2.3'  # caf\xc3\xa9\r\n"
MODEL = b"\n\nfrom bump_pkg.base import Planner\n\n\nclass Model(Planner):\n    VERSION = '0.1.0'\n"
CRITIC = b"""import bump_pkg.rules
from aoe4ai.observability.component import Component


class Critic(Component):
    NAME = "critic"
    VERSION = "0.1.0"
"""


def test_every_library_component_matches_the_lock() -> None:
    errors = lock_errors(Path(__file__).parents[1])
    assert not errors, "\n".join(errors)


def _write(project: Path, file: str, source: bytes) -> Path:
    """Writes a module of the package and drops the imported copies, as a new process would."""
    path = project / "src" / "bump_pkg" / file
    path.write_bytes(source)
    for name in [name for name in sys.modules if name.split(".")[0] == "bump_pkg"]:
        del sys.modules[name]
    return path


@pytest.fixture
def project(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Path:
    """A project with a `planner` interface and its implementation `Rules`, which imports a helper,
    and a `critic` that imports `Rules`."""
    (tmp_path / "src" / "bump_pkg").mkdir(parents=True)
    (tmp_path / "pyproject.toml").write_text("", encoding="utf-8")
    _write(tmp_path, "__init__.py", b"")
    _write(tmp_path, "helper.py", b"import bump_pkg.critic\n")  # an import cycle
    _write(tmp_path, "base.py", BASE)
    _write(tmp_path, "rules.py", RULES)
    _write(tmp_path, "critic.py", CRITIC)
    monkeypatch.syspath_prepend(str(tmp_path / "src"))
    monkeypatch.chdir(tmp_path)
    return tmp_path


def _versions(project: Path) -> dict:
    lock = json.loads((project / "component_versions.json").read_text(encoding="utf-8"))
    return {name: {cls: list(entry) for cls, entry in classes.items()} for name, classes in lock.items()}


def test_a_bump_rewrites_only_the_version_and_leaves_other_components_locked(project: Path) -> None:
    rules = project / "src" / "bump_pkg" / "rules.py"
    assert ["Run: uv run python -m aoe4ai.observability.bump" in e for e in lock_errors(project)] == [True, True]
    bump("planner")
    bump("critic")
    assert lock_errors(project) == []
    _write(project, "helper.py", b"import bump_pkg.critic\nX = 2\n")
    assert len(lock_errors(project)) == 2  # both reach the helper
    bump("critic", "patch")
    bump(str(rules), "minor")  # critic imports it, and stays locked
    assert rules.read_bytes() == RULES.replace(b"1.2.3", b"1.3.0")
    assert _versions(project) == {'planner': {'Rules': ["1.3.0"]}, 'critic': {'Critic': ["0.1.1"]}}
    assert lock_errors(project) == []


@pytest.mark.parametrize("file, before", [("rules.py", RULES), ("model.py", b"")])
def test_two_implementations_of_one_interface_are_bumped_by_class_name(project: Path, file: str, before: bytes) -> None:
    _write(project, file, before + MODEL)
    with pytest.raises(BumpError, match="Several.*Model.*Rules|Several.*Rules.*Model"):
        bump("planner", "patch")
    bump("critic")
    commands = [error.split("bump ")[-1] for error in lock_errors(project)]
    assert sorted(commands) == ["Model", "Rules"]  # the interface isn't one
    for command in commands:
        bump(command)
    bump("Model", "minor")
    if not before:
        bump(str(project / "src" / "bump_pkg" / file), "patch")
    assert _versions(project)['planner'] == {'Rules': ["1.2.3"], 'Model': ["0.2.0" if before else "0.2.1"]}
    assert lock_errors(project) == []


def test_a_deleted_implementation_is_reported_and_the_next_bump_drops_it(project: Path) -> None:
    _write(project, "model.py", MODEL)
    bump("Model")
    bump("Rules")
    bump("critic")
    (project / "src" / "bump_pkg" / "model.py").unlink()
    errors = lock_errors(project)
    assert len(errors) == 1 and "planner (Model)" in errors[0]
    assert bump("critic", "patch")[1:] == ["(-) planner (Model) no longer exists"]
    assert lock_errors(project) == []


def test_an_implementation_that_only_inherits_a_version_is_reported(project: Path) -> None:
    _write(project, "fast.py", b"from bump_pkg.rules import Rules\n\n\nclass FastRules(Rules):\n    pass\n")
    assert any("(FastRules) needs a VERSION" in error for error in lock_errors(project))


def test_an_implementation_of_a_library_component_is_found(project: Path) -> None:
    _write(project, "shim.py", b"from aoe4ai.gameshim.shim import FileBasedGameShim\n\n\n"
                               b"class TestShim(FileBasedGameShim):\n    VERSION = '1.0.0'\n")
    bump("TestShim")
    assert _versions(project) == {'gameshim': {'TestShim': ["1.0.0"]}}


@pytest.mark.parametrize("source, target, level, match", [
    (RULES, "planner", None, "give a level"),
    (RULES, "nobody", "patch", "No component"),
    (RULES.replace(b"'1.2.3'", b"str(1)"), "planner", "patch", "needs a VERSION"),
    (RULES + MODEL, "src/bump_pkg/rules.py", "patch", "Several components"),
    (RULES + b"import no_such_module\r\n", "planner", "patch", "importing it failed.*no_such_module"),
])
def test_a_component_that_cant_be_bumped_changes_nothing(project: Path, source: bytes, target: str, level: str, match: str) -> None:
    bump("planner")
    rules = _write(project, "rules.py", source)
    with pytest.raises(BumpError, match=match):
        bump(target, level)
    assert rules.read_bytes() == source
    assert _versions(project) == {'planner': {'Rules': ["1.2.3"]}}


def _put_on_main(project: Path) -> None:
    """Commits the project and points `origin/main` at it."""
    for args in (["init"], ["add", "."], ["-c", "user.name=t", "-c", "user.email=t@t", "commit", "-m", "main"],
                 ["update-ref", "refs/remotes/origin/main", "HEAD"]):
        subprocess.run(["git", "-C", str(project), *args], check=True, capture_output=True)


def test_changed_code_is_recorded_again_under_a_version_that_isnt_on_main(project: Path) -> None:
    _put_on_main(project)  # without a lock
    bump("planner")
    _write(project, "helper.py", b"X = 2\n")
    lock = project / "component_versions.json"
    stale = lock.read_bytes()
    assert bump("planner", dry_run=True) == ["(*) planner (Rules) 1.2.3"]
    assert lock.read_bytes() == stale
    assert bump("planner") == ["(*) planner (Rules) 1.2.3"]
    assert _versions(project) == {'planner': {'Rules': ["1.2.3"]}}
    assert not any("planner" in error for error in lock_errors(project))

    _put_on_main(project)
    bump("planner", "patch")  # main's lock has only 1.2.3
    _write(project, "helper.py", b"X = 3\n")
    assert bump("planner") == ["(*) planner (Rules) 1.2.4"]


def test_changed_code_under_a_version_on_main_needs_a_level(project: Path) -> None:
    bump("planner")
    _put_on_main(project)
    _write(project, "helper.py", b"X = 2\n")
    with pytest.raises(BumpError, match="1.2.3 is on main: give a level"):
        bump("planner")


def test_changed_code_isnt_recorded_when_main_cant_be_read(project: Path) -> None:
    bump("planner")
    lock = (project / "component_versions.json").read_bytes()
    _write(project, "helper.py", b"X = 2\n")
    subprocess.run(["git", "init", str(project)], check=True, capture_output=True)  # no origin/main
    with pytest.raises(BumpError, match="Can't tell whether .* is on main"):
        bump("planner")
    assert (project / "component_versions.json").read_bytes() == lock


def test_a_dry_run_writes_nothing(project: Path) -> None:
    assert bump("planner", "major", dry_run=True) == ["(+) planner (Rules) 1.2.3 -> 2.0.0"]
    assert (project / "src" / "bump_pkg" / "rules.py").read_bytes() == RULES
    assert not (project / "component_versions.json").exists()
