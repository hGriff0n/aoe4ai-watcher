"""The Watcher: follows AoE4's logs and launches the agent script for each game run with the recorder."""
import argparse
from pathlib import Path

from aoe4ai import config
from aoe4ai.watcher.watcher import Watcher


def _ring_size(text: str) -> int:
    try:
        size = int(text)
    except ValueError as exc:
        raise argparse.ArgumentTypeError(f"Invalid ring size: {text}") from exc
    if size < 0:
        raise argparse.ArgumentTypeError(f"Invalid ring size: {text} is below 0")
    return size


def main() -> None:
    parser = argparse.ArgumentParser(prog="python -m aoe4ai", description="Follow AoE4's logs and launch an Agent per game.")
    parser.add_argument("--agent-script", type=Path, required=True, help="The agent script to launch per agent seat")
    parser.add_argument("--agent-python", type=Path, required=True,
                        help="The Python that runs the agent script, e.g. its project's .venv Python")
    parser.add_argument("--documents-root", type=Path, default=config.DOCUMENTS_ROOT,
                        help="The game's Documents folder, holding LogFiles/ and Scratch/")
    parser.add_argument("--runs-dir", type=Path, default=config.RUNS_DIR, help="Where per-game Agent logs go")
    parser.add_argument("--ring-size", type=_ring_size, default=config.RING_SIZE,
                        help="Tick files in the recorder's ring, written to its datastore for the next game; 0 is no ring")
    args = parser.parse_args()
    Watcher(args.documents_root, args.runs_dir, args.ring_size, args.agent_script, args.agent_python).run()


if __name__ == "__main__":
    main()
