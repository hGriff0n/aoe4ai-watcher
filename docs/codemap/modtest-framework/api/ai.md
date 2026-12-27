# `AI_*`

`fakes/ai.py`: the game's built-in AI players. Types are in [readme.md](readme.md#argument-types); the `Player` fields are in [world.md](../world.md#player).

| Function | Returns | Behavior |
|---|---|---|
| `AI_IsAIPlayer(player)` | boolean | `Player.ai`, whether or not the AI is enabled |
| `AI_Enable(player, enable: boolean)` | nil | Sets `Player.ai_enabled`. Raises `AI_Enable: argument 1 is player <id>, which is not an AI player` for a human and `AI_Enable: argument 2 expected a boolean, got <value>` for anything but a boolean |
