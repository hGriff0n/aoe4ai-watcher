"""IPC between the Watcher and its Agents: the wire format and message dispatch, shared by both
programs.

Messages are JSON objects `{'type': ..., ...}` sent with `send_bytes`/`recv_bytes` and dispatched
through a `Registry` of handlers by type. The Watcher listens on localhost
(`ipc_server.AgentServer`); each Agent connects (`ipc_client.AgentClient`) and sends `hello` on
every connect.
"""
from __future__ import annotations

import json
from multiprocessing.connection import Connection
from typing import Any, Callable, Dict, Tuple

Message = Dict[str, Any]
# Called with the message, then whatever the receiving side passes to `dispatch`
Handler = Callable[..., None]
Address = Tuple[str, int]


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

    def dispatch(self, msg: Message, *context: Any) -> None:
        handler = self._handlers.get(msg.get('type'))
        if handler is None:
            print(f"[{self._tag}] Ignored unknown message type={msg.get('type')}")
            return
        handler(msg, *context)
