"""`VisibilityFilter`: narrows each recorder tick delta to what one seat's player can see.

A trial: the Agent writes its output beside the game log, one line per game log line, so the two
can be compared after test games.
"""
from __future__ import annotations

import copy
import json
from typing import Any, Dict, Optional, Set, Tuple

# What a player sees of a player not on their team
PUBLIC_PLAYER_FIELDS = ('name', 'race', 'team', 'alive', 'age')
# Per-player maps on an item, narrowed to the seat's own key
PER_PLAYER_FIELDS = ('visible', 'selected', 'on_screen')


class VisibilityFilter:
    """Keeps, from each tick delta: the seat's team's player changes in full and the others'
    `PUBLIC_PLAYER_FIELDS`; and an item's changes only while the seat sees it, with its per-player
    maps cut to the seat's key; at the seat's first sight of an item, its whole current state. The
    lobby passes through.

    Across ticks the filter keeps who the seat is (its player ID and team, from tick 1), every
    item's full state, folded from every tick's patches, and the IDs of the items the seat sees,
    from the `visible` keys alone: in on the seat's key turning `true`, out on it turning `false`
    or the item's `null`. An item missing from a delta is unchanged, not gone or out of sight, so
    it keeps its place."""

    def __init__(self, seat: int):
        self._seat = seat
        self._visible: Set[str] = set()  # the items the seat sees
        # ponytail: every Agent folds the whole game's items itself; one shared reader per game
        # folding once and pushing each Agent its view removes the repeat (docs/plans/todo.md)
        self._entities: Dict[str, Dict[str, Any]] = {}  # item ID -> full state
        self._player: Optional[str] = None
        self._local_player: Optional[str] = None
        self._team: Set[str] = set()  # the seat's team's player IDs

    def line(self, item: Tuple[str, Optional[list]]) -> str:
        """A `TraceWriter` encoder over the game log's items: a snapshot's file text and errors."""
        text, errors = item
        data = json.loads(text)
        if errors is not None:
            data['errors'] = errors
        try:
            return json.dumps(self.filter(data))
        except Exception as exc:  # skipped as a bad line, not the end of the writer's thread
            raise ValueError(f"filter failed tick={data.get('tick')} error={exc!r}") from exc

    def filter(self, data: Dict[str, Any]) -> Dict[str, Any]:
        if 'tick' not in data:
            self._local_player = data.get('local_player')
            return data
        out: Dict[str, Any] = {'tick': data['tick']}
        if self._player is None and data.get('players'):
            self._find_seat(data['players'])
        players = {}
        for player_id, p in data.get('players', {}).items():
            kept = p if player_id in self._team else {k: p[k] for k in PUBLIC_PLAYER_FIELDS if k in p}
            if kept:
                players[player_id] = kept
        if players:
            out['players'] = players
        if self._player is None:
            for item_id, p in data.get('entities', {}).items():
                self._fold(item_id, p)
        else:
            entities = {}
            for item_id, p in data.get('entities', {}).items():
                if (change := self._entity(item_id, p)) is not _DROPPED:
                    entities[item_id] = change
            if entities:
                out['entities'] = entities
        if 'view' in data and self._player == self._local_player:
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
        at first sight, the patch while the seat sees it, only `{"visible": {seat: false}}` when it
        leaves sight, and nothing for an item the seat doesn't see."""
        me = self._player
        full = self._fold(item_id, patch)
        seen = item_id in self._visible
        sees = None if patch is None else patch.get('visible', {}).get(me)
        if patch is None or sees is False:
            self._visible.discard(item_id)
            if not seen:
                return _DROPPED
            return None if patch is None else {'visible': {me: False}}
        if sees and not seen:
            self._visible.add(item_id)
            return _narrow(copy.deepcopy(full), me)
        return _narrow(patch, me) if seen else _DROPPED

    def _fold(self, item_id: str, patch: Optional[Dict[str, Any]]) -> Optional[Dict[str, Any]]:
        """Applies an item's patch to its full state and returns that, or None once it's gone."""
        if patch is None:
            self._entities.pop(item_id, None)
            return None
        return merge_patch(self._entities.setdefault(item_id, {}), patch)

    def _find_seat(self, players: Dict[str, Any]) -> None:
        # ponytail: seat N is the Nth lowest player ID, as World_GetPlayerAt numbered them in the
        # games seen ("1000" is seat 1); match by name (SessionState --player) if that ever differs
        ids = sorted(players, key=int)
        if self._seat > len(ids):
            print(f"[VisibilityFilter] No player for seat={self._seat} players={ids}")
            return
        self._player = ids[self._seat - 1]
        team = players[self._player].get('team')
        self._team = {player_id for player_id, p in players.items() if p.get('team') == team}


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


def _narrow(patch: Dict[str, Any], me: str) -> Dict[str, Any]:
    """An item patch with its per-player maps cut to `me`'s key."""
    narrowed = dict(patch)
    for key in PER_PLAYER_FIELDS:
        if key in narrowed:
            if me in narrowed[key]:
                narrowed[key] = {me: narrowed[key][me]}
            else:
                del narrowed[key]
    return narrowed
