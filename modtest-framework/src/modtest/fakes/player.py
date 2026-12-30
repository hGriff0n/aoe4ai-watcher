"""Player_* fakes."""

from __future__ import annotations

from typing import Any, Callable, Dict

from modtest.fakes.context import Context
from modtest.sim import construction, effects, ops


def fakes(ctx: Context) -> Dict[str, Callable]:
    world = ctx.world

    def Player_GetID(p: Any) -> int:
        return ctx.player("Player_GetID", p).id

    def Player_GetSlotIndex(p: Any) -> int:
        return ctx.player("Player_GetSlotIndex", p).slot

    def Player_GetDisplayName(p: Any) -> Any:
        return ctx.h.locstring(ctx.player("Player_GetDisplayName", p).name)

    def Player_GetRaceName(p: Any) -> str:
        return ctx.player("Player_GetRaceName", p).race

    def Player_GetTeam(p: Any) -> int:
        return ctx.player("Player_GetTeam", p).team

    def Player_IsAlive(p: Any) -> bool:
        return ctx.player("Player_IsAlive", p).alive

    def Player_GetCurrentAge(p: Any) -> int:
        # library function: official reduces to Player_HasUpgrade checks on the age upgrades
        return ctx.player("Player_GetCurrentAge", p).age

    def Player_GetStartingPosition(p: Any) -> Any:
        return ctx.position_handle(ctx.player("Player_GetStartingPosition", p).start)

    def Player_GetResource(p: Any, rt: Any) -> float:
        player = ctx.player("Player_GetResource", p)
        return player.resources.get(ctx.resource("Player_GetResource", rt), 0)

    def Player_SetResource(p: Any, rt: Any, amount: Any) -> None:
        player = ctx.player("Player_SetResource", p)
        ops.set_resource(ctx.sim, player.id, ctx.resource("Player_SetResource", rt),
                        ctx.number("Player_SetResource", amount, 3))

    def Player_GetCurrentPopulation(p: Any, cap_type: Any = None) -> int:
        return ctx.player("Player_GetCurrentPopulation", p).population

    def Player_GetCurrentPopulationCap(p: Any, cap_type: Any = None) -> int:
        """The cap houses and town centers give, which the World keeps as the `popcap` resource."""
        return ctx.player("Player_GetCurrentPopulationCap", p).resources.get('popcap', 0)

    def Player_GetMaxPopulationCap(p: Any, cap_type: Any = None) -> int:
        return ctx.player("Player_GetMaxPopulationCap", p).max_population

    def Player_GetStrategicPointCaptureProgress(p: Any, e: Any) -> float:
        """0 to 1, and 1 for good once captured (game_0091)."""
        player = ctx.player("Player_GetStrategicPointCaptureProgress", p)
        return ctx.entity("Player_GetStrategicPointCaptureProgress", e, 2).capture.get(player.id, 0.0)

    def Player_GetStateModelFloat(p: Any, key: Any) -> float:
        return _state_model(ctx, "Player_GetStateModelFloat", p, key)

    def Player_GetStateModelInt(p: Any, key: Any) -> int:
        return int(_state_model(ctx, "Player_GetStateModelInt", p, key))

    def Player_GetStateModelBool(p: Any, key: Any) -> bool:
        return bool(_state_model(ctx, "Player_GetStateModelBool", p, key))

    def Player_GetStateModelEntityTarget(p: Any, key: Any) -> Any:
        """The value is the target's entity ID; a key never set reads nil."""
        eid = _state_model(ctx, "Player_GetStateModelEntityTarget", p, key)
        return ctx.entity_handle(world.entities[eid]) if eid in world.entities else None

    def Player_GetEntitiesEGroup(p: Any, g: Any) -> None:
        player = ctx.player("Player_GetEntitiesEGroup", p)
        ctx.group("Player_GetEntitiesEGroup", g, 'egroup', 2).members = world.player_entities(player.id)

    def Player_GetResources(p: Any) -> Any:
        """Every World resource by name, civ currencies included."""
        return ctx.env.lua.table_from(dict(ctx.player("Player_GetResources", p).resources))

    def Player_GetSquadBPCost(p: Any, sbp: Any) -> Dict[str, float]:
        """food, wood, gold and stone after the player's owned effects (the fields official SCAR reads)."""
        player = ctx.player("Player_GetSquadBPCost", p)
        costs = effects.costs(world, player, 'squad', ctx.blueprint("Player_GetSquadBPCost", sbp, 2).name)
        return ctx.env.lua.table_from({r: costs.get(r, 0) for r in ("food", "wood", "gold", "stone")})

    def Player_GetEntityBPCost(p: Any, ebp: Any) -> Dict[str, float]:
        """The same four fields for a building."""
        player = ctx.player("Player_GetEntityBPCost", p)
        costs = effects.costs(world, player, 'entity', ctx.blueprint("Player_GetEntityBPCost", ebp, 2).name)
        return ctx.env.lua.table_from({r: costs.get(r, 0) for r in ("food", "wood", "gold", "stone")})

    def Player_GiftResource(p: Any, rt: Any, amount: Any) -> None:
        """Adds the amount, or takes a negative one; nobody else gains or pays (game_0089)."""
        player = ctx.player("Player_GiftResource", p)
        resource = ctx.resource("Player_GiftResource", rt)
        ops.set_resource(ctx.sim, player.id, resource, player.resources.get(resource, 0)
                         + ctx.number("Player_GiftResource", amount, 3))

    def Player_CanPlaceStructureOnPosition(p: Any, sgroup: Any, ebp: Any, pos: Any, facing: Any) -> bool:
        """False off the map and on another entity's footprint (game_0089)."""
        ctx.player("Player_CanPlaceStructureOnPosition", p)
        bp = ctx.blueprint("Player_CanPlaceStructureOnPosition", ebp, 3).name
        return construction.site_problem(ctx.sim, bp, ctx.position("Player_CanPlaceStructureOnPosition", pos, 4)) is None

    def Player_GetUpgradeBPCost(p: Any, upgrade: Any) -> Dict[str, float]:
        """The same four fields for an upgrade."""
        player = ctx.player("Player_GetUpgradeBPCost", p)
        costs = effects.costs(world, player, 'upgrade', ctx.blueprint("Player_GetUpgradeBPCost", upgrade, 2).name)
        return ctx.env.lua.table_from({r: costs.get(r, 0) for r in ("food", "wood", "gold", "stone")})

    def Player_GetSquads(p: Any) -> Any:
        player = ctx.player("Player_GetSquads", p)
        return ctx.group_handle(_refresh(ctx, 'sgroup', f"__Player_GetSquads_{player.id}", world.player_squads(player.id)))

    def Player_GetEntities(p: Any) -> Any:
        player = ctx.player("Player_GetEntities", p)
        return ctx.group_handle(_refresh(ctx, 'egroup', f"__Player_GetEntities_{player.id}", world.player_entities(player.id)))

    def Player_CanSeeEntity(p: Any, e: Any) -> bool:
        player = ctx.player("Player_CanSeeEntity", p)
        entity = ctx.entity("Player_CanSeeEntity", e, 2)
        return entity.owner == player.id or world.is_visible('entity', entity.id, player.id)

    def Player_CanSeePosition(p: Any, pos: Any) -> bool:
        """`World.sees_ground`, which has no tie to the fog on objects."""
        player = ctx.player("Player_CanSeePosition", p)
        x, _, z = ctx.position("Player_CanSeePosition", pos, 2)
        return ctx.world.sees_ground(player.id, x, z)

    def Player_CanSeeSquad(p: Any, s: Any, all_units: Any = False) -> bool:
        player = ctx.player("Player_CanSeeSquad", p)
        squad = ctx.squad("Player_CanSeeSquad", s, 2)
        return squad.owner == player.id or world.is_visible('squad', squad.id, player.id)

    def Player_HasUpgrade(p: Any, upgrade: Any) -> bool:
        player = ctx.player("Player_HasUpgrade", p)
        return ctx.blueprint("Player_HasUpgrade", upgrade, 2).name in player.upgrades

    def Player_FromId(pid: Any) -> Any:
        pid = ctx.integer("Player_FromId", pid)
        if pid not in world.players:
            raise _unknown("Player_FromId", pid)
        return ctx.h.player(pid)

    return {k: v for k, v in locals().items() if k.startswith("Player_")}


def _refresh(ctx: Context, kind: str, name: str, members: list) -> Any:
    """The game's Player_GetSquads/GetEntities return a live observer group; here the named
    group's members are recomputed on each call."""
    group = ctx.world.group_named(kind, name)
    if group is None:
        group = ctx.world.add_group(kind, name)
    group.members = list(members)
    return group


def _unknown(fn: str, pid: int) -> Exception:
    from modtest.fakes.context import ScarError

    return ScarError(f"{fn}: no player with id {pid}")


def _state_model(ctx: Context, name: str, p: Any, key: Any) -> float:
    """A key never set reads 0."""
    player = ctx.player(name, p)
    return player.state_model.get(ctx.string(name, key, 2), 0)
