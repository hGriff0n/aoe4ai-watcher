"""What a player's owned upgrades (`Player.upgrades`, declared or researched) do to the
properties stage-1 mechanics read: hit points, costs and production time.

An upgrade's `effects` records say `{property, select: {id|class: [...]}, effect: change|
multiply, value}`. Only the properties in `dump.EFFECT_PROPERTIES` are in the data file;
anything else an owned upgrade does is "owned, no effect yet" (assumed-behaviors.md).
"""

from __future__ import annotations

from typing import Any, Dict, List

from modtest.sim import data
from modtest.world import Player, World

# effect property -> the cost key it scales
COST_PROPERTIES = {"foodCost": "food", "woodCost": "wood", "stoneCost": "stone", "goldCost": "gold"}


def owned_effects(world: World, player: Player) -> List[Dict[str, Any]]:
    """Every effect of every upgrade the player owns, in the order the upgrades were gained;
    an owned upgrade without a record contributes nothing."""
    out = []
    for name in player.upgrades:
        if data.has_attribute(world, 'upgrade', name, 'effects'):
            out.extend(data.attribute(world, 'upgrade', name, 'effects'))
    return out


def selects(effect: Dict[str, Any], record: Dict[str, Any]) -> bool:
    """Whether an effect's `select` names this blueprint record (by aoe4world id or class)."""
    select = effect.get('select', {})
    if not select:
        return False
    if record.get('base_id') in select.get('id', []):
        return True
    classes = set(record.get('classes', []))
    return any(set(group) <= classes for group in select.get('class', []) if isinstance(group, list))


def apply(value: float, effect: Dict[str, Any]) -> float:
    if effect.get('effect') == "multiply":
        return value * effect['value']
    return value + effect['value']


def hitpoints(world: World, player: Player, kind: str, bp: str) -> float:
    """The blueprint's `hitpoints` after the player's owned hitpoints effects."""
    record = world.blueprints.get(kind, bp).attributes
    value = float(data.attribute(world, kind, bp, 'hitpoints'))
    for effect in owned_effects(world, player):
        if effect.get('property') == "hitpoints" and selects(effect, record):
            value = apply(value, effect)
    return value


def costs(world: World, player: Player, kind: str, bp: str) -> Dict[str, float]:
    """The blueprint's `costs` (resources, popcap and time) after the player's owned cost and
    production-speed effects."""
    record = world.blueprints.get(kind, bp).attributes
    out = dict(data.attribute(world, kind, bp, 'costs'))
    for effect in owned_effects(world, player):
        if not selects(effect, record):
            continue
        prop = effect.get('property')
        if prop in COST_PROPERTIES and COST_PROPERTIES[prop] in out:
            out[COST_PROPERTIES[prop]] = apply(out[COST_PROPERTIES[prop]], effect)
        elif prop == "productionSpeed" and effect.get('effect') == "multiply" and 'time' in out:
            out['time'] = out['time'] / effect['value']
    return out
