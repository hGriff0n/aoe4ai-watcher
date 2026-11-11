"""The Watcher's side of IPC: one listener serving every launched Agent."""
from __future__ import annotations

import subprocess
import threading
from dataclasses import dataclass, field
from multiprocessing.connection import Connection, Listener
from typing import Dict, List, Optional

from harness.gameshim.ipc import Address, Message, Registry, recv, send


@dataclass
class AgentHandle:
    """The Watcher's view of one launched Agent: its process, its connection and the messages
    queued while it is disconnected. `started_at` is its id."""
    started_at: str
    process: Optional[subprocess.Popen] = None
    conn: Optional[Connection] = None
    queue: List[Message] = field(default_factory=list)
    over: bool = False


class AgentServer:
    """Listens for Agents and sends each message to one of them, by id. Every Agent has its own
    connection and queue: messages for a disconnected Agent are queued and sent, in order, after
    its next `hello`.

    Received messages are dispatched with the sending Agent's `AgentHandle` as context.
    """

    def __init__(self, registry: Registry, address: Address = ("localhost", 0)):
        self._registry = registry
        self._listener = Listener(address)
        self._lock = threading.Lock()
        self.agents: Dict[str, AgentHandle] = {}
        threading.Thread(target=self._accept_loop, daemon=True).start()

    @property
    def address(self) -> Address:
        return self._listener.address

    def add(self, agent: AgentHandle) -> None:
        with self._lock:
            self.agents[agent.started_at] = agent

    def remove(self, started_at: str) -> None:
        """Forgets the Agent and closes its connection, dropping its queue."""
        with self._lock:
            agent = self.agents.pop(started_at, None)
        if agent is not None and agent.conn is not None:
            agent.conn.close()

    def send(self, started_at: str, msg: Message) -> None:
        with self._lock:
            agent = self.agents.get(started_at)
            if agent is None:
                print(f"[Watcher] Skipped message for unknown agent started_at={started_at} type={msg['type']}")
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
            agent = self.agents.get(hello.get('started_at')) if hello.get('type') == 'hello' else None
            if agent is None:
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
            self._registry.dispatch(msg, agent)
