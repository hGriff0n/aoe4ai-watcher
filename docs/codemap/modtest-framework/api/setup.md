# `Setup_*`

`fakes/setup.py`: the lobby's options. Types are in [readme.md](readme.md#argument-types).

| Function | Returns | Behavior |
|---|---|---|
| `Setup_GetWinConditionOptions(options: any)` | nil | Fills the table it is given: one subtable per section of `World.win_condition_options` ([world.md](../world.md#lobby-options)), keyed by section, holding that section's options as set. Values pass through as given, so a boolean option is a Lua boolean. With nothing set, `options` stays empty |
