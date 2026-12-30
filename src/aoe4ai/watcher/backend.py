"""`GameBackend`: what the Watcher needs from the game's mod. `RecorderModBackend` is the recorder
mod's (`gamemod/aoe4ai2/`).

Everything else the Watcher does (log tailing, `Session`, SessionState, IPC, the agent processes) works
from AoE4's own logs and doesn't change with the backend.
"""
from __future__ import annotations

import re
from abc import ABC, abstractmethod
from datetime import datetime
from pathlib import Path
from typing import Dict, List

from aoe4ai.watcher import datastore

_AGENT_SEAT = re.compile(r"option_agent_seat_(\d+)$")  # the mod's Agent Seats lobby section
_SWITCHES_ON = {'enable_tick_export': True, 'process_command_scripts': True}  # recorder.scar's defaults


def _written_since(path: Path, at: datetime) -> bool:
    try:
        return datetime.fromtimestamp(path.stat().st_mtime) >= at
    except OSError:
        return False


class GameBackend(ABC):
    @abstractmethod
    def setup(self) -> None:
        """Prepares the game's mod, once at Watcher start."""
        pass

    @abstractmethod
    def seats(self, options: Dict[str, str]) -> List[int]:
        """The lobby slots given an agent, from 1, from the game's lobby options (DataCRC's `optionkey`/`optionvalue`)."""
        pass

    @abstractmethod
    def agent_args(self, started_at: datetime) -> List[str]:
        """Extra arguments for each agent of the game that started at `started_at`."""
        pass


class RecorderModBackend(GameBackend):
    def __init__(self, documents_root: Path, ring_size: int, tick_export: bool = True, command_scripts: bool = True):
        self._documents_root = documents_root
        self._recorder_root = documents_root / "Scratch" / "aoe4ai"
        self._settings = {'ring': ring_size, 'enable_tick_export': tick_export,
                          'process_command_scripts': command_scripts}

    def setup(self) -> None:
        """Writes the ring size and the tick export and command script switches to the recorder's
        datastore in each profile, where they differ. The recorder reads them at each game's start,
        so they apply from the next game."""
        files = datastore.paths(self._documents_root)
        if not files:
            print(f"[Watcher] No profile for the recorder's datastore users={self._documents_root / 'Users'}")
        for path in files:
            data = datastore.load_datastore(path)
            current = _SWITCHES_ON | data  # a missing switch is on, as the recorder reads it
            changed = {k: v for k, v in self._settings.items() if current.get(k) != v}
            if not changed:
                continue
            datastore.save_datastore(data | changed, path)
            s = self._settings
            print(f"[Watcher] Set recorder ring_size={s['ring']} enable_tick_export={s['enable_tick_export']} "
                  f"process_command_scripts={s['process_command_scripts']} datastore={path}")

    def seats(self, options: Dict[str, str]) -> List[int]:
        """The Agent Seats lobby section's options turned on, `option_agent_seat_<N>`."""
        return sorted(int(m.group(1)) for k, v in options.items() if (m := _AGENT_SEAT.match(k)) and v == "1")

    def agent_args(self, started_at: datetime) -> List[str]:
        return ["--game-dir", str(self.claim_game_dir(started_at))]

    def claim_game_dir(self, started_at: datetime) -> Path:
        """The folder the recorder writes this game to, created here once per game so every agent
        of the game watches it from launch. The recorder takes the number after last_game.txt's in
        its OnInit and writes it back, at about the time of the `Starting mission` line that
        launches the agents: a counter written since the game started already holds this game's."""
        counter = self._recorder_root / "last_game.txt"
        try:
            last = int(counter.read_text(encoding="utf-8").strip())
        except (OSError, ValueError):
            last = 0  # as the recorder reads a missing or unreadable counter
        if not _written_since(counter, started_at):
            last += 1
        game_dir = self._recorder_root / f"game_{last:04d}"
        game_dir.mkdir(parents=True, exist_ok=True)
        return game_dir
