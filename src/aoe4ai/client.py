"""`WatcherIpcClient`: an agent script's link to the Watcher that launched it.

It parses the agent script contract's arguments, keeps the game's SessionState, relays the Watcher's
messages to registered callbacks and owns the silence timeout.
"""
from __future__ import annotations

import argparse
import re
import threading
import time
from dataclasses import dataclass
from datetime import datetime
from pathlib import Path
from typing import Any, Callable, Dict, List, Optional

import yaml

from aoe4ai.gameshim.provider import TickProvider, TickSnapshot
from aoe4ai.gameshim.shim import NULL_SEAT, AgentMode
from aoe4ai.watcher import session_state as statelib
from aoe4ai.watcher.ipc import Address, Message, Registry, parse_address
from aoe4ai.watcher.ipc_client import AgentClient

# Unpaused seconds without a live tick before the client ends the game as `silence`
SILENCE_TIMEOUT = 60.0
SEND_WAIT = 5.0  # longer than ipc_client.RECONNECT_DELAY, so one reconnect fits
POLL_SECONDS = 0.5

add_session_state_args = statelib.add_session_state_args
MessageCallback = Callable[[Message], None]


def add_watcher_args(parser: argparse.ArgumentParser) -> None:
    """Adds every argument the Watcher passes an agent script: the contract's, the recorder mod
    backend's `--game-dir` and the SessionState."""
    parser.add_argument("--ipc", type=parse_address, required=True, help="The Watcher's host:port")
    parser.add_argument("--started-at", type=datetime.fromisoformat, required=True,
                        help="ISO time of the game's first MapGen line; the game's id in IPC")
    parser.add_argument("--agent-id", required=True, help="This agent's id within its game, agent_<seat>")
    parser.add_argument("--seat", type=int, required=True, help="The player this agent plays, by lobby slot from 1")
    parser.add_argument("--trace-dir", type=Path, help="This agent's own trace folder")
    parser.add_argument("--game-dir", type=Path,
                        help="The game's folder under the recorder's Scratch/aoe4ai, which the Watcher creates")
    parser.add_argument("--config-file", type=Path,
                        help="The Watcher's config file, given when it was started with one; its `agent` section "
                             "holds this agent script's own options (`get_agent_config`)")
    add_session_state_args(parser)


@dataclass
class AgentState:
    """The raw facts about this agent that the agent config's templates are filled from. A field
    left None leaves the templates that read it as written."""
    seat: Optional[int] = None
    agent_id: Optional[str] = None

    @staticmethod
    def assemble(args: argparse.Namespace) -> AgentState:
        """The state from what the agent knows: the arguments parsed with `add_watcher_args`."""
        return AgentState(seat=args.seat, agent_id=args.agent_id)


# `{KEY}` in an agent config string value becomes str(fn(state)); a None result, or a key not here,
# leaves it as written
TEMPLATES: Dict[str, Callable[[AgentState], Any]] = {
    'AGENT_ID': lambda state: "null" if state.seat == NULL_SEAT else state.seat,  # agent_null
}
_TEMPLATE = re.compile(r"\{(\w+)\}")


def get_agent_config(config_file: Optional[Path], state: Optional[AgentState] = None) -> Dict[str, Any]:
    """The `agent` section of the Watcher's config file (`--config-file`): the agent script's own
    options, with every `{KEY}` of `TEMPLATES` in its string values, nested ones included, filled
    from `state`. `"agent_{AGENT_ID}"` is `"agent_1"` for seat 1. {} without a file or a section."""
    if config_file is None:
        return {}
    data = yaml.safe_load(config_file.read_text(encoding="utf-8")) or {}
    return _fill(dict(data.get('agent') or {}), state or AgentState(), {})


def _fill(value: Any, state: AgentState, memo: Dict[str, Any]) -> Any:
    """`value` with the templates in every string inside it filled. A string that is one template
    becomes its value as is (`"{AGENT_ID}"` is the int 1); within a longer string it becomes str().
    Each template's callable runs only when a string uses it, once; `memo` keeps its value."""
    if isinstance(value, str):
        whole = _TEMPLATE.fullmatch(value)
        if whole:
            found = _template_value(whole.group(1), state, memo)
            return value if found is None else found
        return _TEMPLATE.sub(lambda match: _template_text(match, state, memo), value)
    if isinstance(value, dict):
        return {k: _fill(v, state, memo) for k, v in value.items()}
    if isinstance(value, list):
        return [_fill(v, state, memo) for v in value]
    return value


def _template_value(key: str, state: AgentState, memo: Dict[str, Any]) -> Any:
    """`key`'s value for `state`, None when it has none or isn't in `TEMPLATES`."""
    if key not in memo:
        fn = TEMPLATES.get(key)
        memo[key] = fn(state) if fn else None
    return memo[key]


def _template_text(match: re.Match, state: AgentState, memo: Dict[str, Any]) -> str:
    found = _template_value(match.group(1), state, memo)
    return match.group(0) if found is None else str(found)


class _Silence:
    """Counts unpaused wall-clock time since the last live tick. Nothing counts before the first
    one, so loading and fast-forwarding, however long, never run it out."""

    def __init__(self, timeout: float):
        self._timeout = timeout
        self._left = timeout
        self._at: Optional[float] = None  # None until the first live tick
        self._paused = False
        self._lock = threading.Lock()

    def _advance(self) -> None:
        if self._at is None:
            return
        now = time.monotonic()
        if not self._paused:
            self._left -= now - self._at
        self._at = now

    def tick(self) -> None:
        with self._lock:
            self._at = time.monotonic()
            self._left = self._timeout

    def pause(self, paused: bool) -> None:
        with self._lock:
            self._advance()
            self._paused = paused

    def expired(self) -> bool:
        with self._lock:
            self._advance()
            return self._left <= 0


class WatcherIpcClient:
    """Connects to the Watcher at `address`, sending `hello` on every connect and reconnecting when
    the connection drops. Callbacks run on the client's own threads.

    The game is over, once, when the Watcher sends `game_over` or the silence timeout runs out;
    either way every `on_game_over` callback gets the message, and `wait()` returns."""

    def __init__(self, address: Address, game: str, agent_id: str, session_state: Optional[Dict[str, Any]] = None,
                 silence_timeout: float = SILENCE_TIMEOUT):
        self.session_state: Dict[str, Any] = dict(session_state or {})
        self._callbacks: Dict[str, List[Callable]] = {}
        self._lock = threading.Lock()
        self._silence = _Silence(silence_timeout)
        self._over = threading.Event()
        self._ended = False
        registry = Registry("WatcherIpcClient")
        registry.on('session_state', self._on_session_state)
        registry.on('paused', lambda m: self._on_pause(m, True))
        registry.on('resumed', lambda m: self._on_pause(m, False))
        registry.on('player_killed', lambda m: self._fire('player_killed', m))
        registry.on('game_over', self._on_game_over)
        self._link = AgentClient(address, game, agent_id, registry)

    @staticmethod
    def from_args(args: argparse.Namespace, silence_timeout: float = SILENCE_TIMEOUT) -> WatcherIpcClient:
        """The client for arguments parsed with `add_watcher_args`."""
        return WatcherIpcClient(args.ipc, args.started_at.isoformat(), args.agent_id, statelib.session_state_from_args(args),
                                silence_timeout)

    ###
    # Callbacks
    ###

    def on_session_state(self, callback: Callable[[Dict[str, Any]], None]) -> None:
        """Called with the keys a `session_state` message brought, after they're merged into `session_state`."""
        self._register('session_state', callback)

    def on_paused(self, callback: MessageCallback) -> None:
        self._register('paused', callback)

    def on_resumed(self, callback: MessageCallback) -> None:
        self._register('resumed', callback)

    def on_player_killed(self, callback: MessageCallback) -> None:
        self._register('player_killed', callback)

    def on_game_over(self, callback: MessageCallback) -> None:
        self._register('game_over', callback)

    def _register(self, kind: str, callback: Callable) -> None:
        with self._lock:
            self._callbacks.setdefault(kind, []).append(callback)

    def _fire(self, kind: str, arg: Any) -> None:
        with self._lock:
            callbacks = list(self._callbacks.get(kind, []))
        for callback in callbacks:
            callback(arg)

    ###
    # Running
    ###

    def watch(self, ticks: TickProvider) -> None:
        """Starts the silence timer from `ticks`' live ticks; fast-forwarding ones don't count."""
        ticks.on_new_tick(self._on_tick, observer=True)

    def start(self) -> None:
        self._link.start()
        threading.Thread(target=self._watch_silence, name="silence", daemon=True).start()

    def wait(self, timeout: Optional[float] = None) -> bool:
        """Blocks until the game is over; returns whether it is."""
        return self._over.wait(timeout)

    def stop(self) -> None:
        self._over.set()
        self._link.stop()

    def send_game_over(self, reason: str) -> bool:
        """Tells the Watcher this agent stops, waiting out a reconnect, then ends the game here as
        a Watcher `game_over` would. Returns whether it was sent; unsent, the Watcher sees the exit
        as `agent_exit` instead."""
        msg = {'type': 'game_over', 'at': datetime.now().isoformat(), 'reason': reason}
        end = time.monotonic() + SEND_WAIT
        sent = True
        while not self._link.send(msg):
            if time.monotonic() > end:
                print(f"[WatcherIpcClient] Watcher unreachable; unsent type=game_over reason={reason}")
                sent = False
                break
            time.sleep(0.1)
        self._end(msg)
        return sent

    def _on_tick(self, snapshot: TickSnapshot) -> None:
        if snapshot.tick is not None and not snapshot.fast_forwarding:
            self._silence.tick()

    def _watch_silence(self) -> None:
        while not self._over.wait(POLL_SECONDS):
            if self._silence.expired():
                # Covers a game that stopped writing ticks mid-game
                print("[WatcherIpcClient] No tick within the silence timeout; ending the game")
                self.send_game_over('silence')

    ###
    # Watcher messages
    ###

    def _on_session_state(self, msg: Message) -> None:
        try:
            found = statelib.parse_session_state_message(msg)
        except Exception as exc:
            print(f"[WatcherIpcClient] Skipped bad session_state message error={exc}")
            return
        mode = self.session_state.get('agent_mode', AgentMode.UNSPECIFIED)
        if found.get('agent_mode') not in (None, mode) and mode != AgentMode.UNSPECIFIED:
            # fixed for the game once given, as the Gameshim's mode is
            print(f"[WatcherIpcClient] Skipped agent_mode change; it is fixed for the game agent_mode={found.pop('agent_mode')}")
        self.session_state |= found
        self._fire('session_state', found)

    def _on_pause(self, msg: Message, paused: bool) -> None:
        self._silence.pause(paused)
        self._fire('paused' if paused else 'resumed', msg)

    def _on_game_over(self, msg: Message) -> None:
        self._end(msg)

    def _end(self, msg: Message) -> None:
        """Fires `on_game_over` once, then releases `wait()`."""
        with self._lock:
            if self._ended:
                return
            self._ended = True
        self._fire('game_over', msg)
        self._over.set()
