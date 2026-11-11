"""Entry point for the harness: `watch` runs the Watcher, `play` runs one game's Agent."""
import argparse
from datetime import datetime
from pathlib import Path

from harness import config
from harness.agent import Agent
from harness.gameshim import facts as factlib
from harness.gameshim.ipc import parse_address
from harness.gameshim.session import Watcher


def watch(args: argparse.Namespace) -> None:
    Watcher(args.documents_root, args.runs_dir).run()


def play(args: argparse.Namespace) -> None:
    agent = Agent(factlib.facts_from_args(args), args.recorder_root, args.started_at, args.ipc, args.silence_timeout)
    agent.run()


def main() -> None:
    parser = argparse.ArgumentParser(prog="aoe4-harness", description="Run the AoE4 Agent harness.")
    sub = parser.add_subparsers(required=True)

    p = sub.add_parser("watch", help="Follow AoE4's logs and launch an Agent per game")
    p.add_argument("--documents-root", type=Path, default=config.DOCUMENTS_ROOT,
                   help="The game's Documents folder, holding warnings.log")
    p.add_argument("--runs-dir", type=Path, default=config.RUNS_DIR, help="Where per-game Agent logs go")
    p.set_defaults(func=watch)

    p = sub.add_parser("play", help="Play one game (launched by the Watcher)")
    factlib.add_fact_arguments(p)
    p.add_argument("--recorder-root", type=Path, required=True, help="The recorder's Scratch/aoe4ai folder")
    p.add_argument("--started-at", type=datetime.fromisoformat, required=True,
                   help="ISO time of the game's first MapGen line")
    p.add_argument("--ipc", type=parse_address, required=True, help="The Watcher's host:port")
    p.add_argument("--silence-timeout", type=float, default=config.SILENCE_TIMEOUT,
                   help="Unpaused seconds without a tick before the Agent stops")
    p.set_defaults(func=play)

    args = parser.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
