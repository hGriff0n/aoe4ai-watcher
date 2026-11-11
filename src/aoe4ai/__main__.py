"""The Watcher: follows AoE4's logs and launches `aoe4_agent.py` for each game run with the recorder."""
import argparse
from pathlib import Path

from harness import config
from harness.gameshim.watcher import Watcher


def main() -> None:
    parser = argparse.ArgumentParser(prog="harness", description="Follow AoE4's logs and launch an Agent per game.")
    parser.add_argument("--documents-root", type=Path, default=config.DOCUMENTS_ROOT,
                        help="The game's Documents folder, holding LogFiles/ and Scratch/")
    parser.add_argument("--runs-dir", type=Path, default=config.RUNS_DIR, help="Where per-game Agent logs go")
    args = parser.parse_args()
    Watcher(args.documents_root, args.runs_dir).run()


if __name__ == "__main__":
    main()
