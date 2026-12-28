"""The Simulator's state primitives: every change a test or a client (a SCAR fake, the Arena)
makes to a record after it was built goes through one of these, and so does any change a
mechanic shares with them, so they all do it the same way. Tests build records with the World's `add_*` builders (Arrange) and change
them only through these (Arrange and Act alike)."""

from __future__ import annotations

from typing import Dict, Optional

from modtest.sim import accounting, data, effects
from modtest.sim.simulator import Ref, SimError, Simulator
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


def set_pos(sim: Simulator, id: "int | Ref", pos: Vec3) -> None:
    """Places a squad, with its members, or one entity at `pos`. Only the position changes:
    any order the squad is carrying out stays as it was."""
    ref = sim.resolve(id, "set_pos")
    if ref.kind == 'squad':
        record = sim.world.squads[ref.id]
        record.pos = pos
        for member in record.entities:
            sim.world.entities[member].pos = pos
        return
    sim.world.entities[ref.id].pos = pos


def set_health(sim: Simulator, id: "int | Ref", fraction: float) -> None:
    """Sets one entity's health, or every member's, to `fraction` of its max health."""
    ref = sim.resolve(id, "set_health")
    members = sim.world.squads[ref.id].entities if ref.kind == 'squad' else [ref.id]
    for member in members:
        record = sim.world.entities[member]
        record.health = record.max_health * float(fraction)


def set_visible(sim: Simulator, id: "int | Ref", player: int, visible: bool) -> None:
    """Sets whether `player` sees a squad (and its members) or an entity. The World holds
    visibility as test-set data (no fog mechanic), so this only records it."""
    ref = sim.resolve(id, "set_visible")
    sim.world.set_visible(player, visible, **{ref.kind: ref.id})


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


def set_state_model(sim: Simulator, player_id: int, key: str, value: float) -> None:
    """Sets one player state-model value, such as a civ's progress bar, with no event."""
    sim.world.players[player_id].state_model[key] = value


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


def set_rally(sim: Simulator, entity: int, target: Optional[Vec3]) -> None:
    """A building's rally point: where squads it produces walk to (None clears it)."""
    _entity(sim, entity, "set_rally").rally = target


def set_entity_state_model(sim: Simulator, entity: int, key: str, value: float) -> None:
    """Sets one entity state-model value, such as a civ building's counter, with no event."""
    _entity(sim, entity, "set_entity_state_model").state_model[key] = value


def set_entity_resource(sim: Simulator, entity: int, resource: str, amount: float) -> None:
    """What a resource node holds of one resource."""
    _entity(sim, entity, "set_entity_resource").resources[resource] = amount


def set_capture(sim: Simulator, entity: int, player: int, progress: float) -> None:
    """How far `player`'s capture of a holy site is, 0 to 1. At 1 the player owns it."""
    site = _entity(sim, entity, "set_capture")
    site.capture[player] = progress
    if progress >= 1:
        site.owner = player


###
# Squads
###


def set_targets(sim: Simulator, squad: int, targets: Dict[str, int], destination: Optional[Vec3] = None,
                attack_moving: bool = False) -> None:
    """What a squad does that no mechanic models: the entities in its state-tree slots, by slot
    name, and where it walks to."""
    record = _squad(sim, squad, "set_targets")
    record.targets, record.destination, record.attack_moving = dict(targets), destination, attack_moving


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


def set_blueprint(sim: Simulator, id: "int | Ref", bp: str) -> None:
    """Changes a squad's or entity's blueprint in place, keeping its ID, as veterancy or an
    animal's death does in the game. Fires no event."""
    ref = sim.resolve(id, "set_blueprint")
    (sim.world.squads if ref.kind == 'squad' else sim.world.entities)[ref.id].bp = bp


def destroy_squad(sim: Simulator, squad: int) -> None:
    """Removes a squad and its members; accounting frees its population on the next tick."""
    sim.world.destroy_squad(squad)


def destroy_entity(sim: Simulator, entity: int) -> None:
    sim.world.destroy_entity(entity)


###
# Simulator methods
###

# Every primitive is also a method of the Simulator (`sim.set_pos(7, pos)`,
# `runner.sim.set_age(1, 2)`), so tests call them where they hold the engine.
PRIMITIVES = [
    spawn_squad, set_resource, set_resources, set_population, set_state_model, set_age, grant_upgrade, defeat_player,
    set_pos, set_health, set_visible, create_entity, set_spawned, set_complete, set_entity_resource, set_rally,
    set_entity_state_model, set_capture, set_targets, set_blueprint, destroy_squad, destroy_entity,
]
for _primitive in PRIMITIVES:
    setattr(Simulator, _primitive.__name__, _primitive)
