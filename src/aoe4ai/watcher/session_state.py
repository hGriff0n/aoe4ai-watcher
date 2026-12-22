"""SessionState: what the native logs say about a game that the Agent uses, as a dict keyed by dest name.

Every SessionState key is a named `aoe4_agent.py` argument, and can also arrive later in an IPC `session_state` message keyed
by the argument's dest name (`map_layout`). Both go through the same argparse `type=` parsers, so
the Agent treats a key the same whichever way it arrived.
"""
from __future__ import annotations

import argparse
import json
from dataclasses import asdict, dataclass
from typing import Any, Dict, List, Optional

from aoe4ai.gameshim.shim import AgentMode


@dataclass
class Player:
    """One `Player N (team T): <name>, <civ>` line. `id` is the log's player number N,
    `player_id` the game's own ID for the player, the key of the recorder's tick `players`; None
    when the Watcher couldn't find it."""
    id: int
    name: str
    civ: str
    team: int
    player_id: Optional[str] = None

    @staticmethod
    def parse_arg(raw: str) -> Player:
        try:
            data = json.loads(raw)
        except json.JSONDecodeError as exc:
            raise argparse.ArgumentTypeError(f"Invalid player JSON: {exc}") from exc
        if not isinstance(data, dict):
            raise argparse.ArgumentTypeError(f"Player must be an object: {raw}")
        for key, kind in (('id', int), ('name', str), ('civ', str), ('team', int)):
            value = data.get(key)
            if not isinstance(value, kind) or isinstance(value, bool):
                raise argparse.ArgumentTypeError(f"Player field {key} must be {kind.__name__}: {raw}")
        player_id = data.get('player_id')
        if player_id is not None and not isinstance(player_id, str):
            raise argparse.ArgumentTypeError(f"Player field player_id must be str: {raw}")
        return Player(id=data['id'], name=data['name'], civ=data['civ'], team=data['team'], player_id=player_id)

    def to_arg(self) -> str:
        """Inverse of `parse_arg`."""
        return json.dumps(asdict(self))


def _names(raw: str) -> List[str]:
    names = [n.strip() for n in raw.split(",") if n.strip()]
    if not names:
        raise argparse.ArgumentTypeError(f"Expected a comma-separated list: {raw!r}")
    return names


def _flag(raw: str) -> bool:
    if raw.lower() in ("true", "1"):
        return True
    if raw.lower() in ("false", "0"):
        return False
    raise argparse.ArgumentTypeError(f"Expected true or false: {raw!r}")


def add_session_state_args(parser: argparse.ArgumentParser) -> None:
    """Adds one argument per SessionState key. A key is added here when the Agent first uses it."""
    parser.add_argument("--player", type=Player.parse_arg, action="append",
                        help='One per player: {"id": 2, "name": "...", "civ": "english", "team": 1, "player_id": "1003"}')
    parser.add_argument("--local-player", type=int, help="The --player id of the human at this machine")
    parser.add_argument("--map-layout", help="MapGen layout, e.g. dry_arabia")
    parser.add_argument("--map-biome", help="MapGen biome")
    parser.add_argument("--map-size", help="MapGen size, e.g. map_size_416")
    parser.add_argument("--game-speed", type=int, help="DataCRC option_gamespeed (the Simrate)")
    parser.add_argument("--win-conditions", type=_names, help="Enabled win conditions, comma-separated")
    parser.add_argument("--fog-of-war", type=int, help="DataCRC option_fow")
    parser.add_argument("--disable-command-send", type=_flag, nargs="?", const=True,
                        help="Trace command batches without sending them, for a seat a human plays; "
                             "true when given without a value")
    parser.add_argument("--agent-mode", type=AgentMode, choices=list(AgentMode),
                        help="full: run the agent; send_disabled: run it, tracing its commands unsent; null: only read "
                             "and log the game (aoe4ai.gameshim.shim.AgentMode). Fixed for the game once given")


def _state_actions() -> Dict[str, argparse.Action]:
    parser = argparse.ArgumentParser(add_help=False)
    add_session_state_args(parser)
    return {a.dest: a for a in parser._actions}


_ACTIONS = _state_actions()


def _force_string(value: Any) -> str:
    """A message value in its argument form: a list as the comma-separated list its argument takes."""
    if isinstance(value, str):
        return value
    if isinstance(value, list):
        return ",".join(map(str, value))
    return json.dumps(value)


def parse_session_state_message(msg: Dict[str, Any]) -> Dict[str, Any]:
    """Parses a `session_state` message's SessionState with the argument parsers; unknown keys are logged and skipped.

    Raises:
        argparse.ArgumentTypeError: a value fails its parser.
    """
    state = {}
    for name, value in msg.items():
        if name == 'type':
            continue
        action = _ACTIONS.get(name)
        if action is None:
            print(f"[SessionState] Skipped unknown key={name}")
            continue
        parse = action.type or str
        if isinstance(action, argparse._AppendAction):
            state[name] = [parse(_force_string(v)) for v in value]
        else:
            state[name] = parse(_force_string(value))
    return state


def session_state_from_args(args: argparse.Namespace) -> Dict[str, Any]:
    """The SessionState given on the command line, without the unset ones."""
    return {name: getattr(args, name) for name in _ACTIONS if getattr(args, name, None) is not None}


def to_message(state: Dict[str, Any]) -> Dict[str, Any]:
    """Inverse of `parse_session_state_message`: JSON-ready SessionState for a `session_state` message."""
    return {name: [asdict(p) for p in value] if name == 'player' else value for name, value in state.items()}


def to_args(state: Dict[str, Any]) -> List[str]:
    """Inverse of `session_state_from_args`: the `aoe4_agent.py` arguments for this SessionState."""
    argv = []
    for name, value in state.items():
        flag = "--" + name.replace("_", "-")
        if name == 'player':
            argv += [x for p in value for x in (flag, p.to_arg())]
        elif isinstance(value, list):
            argv += [flag, ",".join(value)]
        else:
            argv += [flag, str(value)]
    return argv
