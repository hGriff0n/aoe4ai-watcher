# `Core_*`

`fakes/core.py`: module registration and delegate calls, following official `core.scar`. Types are in [readme.md](readme.md#argument-types).

A delegate call runs `<module>_<suffix>(...)` on every registered module that defines it as a function, skipping the rest, in an order reshuffled on every call from the Runner's seed ([driver.md](../driver.md#startup-hooks)). `call_delegates(ctx, suffix, *args)` is the Python side of it, which the driver's startup hooks use.

| Function | Returns | Behavior |
|---|---|---|
| `Core_RegisterModule(name: string)` | nil | Registers the module for delegate calls and appends `{name = name, is_enabled = true}` to `t_registeredScriptModules`. A name already registered is ignored |
| `Core_UnregisterModule(name: string)` | nil | Stops delegate calls to the module and removes its entry from `t_registeredScriptModules`, as official `core.scar` does; an unregistered name is a no-op |
| `Core_IsModuleRegistered(name: any)` | true or nil | True for a registered name, nil (not false) otherwise, as official `core.scar` documents for a module not in the registry |
| `Core_CallDelegateFunctions(suffix: string, ...)` | nil | A delegate call of `suffix` with the remaining arguments |
| `Core_SetPlayerDefeated(player, presentation?: any, reason?: any)` | nil | Records the command `Core_SetPlayerDefeated` with `(player_id, reason)` through `capture.record`, so the Simulator sees it, clears `Player.alive` through `ops.defeat_player`, then makes the delegate call `OnPlayerDefeated(player, reason)`. `presentation` is never called and no game-over check follows |
| `Core_IsPlayerEliminated(player)` | boolean | `not Player.alive` |
| `Core_OnGameOver()` | nil | Records the command `Core_OnGameOver` with `()` through `capture.record`, then makes the delegate call `OnGameOver()` |
