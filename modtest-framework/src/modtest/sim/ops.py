"""World changes that more than one client makes, so a mechanic and a SCAR fake that do the
same thing do it the same way: spawning a squad, setting a stockpile."""

from __future__ import annotations

from typing import Optional

from modtest.sim import accounting, data, effects
from modtest.sim.simulator import Simulator
from modtest.world import Squad, Vec3


def spawn_squad(
    sim: Simulator,
    owner: int,
    bp: str,
    pos: Vec3,
    count: int = 1,
    health: Optional[float] = None,
    popcap: Optional[float] = None,
) -> Squad:
    """Adds a spawned squad of `count` members. `health` defaults to the data's hitpoints after
    the owner's upgrades, else 100. `popcap` defaults to the data's `costs.popcap`, else 0;
    with accounting on, it's taken from the owner's population, cap or no cap."""
    player = sim.world.players.get(owner)
    has_data = player is not None and data.has_attribute(sim.world, 'squad', bp, 'costs')
    if health is None:
        has_hp = player is not None and data.has_attribute(sim.world, 'squad', bp, 'hitpoints')
        health = effects.hitpoints(sim.world, player, 'squad', bp) if has_hp else 100.0
    if popcap is None:
        popcap = effects.costs(sim.world, player, 'squad', bp).get('popcap', 0) if has_data else 0
    squad = sim.world.add_squad(owner=owner, bp=bp, pos=pos, health=health, count=count)
    if player is not None:
        accounting.take_population(sim, player, squad, popcap)
    return squad


def set_resource(sim: Simulator, player_id: int, resource: str, amount: float) -> None:
    """Sets one stockpile through accounting, as a change by the difference."""
    player = sim.world.players[player_id]
    accounting.change(sim, player, {resource: amount - player.resources.get(resource, 0)})
