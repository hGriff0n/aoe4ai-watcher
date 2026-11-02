"""Accounting: the one place a player's resources and population change.

Resources go out when an item is queued and come back when it's cancelled; population is
taken when a squad spawns and freed when it's destroyed; the cap is the test's declared
`Player.max_population`. Later mechanics (gathering, income, refunds) call `change` too.

With the mechanic off, `charge` takes nothing and `population_free` always says yes, so a
test of production alone needs no resources.
"""

from __future__ import annotations

from typing import Dict

from modtest.sim.simulator import Mechanic, Refused, Simulator, register
from modtest.world import Player, Squad

NAME = "accounting"
# cost keys that aren't resources
NOT_RESOURCES = ("popcap", "time")


def change(sim: Simulator, player: Player, delta: Dict[str, float]) -> None:
    """Adds `delta` (negative to spend) to the player's resources."""
    for resource, amount in delta.items():
        player.resources[resource] = player.resources.get(resource, 0) + amount


def resources_of(costs: Dict[str, float]) -> Dict[str, float]:
    return {k: v for k, v in costs.items() if k not in NOT_RESOURCES and v}


def charge(sim: Simulator, player: Player, costs: Dict[str, float]) -> Dict[str, float]:
    """Takes an item's resource cost, refusing if the player can't pay all of it; returns what
    was paid, for the refund on cancel."""
    if not sim.enabled(NAME):
        return {}
    paid = resources_of(costs)
    short = {r: a for r, a in paid.items() if player.resources.get(r, 0) < a}
    if short:
        raise Refused(f"player {player.id} lacks {short} (has {player.resources})")
    change(sim, player, {r: -a for r, a in paid.items()})
    return paid


def refund(sim: Simulator, player: Player, paid: Dict[str, float]) -> None:
    change(sim, player, paid)


def population_free(sim: Simulator, player: Player, popcap: float) -> bool:
    """Whether `popcap` more population fits under the player's cap."""
    if not sim.enabled(NAME):
        return True
    return player.population + popcap <= player.max_population


def take_population(sim: Simulator, player: Player, squad: Squad, popcap: float) -> None:
    if not sim.enabled(NAME):
        return
    squad.population = int(popcap)
    player.population += squad.population


def tick(sim: Simulator) -> None:
    """Frees the population of squads destroyed since the last tick."""
    for squad in sim.world.destroyed_squads.values():
        if squad.population and squad.owner in sim.world.players:
            sim.world.players[squad.owner].population -= squad.population
        squad.population = 0


register(Mechanic(NAME, tick))
