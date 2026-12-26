"""The Watcher: follows AoE4's logs and launches the agent script for each game run with the recorder."""
from __future__ import annotations

import argparse
from pathlib import Path
from typing import Any, Dict, List, Optional

import yaml

from aoe4ai import config
from aoe4ai.watcher.backend import RecorderModBackend
from aoe4ai.watcher.watcher import Watcher


def _ring_size(text: str) -> int:
    try:
        size = int(text)
    except ValueError as exc:
        raise argparse.ArgumentTypeError(f"Invalid ring size: {text}") from exc
    if size < 0:
        raise argparse.ArgumentTypeError(f"Invalid ring size: {text} is below 0")
    return size


def _path(text: str) -> Path:
    """The type of every path option. Flags and config file values both parse through it, so a
    relative path always means the same thing: from the directory the Watcher was started in."""
    return Path(text).resolve()


def _parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="python -m aoe4ai", description="Follow AoE4's logs and launch an Agent per game.")
    parser.add_argument("--config", type=_path,
                        help="A YAML file of option values, keyed by option name (agent_script or agent-script); "
                             "flags win over it; relative paths in both are from the starting directory")
    parser.add_argument("--agent-script", type=_path,
                        help="The agent script to launch per agent seat, run with `uv run` in its own project. Required, "
                             "here or in --config")
    parser.add_argument("--documents-root", type=_path, default=config.DOCUMENTS_ROOT,
                        help="The game's Documents folder, holding LogFiles/ and Scratch/")
    parser.add_argument("--data-dir", type=_path, default=config.DATA_DIR,
                        help="Where the Watcher writes its output: each Agent's trace folder goes under <data-dir>/runs/")
    parser.add_argument("--ring-size", type=_ring_size, default=config.RING_SIZE,
                        help="Tick files in the recorder's ring, written to its datastore for the next game; 0 is no ring")
    parser.add_argument("--disable-command-send", action="store_true",
                        help="Launch every agent with disable_command_send set in its SessionState: it traces its commands "
                             "without sending them, for games a human plays")
    parser.add_argument("--observer-mode", action="store_true",
                        help="Launch the seated agents with --agent-mode send_disabled: each runs and traces the commands "
                             "it would send without sending them, for games a human plays")
    parser.add_argument("--disable-tick-export", action="store_true",
                        help="Turn off the recorder's tick files, written to its datastore for the next game")
    parser.add_argument("--disable-command-scripts", action="store_true",
                        help="Turn off the recorder's command script runs, written to its datastore for the next game; "
                             "implies --disable-command-send")
    return parser


def _load_config(parser: argparse.ArgumentParser, path: Path) -> Dict[str, Any]:
    """The config file's values as parser defaults, each parsed with its option's type, as the
    flag would be. An unknown key or a bad value is a parser error, except under `agent`, the agent
    script's own section, which the Watcher leaves to the agent (`--config-file`)."""
    try:
        data = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
    except (OSError, yaml.YAMLError) as exc:
        parser.error(f"Invalid config file {path}: {exc}")
    if not isinstance(data, dict):
        parser.error(f"Invalid config file {path}: expected a mapping of option names to values")
    actions = {a.dest: a for a in parser._actions if a.dest not in ('help', 'config')}
    defaults = {}
    if not isinstance(data.get('agent', {}), dict):
        parser.error(f"Invalid config file {path}: agent must be a mapping of the agent script's options")
    for key, value in data.items():
        if key == 'agent':
            continue
        dest = str(key).replace("-", "_")
        action = actions.get(dest)
        if action is None:
            parser.error(f"Unknown option in config file {path}: {key}")
        try:
            defaults[dest] = action.type(str(value)) if action.type else value
        except (argparse.ArgumentTypeError, ValueError) as exc:
            parser.error(f"Invalid {key} in config file {path}: {exc}")
    return defaults


def parse_args(argv: Optional[List[str]] = None) -> argparse.Namespace:
    """The Watcher's options: flags, then `--config`'s values, then the defaults."""
    parser = _parser()
    known, _ = parser.parse_known_args(argv)
    if known.config is not None:
        parser.set_defaults(**_load_config(parser, known.config))
    args = parser.parse_args(argv)
    if args.agent_script is None:
        parser.error("--agent-script is required, as a flag or in --config")
    return args


def watcher_from_args(args: argparse.Namespace) -> Watcher:
    """The Watcher for parsed options; every value it passes its agents comes from these."""
    backend = RecorderModBackend(args.documents_root, args.ring_size, tick_export=not args.disable_tick_export,
                                 command_scripts=not args.disable_command_scripts)
    return Watcher(args.documents_root, args.data_dir / "runs", args.ring_size, args.agent_script, backend=backend,
                   # the recorder won't run the scripts, so the agents shouldn't write them
                   disable_command_send=args.disable_command_send or args.disable_command_scripts,
                   config_file=args.config, observer_mode=args.observer_mode)


def main() -> None:
    watcher_from_args(parse_args()).run()


if __name__ == "__main__":
    main()
