"""What the mod emitted: files written through `Misc_WriteFile`, `print` lines, and every
call to a command-like function (`LocalCommand_*`, `Command_*`, ...) with its arguments."""

from __future__ import annotations

import sys
from dataclasses import dataclass, field
from typing import Any, Callable, Dict, List, Optional, Tuple

SCRATCH_ALIAS = "scratch:"
COMMAND_PREFIXES = ("LocalCommand_", "Command_")


@dataclass
class CommandCall:
    name: str
    args: Tuple[Any, ...]  # plain values: handles become (kind, id), enums their name
    game_time: float
    # each group argument's members at the call, by the group's ID, as the mod may change or destroy it after
    members: Dict[int, Tuple[int, ...]] = field(default_factory=dict)


@dataclass
class Capture:
    scratch: Dict[str, str] = field(default_factory=dict)  # path after "scratch:" -> last text written
    # text datastore id -> the table Game_RetrieveTableData gives, as on disk; a test sets it
    datastores: Dict[str, Dict[str, Any]] = field(default_factory=dict)
    prints: List[str] = field(default_factory=list)
    sim_rate: float = 8.0  # Misc_SetSimRate's last value; 8 is the game's normal rate, 0 pauses it
    ui: Dict[str, str] = field(default_factory=dict)  # UI_AddChild name -> its Xaml, until UI_Remove
    commands: List[CommandCall] = field(default_factory=list)
    # called with each CommandCall as it's recorded; the Runner hands them to its Simulator
    on_command: Optional[Callable[[CommandCall], None]] = None

    def record(self, name: str, args: Tuple[Any, ...], game_time: float,
               members: Optional[Dict[int, Tuple[int, ...]]] = None) -> CommandCall:
        call = CommandCall(name, args, game_time, members or {})
        self.commands.append(call)
        if self.on_command is not None:
            self.on_command(call)
        return call

    def scratch_key(self, path: str) -> Optional[str]:
        """The scratch key of a `Misc_WriteFile` path, or None if the path isn't under scratch:."""
        if path[: len(SCRATCH_ALIAS)].lower() != SCRATCH_ALIAS:
            return None
        return path[len(SCRATCH_ALIAS):]

    def commands_named(self, name: str) -> List[CommandCall]:
        return [c for c in self.commands if c.name == name]


def install_capture(ctx: Any) -> None:
    """Replaces `print` and every still-unfaked command-like global with recorders."""
    env = ctx.env
    tostring = env.globals.tostring

    def print_(*args: Any) -> None:
        line = "\t".join(tostring(a) for a in args)
        ctx.capture.prints.append(line)
        sys.stdout.write(line + "\n")  # pytest shows it with a failing test

    env.install("print", print_)
    for name in env.data['functions']:
        if name.startswith(COMMAND_PREFIXES) and name not in ctx.installed:
            env.install(name, _recorder(ctx, name))


def _recorder(ctx: Any, name: str) -> Any:
    def record(*args: Any) -> None:
        given = tuple(plain(ctx, a) for a in args)
        groups = [ctx.group(name, a, a_plain[0], i)
                  for i, (a, a_plain) in enumerate(zip(args, given), 1)
                  if isinstance(a_plain, tuple) and a_plain[0] in ('sgroup', 'egroup')]
        ctx.capture.record(name, given, ctx.world.game_time, {g.id: tuple(g.members) for g in groups})

    return record


def plain(ctx: Any, value: Any) -> Any:
    """A Lua argument as a plain Python value for assertions."""
    from modtest.env import Enum
    from modtest.handles import KINDS

    kind = ctx.h.kind(value)
    if kind == 'position':
        return (value.x, value.y, value.z)
    if kind == 'locstring':
        return value.LocString
    if kind == 'blueprint':
        bp = ctx.world.blueprints.from_id(value.PropertyBagGroupID)
        return ('blueprint', bp.name if bp else value.PropertyBagGroupID)
    if kind is not None:
        return (kind, value[KINDS[kind][2]])
    if isinstance(value, Enum):
        return value.name
    return value
