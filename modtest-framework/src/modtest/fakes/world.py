"""World_* and Game_* fakes."""

from __future__ import annotations

from typing import Any, Callable, Dict

from modtest.fakes.context import Context, ScarError


def fakes(ctx: Context) -> Dict[str, Callable]:
    world = ctx.world

    def World_GetGameTime() -> float:
        return world.game_time

    def World_GetPlayerCount() -> int:
        return len(world.players)

    def World_GetPlayerAt(index: Any) -> Any:
        i = ctx.integer("World_GetPlayerAt", index)
        players = list(world.players.values())
        if not 1 <= i <= len(players):
            raise ScarError(f"World_GetPlayerAt: index {i} out of range 1..{len(players)}")
        return ctx.player_handle(players[i - 1])

    def World_GetWidth() -> float:
        return world.width

    def World_GetLength() -> float:
        return world.length

    def World_OwnsEntity(e: Any) -> bool:
        return ctx.entity("World_OwnsEntity", e).owner is None

    def World_OwnsSquad(s: Any) -> bool:
        return ctx.squad("World_OwnsSquad", s).owner is None

    def World_GetAllEntities(g: Any) -> None:
        group = ctx.group("World_GetAllEntities", g, 'egroup')
        group.members = list(world.entities)

    def World_Pos(x: Any, y: Any, z: Any) -> Any:
        return ctx.h.position(float(x), float(y), float(z))

    def World_GetRand(low: Any, high: Any) -> int:
        # deterministic: tests should not depend on randomness
        return ctx.integer("World_GetRand", low)

    def Game_GetLocalPlayer() -> Any:
        player = world.local_player()
        if player is None:
            raise ScarError("Game_GetLocalPlayer: the World has no players")
        return ctx.player_handle(player)

    return {k: v for k, v in locals().items() if k.startswith(("World_", "Game_"))}
