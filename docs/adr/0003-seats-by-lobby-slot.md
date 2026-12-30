# 0003: Seats are numbered by lobby slot

Decided by the user on 2026-12-30.

## Context

A seat used to be the game log's `Player N`, which is `World_GetPlayerAt` order: ascending player ID. The game gives the players random IDs each match, so the lobby option "Agent plays Player 1" could mean the second row, differently from match to match.

## Decision

A seat is the player's lobby slot, from 1 at the top row. This replaces the old meaning for good. These keep their names and take the new meaning:

- `--seat`, the `--player` ids and `--local-player`
- the player numbers in the IPC messages
- the keys of `seats` in `lobby.json`
- the seat in `cmd_<seq>_<seat>` and `agent_<seat>.json`

It is an exception to the rule in [AGENTS.md](../../AGENTS.md) that a change to the agent script contract and the mod's files is added alongside the old form.

Rejected alternative: keeping the old names as they were and adding the slot as new fields and arguments. Two numberings side by side are what lets an agent play the wrong seat.

## Consequences

- `seat_numbering: "lobby_slot"` in `lobby.json` marks the new meaning. A recording without it uses the old numbers.
- The library and the mod are updated together. A new library refuses an older mod build's seats: the seat gets no items, and the log says why ([visibility filter](../interface.md#visibility-filter)). An older library with a new mod build doesn't read the marker, and can give an agent another player's view.
- `gameshim` went to 2.0.0.
- Seat numbers don't match the game log's `Player N`. The Watcher [translates them](../codemap/aoe4ai/watcher.md#player-numbers).
