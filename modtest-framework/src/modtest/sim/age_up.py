"""Age-up: completing an age landmark grants the player the next age on the following tick.

The recorder shows the generic path: `GE_UpgradeComplete` for `feudal_age`, `castle_age` or
`imperial_age`, with the landmark as `executer`, on the tick after the landmark's
`GE_ConstructionComplete`, with no `GE_UpgradeStart` or `GE_UpgradeCancelled` (recorder-
issues.md, "Age is only available from events"). Which age a landmark grants comes from the
data, not its name: its `classes` read `age`, a roman numeral, then `landmark` ("Age II -
Military Landmark"). A second landmark of the same age grants nothing (observed: the second
Chinese landmark moves the dynasty instead, which is out of scope). Wing upgrades, dynasties
and other civ paths are out of scope.
"""

from __future__ import annotations

from typing import List, Optional

from modtest.sim import data
from modtest.sim.simulator import Event, Mechanic, SimError, Simulator, register

NAME = "age_up"
KIND = 'entity'
ROMAN = {"i": 1, "ii": 2, "iii": 3, "iv": 4}
# the upgrade the game grants for each age reached
AGE_UPGRADES = {2: "feudal_age", 3: "castle_age", 4: "imperial_age"}


def granted_age(classes: List[str]) -> Optional[int]:
    """The age a landmark with these `classes` grants, or None for any other building."""
    if "landmark" not in classes or "age" not in classes:
        return None
    return next((ROMAN[c] for c in classes if c in ROMAN), None)


def executer_entity(event: Event) -> int:
    """The entity ID in the event's `executer`. Injected events drive the simulation like
    emitted ones, so a malformed one is the test's mistake and fails here, naming the field."""
    executer = event.payload.get('executer') if isinstance(event.payload, dict) else None
    if not (isinstance(executer, tuple) and len(executer) == 2 and executer[0] == 'entity'):
        raise SimError(f"{event.name} on tick {event.tick} needs executer=('entity', id) for the age_up "
                       f"mechanic, got {executer!r}")
    return executer[1]


def tick(sim: Simulator) -> None:
    for event in sim.events_at(sim.tick - 1):
        if event.name != "GE_ConstructionComplete":
            continue
        landmark = sim.world.entities.get(executer_entity(event))
        if landmark is None or landmark.owner not in sim.world.players:
            continue
        if not data.has_attribute(sim.world, KIND, landmark.bp, 'classes'):
            continue
        age = granted_age(data.attribute(sim.world, KIND, landmark.bp, 'classes'))
        player = sim.world.players[landmark.owner]
        if age is None or age <= player.age or age not in AGE_UPGRADES:
            continue
        player.age = age
        player.upgrades.append(AGE_UPGRADES[age])
        sim.emit("GE_UpgradeComplete", executer=('entity', landmark.id), upgrade=('blueprint', 'upgrade', AGE_UPGRADES[age]))


register(Mechanic(NAME, tick))
