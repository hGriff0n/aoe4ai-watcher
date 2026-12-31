"""A building's production queue, shared by production (squads) and research (upgrades):
queuing, the front item's countdown, and cancelling with its refund."""

from __future__ import annotations

from typing import Any, Dict, Iterable, List, Optional

from modtest.sim import accounting, data, effects
from modtest.sim.simulator import Command, Refused, Simulator
from modtest.world import TICK, Entity, Player, QueueItem

# QueueItem.kind -> the cost/age record's blueprint kind (the same names, kept explicit)
BLUEPRINT_KIND = {'squad': 'squad', 'upgrade': 'upgrade'}
# Observed (game_0095): the game ignores an item for a full queue, and charges nothing for it
CAPACITY = 15


def building_of(sim: Simulator, command: Command) -> Entity:
    """The complete building the command names, owned by its player."""
    building = sim.world.entities.get(command.args.get('building'))
    if building is None:
        raise Refused(f"no entity {command.args.get('building')}")
    if building.owner != command.player:
        raise Refused(f"entity {building.id} belongs to player {building.owner}, not {command.player}")
    if building.squad is not None:
        raise Refused(f"entity {building.id} is a squad member, not a building")
    if not building.complete:
        raise Refused(f"building {building.id} is not complete")
    return building


def player_of(sim: Simulator, command: Command) -> Player:
    player = sim.world.players.get(command.player)
    if player is None:
        raise Refused(f"no player {command.player}")
    return player


def check_producible(sim: Simulator, player: Player, building: Entity, kind: str, bp: str) -> None:
    """The building's `base_id` must be in the item's `produced_by`, and the player's age at
    least the item's `age`. Civ isn't checked (assumed-behaviors.md)."""
    producers = data.attribute(sim.world, kind, bp, 'produced_by')
    base_id = data.attribute(sim.world, 'entity', building.bp, 'base_id')
    if base_id not in producers:
        raise Refused(f"{building.bp} ({base_id}) can't produce {bp}; produced by {producers}")
    age = data.attribute(sim.world, kind, bp, 'age')
    if player.age < age:
        raise Refused(f"{bp} needs age {age}, player {player.id} is in age {player.age}")


def enqueue(sim: Simulator, player: Player, building: Entity, kind: str, bp: str, instant: bool = False) -> QueueItem:
    """Checks, charges and appends. `instant` (the cheat flag of `LocalCommand_*Upgrade`)
    makes the item complete on its first countdown tick."""
    check_producible(sim, player, building, kind, bp)
    if len(building.queue) >= CAPACITY:
        raise Refused(f"building {building.id} already has {CAPACITY} items in its queue")
    costs = effects.costs(sim.world, player, kind, bp)
    paid = accounting.charge(sim, player, costs)
    item = QueueItem(kind, bp, remaining=0.0 if instant else float(costs.get('time', 0)), cost=paid)
    building.queue.append(item)
    return item


def front(building: Entity, kind: str) -> Optional[QueueItem]:
    """The front item if it's of `kind`; an item of the other kind blocks this mechanic."""
    if building.queue and building.queue[0].kind == kind:
        return building.queue[0]
    return None


def count_down(item: QueueItem) -> bool:
    """One tick of work; true when the item is done."""
    item.started = True
    item.remaining -= TICK
    return item.remaining <= 1e-9


def buildings(sim: Simulator) -> Iterable[Entity]:
    """Every complete building with a queue, in entity-ID order (deterministic)."""
    for id in sorted(sim.world.entities):
        entity = sim.world.entities[id]
        if entity.queue and entity.complete and entity.squad is None:
            yield entity


def cancel(sim: Simulator, command: Command) -> QueueItem:
    """`cancel(building, index)`: index 0 is the item in production, as
    `Entity_CancelProductionQueueItem` counts. Refunds what was paid."""
    building = building_of(sim, command)
    index = int(command.args.get('index', 0))
    if not 0 <= index < len(building.queue):
        raise Refused(f"building {building.id} has no queue item {index} (queue has {len(building.queue)})")
    item = building.queue.pop(index)
    accounting.refund(sim, player_of(sim, command), item.cost)
    if item.kind == 'upgrade':
        sim.emit("GE_UpgradeCancelled", executer=('player', command.player), upgrade=('blueprint', 'upgrade', item.bp))
    else:
        # Observed (game_0091): the payload names the unit and the player, not the building
        sim.emit("GE_BuildItemCancelled", pbg=('blueprint', item.kind, item.bp), player=('player', command.player))
    return item


def mod_cancel(sim: Simulator, player: int, args: tuple) -> Iterable[Tuple[str, dict]]:
    """`Entity_CancelProductionQueueItem(entity, index)`, recorded by its fake as a command. A state
    function, so it takes effect on the call (observed, game_0091) and leaves no entry to apply."""
    if len(args) >= 2 and isinstance(args[0], tuple) and args[0][0] == 'entity':
        sim.apply_now(player, "cancel", building=args[0][1], index=int(args[1]))
    return []


def shortest_queue(sim: Simulator, player: int, entity_ids: List[int]) -> Optional[int]:
    """Of a group order, the one building the item goes to: the player's complete building
    with the fewest items queued, first on ties (assumed; the game picks one too)."""
    own = [sim.world.entities[e] for e in entity_ids
           if e in sim.world.entities and sim.world.entities[e].owner == player and sim.world.entities[e].complete]
    if not own:
        return None
    return min(own, key=lambda e: (len(e.queue), entity_ids.index(e.id))).id


def group_entities(sim: Simulator, arg: Any) -> List[int]:
    """The entity IDs of a captured `('egroup', id)` argument; a `('entity', id)` is itself."""
    if isinstance(arg, tuple) and arg[0] == 'egroup' and arg[1] in sim.world.groups:
        return list(sim.world.groups[arg[1]].members)
    if isinstance(arg, tuple) and arg[0] == 'entity':
        return [arg[1]]
    return []


def group_squads(sim: Simulator, arg: Any, player: Optional[int] = None) -> List[int]:
    """The squad IDs of a captured `('sgroup', id)` argument, or a `('squad', id)` itself;
    with `player`, only that player's squads."""
    if isinstance(arg, tuple) and arg[0] == 'sgroup' and arg[1] in sim.world.groups:
        ids = list(sim.world.groups[arg[1]].members)
    elif isinstance(arg, tuple) and arg[0] == 'squad':
        ids = [arg[1]]
    else:
        return []
    if player is None:
        return ids
    return [s for s in ids if s in sim.world.squads and sim.world.squads[s].owner == player]


def blueprint_name(arg: Any) -> Optional[str]:
    """The name of a captured `('blueprint', name)` argument."""
    if isinstance(arg, tuple) and arg[0] == 'blueprint' and isinstance(arg[1], str):
        return arg[1]
    return None
