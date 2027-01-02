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

from modtest.sim import data, ops, queue
from modtest.sim.simulator import Command, Mechanic, Ref, Refused, SimError, Simulator, register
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


def send(squad: Squad, target: Vec3, reason: str) -> None:
    """Starts the squad walking to `target`. `reason` names the order that sent it ("move
    order", "rally point of building 100"), so a missing `movement.speed` names it too. Moves queued behind the last order go."""
    squad.destination = target
    squad.queued_moves, squad.queued_garrison = [], None
    squad.move_reason = reason


WALK_OUT = "walk out"  # of something it was inside
SKIPPED = 1  # beside the building it sometimes was up to 3 (game_0098)


def stop(squad: Squad) -> None:
    """Ends whatever the squad does, with what is queued behind it. What it carries stays."""
    squad.destination = squad.building = squad.gathering = squad.dropoff = squad.entering = None
    squad.queued_moves, squad.queued_garrison, squad.move_reason = [], None, ""


def order(squad: Squad, target: Vec3, reason: str, queued: bool) -> None:
    """Sends the squad to `target`, in place of what it does or, with `queued`, behind its walk. A walk out gives
    way to both (game_0096). A garrison waiting last is skipped once something is queued behind it (game_0097), and so is
    the one it is at when that comes within `SKIPPED` ticks (game_0098)."""
    skipped = squad.entering is not None and squad.entering_ticks <= SKIPPED
    if queued and squad.move_reason != WALK_OUT and not skipped:
        if squad.building is not None or squad.gathering is not None:
            raise Refused(f"squad {squad.id} builds or gathers, and a move queued behind that isn't modelled")
        if squad.destination is not None:
            if squad.queued_garrison is not None:
                squad.queued_moves.pop()
                squad.queued_garrison = None
            squad.queued_moves.append(target)
            return
    stop(squad)
    send(squad, target, reason)


def move(sim: Simulator, command: Command) -> None:
    """A plain move: the last order wins, so it also ends a build or gather task. With `queued`, a
    walking squad goes there afterwards (seen in game_0091)."""
    squad = squad_of(sim, command)
    target = position(command.args.get('target'), "move")
    order(squad, target, "move order", bool(command.args.get('queued')))


def place(sim: Simulator, squad: Squad, pos: Vec3) -> None:
    """Puts the squad and its members at `pos`, through the same primitive the fakes use."""
    ops.set_pos(sim, Ref('squad', squad.id), pos)


def speed(sim: Simulator, squad: Squad) -> float:
    """The squad's `movement.speed`; without one, the error names the order that needs it,
    since a squad can be sent walking by an order the test never gave it directly."""
    try:
        return float(data.attribute(sim.world, 'squad', squad.bp, 'movement', 'speed'))
    except data.MissingAttribute as missing:
        raise data.MissingAttribute(f"squad {squad.id} can't walk for its {squad.move_reason or 'order'}: {missing}") from missing


def go_on(squad: Squad) -> None:
    """Starts the order queued behind the one the squad is done with, or leaves it still."""
    squad.destination, squad.move_reason = None, ""
    if squad.queued_moves:
        (target, *later), holder = squad.queued_moves, squad.queued_garrison
        send(squad, target, "queued move order")
        if later:
            squad.queued_moves, squad.queued_garrison = later, holder
        else:
            squad.entering, squad.entering_ticks = holder, 0


def tick(sim: Simulator) -> None:
    for id in sorted(sim.world.squads):
        squad = sim.world.squads[id]
        if squad.destination is None:
            continue
        left = distance(squad.pos, squad.destination)
        # standing on the target already needs no speed: an order there costs no walk
        step = speed(sim, squad) * TICK if left > 1e-9 else 0.0
        if left <= step + 1e-9:
            place(sim, squad, squad.destination)
            go_on(squad)
            continue
        place(sim, squad, tuple(p + (t - p) * step / left for p, t in zip(squad.pos, squad.destination)))


def mod_move_pos(sim: Simulator, player: int, args: tuple) -> Iterable[Tuple[str, dict]]:
    """`LocalCommand_SquadMovePos(player, sgroup, target, queued, reverseMove, split,
    acceptableProximity)`: one move per squad of the player's in the group; the flags after
    `queued` are ignored."""
    if len(args) < 3 or not isinstance(args[2], tuple):
        return []
    queued = {'queued': True} if len(args) > 3 and args[3] else {}
    return [("move", {'squad': squad, 'target': args[2]} | queued) for squad in queue.group_squads(sim, args[1], player)]


register(Mechanic(NAME, tick, commands={'move': move}, mod_commands={'LocalCommand_SquadMovePos': mod_move_pos}))
