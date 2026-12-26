import subprocess
from datetime import datetime
from pathlib import Path

import pytest

from aoe4ai import config
from aoe4ai.__main__ import parse_args, watcher_from_args


def write(tmp_path: Path, text: str) -> Path:
    path = tmp_path / "watcher.yaml"
    path.write_text(text, encoding="utf-8")
    return path


def test_config_values_fill_in_and_flags_win(tmp_path: Path) -> None:
    cfg = write(tmp_path, "agent_script: C:/agent/aoe4_agent.py\ndata-dir: C:/runs-here\nring_size: 0\n")
    args = parse_args(["--config", str(cfg), "--ring-size", "8"])
    assert args.agent_script == Path("C:/agent/aoe4_agent.py")
    assert args.data_dir == Path("C:/runs-here")
    assert args.ring_size == 8
    assert args.documents_root == config.DOCUMENTS_ROOT


@pytest.mark.parametrize("option", ["agent-script", "documents-root", "data-dir"])
def test_a_relative_path_is_from_the_starting_directory_in_the_config_and_as_a_flag(
        tmp_path: Path, monkeypatch, option: str) -> None:
    started_in = tmp_path / "worktree"
    started_in.mkdir()
    cfg = write(tmp_path, f"agent-script: a.py\n{option}: sub/x\n")
    monkeypatch.chdir(started_in)
    from_config = parse_args(["--config", str(cfg)])
    from_flag = parse_args(["--agent-script", "a.py", f"--{option}", "sub/x"])
    monkeypatch.chdir(tmp_path)  # resolved at startup, so a later working directory doesn't matter
    dest = option.replace("-", "_")
    assert getattr(from_config, dest) == getattr(from_flag, dest) == started_in / "sub" / "x"


@pytest.mark.parametrize("text", ["agent_script: a.py\nring_size: -1\n", "agent_script: a.py\nrunz: 1\n", "- a\n", "ring_size: 1\n"])
def test_a_bad_config_or_no_agent_script_is_an_error(tmp_path: Path, text: str) -> None:
    with pytest.raises(SystemExit):
        parse_args(["--config", str(write(tmp_path, text))])


def test_the_agents_get_the_values_the_watcher_uses_and_its_config_file(tmp_path: Path, monkeypatch) -> None:
    launched = []

    class Popen:
        pid = 1

        def __init__(self, argv, **kwargs):
            launched.append(argv)

    monkeypatch.setattr(subprocess, 'Popen', Popen)
    monkeypatch.chdir(tmp_path)
    cfg = write(tmp_path, "agent_script: agent.py\ndata_dir: out\ndocuments_root: docs\n"
                          "disable_command_send: true\nagent:\n  model: small\n")
    watcher_from_args(parse_args(["--config", cfg.name]))._launch({'map_layout': "dry_arabia"}, "07:28:18.265", [1])
    argv = launched[0]
    args = dict(zip(argv, argv[1:]))
    assert args["--config-file"] == str(cfg.resolve())
    assert Path(args["--trace-dir"]).is_relative_to(tmp_path / "out" / "runs")  # data_dir from the file
    assert Path(args["--game-dir"]).is_relative_to(tmp_path / "docs" / "Scratch" / "aoe4ai")
    assert "--disable-command-send" in argv


def test_the_recorder_switches_reach_its_datastore(tmp_path: Path) -> None:
    cfg = write(tmp_path, f"agent_script: a.py\ndocuments_root: {(tmp_path / 'docs').as_posix()}\ndisable_tick_export: true\n")
    path = tmp_path / "docs" / "Users" / "1" / "datastore" / "aoe4ai_recorder.rlt"
    path.parent.mkdir(parents=True)
    watcher_from_args(parse_args(["--config", str(cfg), "--disable-command-scripts"])).backend.setup()
    assert "enable_tick_export=false" in path.read_text(encoding="utf-8").replace(" ", "")
    assert "process_command_scripts=false" in path.read_text(encoding="utf-8").replace(" ", "")


def test_observer_mode_launches_the_seats_send_disabled_and_leaves_the_null_agent(tmp_path: Path) -> None:
    watcher = watcher_from_args(parse_args(["--agent-script", "a.py", "--documents-root", str(tmp_path), "--observer-mode"]))
    seated, null = (watcher._agent_args(datetime.now(), [], {}, seat, tmp_path) for seat in (1, 0))
    assert seated[seated.index("--agent-mode") + 1] == "send_disabled"
    assert null[null.index("--agent-mode") + 1] == "shim_only"
    assert "--disable-command-send" not in seated  # the mod's switch is separate


def test_disabled_command_scripts_disable_the_agents_command_send(tmp_path: Path) -> None:
    watcher = watcher_from_args(parse_args(["--agent-script", "a.py", "--documents-root", str(tmp_path),
                                            "--disable-command-scripts"]))
    argv = watcher._agent_args(datetime.now(), [], {}, 1, tmp_path)
    assert "--disable-command-send" in argv
