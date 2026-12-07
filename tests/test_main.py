from pathlib import Path

import pytest

from aoe4ai import config
from aoe4ai.__main__ import parse_args


def write(tmp_path: Path, text: str) -> Path:
    path = tmp_path / "watcher.yaml"
    path.write_text(text, encoding="utf-8")
    return path


def test_config_values_fill_in_and_flags_win(tmp_path: Path) -> None:
    cfg = write(tmp_path, "agent_script: agent/aoe4_agent.py\ndata-dir: C:/runs-here\nring_size: 0\n")
    args = parse_args(["--config", str(cfg), "--ring-size", "8"])
    assert args.agent_script == tmp_path / "agent" / "aoe4_agent.py"  # relative to the file's folder
    assert args.data_dir == Path("C:/runs-here")
    assert args.ring_size == 8
    assert args.documents_root == config.DOCUMENTS_ROOT


@pytest.mark.parametrize("text", ["agent_script: a.py\nring_size: -1\n", "agent_script: a.py\nrunz: 1\n", "- a\n", "ring_size: 1\n"])
def test_a_bad_config_or_no_agent_script_is_an_error(tmp_path: Path, text: str) -> None:
    with pytest.raises(SystemExit):
        parse_args(["--config", str(write(tmp_path, text))])
