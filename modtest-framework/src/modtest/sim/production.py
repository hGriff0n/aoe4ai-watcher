"""Production: a building trains squads from its queue.

`train(building, squad)` checks `produced_by` and age, pays the cost and queues the squad;
`cancel(building, index)` refunds it. The front squad counts down its `costs.time`, waiting
while the player lacks population for it, and spawns at the building when done, with
`GE_BuildItemComplete`.
"""

from __future__ import annotations

from typing import Iterable, Tuple

from modtest.sim import accounting, data, effects, queue
from modtest.sim.simulator import Command, Mechanic, Simulator, register

NAME = "production"
KIND = 'squad'


def train(sim: Simulator, command: Command) -> None:
    player = queue.player_of(sim, command)
    building = queue.building_of(sim, command)
    squad = command.args.get('squad')
    if not isinstance(squad, str):
        raise data.MissingAttribute(f"train needs squad=<blueprint name>, got {squad!r}")
    queue.enqueue(sim, player, building, KIND, squad)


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
        if not queue.count_down(item):
            continue
        building.queue.pop(0)
        spawn(sim, building, item.bp, popcap)


def spawn(sim: Simulator, building, bp: str, popcap: float) -> None:
    player = sim.world.players[building.owner]
    health = effects.hitpoints(sim.world, player, KIND, bp)
    # One member per squad (assumed): the base data has no loadout size.
    squad = sim.world.add_squad(owner=player.id, bp=bp, pos=building.pos, health=health, count=1)
    accounting.take_population(sim, player, squad, popcap)
    sim.emit("GE_BuildItemComplete", executer=('entity', building.id), spawnedSquad=('squad', squad.id),
             pbg=('blueprint', KIND, bp))


def mod_build_squad(sim: Simulator, player: int, args: tuple) -> Iterable[Tuple[str, dict]]:
    """`LocalCommand_EntityBuildSquad(player, egroup, squadPbg)`: one train on the group's
    least-busy building."""
    building = queue.shortest_queue(sim, player, queue.group_entities(sim, args[1] if len(args) > 1 else None))
    squad = queue.blueprint_name(args[2] if len(args) > 2 else None)
    if building is None or squad is None:
        return []
    return [("train", {'building': building, 'squad': squad})]


register(Mechanic(NAME, tick, commands={'train': train, 'cancel': queue.cancel},
                  mod_commands={'LocalCommand_EntityBuildSquad': mod_build_squad}))
