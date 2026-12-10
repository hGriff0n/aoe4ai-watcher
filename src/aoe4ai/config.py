"""Watcher settings."""
import subprocess
from pathlib import Path

# Documents can be redirected, so `--documents-root` overrides this.
DOCUMENTS_ROOT = Path.home() / "Documents" / "My Games" / "Age of Empires IV"

_CHECKOUT = Path(__file__).resolve().parents[2]


def _main_checkout() -> Path:
    """The main checkout's root, also from a git worktree, so every worktree's runs land in one
    place. This checkout's root when git can't say."""
    try:
        common = subprocess.run(["git", "rev-parse", "--path-format=absolute", "--git-common-dir"],
                                cwd=_CHECKOUT, capture_output=True, text=True, check=True).stdout.strip()
    except (OSError, subprocess.CalledProcessError):
        return _CHECKOUT
    return Path(common).parent


# The Watcher's output, in the main checkout's data/, which is gitignored. Per-game Agent traces go
# to its runs/. `--data-dir` overrides it, so another repo's launcher can keep them in its own data/.
DATA_DIR = _main_checkout() / "data"

# Tick files in the recorder's ring, which the Watcher writes to its datastore: recorder.scar's
# _RING_DEFAULT. 0 is no ring: every tick keeps its own file.
RING_SIZE = 256
