"""The Watcher: tails AoE4's log through a `Session`, launches an Agent per agent seat of each
game and relays game-level signals to them.

It keeps a table of every Agent process still running, by game id (the game's `started_at`), each
Agent with its own IPC connection and queue, so an Agent left over from an earlier game is closed
rather than lost. Only one game runs at a time: `Session` messages go to the newest game.
"""
from __future__ import annotations

import os
import signal
import subprocess
import sys
import time
from datetime import datetime, timedelta
from pathlib import Path
from typing import Any, BinaryIO, Dict, List, Optional, Set

from aoe4ai import config
from aoe4ai.gameshim.shim import AgentMode
from aoe4ai.watcher import session_state as statelib
from aoe4ai.watcher.backend import GameBackend, RecorderModBackend
from aoe4ai.watcher.ipc import Message, Registry, format_address
from aoe4ai.watcher.ipc_server import AgentHandle, AgentServer
from aoe4ai.watcher.session import Session

POLL_SECONDS = 0.25
# Seconds an Agent gets to exit once its game is over, or once the Watcher stops, before the
# Watcher kills it and its children.
AGENT_EXIT_GRACE = 30.0
# The null agent's --seat: no player. It reads and logs the whole game, unfiltered, and plays no seat
NULL_SEAT = 0


def _detached() -> Dict[str, Any]:
    if sys.platform == "win32":
        # Not DETACHED_PROCESS: a venv's python.exe is a launcher, and the Python it starts opens a
        # console window of its own when its parent has none. CREATE_NO_WINDOW gives both a hidden one.
        return {'creationflags': subprocess.CREATE_NO_WINDOW | subprocess.CREATE_NEW_PROCESS_GROUP}
    return {'start_new_session': True}


def _kill_tree(process: subprocess.Popen) -> None:
    """Kills the Agent's process and its children: under `uv run`, the venv launcher and the
    Python it starts, which killing uv alone leaves running."""
    if sys.platform == "win32":
        subprocess.run(["taskkill", "/T", "/F", "/PID", str(process.pid)], capture_output=True)
    else:
        os.killpg(process.pid, signal.SIGKILL)  # its own session from _detached, so its own group


def _kill_agents_with_watcher() -> None:
    """Puts the Watcher in a Windows job that kills every process in it when its last handle
    closes. Agents are launched into it, so a Watcher that is killed, crashes or has its console
    closed takes its Agents with it."""
    import ctypes
    from ctypes import wintypes

    class IoCounters(ctypes.Structure):
        _fields_ = [(name, ctypes.c_ulonglong) for name in (
            "ReadOperationCount", "WriteOperationCount", "OtherOperationCount",
            "ReadTransferCount", "WriteTransferCount", "OtherTransferCount")]

    class BasicLimits(ctypes.Structure):
        _fields_ = [("PerProcessUserTimeLimit", ctypes.c_int64), ("PerJobUserTimeLimit", ctypes.c_int64),
                    ("LimitFlags", wintypes.DWORD), ("MinimumWorkingSetSize", ctypes.c_size_t),
                    ("MaximumWorkingSetSize", ctypes.c_size_t), ("ActiveProcessLimit", wintypes.DWORD),
                    ("Affinity", ctypes.c_size_t), ("PriorityClass", wintypes.DWORD),
                    ("SchedulingClass", wintypes.DWORD)]

    class ExtendedLimits(ctypes.Structure):
        _fields_ = [("BasicLimitInformation", BasicLimits), ("IoInfo", IoCounters),
                    ("ProcessMemoryLimit", ctypes.c_size_t), ("JobMemoryLimit", ctypes.c_size_t),
                    ("PeakProcessMemoryUsed", ctypes.c_size_t), ("PeakJobMemoryUsed", ctypes.c_size_t)]

    kernel32 = ctypes.WinDLL("kernel32", use_last_error=True)
    kernel32.CreateJobObjectW.restype = wintypes.HANDLE
    kernel32.GetCurrentProcess.restype = wintypes.HANDLE
    kernel32.SetInformationJobObject.argtypes = [wintypes.HANDLE, ctypes.c_int, ctypes.c_void_p, wintypes.DWORD]
    kernel32.AssignProcessToJobObject.argtypes = [wintypes.HANDLE, wintypes.HANDLE]
    job = kernel32.CreateJobObjectW(None, None)  # never closed: the Watcher's exit closes it
    limits = ExtendedLimits()
    limits.BasicLimitInformation.LimitFlags = 0x2000  # JOB_OBJECT_LIMIT_KILL_ON_JOB_CLOSE
    if not (job and kernel32.SetInformationJobObject(job, 9, ctypes.byref(limits), ctypes.sizeof(limits))
            and kernel32.AssignProcessToJobObject(job, kernel32.GetCurrentProcess())):
        print(f"[Watcher] Agents can outlive the Watcher: no kill-on-close job error={ctypes.get_last_error()}")


def _agent_env() -> Dict[str, str]:
    """The Watcher's environment minus its own venv, which uv would otherwise warn doesn't match
    the agent's project; unbuffered so agent.log is written as the Agent prints."""
    env = {k: v for k, v in os.environ.items() if k != "VIRTUAL_ENV"}
    env["PYTHONUNBUFFERED"] = "1"
    return env


def _created(path: Path) -> float:
    st = path.stat()
    return getattr(st, 'st_birthtime', st.st_ctime)


def _written_since(path: Path, at: datetime) -> bool:
    try:
        return datetime.fromtimestamp(path.stat().st_mtime) >= at
    except OSError:
        return False


def started_at_from(at: Optional[str], now: Optional[datetime] = None) -> datetime:
    """A log timestamp (time of day only) as the latest datetime at or before now.

    The Watcher reads lines as they are written, so a time later than now was logged yesterday,
    before midnight."""
    now = now or datetime.now()
    if at is None:
        return now
    started = datetime.combine(now.date(), datetime.strptime(at, "%H:%M:%S.%f").time())
    return started - timedelta(days=1) if started > now else started


def _agent_id(seat: int) -> str:
    return "agent_null" if seat == NULL_SEAT else f"agent_{seat}"


class Watcher:
    def __init__(self, documents_root: Path, runs_dir: Path, ring_size: int = config.RING_SIZE,
                 agent_script: Optional[Path] = None, backend: Optional[GameBackend] = None,
                 disable_command_send: bool = False, config_file: Optional[Path] = None):
        self._agent_script = agent_script
        self._config_file = config_file  # passed on as --config-file, for the agent's own section
        self._disable_command_send = disable_command_send
        self._logfiles = documents_root / "LogFiles"
        self._runs_dir = runs_dir
        self.backend = backend or RecorderModBackend(documents_root, ring_size)
        registry = Registry("Watcher")
        registry.on('game_over', self._on_agent_game_over)
        self._server = AgentServer(registry)
        self.session = Session(launch=self._launch, emit=self._send, datacrc=self._read_datacrc,
                               seats=self.backend.seats)
        self._current: Optional[str] = None  # the newest game's id, which Session messages go to
        self._sessions: Optional[Set[Path]] = None  # LogFiles/AoE4_* folders seen
        self._session_dir: Optional[Path] = None  # the client session being tailed
        self._logfiles_mtime: Optional[int] = None  # LogFiles changes only when a session folder comes or goes
        self._log: Optional[BinaryIO] = None  # held open: the game appends to it and never rotates it
        self._prime = True  # the first log opened is tailed from its end
        self._partial = b""

    def run(self) -> None:
        print(f"[Watcher] Watching logs={self._logfiles} ipc={format_address(self._server.address)}")
        if sys.platform == "win32":
            _kill_agents_with_watcher()
        self.backend.setup()
        try:
            while True:
                for line in self._read_lines():
                    self.session.feed(line)
                self._drop_finished_agents()
                time.sleep(POLL_SECONDS)
        except KeyboardInterrupt:
            self._stop_agents()

    def _stop_agents(self) -> None:
        """Sends `game_over` `shutdown` to every Agent still playing and waits for them all to
        exit; an Agent still running after AGENT_EXIT_GRACE is killed."""
        print("[Watcher] Stopping; ending every Agent")
        for agent in self._server.agents():
            if not agent.over:
                self._send_over(agent, {'type': 'game_over', 'at': None, 'reason': 'shutdown'})
        deadline = time.monotonic() + AGENT_EXIT_GRACE
        while self._server.agents() and time.monotonic() < deadline:
            self._drop_finished_agents()
            time.sleep(POLL_SECONDS)
        for agent in self._server.agents():
            if agent.process is not None:
                print(f"[Watcher] Killed agent game={agent.game} agent={agent.id} pid={agent.process.pid}")
                _kill_tree(agent.process)

    ###
    # Tailing
    ###

    def _read_lines(self) -> List[str]:
        """New lines of the current client session's log, `LogFiles/AoE4_<session>/warnings.*.txt`."""
        self._follow_session()
        if self._log is None and not self._open_log():
            return []
        data = self._log.read()
        if not data:
            return []
        *lines, self._partial = (self._partial + data).split(b"\n")
        return [line.rstrip(b"\r").decode("utf-8", errors="replace") for line in lines]

    def _open_log(self) -> bool:
        """Opens the session's log once and keeps it open; reads continue from where the last left off."""
        log = next(self._session_dir.glob("warnings*.txt"), None) if self._session_dir else None
        if log is None:
            return False
        self._log = open(log, "rb")
        if self._prime:
            print(f"[Watcher] Searching the running session's log for an active game log={log}")
            text, _, self._partial = self._log.read().rpartition(b"\n")
            self.session.prime(text.decode("utf-8", errors="replace"))
            self._prime = False
        return True

    def _follow_session(self) -> None:
        """Switches to a new `LogFiles/AoE4_*` folder, which the game makes each time the client
        starts. The first poll picks the newest folder and tails it from the end; a later one is
        read from its start, and ends any game of the session before it. LogFiles is only rescanned
        when its mtime changes."""
        try:
            mtime = self._logfiles.stat().st_mtime_ns
        except FileNotFoundError:
            mtime = None
        if self._sessions is not None and mtime == self._logfiles_mtime:
            return
        self._logfiles_mtime = mtime
        found = {p for p in self._logfiles.glob("AoE4_*") if p.is_dir()}
        if self._sessions is None:
            self._sessions = found
            if found:
                self._session_dir = max(found, key=_created)
            return
        new = found - self._sessions
        self._sessions = found
        if not new:
            return
        self._session_dir = max(new, key=_created)
        print(f"[Watcher] New client session folder={self._session_dir.name}")
        self.session.restart()
        if self._log:
            self._log.close()
        self._log, self._prime, self._partial = None, False, b""

    def _read_datacrc(self, at: Optional[str]) -> Optional[str]:
        """The client session's newest DataCRCNNN.txt, if it was written for the game whose first
        MapGen line was logged at `at`."""
        files = list(self._session_dir.glob("DataCRC*.txt")) if self._session_dir else []
        if not files:
            return None
        newest = max(files, key=lambda p: p.stat().st_mtime)
        if not _written_since(newest, started_at_from(at)):
            return None
        return newest.read_text(encoding="utf-8", errors="replace")

    ###
    # Agents
    ###

    def _launch(self, state: Dict[str, Any], at: Optional[str], seats: List[int]) -> None:
        """Launches one Agent per seat, then the null agent, all watching the game's one folder."""
        self._close_agents(at)
        started_at = started_at_from(at)
        game = started_at.isoformat()
        # uv finds the agent script's own project (or its inline PEP 723 metadata) and runs it with
        # that environment. UV is uv's path when the Watcher itself runs under `uv run`.
        script = Path(self._agent_script).resolve()
        uv = [os.environ.get("UV", "uv"), "run", "--frozen", "--project", str(script.parent), str(script)]
        backend_args = self.backend.agent_args(started_at)
        for seat in seats + [NULL_SEAT]:
            agent_id = _agent_id(seat)  # names its trace folder too, so agent_N/ is seat N's
            trace_dir = self._runs_dir / f"{started_at:%Y-%m-%d}" / f"{started_at:%H-%M-%S}" / agent_id
            log_path = trace_dir / "agent.log"
            argv = uv + self._agent_args(started_at, backend_args, state, seat, trace_dir)
            trace_dir.mkdir(parents=True, exist_ok=True)
            with open(log_path, "wb") as out:
                process = subprocess.Popen(argv, stdout=out, stderr=subprocess.STDOUT, stdin=subprocess.DEVNULL,
                                           close_fds=True, env=_agent_env(), **_detached())
            print(f"[Watcher] Launched agent game={game} agent={agent_id} seat={seat} pid={process.pid} log={log_path}")
            self._server.add(AgentHandle(game=game, id=agent_id, process=process))
        self._current = game

    def _agent_args(self, started_at: datetime, backend_args: List[str], state: Dict[str, Any], seat: int,
                   trace_dir: Path) -> List[str]:
        """The arguments the agent script gets for one seat, or the null agent (`NULL_SEAT`), after
        the script's path. The null agent also gets `--disable-command-send`, so a script that
        predates `--agent-mode` still sends nothing for it."""
        if seat == NULL_SEAT:
            state = state | {'disable_command_send': True, 'agent_mode': AgentMode.NULL}
        elif self._disable_command_send:
            state = state | {'disable_command_send': True, 'agent_mode': AgentMode.SEND_DISABLED}
        else:
            state = state | {'agent_mode': AgentMode.FULL}
        return (["--started-at", started_at.isoformat(), "--ipc", format_address(self._server.address)]
                + backend_args + statelib.to_args(state)
                + ["--seat", str(seat), "--agent-id", _agent_id(seat), "--trace-dir", str(trace_dir),
                   "--filter-gamestate", "false" if seat == NULL_SEAT else "true"]
                + (["--config-file", str(self._config_file)] if self._config_file else []))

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
        print(f"[Watcher] game_over reason={msg['reason']} game={agent.game} agent={agent.id}")
        self._server.send_to(agent, msg)

    def _on_agent_game_over(self, msg: Message, agent: AgentHandle) -> None:
        agent.over = True
        print(f"[Watcher] Agent sent game_over reason={msg.get('reason')} game={agent.game} agent={agent.id}")

    def _drop_finished_agents(self) -> None:
        """Drops every Agent whose process has exited, and kills one still running
        AGENT_EXIT_GRACE after its game was over (it got `game_over`, or sent its own)."""
        for agent in self._server.agents():
            if agent.process is None:
                continue
            if agent.process.poll() is None:
                if agent.over and agent.over_at is None:
                    agent.over_at = time.monotonic()
                if agent.over_at is not None and time.monotonic() - agent.over_at > AGENT_EXIT_GRACE:
                    print(f"[Watcher] Killed agent still running after game_over game={agent.game} "
                          f"agent={agent.id} pid={agent.process.pid}")
                    _kill_tree(agent.process)
                    agent.over_at = None  # dropped on a later poll, once it has exited
                continue
            if not agent.over and agent.id == _agent_id(NULL_SEAT):
                agent.over = True  # plays no seat, so no player left the game
                print(f"[Watcher] Null agent exited before its game was over game={agent.game} "
                      f"code={agent.process.returncode}")
            elif not agent.over:
                # An Agent that exits mid-game is its player disconnecting, which ends the game.
                # Ending the match in AoE4 belongs to the Command channel.
                agent.over = True
                print(f"[Watcher] game_over reason=agent_exit game={agent.game} agent={agent.id} "
                      f"code={agent.process.returncode}")
            print(f"[Watcher] Agent exited game={agent.game} agent={agent.id}")
            self._server.remove(agent)
