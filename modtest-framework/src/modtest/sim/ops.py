"""The Simulator's state primitives: every change a test or a client (a SCAR fake, the Arena)
makes to a record after it was built goes through one of these, and so does any change a
mechanic shares with them, so they all do it the same way. Tests build records with the World's `add_*` builders (Arrange) and change
them only through these (Arrange and Act alike)."""

from __future__ import annotations

from typing import Dict, Optional

from modtest.sim import accounting, data, effects
from modtest.sim.simulator import SimError, Simulator
from modtest.world import Entity, Player, Squad, Vec3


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


###
# Players
###


def set_resources(sim: Simulator, player_id: int, resources: Dict[str, float]) -> None:
    """Replaces a player's whole stockpile, through accounting (a resource left out goes to 0)."""
    player = _player(sim, player_id, "set_resources")
    delta = {r: resources.get(r, 0) - player.resources.get(r, 0) for r in set(player.resources) | set(resources)}
    accounting.change(sim, player, delta)
    for resource in [r for r in player.resources if r not in resources]:
        del player.resources[resource]


def set_population(sim: Simulator, player_id: int, population: Optional[int] = None, cap: Optional[int] = None) -> None:
    """Sets the population a player uses and/or their population cap."""
    player = _player(sim, player_id, "set_population")
    if population is not None:
        player.population = population
    if cap is not None:
        player.max_population = cap


def set_age(sim: Simulator, player_id: int, age: int) -> None:
    """Sets a player's age (1 dark to 4 imperial) without granting the age upgrade or firing
    an event: the state a test arranges, not an age-up."""
    _player(sim, player_id, "set_age").age = age


def grant_upgrade(sim: Simulator, player_id: int, upgrade: str) -> None:
    """Gives a player an upgrade, without events. Its effects apply to what's spawned or
    queued afterwards; research also raises live squads' hit points on completion."""
    player = _player(sim, player_id, "grant_upgrade")
    if upgrade not in player.upgrades:
        player.upgrades.append(upgrade)


def defeat_player(sim: Simulator, player_id: int) -> None:
    """Marks a player defeated (`Player.alive` false); the SCAR fake also calls the mod's
    `OnPlayerDefeated` hooks."""
    _player(sim, player_id, "defeat_player").alive = False


###
# Entities
###


def create_entity(sim: Simulator, owner: Optional[int], bp: str, pos: Vec3, spawned: bool = True, **fields) -> Entity:
    """Adds an entity during a run (`Entity_Create` makes it unspawned); `fields` are any other
    `Entity` fields, e.g. `complete=False`."""
    return sim.world.add_entity(owner=owner, bp=bp, pos=pos, spawned=spawned, **fields)


def set_spawned(sim: Simulator, entity: int, spawned: bool) -> None:
    _entity(sim, entity, "set_spawned").spawned = spawned


def set_complete(sim: Simulator, entity: int, complete: bool) -> None:
    """Whether a building is complete; an incomplete one can't produce."""
    _entity(sim, entity, "set_complete").complete = complete


def set_entity_resource(sim: Simulator, entity: int, resource: str, amount: float) -> None:
    """What a resource node holds of one resource."""
    _entity(sim, entity, "set_entity_resource").resources[resource] = amount


def _player(sim: Simulator, player: int, fn: str) -> Player:
    if player not in sim.world.players:
        raise SimError(f"{fn}: no player {player}")
    return sim.world.players[player]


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
