"""Production: a building trains squads from its queue.

`train(building, squad)` checks `produced_by` and age, pays the cost and queues the squad;
`cancel(building, index)` refunds it. The front squad counts down its `costs.time`, waiting
while the player lacks population for it, and spawns beside the building when done, with
`GE_BuildItemComplete`; `GE_BuildItemStart` fires when its countdown begins. `rally(building, target)` sets `Entity.rally`; a squad spawned by a
building with one walks there (`Squad.destination`, which the movement mechanic serves).
"""

from __future__ import annotations

from typing import Iterable, Tuple

from modtest.sim import accounting, data, effects, movement, ops, queue
from modtest.sim.simulator import Command, Mechanic, Refused, SimError, Simulator, register

NAME = "production"
KIND = 'squad'
# How far from its building's middle a new squad appears: 4.5 to 8.5 in game_0091, on a side that varies.
# Here always toward positive x, so a test can tell where.
EXIT = 5.5


def train(sim: Simulator, command: Command) -> None:
    player = queue.player_of(sim, command)
    building = queue.building_of(sim, command)
    squad = command.args.get('squad')
    if not isinstance(squad, str):
        raise data.MissingAttribute(f"train needs squad=<blueprint name>, got {squad!r}")
    queue.enqueue(sim, player, building, KIND, squad)


def rally(sim: Simulator, command: Command) -> None:
    """Sets the rally point of one of the player's buildings, complete or not."""
    building = sim.world.entities.get(command.args.get('building'))
    if building is None or building.squad is not None:
        raise Refused(f"no building {command.args.get('building')}")
    if building.owner != command.player:
        raise Refused(f"entity {building.id} belongs to player {building.owner}, not {command.player}")
    ops.set_rally(sim, building.id, movement.position(command.args.get('target'), "rally"))


def tick(sim: Simulator) -> None:
    for building in list(queue.buildings(sim)):
        item = queue.front(building, KIND)
        if item is None:
            continue
        player = sim.world.players[building.owner]
        popcap = effects.costs(sim.world, player, KIND, item.bp).get('popcap', 0)
        # Observed (game_0013): squads wait on the cap. Assumed: the countdown itself waits,
        # not just the spawn.
        if not accounting.population_free(sim, player, popcap):
            continue
        if not item.started:
            # Observed (game_0091): the payload names the unit and the player, not the building
            sim.emit("GE_BuildItemStart", pbg=('blueprint', KIND, item.bp), player=('player', building.owner))
        if not queue.count_down(item):
            continue
        building.queue.pop(0)
        spawn(sim, building, item.bp, popcap)


def spawn(sim: Simulator, building, bp: str, popcap: float) -> None:
    # One member per squad (assumed): the base data has no loadout size.
    x, y, z = building.pos
    squad = ops.spawn_squad(sim, building.owner, bp, (x + EXIT, y, z), count=1, popcap=popcap)
    if building.rally is not None:
        # A rally point means the squad walks there; with nothing to walk it, the test is
        # missing a mechanic rather than the game ignoring the rally.
        if not sim.enabled(movement.NAME):
            raise SimError(f"building {building.id} has a rally point, but the movement mechanic is off, "
                           f"so squad {squad.id} ({bp}) can't walk to it; enable 'movement'")
        # Observed (game_0013): new squads walk to the building's rally point.
        movement.send(squad, building.rally, f"rally point of building {building.id}")
    # Observed (game_0048): the payload names the owner as `player`, not the building
    sim.emit("GE_BuildItemComplete", pbg=('blueprint', KIND, bp), player=('player', building.owner),
             spawnedSquad=('squad', squad.id))


def mod_build_squad(sim: Simulator, player: int, args: tuple) -> Iterable[Tuple[str, dict]]:
    """`LocalCommand_EntityBuildSquad(player, egroup, squadPbg)`: one train on the group's
    least-busy building."""
    building = queue.shortest_queue(sim, player, queue.group_entities(sim, args[1] if len(args) > 1 else None))
    squad = queue.blueprint_name(args[2] if len(args) > 2 else None)
    if building is None or squad is None:
        return []
    return [("train", {'building': building, 'squad': squad})]


def mod_entity_pos(sim: Simulator, player: int, args: tuple) -> Iterable[Tuple[str, dict]]:
    """`LocalCommand_EntityPos(player, egroup, entityCommand, target)`: `CMD_RallyPoint` sets
    the rally point of each of the player's buildings in the group; other commands make no
    entry."""
    if len(args) < 4 or args[2] != "CMD_RallyPoint" or not isinstance(args[3], tuple):
        return []
    return [("rally", {'building': e, 'target': args[3]}) for e in queue.group_entities(sim, args[1])
            if e in sim.world.entities and sim.world.entities[e].owner == player]


register(Mechanic(NAME, tick, at_once=('train',), commands={'train': train, 'cancel': queue.cancel, 'rally': rally},
                  mod_commands={'LocalCommand_EntityBuildSquad': mod_build_squad,
                                'Entity_CancelProductionQueueItem': queue.mod_cancel,
                                'LocalCommand_EntityPos': mod_entity_pos}))
