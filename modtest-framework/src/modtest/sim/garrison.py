"""Garrisoning: squads go inside a building or another squad, and come out.

`garrison(squad, holder)` sends a squad there; it goes in once it is within reach. What is queued behind
that is never done, whatever lets the squad out, and skips the garrison when it comes within a tick of it
(`movement.SKIPPED`). A squad for which a building has no `Entity.room`, or whose holder is gone, goes on to what is
queued behind, or stands there idle: that last is assumed, no game has shown it. One queued behind a walk is skipped when something is queued behind it
in turn: the game takes a garrison only as the first or the last order. `ungarrison(holder)` lets everyone out, and
`return_to_work(squad)` one squad. So does the destruction of the holder (`World.destroy_*`), which they survive.
On the first tick a squad is outside, the game's own walk out begins: to the building's rally or none. An order given on
that tick is lost to it, one given on the next isn't. The way back to work, to where the squad was when it was sent in,
begins `BACK` ticks after it came out, and a tick later for each other one let out with it. Until then its ability slot is filled, and an order, queued or not, replaces it.
The rest was seen in game_0096, game_0097 and game_0098, which also show that no event tells of a squad that came out.
"""

from __future__ import annotations

from typing import Iterable, List, Optional, Tuple

from modtest.sim import construction, movement, queue
from modtest.sim.production import EXIT
from modtest.sim.simulator import Command, Mechanic, Refused, Simulator, register
from modtest.world import Squad, Vec3

NAME = "garrison"
BACK = 6  # the game took 5 to 12 for up to five let out together (game_0097)
_ABILITY = "COMMITTED_ABILITY"


def holder_position(sim: Simulator, holder: int) -> Optional[Vec3]:
    record = sim.world.entities.get(holder) or sim.world.squads.get(holder)
    return record.pos if record is not None else None


def reach(sim: Simulator, holder: int) -> float:
    building = sim.world.entities.get(holder)
    return (construction.footprint(sim, building.bp) / 2 if building else 0) + construction.REACH


###
# Commands
###


def garrison(sim: Simulator, command: Command) -> None:
    """Whether the holder takes the squad isn't checked. Its room is, once the squad is there."""
    squad = movement.squad_of(sim, command)
    holder = command.args.get('holder')
    target = holder_position(sim, holder)
    if target is None:
        raise Refused(f"no holder {holder}")
    if squad.hold_entity is not None or squad.hold_squad is not None:
        raise Refused(f"squad {squad.id} is inside something")
    movement.order(squad, target, "garrison order", bool(command.args.get('queued')))
    squad.sent_from = squad.pos
    if squad.queued_moves and not squad.entering:
        squad.queued_garrison = holder
    elif not squad.queued_moves:
        squad.entering, squad.entering_ticks = holder, 0


def ungarrison(sim: Simulator, command: Command) -> None:
    holder = command.args.get('holder')
    record = sim.world.entities.get(holder) or sim.world.squads.get(holder)
    if record is None or record.owner != command.player:
        raise Refused(f"no holder {holder} of player {command.player}")
    for id in sorted(sim.world.held_by(holder)):
        let_out(sim, sim.world.squads[id], record.pos, getattr(record, 'rally', None))


def return_to_work(sim: Simulator, command: Command) -> None:
    squad = movement.squad_of(sim, command)
    holder = squad.hold_entity if squad.hold_entity is not None else squad.hold_squad
    if holder is None:
        raise Refused(f"squad {squad.id} is not inside anything")
    let_out(sim, squad, holder_position(sim, holder), squad.sent_from,
            back_in=BACK + sum(s.back_in is not None and s.out_ticks == 0 for s in sim.world.squads.values()))
    squad.targets[_ABILITY] = squad.entities[0]


def let_out(sim: Simulator, squad: Squad, from_: Vec3, toward: Optional[Vec3], back_in: Optional[int] = None) -> None:
    x, y, z = from_
    movement.place(sim, squad, (x + EXIT, y, z))
    squad.release(toward, back_in)


###
# Ticks
###


def tick(sim: Simulator) -> None:
    for id in sorted(sim.world.squads):
        squad = sim.world.squads[id]
        if squad.out_ticks is not None:
            (start_back if squad.back_in is not None else walk_out)(squad)
        elif squad.entering is not None:
            go_in(sim, squad)


def walk_out(squad: Squad) -> None:
    """The walk out on the squad's first two ticks outside: the second time it replaces what was ordered on the first."""
    movement.stop(squad)
    if squad.walk_out is not None:
        movement.send(squad, squad.walk_out, movement.WALK_OUT)
    squad.out_ticks += 1
    if squad.out_ticks == 2:
        squad.out_ticks = squad.walk_out = None


def start_back(squad: Squad) -> None:
    """The wait before the way back to work, which any order from the second tick outside on ends."""
    if squad.out_ticks < 1:
        movement.stop(squad)
    replaced = squad.destination is not None or squad.building is not None or squad.gathering is not None
    squad.out_ticks += 1
    if replaced or squad.out_ticks == squad.back_in:
        if not replaced and squad.walk_out is not None:
            movement.send(squad, squad.walk_out, "way back to work")
        squad.targets.pop(_ABILITY, None)
        squad.out_ticks, squad.walk_out, squad.back_in = None, None, None


def go_in(sim: Simulator, squad: Squad) -> None:
    target = holder_position(sim, squad.entering)
    squad.entering_ticks += 1
    if target is None:
        squad.entering = None
        movement.go_on(squad)
    elif squad.destination in (None, target) and movement.distance(squad.pos, target) <= reach(sim, squad.entering) + 1e-9:
        holder = squad.entering
        building = sim.world.entities.get(holder)
        if building and building.room is not None and len(sim.world.held_by(holder)) >= building.room:
            squad.entering = None
            movement.go_on(squad)
            return
        movement.stop(squad)
        movement.place(sim, squad, target)
        if building:
            squad.hold_entity = holder
        else:
            squad.hold_squad = holder


###
# Mod commands
###


def mod_load(sim: Simulator, player: int, args: tuple) -> Iterable[Tuple[str, dict]]:
    """`LocalCommand_SquadEntity` and `LocalCommand_SquadSquad(player, sgroup, SCMD_Load, target, queued)`."""
    if len(args) < 5 or args[2] != "SCMD_Load":
        return []
    holders = queue.group_entities(sim, args[3]) or queue.group_squads(sim, args[3], player)
    return [("garrison", {'squad': s, 'holder': holders[0], 'queued': bool(args[4])})
            for s in queue.group_squads(sim, args[1], player)] if holders else []


def mod_unload(sim: Simulator, player: int, args: tuple) -> Iterable[Tuple[str, dict]]:
    """`CMD_UnloadSquads` of buildings, by `LocalCommand_Entity` or `LocalCommand_EntityPos`, and `SCMD_UnloadSquads`
    of carriers by `LocalCommand_SquadPos`. One queued behind a carrier's move isn't modelled."""
    holders: List[int] = []
    if len(args) >= 3 and args[2] == "CMD_UnloadSquads":
        holders = queue.group_entities(sim, args[1])
    elif len(args) >= 5 and args[2] == "SCMD_UnloadSquads" and not args[4]:
        holders = queue.group_squads(sim, args[1], player)
    return [("ungarrison", {'holder': h}) for h in holders]


def mod_return(sim: Simulator, player: int, args: tuple) -> Iterable[Tuple[str, dict]]:
    """`LocalCommand_SquadSquadAbility(player, sgroup, sgroup, villager_return_to_work, ...)`."""
    if len(args) < 4 or queue.blueprint_name(args[3]) != "villager_return_to_work":
        return []
    return [("return_to_work", {'squad': s}) for s in queue.group_squads(sim, args[1], player)]


register(Mechanic(NAME, tick, requires=("movement",),
                  commands={'garrison': garrison, 'ungarrison': ungarrison, 'return_to_work': return_to_work},
                  mod_commands={'LocalCommand_SquadEntity': mod_load, 'LocalCommand_SquadSquad': mod_load,
                                'LocalCommand_Entity': mod_unload, 'LocalCommand_EntityPos': mod_unload,
                                'LocalCommand_SquadPos': mod_unload, 'LocalCommand_SquadSquadAbility': mod_return}))
