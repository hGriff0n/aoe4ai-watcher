"""`WatcherIpcClient`: an agent script's link to the Watcher that launched it.

It parses the agent script contract's arguments, keeps the game's Facts, relays the Watcher's
messages to registered callbacks and owns the silence timeout.
"""
from __future__ import annotations

import argparse
import threading
import time
from datetime import datetime
from pathlib import Path
from typing import Any, Callable, Dict, List, Optional

from aoe4ai.gameshim.provider import TickProvider, TickSnapshot
from aoe4ai.watcher import facts as factlib
from aoe4ai.watcher.ipc import Address, Message, Registry, parse_address
from aoe4ai.watcher.ipc_client import AgentClient
from aoe4ai.watcher.watcher import Watcher, started_at_from

# Unpaused seconds without a live tick before the client ends the game as `silence`
SILENCE_TIMEOUT = 60.0
SEND_WAIT = 5.0  # longer than ipc_client.RECONNECT_DELAY, so one reconnect fits
POLL_SECONDS = 0.5

add_fact_arguments = factlib.add_fact_arguments
MessageCallback = Callable[[Message], None]


def add_arguments(parser: argparse.ArgumentParser) -> None:
    """Adds every argument the Watcher passes an agent script: the contract's, the recorder mod
    backend's `--game-dir` and the Facts."""
    parser.add_argument("--ipc", type=parse_address, required=True, help="The Watcher's host:port")
    parser.add_argument("--started-at", type=datetime.fromisoformat, required=True,
                        help="ISO time of the game's first MapGen line; the game's id in IPC")
    parser.add_argument("--agent-id", required=True, help="This agent's id within its game, agent_<seat>")
    parser.add_argument("--seat", type=int, required=True, help="The player this agent plays (the log's Player N)")
    parser.add_argument("--trace-dir", type=Path, help="This agent's own trace folder")
    parser.add_argument("--game-dir", type=Path,
                        help="The game's folder under the recorder's Scratch/aoe4ai, which the Watcher creates")
    add_fact_arguments(parser)


# A value for every Fact, so `example_launch_args` passes each one
EXAMPLE_FACTS: Dict[str, Any] = {
    'player': [factlib.Player(1, "a", "english", 1), factlib.Player(2, "b", "mongols", 2)],
    'local_player': 2, 'map_layout': "dry_arabia", 'map_biome': "b", 'map_size': "map_size_416",
    'game_speed': 2, 'win_conditions': ["conquest", "religious"], 'fog_of_war': 0, 'disable_command_send': True,
}


def example_launch_args(work_dir: Path, seat: int = 2) -> List[str]:
    """The arguments the Watcher passes an agent script, after the script's path, for a game with
    every Fact in `EXAMPLE_FACTS` set, built by the Watcher's own launch code. For a contract test
    in the agent's repo: its parser must accept them. Creates the game and trace folders it names
    under `work_dir`."""
    assert EXAMPLE_FACTS.keys() == factlib.fact_names(), "EXAMPLE_FACTS needs a value for every Fact"
    watcher = Watcher(work_dir, work_dir / "runs", agent_script=work_dir / "agent.py")
    started_at = started_at_from("07:28:18.265")
    trace_dir = work_dir / "runs" / f"agent_{seat}"
    trace_dir.mkdir(parents=True, exist_ok=True)
    return watcher.agent_args(started_at, watcher.backend.agent_args(started_at), EXAMPLE_FACTS, seat, trace_dir)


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

    def __init__(self, address: Address, game: str, agent_id: str, facts: Optional[Dict[str, Any]] = None,
                 silence_timeout: float = SILENCE_TIMEOUT):
        self.facts: Dict[str, Any] = dict(facts or {})
        self._callbacks: Dict[str, List[Callable]] = {}
        self._lock = threading.Lock()
        self._silence = _Silence(silence_timeout)
        self._over = threading.Event()
        self._ended = False
        registry = Registry("WatcherIpcClient")
        registry.on('facts', self._on_facts)
        registry.on('paused', lambda m: self._on_pause(m, True))
        registry.on('resumed', lambda m: self._on_pause(m, False))
        registry.on('player_killed', lambda m: self._fire('player_killed', m))
        registry.on('game_over', self._on_game_over)
        self._link = AgentClient(address, game, agent_id, registry)

    @staticmethod
    def from_args(args: argparse.Namespace, silence_timeout: float = SILENCE_TIMEOUT) -> WatcherIpcClient:
        """The client for arguments parsed with `add_arguments`."""
        return WatcherIpcClient(args.ipc, args.started_at.isoformat(), args.agent_id, factlib.facts_from_args(args),
                                silence_timeout)

    ###
    # Callbacks
    ###

    def on_facts(self, callback: Callable[[Dict[str, Any]], None]) -> None:
        """Called with the Facts a `facts` message brought, after they're merged into `facts`."""
        self._register('facts', callback)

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
        ticks.on_new_tick(self._on_tick)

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

    def _on_facts(self, msg: Message) -> None:
        try:
            found = factlib.parse_facts_message(msg)
        except Exception as exc:
            print(f"[WatcherIpcClient] Skipped bad facts message error={exc}")
            return
        self.facts |= found
        self._fire('facts', found)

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
