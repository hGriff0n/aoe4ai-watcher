# `Rule_*`

`driver.py` (`Driver.fakes`), installed by the Runner next to the fakes. When rules fire within a tick is in [driver.md](../driver.md#ticks-and-rules). Types are in [readme.md](readme.md#argument-types); `GE` is the value of a `GE_*` constant, an integer in the dump.

Every function that registers a callback requires `f` to be a named global function, as the game does ([scar.md](../../../styleguide/scar.md)): a non-function raises `<fn>: argument 1 expected a function, got <value>`, and a function no global is bound to (a closure, a local) raises `<fn>: the callback must be a named global function`. Callbacks are matched by Lua `rawequal`, so removing or checking a rule works with the same global. A tick rule's callback is called as `f(context, data)` with an empty table as `context`; an event rule's as `f(payload, data)`.

| Function | Returns | Behavior |
|---|---|---|
| `Rule_Add(f, data?: any, group?: any)` | nil | Fires every tick, from the first tick after registration. `group` is ignored |
| `Rule_AddInterval(f, interval: number, data?: any, group?: any)` | nil | First fires `interval` seconds after registration, then every `interval` |
| `Rule_AddInterval(f, {delay, interval, count}, data?: any, group?: any)` | nil | The table form of official `rulesystem.scar`: `interval` defaults to 1, `delay` to `interval`, `count` (firings before removal) to unlimited. Anything but a number or a table raises `Rule_AddInterval: argument 2 expected a number or an interval table, got <value>` |
| `Rule_AddOneShot(f, delay?: number, data?: any, group?: any)` | nil | Fires once, `delay` seconds after registration, then is removed; `0` or nil is the next tick |
| `Rule_Remove(f)` | nil | Removes every tick rule of `f`; one removed during a firing pass doesn't fire in it. An unregistered `f` is a no-op. Event rules stay |
| `Rule_RemoveMe()` | nil | Removes the rule whose callback is running, a tick rule or an event rule, as official `rulesystem.scar` tries both. Raises `Rule_RemoveMe: no rule is running` outside a callback |
| `Rule_ChangeInterval(f, interval: number)` | nil | For every tick rule of `f`: sets the interval and the next firing to now + `interval` |
| `Rule_Exists(f)` | boolean | Whether `f` has a tick rule or an event rule |
| `Rule_AddGlobalEvent(f, event: GE, data?: any)` | nil | Calls `f(payload, data)` for every event of that type, emitted by the Simulator or fired by the test. A value that is not a `GE_*` constant raises `<fn>: argument 2 expected a GE_* event, got <value>` |
| `Rule_AddPlayerEvent(f, target: any, event: GE, data?: any)`, `Rule_AddSquadEvent(...)`, `Rule_AddEntityEvent(...)` | nil | The same as `Rule_AddGlobalEvent`, with the event as argument 3 (the error names argument 3): `target` is kept but filters nothing, so the listener gets every event of the type |
| `Rule_RemoveGlobalEvent(f, event?: any)` | nil | Removes every event rule of `f`, whatever its type or scope; `event` is ignored |

Listeners of one event are called in registration order. What each Simulator event carries is in [events.md](events.md); how a test fires one is in [driver.md](../driver.md#events).
