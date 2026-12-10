"""`VisibilityFilter`: narrows each recorder tick delta to what one seat's player can see in it.

A trial: the Agent writes its output beside the game log, one line per game log line, so the two
can be compared after test games. It looks at each delta alone, with no folded game state, to
measure what a stateless filter drops and so how much history a real one would need.
"""
from __future__ import annotations

import json
from typing import Any, Dict, Optional, Set, Tuple

# What a player sees of a player not on their team
PUBLIC_PLAYER_FIELDS = ('name', 'race', 'team', 'alive', 'age')
# Per-player maps on an item, narrowed to the seat's own key
PER_PLAYER_FIELDS = ('visible', 'selected', 'on_screen')


class VisibilityFilter:
    """Keeps, from each tick delta: the seat's team's player changes in full and the others'
    `PUBLIC_PLAYER_FIELDS`; and an item's changes only when the delta itself carries the seat's
    `visible` key, with its per-player maps cut to that key. An item patch without that key, such
    as a move of an item already in sight, or a removal (`null`), is dropped: the delta alone can't
    show the seat sees it. The lobby passes through.

    Without `remember_visible`, the only thing kept across ticks is who the seat is: its player ID
    and team, from tick 1. With it, the filter also keeps the IDs of the items the seat saw as of
    the previous tick, from the `visible` keys alone, and keeps an item's patch, removal included,
    while its ID is in that set."""

    def __init__(self, seat: int, remember_visible: bool = False):
        self._seat = seat
        self._remember_visible = remember_visible
        self._visible: Set[str] = set()  # with remember_visible, the items the seat saw last tick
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
        if self._player is not None:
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
        """The seat's part of one item's patch, or `_DROPPED`."""
        me = self._player
        seen_before = item_id in self._visible
        shown = patch is not None and me in patch.get('visible', {})
        if self._remember_visible:
            if patch is None or (shown and not patch['visible'][me]):
                self._visible.discard(item_id)
            elif shown:
                self._visible.add(item_id)
        if patch is None:
            return None if seen_before else _DROPPED
        return _narrow(patch, me) if shown or seen_before else _DROPPED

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
