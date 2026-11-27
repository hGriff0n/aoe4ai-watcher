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

    The Runner is a client of a Simulator over `world`: `simulator`, or one with no
    mechanics, which only advances time. Each `step()` tick is a Simulator tick: its
    mechanics run, their GE_* events reach the mod's listeners, then the mod's due rules fire.
    The mod's command calls that an enabled mechanic handles become Input stream entries.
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
        if simulator is not None and simulator.world is not self.world:
            raise ValueError("the Simulator must run over the Runner's World")
        self.sim = simulator if simulator is not None else Simulator(self.world)
        self.env = Env(self.mod_root, prefixes)
        self.capture = Capture()
        self.ctx = Context(self.env, self.world, self.capture, self.sim)
        if seed is not None:
            self.ctx.reseed(seed)
        sys.stdout.write(f"[modtest] module order seed={self.ctx.seed}\n")
        install_all(self.ctx)
        self.driver = Driver(self.ctx)
        for name, fn in self.driver.fakes().items():
            self.env.install(name, fn)
            self.ctx.installed.add(name)
        install_capture(self.ctx)
        self.capture.on_command = lambda call: self.sim.mod_command(call.name, call.args)
        self.sim.subscribe(self._deliver)
        self.sim.after_tick.append(self.driver.run_rules)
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
        """Runs `ticks` Simulator ticks of 0.125 s; on each, the mod gets that tick's events,
        then its due rules fire."""
        self.sim.step(ticks)

    def fire_event(self, event: Any, payload: Any = None) -> None:
        """Injects a GE_* event (name or value) through the Simulator; the mod's listeners
        get it at once, with `payload` as the context."""
        if isinstance(event, int):
            if event not in self.driver.event_names:
                raise ValueError(f"fire_event: {event} is not a GE_* event value")
            event = self.driver.event_names[event]
        self.sim.fire(event, payload)

    def _deliver(self, event: Event) -> None:
        self.driver.fire_event(event.name, self._lua_payload(event.payload))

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

    @property
    def game_time(self) -> float:
        return self.world.game_time

    @property
    def scratch(self) -> Dict[str, str]:
        return self.capture.scratch

    @property
    def datastores(self) -> Dict[str, Dict[str, Any]]:
        return self.capture.datastores

    @property
    def prints(self) -> List[str]:
        return self.capture.prints

    @property
    def commands(self) -> List[CommandCall]:
        return self.capture.commands

    @property
    def events(self) -> List[Event]:
        """Every event the Simulator emitted or the test fired so far."""
        return self.sim.events

    @property
    def modules(self) -> List[str]:
        return self.ctx.modules

    @property
    def seed(self) -> int:
        """The module-order seed of this run; pass it as `seed=` to replay it."""
        return self.ctx.seed
