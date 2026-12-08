# Civ helpers

The general-purpose pieces the [civ plugins](civ_plugins.md) build their hooks from: the hook makers in `civs/civ.scar`, and `api`, all a hook can do to the [recorder](recorder.md)'s state.

A hook is called as `hook(ctx, api)`: `ctx` is `{id, h, bp, owner}` for `on_built` and `{bp, owner}` for `on_upgrade`. A hook is keyed by its function value, so one function that several plugins in the game list for the same blueprint runs once per event. Use the hook makers below, which return a shared value where that matters, rather than a new closure per plugin.

## api

Defined at `local api` in `recorder.scar`:

| Function | Does |
|---|---|
| `log(text)` | Logs a line to the scarlog |
| `traits(bp)` | A blueprint's [traits](recorder.md#blueprint-traits) |
| `refresh(id, i)` | Reads `id` within the next `REFRESH_TICKS` ticks: at tick `1 + i % REFRESH_TICKS` to spread many over them, or at the last when `i` is nil |
| `recheck(trait)` | Re-reads, within a second, every polled node with that trait |
| `reread_owner(owner, what)` | Re-reads every blueprint of `owner` (a player ID), or every player's when nil; `what` names the event in the log ([Blueprint re-reads](recorder.md#blueprint-re-reads)) |
| `pulse(p)` | Calls `p.on_pulse(p, n)`, `n` from 0, on entity `p.id`'s cadence: every `p.every` game seconds, `p.count` times or until it returns true, while the entity is in the game ([Pulses](recorder.md#pulses)) |
| `near(h, radius, keep)` | The world-owned entities within `radius` of entity `h` that `keep(e, bp)` accepts: ID -> blueprint |
| `add_node(id, bp)` | Polls a node from the next tick, if it isn't already |
| `deposit(id)` | The food, wood, gold or stone left in entity `id`, or nil once it is gone |

## Hook makers

`civ.scar` builds the hooks the plugins share:

| Maker | Hook |
|---|---|
| `Civ_RecheckTrait(trait)` | Re-reads, within a second, every polled node with that [trait](recorder.md#blueprint-traits) |
| `Civ_BerryMill` | `Civ_RecheckTrait("berry")`: every berry bush, a superset of those near the mill |
| `Civ_Spawner{match, every, radius, want}` | At each [pulse](recorder.md#pulses) of the landmark, every `every` s, adds to the polled nodes the world's node entities within `radius` of it whose blueprint contains `match`, until `want` are found, or while it stands when `want` is nil |
| `Civ_Booster{radius, every, count}` | At completion lists the world's non-animal nodes and trees within `radius` with each one's amount; at each of `count` pulses, every `every` s, schedules them to be read over the next 8 ticks. A node still at its amount at completion at the second pulse is out of reach: it is dropped from later pulses and the scarlog shows `[AOE4AI] <bp> <id>: node <id> unchanged by its second pulse; dropped`. The first pulse isn't used for this: if the first boost lands before the amounts are read, a node in reach matches them then too |

The pulse timings were measured on a Meditation Gardens. If a spawner's timer runs differently, `Civ_Spawner` finds a node up to one cadence late, or misses a deer that has wandered out of `radius` by then; a hunted one is still added as a gather target.

Which plugin uses which maker, and why, is on each civ's page ([Civs](civ_plugins.md#civs)).
