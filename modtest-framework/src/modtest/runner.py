"""The `Runner`: one mod under test, with its Env, World, fakes, Driver and Capture wired up.

    world = World()
    world.add_player(id=1, local=True)
    runner = Runner(mod_root, "winconditions/mymod.scar", world)
    runner.start()
    runner.step(8)
    assert "aoe4ai/game_0001/tick_000001.json" in runner.scratch
"""

from __future__ import annotations

from pathlib import Path
import sys
from typing import Any, Dict, List, Mapping, Optional

from modtest.capture import Capture, CommandCall, install_capture
from modtest.driver import Driver
from modtest.env import Env
from modtest.fakes import Context, install_all
from modtest.sim import Event, Simulator
from modtest.world import World


class Runner:
    """Runs the mod whose entry file is `entry` (relative to `mod_root`, the mod's
    `assets/scar/` directory) over `world`.

    `prefixes` maps the absolute path prefixes the mod's `loadfile` calls use to directories
    on this machine (see `Env`). Registered modules get each hook in a random order drawn
    from `seed`; the seed is printed so a failing run can be replayed with `seed=...`.

    With a `simulator` (over the same World), each `step()` tick runs the Simulator first,
    delivers the GE_* events it emitted to the mod's listeners, then fires the mod's due
    rules; the mod's command calls its mechanics handle become Input stream entries.
    """

    def __init__(
        self,
        mod_root: Path,
        entry: str,
        world: Optional[World] = None,
        prefixes: Optional[Mapping[str, Path]] = None,
        seed: Optional[int] = None,
        simulator: Optional[Simulator] = None,
    ) -> None:
        self.mod_root = Path(mod_root)
        self.entry = entry
        self.world = world if world is not None else World()
        self.simulator = simulator
        if simulator is not None and simulator.world is not self.world:
            raise ValueError("the Simulator must run over the Runner's World")
        self.env = Env(self.mod_root, prefixes)
        self.capture = Capture()
        self.ctx = Context(self.env, self.world, self.capture)
        if seed is not None:
            self.ctx.reseed(seed)
        sys.stdout.write(f"[modtest] module order seed={self.ctx.seed}\n")
        install_all(self.ctx)
        self.driver = Driver(self.ctx)
        for name, fn in self.driver.fakes().items():
            self.env.install(name, fn)
            self.ctx.installed.add(name)
        install_capture(self.ctx)
        if simulator is not None:
            self.capture.on_command = lambda call: simulator.mod_command(call.name, call.args)
        self.loaded = False

    def load(self) -> None:
        """Runs the entry file, as the game does when it loads the wincondition."""
        if self.loaded:
            return
        self.env.run_file(self.mod_root / self.entry, self.entry)
        self.loaded = True

    def start(self, until: Optional[str] = None) -> None:
        """Loads the entry file if needed, then runs the startup hooks in order.

        `until` names the last hook to run (e.g. "OnInit"); the next `start()` continues
        from the following hook. See `driver.START_HOOKS`.
        """
        self.load()
        self.driver.start(until)

    def step(self, ticks: int = 1) -> None:
        """Advances game time by `ticks` ticks of 0.125 s, firing due rules; with a Simulator,
        its tick and its events come first on each tick."""
        before = self._simulate if self.simulator is not None else None
        self.driver.step(ticks, before_rules=before)

    def _simulate(self) -> None:
        for event in self.simulator.run_tick():
            self.fire_event(event.name, self._lua_payload(event.payload))

    def _lua_payload(self, value: Any) -> Any:
        """A Simulator payload with its tagged tuples turned into handles; the driver turns
        the dicts into Lua tables."""
        if isinstance(value, dict):
            return {k: self._lua_payload(v) for k, v in value.items()}
        if isinstance(value, tuple) and value and value[0] in ('player', 'squad', 'entity'):
            return getattr(self.ctx.h, value[0])(value[1])
        if isinstance(value, tuple) and value and value[0] == 'blueprint':
            return self.ctx.blueprint_handle(self.world.blueprints.get(value[1], value[2]))
        return value

    def fire_event(self, event: Any, payload: Any = None) -> None:
        """Calls the mod's listeners for a GE_* event with `payload` as the context."""
        self.driver.fire_event(event, payload)

    @property
    def game_time(self) -> float:
        return self.world.game_time

    @property
    def scratch(self) -> Dict[str, str]:
        return self.capture.scratch

    @property
    def prints(self) -> List[str]:
        return self.capture.prints

    @property
    def commands(self) -> List[CommandCall]:
        return self.capture.commands

    @property
    def events(self) -> List[Event]:
        """Every event the Simulator emitted so far (none without a Simulator)."""
        return self.simulator.events if self.simulator is not None else []

    @property
    def modules(self) -> List[str]:
        return self.ctx.modules

    @property
    def seed(self) -> int:
        """The module-order seed of this run; pass it as `seed=` to replay it."""
        return self.ctx.seed
