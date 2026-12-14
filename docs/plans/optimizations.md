# Optimizations

The one place optimization plans are written down and tracked. Other docs and code comments state how things work today and link here instead of describing a possible speed-up.

## Visibility filter

- **One shared reader per game.** Every seated Agent's `VisibilityFilter` folds every item's full state from the same tick files, so the whole game is folded once per seat. One reader per game, such as the `game.py` idea in [todo.md](todo.md), would fold once and push each Agent its seat-filtered updates, replacing each Agent's `TickFileReader` and fold. The Agents would then take their ticks from it instead of from the game folder. Not planned before the `game.py` direction.
- **Smaller reappearances.** An item coming back into a seat's sight is resent whole ([gameshim.md](../codemap/aoe4ai/gameshim.md#visibility-filter)). Sending only what changed since the seat last saw the item would need the seat's last-seen copy of each item it saw. Not planned before the `game.py` direction.
