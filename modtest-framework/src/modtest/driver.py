"""The mod's side of a run: startup hooks, `Rule_*` scheduling and event delivery into Lua.
The Simulator owns game time and the tick loop; the Runner hooks `run_rules` and
`fire_event` into it.

Rules follow rulesystem.scar's shape (`Rule_Add`, `Rule_AddInterval`, `Rule_AddOneShot`,
`Rule_Remove`, `Rule_RemoveMe`, `Rule_AddGlobalEvent`); the game's time rule engine behind
them is approximated here: a rule fires on the first tick at or after it is due.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Callable, Dict, List, Optional

from modtest.fakes.context import Context, ScarError
from modtest.fakes.core import call_delegates
from modtest.world import TICK

# Delegate suffixes core.scar calls from game setup through Start, in order.
START_HOOKS = [
    "OnGameSetup",
    "PreInit",
    "OnInit",
    "PostInit",
    "SetupVariables",
    "SetDifficulty",
    "SetRestrictions",
    "Preset",
    "InitComplete",
    "PreStart",
    "Start",
]


@dataclass
class Rule:
    fn: Any  # the Lua function
    name: str  # its global name
    interval: Optional[float]  # None: every tick
    next_due: float
    count: Optional[int]  # firings left, None for unlimited
    data: Any


@dataclass
class EventRule:
    fn: Any
    name: str
    event: int  # the GE_* constant's value
    target: Any  # player/squad/entity handle for the scoped Rule_Add*Event, else None
    data: Any


class Driver:
    def __init__(self, ctx: Context) -> None:
        self.ctx = ctx
        self.world = ctx.world
        self.rules: List[Rule] = []
        self.event_rules: List[EventRule] = []
        self.hooks_run: List[str] = []  # the START_HOOKS already called, in order
        self._current: Optional[Rule] = None  # the rule whose callback is running
        self._empty_context = ctx.env.lua.table
        # GE_* event types are integer constants in the dump: value -> name
        self.event_names: Dict[int, str] = {
            v: k for k, v in ctx.env.data['constants'].items() if k.startswith("GE_") and isinstance(v, int)
        }
        # lupa wraps a Lua function in a new proxy on every crossing, so compare in Lua
        self._same = ctx.env.globals.rawequal
        ctx.driver = self

    ###
    # Lifecycle
    ###

    def start(self, until: Optional[str] = None) -> None:
        """Calls the startup hooks in core.scar's order on the registered modules.

        With `until`, stops after that hook (inclusive), so a test can assert on the World
        between hooks; a later `start()` continues from the next hook and never repeats one.
        """
        if until is not None and until not in START_HOOKS:
            raise ValueError(f"unknown startup hook {until!r}; one of {START_HOOKS}")
        stop = START_HOOKS.index(until) + 1 if until is not None else len(START_HOOKS)
        for hook in START_HOOKS[len(self.hooks_run):stop]:
            self.hooks_run.append(hook)
            call_delegates(self.ctx, hook)

    @property
    def started(self) -> bool:
        """Whether every startup hook has run."""
        return len(self.hooks_run) == len(START_HOOKS)

    def run_rules(self) -> None:
        """Fires every rule due at the current game time, in registration order. The
        Simulator calls it at the end of each tick, after its events are delivered."""
        self._fire_due()

    def fire_event(self, event: Any, payload: Any = None) -> None:
        """Calls every listener of `event` (a GE_* name or its value) with `payload` as its
        context. A dict payload becomes a Lua table; handles and other Lua values pass through.
        """
        value = self.ctx.env.data['constants'][event] if isinstance(event, str) else event
        context = self._lua_value(payload)
        for rule in list(self.event_rules):
            if rule.event == value:
                self._current = rule
                try:
                    rule.fn(context, rule.data)
                finally:
                    self._current = None

    ###
    # Rule_* fakes
    ###

    def fakes(self) -> Dict[str, Callable]:
        def Rule_Add(f: Any, data: Any = None, group: Any = None) -> None:
            self._add(f, "Rule_Add", interval=None, delay=0.0, count=None, data=data)

        def Rule_AddInterval(f: Any, interval: Any, data: Any = None, group: Any = None) -> None:
            delay, every, count = self._interval_spec("Rule_AddInterval", interval)
            self._add(f, "Rule_AddInterval", interval=every, delay=delay, count=count, data=data)

        def Rule_AddOneShot(f: Any, delay: Any = None, data: Any = None, group: Any = None) -> None:
            seconds = self.ctx.number("Rule_AddOneShot", delay, 2) if delay is not None else 0.0
            self._add(f, "Rule_AddOneShot", interval=None, delay=seconds, count=1, data=data)

        def Rule_Remove(f: Any) -> None:
            self.rules = [r for r in self.rules if not self._same(r.fn, f)]

        def Rule_RemoveMe() -> None:
            if self._current is None:
                raise ScarError("Rule_RemoveMe: no rule is running")
            # official rulesystem.scar tries both the time and the event rule systems
            self.rules = [r for r in self.rules if r is not self._current]
            self.event_rules = [r for r in self.event_rules if r is not self._current]

        def Rule_Exists(f: Any) -> bool:
            return any(self._same(r.fn, f) for r in self.rules + self.event_rules)

        def Rule_ChangeInterval(f: Any, interval: Any) -> None:
            interval = self.ctx.number("Rule_ChangeInterval", interval, 2)
            for rule in self.rules:
                if self._same(rule.fn, f):
                    rule.interval = interval
                    rule.next_due = self.world.game_time + rule.interval

        def Rule_AddGlobalEvent(f: Any, event: Any, data: Any = None) -> None:
            self._add_event(f, "Rule_AddGlobalEvent", event, None, data, 2)

        def scoped(fn_name: str) -> Callable:
            def add(f: Any, target: Any, event: Any, data: Any = None) -> None:
                self._add_event(f, fn_name, event, target, data, 3)

            return add

        def Rule_RemoveGlobalEvent(f: Any, event: Any = None) -> None:
            self.event_rules = [r for r in self.event_rules if not self._same(r.fn, f)]

        return {
            'Rule_Add': Rule_Add,
            'Rule_AddInterval': Rule_AddInterval,
            'Rule_AddOneShot': Rule_AddOneShot,
            'Rule_Remove': Rule_Remove,
            'Rule_RemoveMe': Rule_RemoveMe,
            'Rule_Exists': Rule_Exists,
            'Rule_ChangeInterval': Rule_ChangeInterval,
            'Rule_AddGlobalEvent': Rule_AddGlobalEvent,
            'Rule_RemoveGlobalEvent': Rule_RemoveGlobalEvent,
            'Rule_AddPlayerEvent': scoped("Rule_AddPlayerEvent"),
            'Rule_AddSquadEvent': scoped("Rule_AddSquadEvent"),
            'Rule_AddEntityEvent': scoped("Rule_AddEntityEvent"),
        }

    ###
    # Scheduling
    ###

    def _add(self, f: Any, fn_name: str, interval: Optional[float], delay: float, count: Optional[int], data: Any) -> None:
        name = self._global_name(fn_name, f)
        self.rules.append(Rule(f, name, interval, self.world.game_time + delay, count, data))

    def _add_event(self, f: Any, fn_name: str, event: Any, target: Any, data: Any, arg: int) -> None:
        name = self._global_name(fn_name, f)
        if isinstance(event, bool) or not isinstance(event, (int, float)) or int(event) not in self.event_names:
            raise ScarError(f"{fn_name}: argument {arg} expected a GE_* event, got {event!r}")
        self.event_rules.append(EventRule(f, name, int(event), target, data))

    def _fire_due(self) -> None:
        now = self.world.game_time
        for rule in list(self.rules):
            if rule not in self.rules or rule.next_due > now + 1e-9:
                continue
            self._current = rule
            try:
                rule.fn(self._empty_context(), rule.data)
            finally:
                self._current = None
            if rule.count is not None:
                rule.count -= 1
                if rule.count <= 0:
                    self.rules = [r for r in self.rules if r is not rule]
                    continue
            rule.next_due = now + (rule.interval if rule.interval is not None else 0.0)
            if rule.interval is None:
                rule.next_due = now + TICK

    def _interval_spec(self, fn_name: str, interval: Any) -> tuple:
        """rulesystem.scar accepts a number or {delay, interval, count}."""
        if isinstance(interval, (int, float)) and not isinstance(interval, bool):
            return float(interval), float(interval), None
        if self.ctx.env.globals.type(interval) == "table":
            every = float(interval.interval if interval.interval is not None else 1.0)
            delay = float(interval.delay if interval.delay is not None else every)
            count = int(interval.count) if interval.count is not None else None
            return delay, every, count
        raise ScarError(f"{fn_name}: argument 2 expected a number or an interval table, got {interval!r}")

    def _global_name(self, fn_name: str, f: Any) -> str:
        """Rule callbacks must be named global functions, as the game requires."""
        if self.ctx.env.globals.type(f) != "function":
            raise ScarError(f"{fn_name}: argument 1 expected a function, got {f!r}")
        name = self.ctx.env.handles.global_name(f)
        if name is None:
            raise ScarError(f"{fn_name}: the callback must be a named global function")
        return name

    def _lua_value(self, value: Any) -> Any:
        if isinstance(value, dict):
            return self.ctx.env.lua.table_from({k: self._lua_value(v) for k, v in value.items()})
        if isinstance(value, (list, tuple)):
            return self.ctx.env.lua.table_from([self._lua_value(v) for v in value])
        return value
