"""`VisibilityFilter`: narrows each recorder tick delta to what one seat's player can see.

`FileBasedGameShim` runs it on every snapshot before its game log and the agent's callbacks.
"""
from __future__ import annotations

import copy
import re
from typing import Any, Dict, List, Optional, Set

# What a player sees of a player not on their team
PUBLIC_PLAYER_FIELDS = ('name', 'race', 'team', 'alive', 'age')
# Per-player maps on an item, narrowed to the seat's own key
PER_PLAYER_FIELDS = ('visible', 'selected', 'on_screen')
# What a player sees only of their team's items
TEAM_ITEM_FIELDS = ('queue', 'unit_orders', 'rally', 'order', 'pending_orders', 'carried_resources')
# The item fields that decide whether the seat sees it, and what of it
_SIGHT_FIELDS = {'visible', 'owner'}
# Events only an item's or player's own team gets, as they tell what TEAM_ITEM_FIELDS and a player's
# resources hide -> the payload key that names whose they are
TEAM_EVENTS = {
    'GE_BuildItemComplete': 'player',
    'GE_UpgradeStart': 'executer', 'GE_UpgradeCancelled': 'executer', 'GE_UpgradeComplete': 'executer',
    'GE_UpgradeRemoved': 'executer',
    'GE_SquadCommandIssued': 'squad', 'GE_EntityCommandIssued': 'entity', 'GE_PlayerCommandIssued': 'executer',
    'GE_PlayerAddResource': 'player',
}
# Events of an item the others get while they see it -> the payload key that names the item
SIGHT_EVENTS = {
    'GE_ConstructionStart': 'entity', 'GE_ConstructionComplete': 'entity', 'GE_ConstructionCancelled': 'entity',
    'GE_AbilityExecuted': 'executer', 'GE_SquadKilled': 'victim', 'GE_EntityKilled': 'victim',
}
# A GE_UpgradeComplete of one is news to every player, but what the player aged up with, its executer,
# takes sight of that building
# TODO: a civ that ages up by research shows its pick on the researching building, for whoever sees it (the
# user's statement). TEAM_EVENTS drops that upgrade's event even in sight, and no field tells it either.
AGE_UPS = {"feudal_age", "castle_age", "imperial_age"}

# Errors of one player's -> the player ID, and of one seat's command script -> the seat
_UNIT_ORDERS_ERROR = re.compile(r"unit_orders of player (\w+): ")
_SCRIPT_ERROR = re.compile(r"cmd_\d+_(\d+): ")


class VisibilityFilter:
    """Keeps, from each tick delta: the seat's team's player changes in full and the others'
    `PUBLIC_PLAYER_FIELDS`; an item's changes only while the seat sees it, with its per-player
    maps cut to the seat's key and another team's items without `TEAM_ITEM_FIELDS`; when an item comes
    into sight, its whole current state, which replaces what the agent held for it; and another team's
    events by `TEAM_EVENTS` and `SIGHT_EVENTS`. The lobby passes through.

    The seat's player is the one the lobby's `seats` gives, by the ID that keys the tick's `players`.
    With none there, or seats that aren't lobby slots (an older mod build), the seat has no team and
    sees no item and no view.

    Across ticks the filter keeps each player's last reported team, every item's full state,
    folded from every tick's patches, the state in which each item last left the seat's sight, and
    every item's last owner, and the IDs of the items the seat sees: in on the seat's `visible` key
    turning `true`, out on it turning `false` or the item's `null`. A squad inside something is visible
    to whoever sees its holder, as in the game's panel for it. An item missing from a delta is
    unchanged, not gone or out of sight, so it keeps its place."""

    def __init__(self, seat: int):
        self._seat = seat
        self._player: Optional[str] = None  # from the lobby, which arrives before every tick
        self._visible: Set[str] = set()  # the items the seat sees
        # ponytail: every seated Agent folds the whole game's items itself; see docs/plans/optimizations.md
        self._entities: Dict[str, Dict[str, Any]] = {}  # item ID -> full state
        self._held: Dict[str, Dict[str, Any]] = {}  # item ID -> what the agent holds of an item out of sight
        self._owners: Dict[str, Optional[str]] = {}  # item ID -> last owner, None for the world's, also once it's gone
        self._local_player: Optional[str] = None
        self._teams: Dict[str, int] = {}  # player ID -> team, from the ticks that report it

    def filter(self, data: Dict[str, Any]) -> Dict[str, Any]:
        if 'tick' not in data:
            self._local_player = data.get('local_player')
            if data.get('seats') and data.get('seat_numbering') != "lobby_slot":
                print("[VisibilityFilter] The lobby's seats aren't lobby slots: the game runs an older mod build. "
                      f"Rebuild the mod; dropping every item for seat={self._seat}")
                return data
            self._player = data.get('seats', {}).get(str(self._seat))
            if self._player is None:
                print(f"[VisibilityFilter] No player ID in the lobby for seat={self._seat}; dropping every item")
            return data
        out: Dict[str, Any] = {'tick': data['tick']}
        self._teams |= {player_id: p['team'] for player_id, p in data.get('players', {}).items() if 'team' in p}
        players = {}
        for player_id, p in data.get('players', {}).items():
            kept = p if self._in_team(player_id) else {k: p[k] for k in PUBLIC_PLAYER_FIELDS if k in p}
            if kept:
                players[player_id] = kept
        if players:
            out['players'] = players
        seen = set(self._visible)  # with those the seat sees after it, so an item's first and last events count
        entities = {}
        for item_id, p in data.get('entities', {}).items():
            if p and ('owner' in p or item_id not in self._owners):
                self._owners[item_id] = p.get('owner')
            if (change := self._entity(item_id, p)) is not _DROPPED:
                entities[item_id] = change
        if entities:
            out['entities'] = entities
        if 'view' in data and self._player is not None and self._player == self._local_player:
            out['view'] = data['view']
        if events := self._events(data.get('events', {}), seen | self._visible):
            out['events'] = events
        if errors := [e for e in map(str, data.get('errors', [])) if self._gets_error(e)]:
            out['errors'] = errors
        if scripts := [s for s in data.get('executed_script', []) if s.endswith(f"_{self._seat}")]:
            out['executed_script'] = scripts
        return out

    def _gets_error(self, error: str) -> bool:
        if error.startswith("unknown "):  # a landmark or upgrade that may be another team's; for the mod's developers
            return False
        if m := _UNIT_ORDERS_ERROR.match(error):
            return m[1] == self._player
        if m := _SCRIPT_ERROR.match(error):
            return m[1] == str(self._seat)
        return True

    def _entity(self, item_id: str, patch: Optional[Dict[str, Any]]) -> Any:
        """Folds one item's patch and returns the seat's part of it, or `_DROPPED`: its whole state
        when it comes into sight or changes owner, the patch while the seat sees it, only
        `{"visible": {seat: false}}` when it leaves sight, and nothing for an item the seat doesn't see."""
        me = self._player
        seen = item_id in self._visible
        held: Dict[str, Any] = {}
        if seen and patch is not None and not _SIGHT_FIELDS.isdisjoint(patch):
            # before the fold: when the item leaves sight, the agent never gets the rest of this patch
            held = copy.deepcopy(self._narrow(self._entities[item_id], self._entities[item_id].get('owner')))
        full = self._fold(item_id, patch)
        if full is None or not full.get('visible', {}).get(me):
            self._visible.discard(item_id)
            if not seen:
                return _DROPPED
            if full is None:
                return None
            self._held[item_id] = held
            return {'visible': {me: False}}
        owner = full.get('owner')
        if not seen or 'owner' in patch:
            # a new owner can turn TEAM_ITEM_FIELDS on or off, so the item is sent whole then too
            self._visible.add(item_id)
            return _replacing(held if seen else self._held.pop(item_id, {}), self._narrow(copy.deepcopy(full), owner))
        return self._narrow(patch, owner) or _DROPPED

    def _events(self, events: Dict[str, List[Any]], seen: Set[str]) -> Dict[str, List[Any]]:
        """The events the seat gets, given the items it sees. One whose player or item the filter can't
        tell is kept."""
        out = {}
        for name, payloads in events.items():
            if kept := [e for p in payloads if (e := self._event(name, p, seen)) is not None]:
                out[name] = kept
        return out

    def _event(self, name: str, payload: Dict[str, Any], seen: Set[str]) -> Optional[Dict[str, Any]]:
        subject = payload.get(TEAM_EVENTS.get(name) or SIGHT_EVENTS.get(name))
        if not isinstance(subject, dict):
            return payload
        # a unit is an item by its squad, an animal or a building by its entity
        ids = (payload.get('victimSquad', {}).get('squad'), subject.get('squad'), subject.get('entity'))
        items = [i for i in ids if i in self._owners]
        owner = subject.get('player') or next((o for i in items if (o := self._owners[i])), None)
        if owner is None and isinstance(payload.get('player'), dict):
            owner = payload['player'].get('player')
        if self._in_team(owner):
            return payload
        if name in SIGHT_EVENTS:
            return payload if not seen.isdisjoint(items) or not items and owner is None else None
        if owner is None:
            return payload
        if name == 'GE_UpgradeComplete' and payload.get('upgrade', {}).get('bp') in AGE_UPS:
            return payload if not seen.isdisjoint(items) else payload | {'executer': {'player': owner}}
        return None

    def _narrow(self, patch: Dict[str, Any], owner: Optional[str]) -> Dict[str, Any]:
        """A patch of an item of `owner`'s with its per-player maps cut to the seat's key and, for
        another team's item, without `TEAM_ITEM_FIELDS`."""
        me = self._player
        narrowed = dict(patch)
        for key in PER_PLAYER_FIELDS:
            if key in narrowed:
                if me in narrowed[key]:
                    narrowed[key] = {me: narrowed[key][me]}
                else:
                    del narrowed[key]
        if not self._in_team(owner):
            for key in TEAM_ITEM_FIELDS:
                narrowed.pop(key, None)
        return narrowed

    def _fold(self, item_id: str, patch: Optional[Dict[str, Any]]) -> Optional[Dict[str, Any]]:
        """Applies an item's patch to its full state and returns that, or None once it's gone."""
        if patch is None:
            self._entities.pop(item_id, None)
            return None
        return merge_patch(self._entities.setdefault(item_id, {}), patch)

    def _in_team(self, player_id: Optional[str]) -> bool:
        """Whether a player is the seat's or, once both teams are known, on its team."""
        if player_id is None:
            return False
        if player_id == self._player:
            return True
        team = self._teams.get(self._player)
        return team is not None and self._teams.get(player_id) == team


_DROPPED = object()


def merge_patch(target: Dict[str, Any], patch: Dict[str, Any]) -> Dict[str, Any]:
    """Applies a JSON merge patch (RFC 7396) to `target` in place and returns it."""
    for key, value in patch.items():
        if value is None:
            target.pop(key, None)
        elif isinstance(value, dict):
            held = target.get(key)
            if not isinstance(held, dict):
                held = target[key] = {}
            merge_patch(held, value)
        else:
            target[key] = value
    return target


def _replacing(held: Dict[str, Any], state: Dict[str, Any]) -> Dict[str, Any]:
    """Makes `state` a merge patch that turns `held` into `state`, by adding in place a null for
    each field, at any depth, that only `held` has. Returns `state`."""
    for key, value in held.items():
        if key not in state:
            state[key] = None
        elif isinstance(value, dict) and isinstance(state[key], dict):
            _replacing(value, state[key])
    return state
