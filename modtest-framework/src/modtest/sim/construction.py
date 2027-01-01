"""Construction: villagers place a building and raise it from a site to a complete building.

`build(blueprint, pos, builders=[squad ids])` checks the placement (map bounds, no overlap
with another footprint, the player's age, builders that can build it), pays the cost and
creates the building incomplete at START_HEALTH of its hit points (observed in game_0010,
before the cheat), with `GE_ConstructionStart`. Builders walk to it (through `Squad.
destination`) and, once in reach, raise `Entity.progress` by TICK / `costs.time` each per
tick, so two builders build twice as fast (assumed). Health rises with progress; at 1 the
building is complete and `GE_ConstructionComplete` fires. `cancel_construction(building)`
refunds the cost, removes the site and fires `GE_ConstructionCancelled` on that tick.
"""

from __future__ import annotations

from typing import Iterable, List, Optional, Tuple

from modtest.sim import accounting, data, effects, movement, queue
from modtest.sim.simulator import Command, Mechanic, Refused, Simulator, register
from modtest.world import TICK, Entity, Player, Squad, Vec3

NAME = "construction"
KIND = 'entity'
# A placed building starts at this share of its hit points (observed: 75 of 750, 200 of
# 2000, 500 of 5000 in game_0010; game_0011 shows other shares for some buildings).
START_HEALTH = 0.1
# Side of a building's square footprint when the blueprint has no `footprint` attribute
# (assumed: the base data has no sizes; override per blueprint).
FOOTPRINT = 4.0
# How far from the footprint's edge a builder still counts as on site (assumed).
REACH = 1.0


def footprint(sim: Simulator, bp: str) -> float:
    if data.has_attribute(sim.world, KIND, bp, 'footprint'):
        return float(data.attribute(sim.world, KIND, bp, 'footprint'))
    return FOOTPRINT


def overlaps(sim: Simulator, bp: str, pos: Vec3, other: Entity) -> bool:
    """Whether a `bp` footprint at `pos` would share ground with `other`'s footprint."""
    half = (footprint(sim, bp) + footprint(sim, other.bp)) / 2
    return abs(pos[0] - other.pos[0]) < half - 1e-9 and abs(pos[2] - other.pos[2]) < half - 1e-9


def site_problem(sim: Simulator, bp: str, pos: Vec3) -> Optional[str]:
    """Why a `bp` can't stand at `pos`: off the map (centred on the origin) or on another footprint."""
    half = footprint(sim, bp) / 2
    if abs(pos[0]) + half > sim.world.width / 2 or abs(pos[2]) + half > sim.world.length / 2:
        return f"{bp} at {pos} is off the {sim.world.width}x{sim.world.length} map"
    for other in sim.world.entities.values():
        if other.squad is None and overlaps(sim, bp, pos, other):
            return f"{bp} at {pos} overlaps entity {other.id} ({other.bp}) at {other.pos}"
    return None


def check_placement(sim: Simulator, player: Player, bp: str, pos: Vec3, builders: List[Squad]) -> None:
    """The site, the player's age, and builders whose `base_id` the building's `produced_by` lists."""
    problem = site_problem(sim, bp, pos)
    if problem:
        raise Refused(problem)
    age = data.attribute(sim.world, KIND, bp, 'age')
    if player.age < age:
        raise Refused(f"{bp} needs age {age}, player {player.id} is in age {player.age}")
    producers = data.attribute(sim.world, KIND, bp, 'produced_by')
    for squad in builders:
        base_id = data.attribute(sim.world, 'squad', squad.bp, 'base_id')
        if base_id not in producers:
            raise Refused(f"squad {squad.id} ({base_id}) can't build {bp}; built by {producers}")


def builders_of(sim: Simulator, command: Command) -> List[Squad]:
    out = []
    for id in command.args.get('builders', ()):
        squad = sim.world.squads.get(id)
        if squad is None:
            raise Refused(f"no squad {id}")
        if squad.owner != command.player:
            raise Refused(f"squad {id} belongs to player {squad.owner}, not {command.player}")
        out.append(squad)
    return out


def build(sim: Simulator, command: Command) -> None:
    player = queue.player_of(sim, command)
    bp = command.args.get('blueprint')
    if not isinstance(bp, str):
        raise data.MissingAttribute(f"build needs blueprint=<entity blueprint name>, got {bp!r}")
    pos = movement.position(command.args.get('pos'), "build")
    builders = builders_of(sim, command)
    check_placement(sim, player, bp, pos, builders)
    costs = effects.costs(sim.world, player, KIND, bp)
    hitpoints = effects.hitpoints(sim.world, player, KIND, bp)
    paid = {} if command.args.get('free') else accounting.charge(sim, player, costs)
    site = sim.world.add_entity(owner=player.id, bp=bp, pos=pos, health=START_HEALTH * hitpoints,
                                max_health=hitpoints, complete=False, cost=paid)
    for squad in builders:
        assign(squad, site)
    site_event(sim, "GE_ConstructionStart", site)


def site_event(sim: Simulator, name: str, site: Entity) -> None:
    # Observed (game_0048): the GE_Construction* events carry the building as `entity`, its
    # blueprint as `pbg` and its owner as `player`; there is no `executer`.
    # ponytail: GE_ConstructionWorkerStart shares the shape by assumption; no recording of its fields
    sim.emit(name, entity=('entity', site.id), pbg=('blueprint', KIND, site.bp), player=('player', site.owner))


def assign(squad: Squad, site: Entity) -> None:
    """Makes the squad a builder of the site; the last order wins, so a gatherer drops its
    node (what it carries stays with it)."""
    squad.building, squad.entering = site.id, None
    squad.gathering = None
    squad.dropoff = None
    movement.send(squad, site.pos, f"build order for site {site.id}")


def on_site(sim: Simulator, site: Entity) -> List[Squad]:
    """The site's assigned builders that are within reach of it."""
    reach = footprint(sim, site.bp) / 2 + REACH
    return [s for s in sim.world.squads.values()
            if s.building == site.id and movement.distance(s.pos, site.pos) <= reach + 1e-9]


def sites(sim: Simulator) -> Iterable[Entity]:
    """Every incomplete player-owned building, in entity-ID order."""
    for id in sorted(sim.world.entities):
        entity = sim.world.entities[id]
        if not entity.complete and entity.owner is not None and entity.squad is None:
            yield entity


def tick(sim: Simulator) -> None:
    for site in list(sites(sim)):
        builders = on_site(sim, site)
        if not builders:
            continue
        if site.progress == 0:
            # Observed (game_0010): fires when the hit points start rising, not at placement.
            site_event(sim, "GE_ConstructionWorkerStart", site)
        player = sim.world.players[site.owner]
        time = float(effects.costs(sim.world, player, KIND, site.bp).get('time', 0))
        site.progress = 1.0 if time <= 0 else min(1.0, site.progress + len(builders) * TICK / time)
        site.health = site.max_health * (START_HEALTH + (1 - START_HEALTH) * site.progress)
        if site.progress >= 1.0 - 1e-9:
            complete(sim, site)


def complete(sim: Simulator, site: Entity) -> None:
    site.complete = True
    site.progress = 1.0
    site.health = site.max_health
    release(sim, site)
    site_event(sim, "GE_ConstructionComplete", site)


def release(sim: Simulator, site: Entity) -> None:
    for squad in sim.world.squads.values():
        if squad.building == site.id:
            squad.building = None


def site_of(sim: Simulator, command: Command) -> Entity:
    site = sim.world.entities.get(command.args.get('building'))
    if site is None:
        raise Refused(f"no entity {command.args.get('building')}")
    if site.owner != command.player:
        raise Refused(f"entity {site.id} belongs to player {site.owner}, not {command.player}")
    if site.complete:
        raise Refused(f"building {site.id} is complete; it has no construction to cancel")
    return site


def cancel_construction(sim: Simulator, command: Command) -> None:
    """Refunds what was paid (the recorder's `GE_PlayerAddResource` on the cancel tick looks
    like the whole cost, game_0013), removes the site and frees its builders."""
    site = site_of(sim, command)
    accounting.refund(sim, queue.player_of(sim, command), site.cost)
    release(sim, site)
    # The event goes out before the site is removed, so a listener's `entity` handle still
    # works (the recorder shows the entity at 0 HP on that tick, then gone on the next).
    site_event(sim, "GE_ConstructionCancelled", site)
    sim.world.destroy_entity(site.id)


###
# Mod commands
###


def mod_squad_construct(sim: Simulator, player: int, args: tuple) -> Iterable[Tuple[str, dict]]:
    """`LocalCommand_PlayerSquadConstructBuilding(player, sgroup, ebp, position, facingPos,
    queued)`: one build with the group's own squads as builders. It charges nothing (game_0089), so a
    cancel refunds nothing either. Facing is ignored."""
    bp = queue.blueprint_name(args[2] if len(args) > 2 else None)
    if bp is None or len(args) < 4 or not isinstance(args[3], tuple):
        return []
    return [("build", {'blueprint': bp, 'pos': args[3], 'builders': queue.group_squads(sim, args[1], player),
                       'free': True})]


def mod_place_planned(sim: Simulator, player: int, args: tuple) -> Iterable[Tuple[str, dict]]:
    """`LocalCommand_PlayerPlaceAndConstructEntitiesPlanned(player, ebp, position, facingPos,
    queued, payOnApply)`: a build with no builders; someone has to be sent later. Without
    `payOnApply` it charges nothing (game_0089).
    ponytail: with it, the game charges when a builder comes near, this one at once."""
    bp = queue.blueprint_name(args[1] if len(args) > 1 else None)
    if bp is None or len(args) < 3 or not isinstance(args[2], tuple):
        return []
    return [("build", {'blueprint': bp, 'pos': args[2], 'builders': [],
                       'free': not (len(args) > 5 and args[5])})]


def mod_entity_command(sim: Simulator, player: int, args: tuple) -> Iterable[Tuple[str, dict]]:
    """`LocalCommand_Entity(player, egroup, entityCommand)`: `CMD_CancelConstruction` cancels
    each of the player's sites in the group; other commands make no entry."""
    if len(args) < 3 or args[2] != "CMD_CancelConstruction":
        return []
    return [("cancel_construction", {'building': e}) for e in queue.group_entities(sim, args[1])
            if e in sim.world.entities and sim.world.entities[e].owner == player and not sim.world.entities[e].complete]


register(Mechanic(NAME, tick, requires=("movement",),
                  commands={'build': build, 'cancel_construction': cancel_construction},
                  at_once=('build', 'cancel_construction'),
                  mod_commands={'LocalCommand_PlayerSquadConstructBuilding': mod_squad_construct,
                                'LocalCommand_PlayerPlaceAndConstructEntitiesPlanned': mod_place_planned,
                                'LocalCommand_Entity': mod_entity_command}))
