"""Research: a building researches upgrades from the same queue production uses.

`research(building, upgrade)` checks `produced_by` and age, pays and queues; `cancel` refunds
(`GE_UpgradeCancelled`). The front upgrade fires `GE_UpgradeStart` on its first countdown
tick and, when done, the player owns it: `Player.upgrades` gains it, `GE_UpgradeComplete`
fires and so does `GE_UpgradeCancelled` (the game fires both on completion, recorder-issues.md
"Misleading events"). Its hitpoints effects apply to the player's live squads on that tick;
cost and time effects apply to what's queued afterwards (sim.effects).
"""

from __future__ import annotations

from typing import Iterable, Tuple

from modtest.sim import data, effects, ops, queue
from modtest.sim.simulator import Command, Mechanic, Refused, Simulator, register
from modtest.world import Player

NAME = "research"
KIND = 'upgrade'


def research(sim: Simulator, command: Command) -> None:
    player = queue.player_of(sim, command)
    building = queue.building_of(sim, command)
    upgrade = command.args.get('upgrade')
    if not isinstance(upgrade, str):
        raise data.MissingAttribute(f"research needs upgrade=<blueprint name>, got {upgrade!r}")
    if upgrade in player.upgrades:
        raise Refused(f"player {player.id} already owns {upgrade}")
    if any(i.kind == KIND and i.bp == upgrade for e in sim.world.entities.values() for i in e.queue if e.owner == player.id):
        raise Refused(f"player {player.id} is already researching {upgrade}")
    queue.enqueue(sim, player, building, KIND, upgrade, instant=bool(command.args.get('instant', False)))


def tick(sim: Simulator) -> None:
    for building in list(queue.buildings(sim)):
        item = queue.front(building, KIND)
        if item is None:
            continue
        if not item.started:
            sim.emit("GE_UpgradeStart", executer=('entity', building.id), upgrade=('blueprint', KIND, item.bp))
        if not queue.count_down(item):
            continue
        building.queue.pop(0)
        complete(sim, sim.world.players[building.owner], building.id, item.bp)


def complete(sim: Simulator, player: Player, building: int, upgrade: str) -> None:
    ops.grant_upgrade(sim, player.id, upgrade)
    apply_hitpoints(sim, player, upgrade)
    sim.emit("GE_UpgradeComplete", executer=('entity', building), upgrade=('blueprint', KIND, upgrade))
    sim.emit("GE_UpgradeCancelled", executer=('player', player.id), upgrade=('blueprint', KIND, upgrade))


def apply_hitpoints(sim: Simulator, player: Player, upgrade: str) -> None:
    """Raises the max and current HP of the player's live squads the upgrade's hitpoints
    effects select, on the completion tick (observed same-tick in game_0003; some techs land
    a tick or two later, see assumed-behaviors.md)."""
    if not data.has_attribute(sim.world, KIND, upgrade, 'effects'):
        return
    hp_effects = [e for e in data.attribute(sim.world, KIND, upgrade, 'effects') if e.get('property') == "hitpoints"]
    for squad in sim.world.squads.values():
        if squad.owner != player.id:
            continue
        record = sim.world.blueprints.get('squad', squad.bp).attributes
        for effect in hp_effects:
            if not effects.selects(effect, record):
                continue
            for member in squad.entities:
                entity = sim.world.entities[member]
                gained = effects.apply(entity.max_health, effect) - entity.max_health
                entity.max_health += gained
                entity.health += gained


def mod_entity_upgrade(sim: Simulator, player: int, args: tuple) -> Iterable[Tuple[str, dict]]:
    """`LocalCommand_EntityUpgrade(player, egroup, upgrade, instant, queued)`: one research on
    the group's least-busy building."""
    building = queue.shortest_queue(sim, player, queue.group_entities(sim, args[1] if len(args) > 1 else None))
    upgrade = queue.blueprint_name(args[2] if len(args) > 2 else None)
    if building is None or upgrade is None:
        return []
    return [("research", {'building': building, 'upgrade': upgrade, 'instant': bool(args[3]) if len(args) > 3 else False})]


def mod_player_upgrade(sim: Simulator, player: int, args: tuple) -> Iterable[Tuple[str, dict]]:
    """`LocalCommand_PlayerUpgrade(player, upgrade, instant, queued)`: no building named, so
    it goes to the player's least-busy building that can research it (assumed)."""
    upgrade = queue.blueprint_name(args[1] if len(args) > 1 else None)
    if upgrade is None or not data.has_attribute(sim.world, KIND, upgrade, 'produced_by'):
        return []
    producers = data.attribute(sim.world, KIND, upgrade, 'produced_by')
    able = [e for e in sim.world.player_entities(player)
            if data.has_attribute(sim.world, 'entity', sim.world.entities[e].bp, 'base_id')
            and data.attribute(sim.world, 'entity', sim.world.entities[e].bp, 'base_id') in producers]
    building = queue.shortest_queue(sim, player, able)
    if building is None:
        return []
    return [("research", {'building': building, 'upgrade': upgrade, 'instant': bool(args[2]) if len(args) > 2 else False})]


def mod_cancel(sim: Simulator, player: int, args: tuple) -> Iterable[Tuple[str, dict]]:
    """`Entity_CancelProductionQueueItem(entity, index)`, recorded by its fake as a command."""
    if len(args) < 2 or not (isinstance(args[0], tuple) and args[0][0] == 'entity'):
        return []
    return [("cancel", {'building': args[0][1], 'index': int(args[1])})]


register(Mechanic(NAME, tick, commands={'research': research, 'cancel': queue.cancel},
                  mod_commands={'LocalCommand_EntityUpgrade': mod_entity_upgrade,
                                'LocalCommand_PlayerUpgrade': mod_player_upgrade,
                                'Entity_CancelProductionQueueItem': mod_cancel}))
