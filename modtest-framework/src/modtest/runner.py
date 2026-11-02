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
from typing import Any, Dict, List, Mapping, Optional, Sequence, Union

from modtest.capture import Capture, CommandCall, install_capture
from modtest.driver import Driver
from modtest.env import Env
from modtest.fakes import Context, install_all
from modtest.world import World


class Runner:
    """Runs the mod whose entry file is `entry` (relative to `mod_root`, the mod's
    `assets/scar/` directory) over `world`.

    `prefixes` maps the absolute path prefixes the mod's `loadfile` calls use to directories
    on this machine (see `Env`). `module_order` fixes the order registered modules get each
    hook: None for registration order, "reversed", or a list of module names.
    """

    def __init__(
        self,
        mod_root: Path,
        entry: str,
        world: Optional[World] = None,
        prefixes: Optional[Mapping[str, Path]] = None,
        module_order: Union[None, str, Sequence[str]] = None,
    ) -> None:
        self.mod_root = Path(mod_root)
        self.entry = entry
        self.world = world if world is not None else World()
        self.env = Env(self.mod_root, prefixes)
        self.capture = Capture()
        self.ctx = Context(self.env, self.world, self.capture)
        self.ctx.module_order = module_order
        install_all(self.ctx)
        self.driver = Driver(self.ctx)
        for name, fn in self.driver.fakes().items():
            self.env.install(name, fn)
            self.ctx.installed.add(name)
        install_capture(self.ctx)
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
        """Advances game time by `ticks` ticks of 0.125 s, firing due rules."""
        self.driver.step(ticks)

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
    def modules(self) -> List[str]:
        return self.ctx.modules

    @property
    def module_order(self) -> Union[None, str, Sequence[str]]:
        return self.ctx.module_order

    @module_order.setter
    def module_order(self, order: Union[None, str, Sequence[str]]) -> None:
        self.ctx.module_order = order
