"""Movement: a squad walks in a straight line to a target position at the data's speed.

`move(squad, target)` sets `Squad.destination`; each tick the squad and its members advance
`movement.speed` × TICK toward it and arrive, exactly on the target, on the tick the rest of
the way fits in one step. No pathfinding, collision or formations (out of scope); a squad's
members stay together at its position. Other mechanics (construction, gathering, a rally
point) set `Squad.destination` themselves and leave the walking to this one.
"""

from __future__ import annotations

import math
from typing import Iterable, Tuple

from modtest.sim import data, queue
from modtest.sim.simulator import Command, Mechanic, Refused, SimError, Simulator, register
from modtest.world import TICK, Squad, Vec3

NAME = "movement"


def distance(a: Vec3, b: Vec3) -> float:
    return math.dist(a, b)


def squad_of(sim: Simulator, command: Command) -> Squad:
    """The live squad the command names, owned by its player."""
    squad = sim.world.squads.get(command.args.get('squad'))
    if squad is None:
        raise Refused(f"no squad {command.args.get('squad')}")
    if squad.owner != command.player:
        raise Refused(f"squad {squad.id} belongs to player {squad.owner}, not {command.player}")
    return squad


def position(value: object, what: str) -> Vec3:
    """A test's `(x, y, z)`; anything else is the test's mistake."""
    if not (isinstance(value, (tuple, list)) and len(value) == 3 and all(isinstance(c, (int, float)) for c in value)):
        raise SimError(f"{what} needs a position (x, y, z), got {value!r}")
    return (float(value[0]), float(value[1]), float(value[2]))


def move(sim: Simulator, command: Command) -> None:
    """A plain move: the last order wins, so it also ends a build or gather task."""
    squad = squad_of(sim, command)
    squad.destination = position(command.args.get('target'), "move")
    squad.building = None
    squad.gathering = None
    squad.dropoff = None


def place(sim: Simulator, squad: Squad, pos: Vec3) -> None:
    """Puts the squad and its members at `pos`."""
    squad.pos = pos
    for member in squad.entities:
        sim.world.entities[member].pos = pos


def tick(sim: Simulator) -> None:
    for id in sorted(sim.world.squads):
        squad = sim.world.squads[id]
        if squad.destination is None:
            continue
        step = float(data.attribute(sim.world, 'squad', squad.bp, 'movement', 'speed')) * TICK
        left = distance(squad.pos, squad.destination)
        if left <= step + 1e-9:
            place(sim, squad, squad.destination)
            squad.destination = None
            continue
        place(sim, squad, tuple(p + (t - p) * step / left for p, t in zip(squad.pos, squad.destination)))


def mod_move_pos(sim: Simulator, player: int, args: tuple) -> Iterable[Tuple[str, dict]]:
    """`LocalCommand_SquadMovePos(player, sgroup, target, queued, reverseMove, split,
    acceptableProximity)`: one move per squad of the player's in the group; the flags are
    ignored."""
    if len(args) < 3 or not isinstance(args[2], tuple):
        return []
    return [("move", {'squad': squad, 'target': args[2]}) for squad in queue.group_squads(sim, args[1], player)]


register(Mechanic(NAME, tick, commands={'move': move}, mod_commands={'LocalCommand_SquadMovePos': mod_move_pos}))
