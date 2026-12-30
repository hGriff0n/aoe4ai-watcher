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
        players = [world.players[id] for id in sorted(world.players)]  # by ID, not lobby slot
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

    def World_GetEntitiesNearPoint(p: Any, g: Any, pos: Any, radius: Any, owner_type: Any) -> None:
        """Spawned entities within `radius` on the ground (x, z) of `pos` whose owner fits
        `owner_type` as seen by `p`: OT_Player its own, OT_Ally a teammate's, OT_Enemy another
        team's, OT_Neutral the world's."""
        player = ctx.player("World_GetEntitiesNearPoint", p)
        group = ctx.group("World_GetEntitiesNearPoint", g, 'egroup', 2)
        x, _, z = ctx.position("World_GetEntitiesNearPoint", pos, 3)
        r = ctx.number("World_GetEntitiesNearPoint", radius, 4)
        kind = getattr(owner_type, 'name', None)

        def fits(owner: Any) -> bool:
            if owner is None:
                return kind == "OT_Neutral"
            if owner == player.id:
                return kind == "OT_Player"
            same_team = world.players[owner].team == player.team
            return kind == ("OT_Ally" if same_team else "OT_Enemy")

        group.members = [e.id for e in world.entities.values()
                         if e.spawned and fits(e.owner) and (e.pos[0] - x) ** 2 + (e.pos[2] - z) ** 2 <= r * r]

    def World_Pos(x: Any, y: Any, z: Any) -> Any:
        return ctx.h.position(*(ctx.number("World_Pos", v, i) for i, v in enumerate((x, y, z), 1)))

    def World_GetTerrainCellType(x: Any, z: Any) -> int:
        return world.terrain(x, z)[0]

    def World_GetHeightAt(x: Any, z: Any) -> float:
        return world.terrain(x, z)[1]

    def World_GetSpawnablePosition(pos: Any, e: Any) -> Any:
        """Observed (game_0091): a point moves by 0.71 where a unit can stand, to the middle of its
        1 m cell, and further where it can't; 4 units is an example."""
        x, y, z = ctx.position("World_GetSpawnablePosition", pos)
        ctx.entity("World_GetSpawnablePosition", e, 2)
        moved = 0.5 if world.terrain(x, z)[2] else 4
        return ctx.h.position(x + moved, y, z + moved)

    def World_GetRand(low: Any, high: Any) -> int:
        # deterministic: tests should not depend on randomness
        return ctx.integer("World_GetRand", low)

    def Game_GetLocalPlayer() -> Any:
        player = world.local_player()
        if player is None:
            raise ScarError("Game_GetLocalPlayer: the World has no players")
        return ctx.player_handle(player)

    return {k: v for k, v in locals().items() if k.startswith(("World_", "Game_"))}
