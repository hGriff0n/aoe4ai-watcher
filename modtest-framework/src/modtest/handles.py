"""SCAR object handles: the Lua tables mods see for players, squads, entities, groups,
positions, loc strings and blueprints.

Each handle is a Lua table carrying its ID field and a per-kind metatable with the game's
`__name`, an `__eq` that compares IDs, and `_scr`, which here is the kind name so
`scartype` can tell handles apart (see `metatables.json` in the dump).
"""

from __future__ import annotations

from typing import Any, Dict, Optional

# kind -> (metatable __name, scartype name, ID field)
KINDS: Dict[str, tuple] = {
    'player': ("plyr_mt", "PLAYER", "PlayerID"),
    'squad': ("sqd _mt", "SQUAD", "SquadID"),
    'entity': ("ent _mt", "ENTITY", "EntityID"),
    'sgroup': ("sg  _mt", "SGROUP", "SGroupID"),
    'egroup': ("eg  _mt", "EGROUP", "EGroupID"),
    'position': ("spos_mt", "SCARPOS", None),
    'locstring': ("utf8_mt", "LOCSTRING", None),
    'blueprint': ("pbg _mt", "PBG", "PropertyBagGroupID"),
}

_PRELUDE = """
local H = {}
local function eq_on(fields)
    return function(a, b)
        for _, f in ipairs(fields) do
            if rawget(a, f) ~= rawget(b, f) then return false end
        end
        return true
    end
end
local function mt(kind, name, fields)
    return {__name = name, _scr = kind, __eq = eq_on(fields)}
end
H.mt = {
    player = mt("player", "plyr_mt", {"PlayerID"}),
    squad = mt("squad", "sqd _mt", {"SquadID"}),
    entity = mt("entity", "ent _mt", {"EntityID"}),
    sgroup = mt("sgroup", "sg  _mt", {"SGroupID"}),
    egroup = mt("egroup", "eg  _mt", {"EGroupID"}),
    position = mt("position", "spos_mt", {"x", "y", "z"}),
    locstring = mt("locstring", "utf8_mt", {"LocString"}),
    blueprint = mt("blueprint", "pbg _mt", {"PropertyBagGroupID", "PropertyBagGroupType"}),
}
function H.new(kind, t) return setmetatable(t, H.mt[kind]) end
function H.global_name(f)
    for k, v in pairs(_G) do
        if v == f then return k end
    end
    return nil
end
function H.kind(v)
    if type(v) ~= "table" then return nil end
    local m = getmetatable(v)
    return m and m._scr or nil
end
return H
"""


class Handles:
    """Builds and inspects handles in one Lua runtime."""

    def __init__(self, lua: Any) -> None:
        self._h = lua.execute(_PRELUDE)
        self._lua = lua

    def new(self, kind: str, **fields: Any) -> Any:
        return self._h.new(kind, self._lua.table_from(fields))

    def player(self, player_id: int) -> Any:
        return self.new('player', PlayerID=player_id)

    def squad(self, squad_id: int) -> Any:
        return self.new('squad', SquadID=squad_id)

    def entity(self, entity_id: int) -> Any:
        return self.new('entity', EntityID=entity_id)

    def sgroup(self, group_id: int) -> Any:
        return self.new('sgroup', SGroupID=group_id)

    def egroup(self, group_id: int) -> Any:
        return self.new('egroup', EGroupID=group_id)

    def position(self, x: float, y: float, z: float) -> Any:
        return self.new('position', x=x, y=y, z=z)

    def locstring(self, text: str) -> Any:
        return self.new('locstring', LocString=text)

    def blueprint(self, pbgid: int, pbg_type: int) -> Any:
        return self.new(
            'blueprint',
            PropertyBagGroupID=pbgid,
            PropertyBagGroupModPackID=0,
            PropertyBagGroupType=pbg_type,
        )

    def global_name(self, fn: Any) -> Optional[str]:
        """The global a Lua function is bound to, or None for a closure the game would reject."""
        return self._h.global_name(fn)

    def kind(self, value: Any) -> Optional[str]:
        """The handle kind of a Lua value, or None for anything that isn't a handle."""
        return self._h.kind(value)

    def id_of(self, value: Any, kind: str) -> int:
        """The ID field of a handle, checked to be of `kind`."""
        if self.kind(value) != kind:
            raise TypeError(f"expected a {kind} handle, got {describe(value)}")
        return value[KINDS[kind][2]]


def describe(value: Any) -> str:
    """A short description of a Lua value for error messages."""
    if value is None:
        return "nil"
    return f"{type(value).__name__} {value!r}"
