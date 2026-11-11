"""The Watcher: tails AoE4's `warnings.log` through a `Session`, launches an Agent per game and
relays game-level signals to it.

It keeps a table of every Agent process still running, by game id (the game's `started_at`), each
Agent with its own IPC connection and queue, so an Agent left over from an earlier game is closed
rather than lost. Only one game runs at a time: `Session` messages go to the newest game.
"""
from __future__ import annotations

import subprocess
import sys
import time
from datetime import datetime, timedelta
from pathlib import Path
from typing import Any, Dict, List, Optional, Set

from harness.gameshim import facts as factlib
from harness.gameshim.ipc import Message, Registry, format_address
from harness.gameshim.ipc_server import AgentHandle, AgentServer
from harness.gameshim.session import Session

POLL_SECONDS = 0.25
AGENT_SCRIPT = Path(__file__).resolve().parents[2] / "aoe4_agent.py"


def _detached() -> Dict[str, Any]:
    if sys.platform == "win32":
        return {'creationflags': subprocess.DETACHED_PROCESS | subprocess.CREATE_NEW_PROCESS_GROUP}
    return {'start_new_session': True}


def started_at_from(at: Optional[str], now: Optional[datetime] = None) -> datetime:
    """A log timestamp (time of day only) as the latest datetime at or before now.

    The Watcher reads lines as they are written, so a time later than now was logged yesterday,
    before midnight."""
    now = now or datetime.now()
    if at is None:
        return now
    started = datetime.combine(now.date(), datetime.strptime(at, "%H:%M:%S.%f").time())
    return started - timedelta(days=1) if started > now else started


class Watcher:
    def __init__(self, documents_root: Path, runs_dir: Path):
        self._log = documents_root / "warnings.log"
        self._logfiles = documents_root / "LogFiles"
        self._recorder_root = documents_root / "Scratch" / "aoe4ai"
        self._runs_dir = runs_dir
        registry = Registry("Watcher")
        registry.on('game_over', self._on_agent_game_over)
        self._server = AgentServer(registry)
        self.session = Session(launch=self._launch, emit=self._send, datacrc=self._read_datacrc)
        self._current: Optional[str] = None  # the newest game's id, which Session messages go to
        self._sessions: Optional[Set[str]] = None  # LogFiles/AoE4_* folders seen
        self._started_at: Optional[datetime] = None
        self._pos = 0
        self._ino: Optional[int] = None
        self._partial = b""

    def run(self) -> None:
        print(f"[Watcher] Watching log={self._log} ipc={format_address(self._server.address)}")
        while True:
            self._check_new_session()
            for line in self._read_lines():
                self.session.feed(line)
            self._check_agents()
            time.sleep(POLL_SECONDS)

    ###
    # Tailing
    ###

    def _read_lines(self) -> List[str]:
        # The game rewrites warnings.log when the client restarts. Whether that's a new file or a
        # truncation is untested, so a new inode and a shrink both mean a restart.
        try:
            st = self._log.stat()
        except FileNotFoundError:
            return []
        if self._ino is None:
            print("[Watcher] Tailing from the end")
            self.session.prime(self._log.read_text(encoding="utf-8", errors="replace"))
            self._ino, self._pos = st.st_ino, st.st_size
            return []
        if st.st_ino != self._ino or st.st_size < self._pos:
            print("[Watcher] Log replaced; game restarted")
            self.session.restart()
            self._ino, self._pos, self._partial = st.st_ino, 0, b""
        if st.st_size == self._pos:
            return []
        with open(self._log, "rb") as f:
            f.seek(self._pos)
            data = self._partial + f.read()
            self._pos = f.tell()
        *lines, self._partial = data.split(b"\n")
        return [line.decode("utf-8", errors="replace") for line in lines]

    def _check_new_session(self) -> None:
        """A new `LogFiles/AoE4_<session>` folder means the game client restarted. A fallback for
        a rewrite of warnings.log that `_read_lines` misses."""
        # ponytail: only ends the running game and leaves the tail position to _read_lines, since
        # whether the folder or the rewritten log appears first is untested.
        found = {p.name for p in self._logfiles.glob("AoE4_*")}
        new = found - self._sessions if self._sessions is not None else set()
        self._sessions = found
        if new:
            print(f"[Watcher] New game session folder={sorted(new)}; game restarted")
            self.session.restart()

    def _read_datacrc(self) -> Optional[str]:
        """The newest DataCRCNNN.txt, if it was written for the current game."""
        files = list(self._logfiles.glob("*/DataCRC*.txt"))
        if not files:
            return None
        newest = max(files, key=lambda p: p.stat().st_mtime)
        if self._started_at and datetime.fromtimestamp(newest.stat().st_mtime) < self._started_at:
            return None
        return newest.read_text(encoding="utf-8", errors="replace")

    ###
    # Agents
    ###

    def _launch(self, facts: Dict[str, Any], at: Optional[str]) -> None:
        self._close_agents(at)
        started_at = started_at_from(at)
        self._started_at = started_at
        argv = [sys.executable, "-u", str(AGENT_SCRIPT),
                "--recorder-root", str(self._recorder_root),
                "--started-at", started_at.isoformat(),
                "--ipc", format_address(self._server.address)] + factlib.to_args(facts)
        self._runs_dir.mkdir(parents=True, exist_ok=True)
        log_path = self._runs_dir / f"{started_at:%Y-%m-%d_%H-%M-%S}.log"
        with open(log_path, "wb") as out:
            process = subprocess.Popen(argv, stdout=out, stderr=subprocess.STDOUT, stdin=subprocess.DEVNULL,
                                       close_fds=True, **_detached())
        print(f"[Watcher] Launched agent pid={process.pid} log={log_path}")
        agent = AgentHandle(game=started_at.isoformat(), process=process)
        self._server.add(agent)
        self._current = agent.game

    def _close_agents(self, at: Optional[str]) -> None:
        """Sends `game_over` `superseded` to every Agent whose game isn't over, so a new game starts
        with no Agent still playing. A disconnected one gets it on reconnect."""
        for agent in self._server.agents():
            if not agent.over:
                self._send_over(agent, {'type': 'game_over', 'at': at, 'reason': 'superseded'})

    def _send(self, msg: Message) -> None:
        """Session's emit: sends to the current game's Agents."""
        agents = [a for a in self._server.agents() if a.game == self._current]
        if not agents:
            return
        if msg['type'] != 'game_over':
            self._server.send(self._current, msg)
            return
        for agent in agents:
            self._send_over(agent, msg)

    def _send_over(self, agent: AgentHandle, msg: Message) -> None:
        agent.over = True
        print(f"[Watcher] game_over reason={msg['reason']} game={agent.game}")
        self._server.send_to(agent, msg)

    def _on_agent_game_over(self, msg: Message, agent: AgentHandle) -> None:
        agent.over = True
        print(f"[Watcher] Agent sent game_over reason={msg.get('reason')} game={agent.game}")

    def _check_agents(self) -> None:
        """Drops every Agent whose process has exited."""
        for agent in self._server.agents():
            if agent.process is None or agent.process.poll() is None:
                continue
            if not agent.over:
                # An Agent that exits mid-game is its player disconnecting, which ends the game.
                # Ending the match in AoE4 belongs to the Command channel.
                agent.over = True
                print(f"[Watcher] game_over reason=agent_exit game={agent.game} "
                      f"code={agent.process.returncode}")
            print(f"[Watcher] Agent exited game={agent.game}")
            self._server.remove(agent)
