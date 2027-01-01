"""The Simulator over the World: mechanics, the Input stream and the events they emit."""

from modtest.sim.data import MissingAttribute, attribute
from modtest.sim.simulator import MECHANICS, Command, Event, Mechanic, Ref, Refused, SimError, Simulator, entity, register, squad
import modtest.sim.accounting as _  # noqa: F401  mechanics register themselves, in tick order
import modtest.sim.garrison as _  # noqa: F401  before movement, so that no step is taken on an order that is lost
import modtest.sim.movement as _  # noqa: F401
import modtest.sim.construction as _  # noqa: F401
import modtest.sim.gathering as _  # noqa: F401
import modtest.sim.production as _  # noqa: F401
import modtest.sim.research as _  # noqa: F401
import modtest.sim.age_up as _  # noqa: F401
import modtest.sim.ops as _  # noqa: F401  binds the state primitives as Simulator methods

__all__ = ["MECHANICS", "Command", "Event", "Mechanic", "MissingAttribute", "Ref", "Refused", "SimError", "Simulator", "attribute", "entity", "register", "squad"]
