"""Core_* fakes: module registration and delegate calls, following core.scar."""

from __future__ import annotations

from typing import Any, Callable, Dict

from modtest.fakes.context import Context
from modtest.sim import ops


def call_delegates(ctx: Context, suffix: str, *args: Any) -> None:
    """Calls `<module>_<suffix>(*args)` for every registered module that defines it, in a
    shuffled order (Core_CallDelegateFunctions walks the registry, but where a mod's modules
    land in it relative to the game's is unknown, so no order is promised here)."""
    for module in ctx.ordered_modules():
        fn = ctx.env.globals[f"{module}_{suffix}"]
        if fn is not None and ctx.env.globals.type(fn) == "function":
            fn(*args)


def fakes(ctx: Context) -> Dict[str, Callable]:
    def Core_RegisterModule(name: Any) -> None:
        name = ctx.string("Core_RegisterModule", name)
        if name in ctx.modules:
            return
        ctx.modules.append(name)
        # mirror the game's registry table, which the dump shows the official modules in
        entry = ctx.env.lua.table_from({'name': name, 'is_enabled': True})
        ctx.env.globals.table.insert(ctx.env.globals.t_registeredScriptModules, entry)

    def Core_UnregisterModule(name: Any) -> None:
        name = ctx.string("Core_UnregisterModule", name)
        if name in ctx.modules:
            ctx.modules.remove(name)
            # and from the game's registry table, as official core.scar does
            registry = ctx.env.globals.t_registeredScriptModules
            for i in range(len(registry), 0, -1):
                if registry[i].name == name:
                    ctx.env.globals.table.remove(registry, i)

    def Core_IsModuleRegistered(name: Any) -> Any:
        return True if name in ctx.modules else None

    def Core_CallDelegateFunctions(suffix: Any, *args: Any) -> None:
        call_delegates(ctx, ctx.string("Core_CallDelegateFunctions", suffix), *args)

    def Core_SetPlayerDefeated(p: Any, presentation: Any = None, reason: Any = None) -> None:
        player = ctx.player("Core_SetPlayerDefeated", p)
        ctx.capture.record("Core_SetPlayerDefeated", (player.id, reason), ctx.world.game_time)
        ops.defeat_player(ctx.sim, player.id)
        call_delegates(ctx, "OnPlayerDefeated", ctx.player_handle(player), reason)

    def Core_IsPlayerEliminated(p: Any) -> bool:
        return not ctx.player("Core_IsPlayerEliminated", p).alive

    def Core_OnGameOver() -> None:
        ctx.capture.record("Core_OnGameOver", (), ctx.world.game_time)
        call_delegates(ctx, "OnGameOver")

    return {k: v for k, v in locals().items() if k.startswith("Core_")}
