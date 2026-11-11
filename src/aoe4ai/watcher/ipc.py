"""IPC between the Watcher and its Agents, shared by both programs.

Messages are JSON objects `{'type': ..., ...}` sent with `send_bytes`/`recv_bytes` and dispatched
through a `Registry` of handlers by type. The Watcher listens on localhost (`AgentServer`); each
Agent connects (`AgentClient`) and sends `hello` on every connect.
"""
from __future__ import annotations

import json
import subprocess
import threading
import time
from dataclasses import dataclass, field
from multiprocessing.connection import Client, Connection, Listener
from typing import Any, Callable, Dict, List, Optional, Tuple

Message = Dict[str, Any]
Handler = Callable[[Message], None]
Address = Tuple[str, int]

RECONNECT_DELAY = 1.0


def send(conn: Connection, msg: Message) -> None:
    conn.send_bytes(json.dumps(msg).encode("utf-8"))


def recv(conn: Connection) -> Message:
    """Inverse of `send`."""
    return json.loads(conn.recv_bytes().decode("utf-8"))


def parse_address(raw: str) -> Address:
    """`host:port` to an address. Inverse of `format_address`."""
    host, _, port = raw.rpartition(":")
    return host, int(port)


def format_address(address: Address) -> str:
    return f"{address[0]}:{address[1]}"


class Registry:
    """Message handlers by `type`. An unknown type is logged and ignored."""

    def __init__(self, tag: str):
        self._tag = tag
        self._handlers: Dict[str, Handler] = {}

    def on(self, kind: str, handler: Handler) -> None:
        self._handlers[kind] = handler

    def dispatch(self, msg: Message) -> None:
        handler = self._handlers.get(msg.get('type'))
        if handler is None:
            print(f"[{self._tag}] Ignored unknown message type={msg.get('type')}")
            return
        handler(msg)


###
# Watcher side
###

@dataclass
class AgentHandle:
    """The Watcher's view of one launched Agent: its process, its connection and the messages
    queued while it is disconnected."""
    started_at: str
    process: Optional[subprocess.Popen] = None
    conn: Optional[Connection] = None
    queue: List[Message] = field(default_factory=list)
    over: bool = False


class AgentServer:
    """Listens for Agents. Messages for the current Agent are queued while it is disconnected and
    sent, in order, after its next `hello`."""

    def __init__(self, registry: Registry, address: Address = ("localhost", 0)):
        self._registry = registry
        self._listener = Listener(address)
        self._lock = threading.Lock()
        self.agent: Optional[AgentHandle] = None
        threading.Thread(target=self._accept_loop, daemon=True).start()

    @property
    def address(self) -> Address:
        return self._listener.address

    def track(self, agent: AgentHandle) -> None:
        """Makes `agent` the current Agent; messages are sent to it from now on."""
        with self._lock:
            self.agent = agent

    def send(self, msg: Message) -> None:
        with self._lock:
            agent = self.agent
            if agent is None:
                return
            if agent.conn is not None:
                try:
                    send(agent.conn, msg)
                    return
                except OSError:
                    print(f"[Watcher] Lost agent started_at={agent.started_at}")
                    agent.conn = None
            agent.queue.append(msg)

    def _accept_loop(self) -> None:
        while True:
            try:
                conn = self._listener.accept()
            except OSError:
                return
            threading.Thread(target=self._serve, args=(conn,), daemon=True).start()

    def _serve(self, conn: Connection) -> None:
        try:
            hello = recv(conn)
        except (EOFError, OSError, ValueError):
            conn.close()
            return
        with self._lock:
            agent = self.agent
            if hello.get('type') != 'hello' or agent is None or hello.get('started_at') != agent.started_at:
                print(f"[Watcher] Refused connection hello={hello}")
                conn.close()
                return
            print(f"[Watcher] Agent connected started_at={agent.started_at} queued={len(agent.queue)}")
            agent.conn = conn
            try:
                for msg in agent.queue:
                    send(conn, msg)
                agent.queue.clear()
            except OSError:
                agent.conn = None
                return
        self._receive(conn, agent)
        with self._lock:
            if agent.conn is conn:
                print(f"[Watcher] Agent disconnected started_at={agent.started_at}")
                agent.conn = None

    def _receive(self, conn: Connection, agent: AgentHandle) -> None:
        while True:
            try:
                msg = recv(conn)
            except (EOFError, OSError, ValueError):
                return
            # A superseded Agent's messages are about a game the Watcher no longer follows
            if self.agent is agent:
                self._registry.dispatch(msg)


###
# Agent side
###

class AgentClient:
    """The Agent's connection to the Watcher. Reconnects when it drops, sending `hello` again."""

    def __init__(self, address: Address, started_at: str, registry: Registry):
        self._address = address
        self._started_at = started_at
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
                send(conn, {'type': 'hello', 'started_at': self._started_at})
            except OSError as exc:
                print(f"[Agent] Watcher unreachable address={format_address(self._address)} error={exc!r}")
                time.sleep(RECONNECT_DELAY)
                continue
            with self._lock:
                self._conn = conn
            print("[Agent] Connected to Watcher")
            while not self._stopped:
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
