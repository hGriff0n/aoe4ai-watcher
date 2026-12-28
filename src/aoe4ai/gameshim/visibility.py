"""`VisibilityFilter`: narrows each recorder tick delta to what one seat's player can see.

`FileBasedGameShim` runs it on every snapshot before its game log and the agent's callbacks.
"""
from __future__ import annotations

import copy
from typing import Any, Dict, Optional, Set

# What a player sees of a player not on their team
PUBLIC_PLAYER_FIELDS = ('name', 'race', 'team', 'alive', 'age')
# Per-player maps on an item, narrowed to the seat's own key
PER_PLAYER_FIELDS = ('visible', 'selected', 'on_screen')
# What a player sees only of their team's items
TEAM_ITEM_FIELDS = ('queue', 'unit_orders', 'rally', 'order', 'pending_orders', 'carried_resources')
# The item fields that decide whether the seat sees it, and what of it
_SIGHT_FIELDS = {'visible', 'garrison', 'owner'}


class VisibilityFilter:
    """Keeps, from each tick delta: the seat's team's player changes in full and the others'
    `PUBLIC_PLAYER_FIELDS`; and an item's changes only while the seat sees it, with its per-player
    maps cut to the seat's key and another team's items without `TEAM_ITEM_FIELDS` and with
    only the unowned items in its `contents`, such as a relic; and when an item comes into sight, its whole current state, which replaces what the agent held for it. The
    lobby passes through.

    The seat's player is the one the lobby's `seats` gives, by the ID that keys the tick's `players`.
    With none there the seat has no team and sees no item and no view.

    Across ticks the filter keeps each player's last reported team, every item's full state,
    folded from every tick's patches, the state in which each item last left the seat's sight, and
    every item ID that has had an owner, and the IDs of the items the seat sees: in on the seat's `visible` key turning `true`, out on it
    turning `false` or the item's `null`. Another team's squad is also out while it is garrisoned
    (`_sees`). An item missing from a delta is unchanged, not gone or out of sight, so it keeps its
    place."""

    def __init__(self, seat: int):
        self._seat = seat
        self._player: Optional[str] = None  # from the lobby, which arrives before every tick
        self._visible: Set[str] = set()  # the items the seat sees
        # ponytail: every seated Agent folds the whole game's items itself; see docs/plans/optimizations.md
        self._entities: Dict[str, Dict[str, Any]] = {}  # item ID -> full state
        self._held: Dict[str, Dict[str, Any]] = {}  # item ID -> what the agent holds of an item out of sight
        self._owned: Set[str] = set()  # every item that has had an owner, also once it's gone
        self._local_player: Optional[str] = None
        self._teams: Dict[str, int] = {}  # player ID -> team, from the ticks that report it

    def filter(self, data: Dict[str, Any]) -> Dict[str, Any]:
        if 'tick' not in data:
            self._local_player = data.get('local_player')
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
        # first, as a holder can come before its passenger
        self._owned |= {item_id for item_id, p in data.get('entities', {}).items() if p and p.get('owner')}
        entities = {}
        for item_id, p in data.get('entities', {}).items():
            if (change := self._entity(item_id, p)) is not _DROPPED:
                entities[item_id] = change
        if entities:
            out['entities'] = entities
        if 'view' in data and self._player is not None and self._player == self._local_player:
            out['view'] = data['view']
        # ponytail: events pass through unfiltered; narrow them once the comparison shows which reveal hidden items
        for key in ('events', 'errors'):
            if key in data:
                out[key] = data[key]
        if scripts := [s for s in data.get('executed_script', []) if s.endswith(f"_{self._seat}")]:
            out['executed_script'] = scripts
        return out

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
        # before the fold too: whether the agent has contents to clear
        carried = self._unowned(self._entities.get(item_id, {}).get('contents'))
        full = self._fold(item_id, patch)
        if full is None or not self._sees(full):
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
        change = self._narrow(patch, owner)
        if carried and 'contents' in patch and patch['contents'] is None:
            change['contents'] = None
        return change or _DROPPED

    def _sees(self, item: Dict[str, Any]) -> bool:
        """Whether the seat sees an item. The recorder has a garrisoned squad visible to whoever sees
        its holder, but only its own team is shown what a holder holds."""
        if not item.get('visible', {}).get(self._player):
            return False
        return 'garrison' not in item or self._in_team(item.get('owner'))

    def _narrow(self, patch: Dict[str, Any], owner: Optional[str]) -> Dict[str, Any]:
        """A patch of an item of `owner`'s with its per-player maps cut to the seat's key and, for
        another team's item, without `TEAM_ITEM_FIELDS` and with only the unowned items in `contents`:
        a player sees a relic being carried, but not who is in a building."""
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
            if contents := self._unowned(narrowed.pop('contents', None)):
                narrowed['contents'] = contents
        return narrowed

    def _unowned(self, contents: Optional[Dict[str, Any]]) -> Dict[str, Any]:
        return {item_id: v for item_id, v in (contents or {}).items() if item_id not in self._owned}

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
