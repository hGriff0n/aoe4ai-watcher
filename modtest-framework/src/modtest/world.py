"""The World: the plain-data game state a mod test sets up and changes between ticks.

Tests build it with `add_*`/`set_*`, and fakes change it for the immediate effects of a call
(create, destroy, add to a group, set health). Nothing here models what the engine does
between ticks; `modtest.sim` does, through the fields its mechanics keep on these records.
"""

from __future__ import annotations

import copy
from dataclasses import dataclass, field
from typing import Any, Callable, Dict, Iterable, List, Optional, Tuple

from modtest import dump

Vec3 = Tuple[float, float, float]

TICK = 0.125  # game seconds per tick, 8 ticks per game second (mod_comms.md)

# The game's own numbering, so IDs in test output look like the real thing.
FIRST_PLAYER_ID = 1001
FIRST_SQUAD_ID = 50001
FIRST_ENTITY_ID = 1000000001
FIRST_GROUP_ID = 1
# Blueprints a test names that the catalogue doesn't know get IDs from here.
FIRST_SYNTHETIC_PBGID = 9_000_000

# blueprint kind -> the dump's PBG_* type name
BLUEPRINT_KINDS = {
    'squad': "PBG_SquadProperties",
    'entity': "PBG_EntityProperties",
    'upgrade': "PBG_Upgrade",
    'ability': "PBG_Ability",
    'race': "PBG_Race",
    'weapon': "PBG_Weapon",
    'slot_item': "PBG_SlotItem",
}


@dataclass
class Blueprint:
    pbgid: int
    name: str
    kind: str  # a BLUEPRINT_KINDS key
    pbg_type: int  # the PBG_* constant's value, the handle's PropertyBagGroupType
    path: str = ""
    # base data (`dump.ATTRIBUTE_FIELDS`) plus test overrides; empty for a blueprint without a record
    attributes: Dict[str, Any] = field(default_factory=dict)


@dataclass
class QueueItem:
    """One item in a building's production queue: a squad to train or an upgrade to research."""

    kind: str  # 'squad' or 'upgrade'
    bp: str
    remaining: float  # game seconds of work left; counts down while at the front of the queue
    cost: Dict[str, float] = field(default_factory=dict)  # what was paid, for the refund on cancel
    started: bool = False  # whether the item has begun its countdown (GE_BuildItemStart fired, for a unit)


@dataclass
class Player:
    id: int
    slot: int = 0  # its lobby slot, from 1 at the top; `add_player` gives the next one when left out
    name: str = ""
    race: str = "english"
    team: int = 1
    age: int = 1
    alive: bool = True
    local: bool = False
    ai: bool = False  # played by the game's built-in AI, not a human
    ai_enabled: bool = True  # whether that AI is switched on; meaningless for a human
    start: Vec3 = (0.0, 0.0, 0.0)
    resources: Dict[str, float] = field(default_factory=dict)  # 'food', 'wood', ... see RESOURCE_NAMES
    population: int = 0
    max_population: int = 200
    upgrades: List[str] = field(default_factory=list)  # owned upgrade blueprint names, in order gained
    state_model: Dict[str, float] = field(default_factory=dict)  # Player_GetStateModel* values by key, such as civ progress bars


@dataclass
class Entity:
    id: int
    owner: Optional[int]  # player ID, or None for a world-owned entity
    bp: str
    pos: Vec3 = (0.0, 0.0, 0.0)
    health: float = 100.0
    max_health: float = 100.0
    spawned: bool = True
    squad: Optional[int] = None  # the squad this entity is a member of
    resources: Dict[str, float] = field(default_factory=dict)  # what a resource node holds
    complete: bool = True  # a building under construction is incomplete; it can't produce
    queue: List[QueueItem] = field(default_factory=list)  # the production queue, front first
    progress: float = 0.0  # construction done, 0 to 1 (sim.construction); meaningless once complete
    cost: Dict[str, float] = field(default_factory=dict)  # what was paid to place it, refunded on cancel
    room: Optional[int] = None  # how many squads fit inside (sim.garrison); None for any number
    rally: Optional[Vec3] = None  # where squads this building produces walk to (sim.production)
    state_model: Dict[str, float] = field(default_factory=dict)  # Entity_GetStateModel* values by key, such as a civ building's counter; an EntityTarget key holds an entity ID
    capture: Dict[int, float] = field(default_factory=dict)  # a holy site's capture progress, 0 to 1, by player ID


@dataclass
class Squad:
    id: int
    owner: Optional[int]
    bp: str
    pos: Vec3 = (0.0, 0.0, 0.0)
    spawned: bool = True
    entities: List[int] = field(default_factory=list)
    hold_entity: Optional[int] = None  # the building it is garrisoned in
    hold_squad: Optional[int] = None  # the squad (a ram, a ship) it is loaded in
    entering: Optional[int] = None  # the building or squad it is to go into (sim.garrison)
    entering_ticks: int = 0  # ticks since that became its order
    queued_garrison: Optional[int] = None  # the one it goes into at the end of `queued_moves`
    sent_from: Optional[Vec3] = None  # where it was when sent in, and goes back to when it returns to work
    out_ticks: Optional[int] = None  # ticks since it came out of something, None once its walk out is under way or replaced
    walk_out: Optional[Vec3] = None  # where that walk goes; None to stand there
    back_in: Optional[int] = None  # ticks outside after which the way back to work starts, when that is its walk
    population: int = 0  # population the squad takes, freed when it's destroyed (sim.accounting)
    destination: Optional[Vec3] = None  # where the squad is walking to (sim.movement); None when still
    queued_moves: List[Vec3] = field(default_factory=list)  # where it goes after `destination`, in turn
    move_reason: str = ""  # the order that sent it there, for error messages (sim.movement.send)
    building: Optional[int] = None  # the construction site this squad is assigned to (sim.construction)
    gathering: Optional[int] = None  # the resource node this squad works (sim.gathering)
    carried: Dict[str, float] = field(default_factory=dict)  # what it carries, by resource key, until dropped off
    dropoff: Optional[int] = None  # the drop-off building it's walking to with a full load; None on the way out
    targets: Dict[str, int] = field(default_factory=dict)  # entity IDs in state-tree slots no mechanic fills, such as ATTACK_COMMAND_TARGET
    attack_moving: bool = False  # whether its walk is an attack-move

    def release(self, toward: Optional[Vec3] = None, back_in: Optional[int] = None) -> None:
        """Takes the squad out of what holds it. With the garrison mechanic on it walks `toward` there, with
        `back_in` after that many ticks."""
        self.hold_entity = self.hold_squad = None
        self.out_ticks, self.walk_out, self.back_in = 0, toward, back_in


@dataclass
class Group:
    """A named SGroup or EGroup. `members` are squad or entity IDs in insertion order."""

    id: int
    name: str
    kind: str  # 'sgroup' or 'egroup'
    members: List[int] = field(default_factory=list)


class World:
    def __init__(self, width: float = 256.0, length: float = 256.0) -> None:
        self.width = width
        self.length = length
        # (x, z) -> (World_GetTerrainCellType's 1 land or 2 water, height, whether a unit can stand there)
        self.terrain: Callable[[float, float], Tuple[int, float, bool]] = lambda x, z: (1, 0.0, True)
        # (player ID, x, z) -> whether the player sees that ground
        self.sees_ground: Callable[[int, float, float], bool] = lambda player, x, z: True
        self.game_time = 0.0  # only Simulator.step advances it
        self.players: Dict[int, Player] = {}
        self.squads: Dict[int, Squad] = {}
        self.entities: Dict[int, Entity] = {}
        self.groups: Dict[int, Group] = {}
        # destroyed squads keep their record (sim.accounting frees their population from it)
        self.destroyed_squads: Dict[int, Squad] = {}
        self.destroyed_entities: set = set()
        # (kind, object ID, player ID) -> visible; anything unset is visible
        self.visibility: Dict[Tuple[str, int, int], bool] = {}
        self.blueprints = BlueprintCatalogue()
        # the lobby's options, section key -> option key -> value, as Setup_GetWinConditionOptions gives them
        self.win_condition_options: Dict[str, Dict[str, Any]] = {}
        self._next = {
            'player': FIRST_PLAYER_ID,
            'squad': FIRST_SQUAD_ID,
            'entity': FIRST_ENTITY_ID,
            'group': FIRST_GROUP_ID,
        }

    ###
    # Building
    ###

    def add_player(self, id: Optional[int] = None, **fields: Any) -> Player:
        fields.setdefault('slot', len(self.players) + 1)
        player = Player(id=self._take_id('player', id), **fields)
        self.players[player.id] = player
        return player

    def add_entity(
        self,
        id: Optional[int] = None,
        owner: Optional[int] = None,
        bp: str = "",
        pos: Vec3 = (0.0, 0.0, 0.0),
        health: float = 100.0,
        **fields: Any,
    ) -> Entity:
        fields.setdefault('max_health', health)
        entity = Entity(id=self._take_id('entity', id), owner=owner, bp=bp, pos=pos, health=health, **fields)
        self.entities[entity.id] = entity
        return entity

    def add_squad(
        self,
        id: Optional[int] = None,
        owner: Optional[int] = None,
        bp: str = "",
        pos: Vec3 = (0.0, 0.0, 0.0),
        health: float = 100.0,
        count: int = 1,
        **fields: Any,
    ) -> Squad:
        """Adds a squad with `count` member entities of the same blueprint at `pos`."""
        squad = Squad(id=self._take_id('squad', id), owner=owner, bp=bp, pos=pos, **fields)
        self.squads[squad.id] = squad
        for _ in range(count):
            member = self.add_entity(owner=owner, bp=bp, pos=pos, health=health, squad=squad.id, spawned=squad.spawned)
            squad.entities.append(member.id)
        return squad

    def add_group(self, kind: str, name: str, members: Iterable[int] = ()) -> Group:
        group = Group(id=self._take_id('group', None), name=name, kind=kind, members=list(members))
        self.groups[group.id] = group
        return group

    def set_visible(
        self,
        player: int,
        visible: bool,
        squad: Optional[int] = None,
        entity: Optional[int] = None,
    ) -> None:
        """Sets whether `player` can see the squad (and its members) or entity."""
        if squad is not None:
            self.visibility[('squad', squad, player)] = visible
            for member in self.squads[squad].entities:
                self.visibility[('entity', member, player)] = visible
        if entity is not None:
            self.visibility[('entity', entity, player)] = visible

    def is_visible(self, kind: str, id: int, player: int) -> bool:
        return self.visibility.get((kind, id, player), True)

    ###
    # Changing
    ###

    def destroy_entity(self, id: int) -> None:
        entity = self.entities.pop(id)
        self._release(id)
        self.destroyed_entities.add(id)
        if entity.squad in self.squads:
            self.squads[entity.squad].entities.remove(id)
        for group in self.groups.values():
            if group.kind == 'egroup' and id in group.members:
                group.members.remove(id)

    def _release(self, holder: int) -> None:
        """Those inside what is destroyed come out alive, at once (game_0096)."""
        for id in self.held_by(holder):
            self.squads[id].release()

    def destroy_squad(self, id: int) -> None:
        squad = self.squads.pop(id)
        self._release(id)
        self.destroyed_squads[id] = squad
        for member in list(squad.entities):
            self.destroy_entity(member)
        for group in self.groups.values():
            if group.kind == 'sgroup' and id in group.members:
                group.members.remove(id)

    ###
    # Queries
    ###

    def group_named(self, kind: str, name: str) -> Optional[Group]:
        return next((g for g in self.groups.values() if g.kind == kind and g.name == name), None)

    def held_by(self, holder: int) -> List[int]:
        """The squads inside a building or squad."""
        return [s.id for s in self.squads.values() if holder in (s.hold_entity, s.hold_squad)]

    def player_squads(self, player: int) -> List[int]:
        return [s.id for s in self.squads.values() if s.owner == player]

    def player_entities(self, player: int) -> List[int]:
        """The player's entities that aren't squad members (buildings), as the game lists them."""
        return [e.id for e in self.entities.values() if e.owner == player and e.squad is None]

    def local_player(self) -> Optional[Player]:
        """The player flagged `local`, else the first player added."""
        flagged = [p for p in self.players.values() if p.local]
        if flagged:
            return flagged[0]
        return next(iter(self.players.values()), None)

    def squad_health(self, squad: Squad) -> float:
        return sum(self.entities[e].health for e in squad.entities if e in self.entities)

    def _take_id(self, kind: str, id: Optional[int]) -> int:
        if id is None:
            id = self._next[kind]
        self._next[kind] = max(self._next[kind], id + 1)
        return id


class BlueprintCatalogue:
    """Blueprints by (kind, name) and by pbgid, from the dump plus any a test names."""

    def __init__(self, data: Optional[Dict[str, Any]] = None) -> None:
        data = data if data is not None else dump.load_environment_data()
        self._type_values = {kind: data['constants'][pbg] for kind, pbg in BLUEPRINT_KINDS.items()}
        kinds_by_type_name = {pbg: kind for kind, pbg in BLUEPRINT_KINDS.items()}
        self.by_id: Dict[int, Blueprint] = {}
        self.by_name: Dict[Tuple[str, str], Blueprint] = {}
        attributes = data.get('attributes', {})
        for pbg_type_name, name, pbgid, path in data['blueprints']:
            kind = kinds_by_type_name.get(pbg_type_name)
            if kind is None:
                continue
            # copied: the data file is cached and shared, and overrides change the record
            record = copy.deepcopy(attributes.get(kind, {}).get(name, {}))
            self._add(Blueprint(pbgid, name, kind, self._type_values[kind], path, record))
        self._next_synthetic = FIRST_SYNTHETIC_PBGID

    def get(self, kind: str, name: str) -> Blueprint:
        """The blueprint of `kind` called `name`; an unknown name gets a synthetic one."""
        bp = self.by_name.get((kind, name))
        if bp is None:
            bp = Blueprint(self._next_synthetic, name, kind, self._type_values[kind])
            self._next_synthetic += 1
            self._add(bp)
        return bp

    def from_id(self, pbgid: int) -> Optional[Blueprint]:
        return self.by_id.get(pbgid)

    def override(self, kind: str, name: str, **attributes: Any) -> Blueprint:
        """Sets attributes on a blueprint for this World, so a test can say a unit takes 2 s
        without depending on the real number. A dict value (`costs={'time': 2}`) merges into
        the existing dict one level deep; anything else replaces the attribute."""
        bp = self.get(kind, name)
        for key, value in attributes.items():
            if isinstance(value, dict) and isinstance(bp.attributes.get(key), dict):
                bp.attributes[key] = bp.attributes[key] | value
            else:
                bp.attributes[key] = value
        return bp

    def _add(self, bp: Blueprint) -> None:
        self.by_id[bp.pbgid] = bp
        self.by_name[(bp.kind, bp.name)] = bp


def resource_names(constants: Dict[str, Any]) -> Dict[int, str]:
    """RT_* constant value -> World resource key ('food', 'wood', ...); RT_Begin/RT_Count skipped."""
    return {
        value: name[3:].lower()
        for name, value in constants.items()
        if name.startswith("RT_") and name not in ("RT_Begin", "RT_Count")
    }
