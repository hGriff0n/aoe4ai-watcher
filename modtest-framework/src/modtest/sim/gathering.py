"""Gathering: workers take resources from a node, carry them to a drop-off and deposit them.

`gather(squad, node)` sends a worker squad (a squad whose `classes` has `worker`) to a
resource node: an entity whose `resources` hold something. Standing at the node it gathers
RATE per second into `Squad.carried` until CAPACITY, then walks to the nearest complete
building of its player that takes that resource, deposits through accounting, and walks back
for more. A node that runs dry stays on the map at 0 (observed: a killed animal or an emptied
bush stays as a 0 HP node) and fires `GE_EntityKilled` with no killer, as the recorder saw.
The base data has no gather rates, carry limits or node amounts: the rate and capacity below
are assumed and a test overrides them with a `gather` attribute on the squad blueprint; node
amounts are declared in `Entity.resources`.
"""

from __future__ import annotations

from typing import Dict, Iterable, List, Optional, Tuple

from modtest.sim import accounting, construction, data, movement, queue
from modtest.sim.simulator import Command, Mechanic, Refused, Simulator, register
from modtest.world import TICK, Entity, Squad

NAME = "gathering"
# Resources gathered per game second and carried at most, for every resource (assumed; the
# base data has neither). Override with `gather={'rate': r, 'capacity': c}` on the squad.
RATE = 0.6
CAPACITY = 10.0
# What a building takes, by `base_id`, when its blueprint has no `dropoff` attribute
# (assumed from the buildings' descriptions; the data has no structured field).
DROPOFFS = {
    'town-center': ("food", "wood", "gold", "stone"),
    'capital-town-center': ("food", "wood", "gold", "stone"),
    'mill': ("food",),
    'lumber-camp': ("wood",),
    'mining-camp': ("gold", "stone"),
}


def gather_attribute(sim: Simulator, squad: Squad, key: str, default: float) -> float:
    if data.has_attribute(sim.world, 'squad', squad.bp, 'gather', key):
        return float(data.attribute(sim.world, 'squad', squad.bp, 'gather', key))
    return default


def takes(sim: Simulator, building: Entity, resource: str) -> bool:
    if data.has_attribute(sim.world, 'entity', building.bp, 'dropoff'):
        return resource in data.attribute(sim.world, 'entity', building.bp, 'dropoff')
    if not data.has_attribute(sim.world, 'entity', building.bp, 'base_id'):
        return False
    return resource in DROPOFFS.get(data.attribute(sim.world, 'entity', building.bp, 'base_id'), ())


def nearest_dropoff(sim: Simulator, squad: Squad, resource: str) -> Optional[Entity]:
    """The squad's player's nearest complete building that takes `resource`; lowest ID on ties."""
    able = [sim.world.entities[e] for e in sorted(sim.world.player_entities(squad.owner))
            if sim.world.entities[e].complete and takes(sim, sim.world.entities[e], resource)]
    if not able:
        return None
    return min(able, key=lambda e: movement.distance(squad.pos, e.pos))


def resource_of(node: Entity) -> Optional[str]:
    """The resource the node still holds, if any."""
    return next((r for r, amount in node.resources.items() if amount > 0), None)


def arrived(sim: Simulator, squad: Squad, target: Entity) -> bool:
    """Standing still within reach of the target (half its footprint plus REACH)."""
    reach = construction.footprint(sim, target.bp) / 2 + construction.REACH
    return squad.destination is None and movement.distance(squad.pos, target.pos) <= reach + 1e-9


###
# Commands
###


def gather(sim: Simulator, command: Command) -> None:
    squad = movement.squad_of(sim, command)
    if "worker" not in data.attribute(sim.world, 'squad', squad.bp, 'classes'):
        raise Refused(f"squad {squad.id} ({squad.bp}) is not a worker")
    node = sim.world.entities.get(command.args.get('node'))
    if node is None:
        raise Refused(f"no entity {command.args.get('node')}")
    if resource_of(node) is None:
        raise Refused(f"entity {node.id} ({node.bp}) holds no resources")
    squad.gathering = node.id
    squad.dropoff = None
    squad.building = squad.entering = None  # the last order wins
    movement.send(squad, node.pos, f"gather order on node {node.id}")


###
# Ticks
###


def tick(sim: Simulator) -> None:
    for id in sorted(sim.world.squads):
        squad = sim.world.squads[id]
        if squad.gathering is None:
            continue
        if squad.dropoff is not None:
            return_load(sim, squad)
        else:
            work(sim, squad)


def work(sim: Simulator, squad: Squad) -> None:
    node = sim.world.entities.get(squad.gathering)
    if node is None or resource_of(node) is None:
        # Nothing left here: bring home what's carried, else stand idle.
        if sum(squad.carried.values()) > 0:
            go_home(sim, squad)
        else:
            squad.gathering = None
        return
    if not arrived(sim, squad, node):
        if squad.destination is None:
            movement.send(squad, node.pos, f"gather order on node {node.id}")
        return
    resource = resource_of(node)
    capacity = gather_attribute(sim, squad, 'capacity', CAPACITY)
    room = capacity - sum(squad.carried.values())
    taken = min(gather_attribute(sim, squad, 'rate', RATE) * TICK, room, node.resources[resource])
    squad.carried[resource] = squad.carried.get(resource, 0) + taken
    node.resources[resource] -= taken
    if node.resources[resource] <= 1e-9:
        node.resources[resource] = 0
        # Observed (game_0011): an emptied berry bush fires GE_EntityKilled with no killer and
        # stays on the map.
        sim.emit("GE_EntityKilled", victim=('entity', node.id))
    if sum(squad.carried.values()) >= capacity - 1e-9:
        go_home(sim, squad)


def go_home(sim: Simulator, squad: Squad) -> None:
    """Heads for the nearest drop-off of what's carried; with none, the squad stands full."""
    resource = max(squad.carried, key=squad.carried.get)
    dropoff = nearest_dropoff(sim, squad, resource)
    if dropoff is None:
        return
    squad.dropoff = dropoff.id
    movement.send(squad, dropoff.pos, f"trip to drop-off {dropoff.id} with its load")


def return_load(sim: Simulator, squad: Squad) -> None:
    dropoff = sim.world.entities.get(squad.dropoff)
    if dropoff is None or not dropoff.complete:
        squad.dropoff = None
        go_home(sim, squad)
        return
    if not arrived(sim, squad, dropoff):
        if squad.destination is None:
            movement.send(squad, dropoff.pos, f"trip to drop-off {dropoff.id} with its load")
        return
    accounting.change(sim, sim.world.players[squad.owner], dict(squad.carried))
    squad.carried = {}
    squad.dropoff = None
    node = sim.world.entities.get(squad.gathering)
    if node is not None and resource_of(node) is not None:
        movement.send(squad, node.pos, f"trip back to node {node.id}")
    else:
        squad.gathering = None


###
# Mod commands
###


def mod_squad_entity(sim: Simulator, player: int, args: tuple) -> Iterable[Tuple[str, dict]]:
    """`LocalCommand_SquadEntity(player, sgroup, squadCommand, target, queued)`: `SCMD_Gather`
    sends each of the player's squads in the group to the target group's first entity."""
    if len(args) < 4 or args[2] != "SCMD_Gather":
        return []
    targets = queue.group_entities(sim, args[3])
    if not targets:
        return []
    return [("gather", {'squad': s, 'node': targets[0]}) for s in queue.group_squads(sim, args[1], player)]


register(Mechanic(NAME, tick, requires=("movement", "accounting"), commands={'gather': gather},
                  mod_commands={'LocalCommand_SquadEntity': mod_squad_entity}))
