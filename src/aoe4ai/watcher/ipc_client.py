"""The Agent's side of IPC: its connection to the Watcher."""
from __future__ import annotations

import threading
import time
from multiprocessing.connection import Client, Connection
from typing import Optional

from harness.gameshim.ipc import Address, Message, Registry, format_address, recv, send

RECONNECT_DELAY = 1.0


class AgentClient:
    """The Agent's connection to the Watcher. Reconnects when it drops, sending `hello` again."""

    def __init__(self, address: Address, game: str, agent: str, registry: Registry):
        self._address = address
        self._hello = {'type': 'hello', 'game': game, 'agent': agent}
        self._registry = registry
        self._conn: Optional[Connection] = None
        self._lock = threading.Lock()
        self._stopped = False

    def start(self) -> None:
        threading.Thread(target=self._loop, daemon=True).start()

    def send(self, msg: Message) -> bool:
        """Sends now if connected; returns whether it was sent."""
        with self._lock:
            if self._conn is None:
                return False
            try:
                send(self._conn, msg)
                return True
            except OSError:
                return False

    def stop(self) -> None:
        self._stopped = True
        with self._lock:
            if self._conn is not None:
                self._conn.close()

    def _loop(self) -> None:
        while not self._stopped:
            try:
                conn = Client(self._address)
                send(conn, self._hello)
            except OSError as exc:
                print(f"[Agent] Watcher unreachable address={format_address(self._address)} error={exc!r}")
                time.sleep(RECONNECT_DELAY)
                continue
            with self._lock:
                self._conn = conn
            print("[Agent] Connected to Watcher")
            # recv blocks until a message arrives; stop() closes conn, which ends this loop
            while True:
                try:
                    msg = recv(conn)
                except (EOFError, OSError, ValueError):
                    break
                self._registry.dispatch(msg)
            with self._lock:
                self._conn = None
            if not self._stopped:
                print("[Agent] Lost Watcher; reconnecting")
                time.sleep(RECONNECT_DELAY)
