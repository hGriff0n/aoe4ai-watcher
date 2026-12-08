"""The Watcher's side of IPC: one listener serving every launched Agent."""
from __future__ import annotations

import subprocess
import threading
from dataclasses import dataclass, field
from multiprocessing.connection import Connection, Listener
from typing import Dict, List, Optional

from aoe4ai.watcher.ipc import Address, Message, Registry, recv, send


@dataclass
class AgentHandle:
    """The Watcher's view of one launched Agent: its game, its process, its connection and the
    messages queued while it is disconnected. `id` is unique within the game and names its log file."""
    game: str
    id: str = "agent_1"
    process: Optional[subprocess.Popen] = None
    conn: Optional[Connection] = None
    queue: List[Message] = field(default_factory=list)
    over: bool = False
    over_at: Optional[float] = None  # time.monotonic() when the Watcher first saw it over


class AgentServer:
    """Listens for Agents and keeps them by game id. A message for a game goes to each of its
    Agents, and every Agent has its own connection and queue: messages for a disconnected Agent are
    queued and sent, in order, after its next `hello`.

    Received messages are dispatched with the sending Agent's `AgentHandle` as context.
    """

    def __init__(self, registry: Registry, address: Address = ("localhost", 0)):
        self._registry = registry
        self._listener = Listener(address)
        self._lock = threading.Lock()
        self.games: Dict[str, List[AgentHandle]] = {}
        threading.Thread(target=self._accept_loop, daemon=True).start()

    @property
    def address(self) -> Address:
        return self._listener.address

    def agents(self) -> List[AgentHandle]:
        with self._lock:
            return [agent for agents in self.games.values() for agent in agents]

    def add(self, agent: AgentHandle) -> None:
        with self._lock:
            self.games.setdefault(agent.game, []).append(agent)

    def remove(self, agent: AgentHandle) -> None:
        """Forgets the Agent and closes its connection, dropping its queue. A game with no Agents
        left is forgotten too."""
        with self._lock:
            agents = self.games.get(agent.game, [])
            if agent in agents:
                agents.remove(agent)
            if not agents:
                self.games.pop(agent.game, None)
        if agent.conn is not None:
            agent.conn.close()

    def send(self, game: str, msg: Message) -> None:
        with self._lock:
            agents = self.games.get(game)
            if not agents:
                print(f"[Watcher] Skipped message for unknown game={game} type={msg['type']}")
                return
            for agent in agents:
                self._send_to(agent, msg)

    def send_to(self, agent: AgentHandle, msg: Message) -> None:
        with self._lock:
            self._send_to(agent, msg)

    def _send_to(self, agent: AgentHandle, msg: Message) -> None:
        if agent.conn is not None:
            try:
                send(agent.conn, msg)
                return
            except OSError:
                print(f"[Watcher] Lost agent game={agent.game} agent={agent.id}")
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
            agents = self.games.get(hello.get('game'), []) if hello.get('type') == 'hello' else []
            agent = next((a for a in agents if a.id == hello.get('agent')), None)
            if agent is None:
                print(f"[Watcher] Refused connection hello={hello}")
                conn.close()
                return
            print(f"[Watcher] Agent connected game={agent.game} agent={agent.id} queued={len(agent.queue)}")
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
                print(f"[Watcher] Agent disconnected game={agent.game} agent={agent.id}")
                agent.conn = None

    def _receive(self, conn: Connection, agent: AgentHandle) -> None:
        while True:
            try:
                msg = recv(conn)
            except (EOFError, OSError, ValueError):
                return
            self._registry.dispatch(msg, agent)
