"""Reading blueprint attributes for a mechanic: the base data merged with test overrides."""

from __future__ import annotations

from typing import Any

from modtest.world import Blueprint, World


class MissingAttribute(Exception):
    """A mechanic needs a base-data field the blueprint has no record for (a dummy, a
    `*_free_*` or viz blueprint, or a name the data doesn't know) and the test didn't
    supply it with `world.blueprints.override(...)`."""


def blueprint(world: World, kind: str, name: str) -> Blueprint:
    return world.blueprints.get(kind, name)


def attribute(world: World, kind: str, name: str, field: str, *path: str) -> Any:
    """`attribute(world, 'squad', 'unit_villager_1_abb', 'costs', 'time')`; raises
    `MissingAttribute` naming the blueprint and field when it isn't there."""
    value: Any = world.blueprints.get(kind, name).attributes
    for key in (field, *path):
        if not isinstance(value, dict) or key not in value:
            dotted = ".".join((field, *path))
            raise MissingAttribute(
                f"{kind} blueprint {name!r} has no attribute {dotted!r}; "
                f"override it with world.blueprints.override({kind!r}, {name!r}, ...)"
            )
        value = value[key]
    return value


def has_attribute(world: World, kind: str, name: str, field: str, *path: str) -> bool:
    try:
        attribute(world, kind, name, field, *path)
    except MissingAttribute:
        return False
    return True
