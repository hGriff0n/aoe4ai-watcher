"""The Simulator's state primitives: every change to a running game that more than one caller
makes (a mechanic, a SCAR fake, a test's Act step, the Arena) goes through one of these, so
they all do it the same way. Each is built on the World's record constructors (`add_*`,
`destroy_*`), the same ones a test's Arrange step uses directly."""

from __future__ import annotations

from typing import Optional

from modtest.sim import accounting, data, effects
from modtest.sim.simulator import SimError, Simulator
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


def set_pos(sim: Simulator, pos: Vec3, squad: Optional[int] = None, entity: Optional[int] = None) -> None:
    """Places a squad, with its members, or one entity at `pos`. Only the position changes:
    any order the squad is carrying out stays as it was."""
    if (squad is None) == (entity is None):
        raise SimError("set_pos needs exactly one of squad= or entity=")
    if squad is not None:
        record = _squad(sim, squad, "set_pos")
        record.pos = pos
        for member in record.entities:
            sim.world.entities[member].pos = pos
        return
    _entity(sim, entity, "set_pos").pos = pos


def set_health(sim: Simulator, fraction: float, squad: Optional[int] = None, entity: Optional[int] = None) -> None:
    """Sets one entity's health, or every member's, to `fraction` of its max health."""
    if (squad is None) == (entity is None):
        raise SimError("set_health needs exactly one of squad= or entity=")
    members = _squad(sim, squad, "set_health").entities if squad is not None else [_entity(sim, entity, "set_health").id]
    for member in members:
        record = sim.world.entities[member]
        record.health = record.max_health * float(fraction)


def set_visible(sim: Simulator, player: int, visible: bool, squad: Optional[int] = None, entity: Optional[int] = None) -> None:
    """Sets whether `player` sees a squad (and its members) or an entity. The World holds
    visibility as test-set data (no fog mechanic), so this only records it."""
    sim.world.set_visible(player, visible, squad=squad, entity=entity)


def _squad(sim: Simulator, squad: int, fn: str) -> Squad:
    if squad not in sim.world.squads:
        raise SimError(f"{fn}: no squad {squad} (destroyed or never added)")
    return sim.world.squads[squad]


def _entity(sim: Simulator, entity: int, fn: str):
    if entity not in sim.world.entities:
        raise SimError(f"{fn}: no entity {entity} (destroyed or never added)")
    return sim.world.entities[entity]


def destroy_squad(sim: Simulator, squad: int) -> None:
    """Removes a squad and its members; accounting frees its population on the next tick."""
    sim.world.destroy_squad(squad)


def destroy_entity(sim: Simulator, entity: int) -> None:
    sim.world.destroy_entity(entity)
