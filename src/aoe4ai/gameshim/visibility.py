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

    The only thing kept across ticks is who the seat is: its player ID and team, from tick 1."""

    def __init__(self, seat: int):
        self._seat = seat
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
            if entities := {item_id: _narrow(p, self._player) for item_id, p in data.get('entities', {}).items()
                            if p is not None and self._player in p.get('visible', {})}:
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
