# Fake SCAR API reference

What every faked SCAR function does in the Mod test runner, one file per family, plus the `GE_*` events the Simulator sends the mod. Where a behavior comes from (seen in the game or assumed) is in [fakes.md](../fakes.md#observed-behaviors) and [assumed-behaviors.md](../assumed-behaviors.md), not here. How the fakes are built and how to add one is in [fakes.md](../fakes.md).

| File | Globals | Source |
|---|---|---|
| [player.md](player.md) | `Player_*` | `fakes/player.py` |
| [squad.md](squad.md) | `Squad_*` | `fakes/squad.py` |
| [entity.md](entity.md) | `Entity_*` | `fakes/entity.py` |
| [groups.md](groups.md) | `SGroup_*`, `EGroup_*` | `fakes/groups.py` |
| [world.md](world.md) | `World_*`, `Game_GetLocalPlayer` | `fakes/world.py` |
| [misc.md](misc.md) | `Misc_*`, the text datastore, `scartype`, `fatal` | `fakes/misc.py` |
| [blueprint.md](blueprint.md) | `BP_*`, `Cardinal_ConvertTypeToSquadBlueprint` | `fakes/blueprint.py` |
| [core.md](core.md) | `Core_*` | `fakes/core.py` |
| [ui.md](ui.md) | `UI_AddChild`, `UI_Remove`, `UI_CreateCommand`, `UI_CreateDataContext` | `fakes/ui.py` |
| [setup.md](setup.md) | `Setup_GetWinConditionOptions` | `fakes/setup.py` |
| [ai.md](ai.md) | `AI_IsAIPlayer`, `AI_Enable` | `fakes/ai.py` |
| [rules.md](rules.md) | `Rule_*` | `driver.py` |
| [events.md](events.md) | The `GE_*` events the Simulator emits, with their payloads | `sim/` |

A dumped `LocalCommand_*`/`Command_*` function with no fake is a recorder ([driver.md](../driver.md#capture)): it returns nil, records the call, and changes the World only through a mechanic that translates it ([sim.md](../sim.md#mechanics)). Any other dumped function with no fake raises `NotFaked`.

## Argument types

The signatures use these types. Each is checked by a `Context` converter ([fakes.md](../fakes.md#context)), which raises `ScarError` naming the function and the 1-based argument position when the value doesn't fit; the per-family tables list only the errors beyond these.

| Type | Accepts | Error when it doesn't |
|---|---|---|
| `player`, `squad`, `entity`, `sgroup`, `egroup` | A handle of that kind whose record is in the World | `<fn>: argument <n> expected a <kind>, got <value>` for nil, a plain value or another kind; `<fn>: argument <n> is <kind> <id>, which is destroyed or unknown` (a player: `which is not in the World`) |
| `blueprint` | A blueprint handle whose pbgid the World's catalogue knows | `... is blueprint <pbgid>, which the catalogue doesn't know` |
| `pos` | A position handle, as `World_Pos` returns; a plain `{x, y, z}` table is not one | `... expected a position, got <value>` |
| `number`, `integer` | A Lua number, not a boolean; `integer` truncates toward zero | `... expected a number, got <value>` |
| `string` | A Lua string | `... expected a string, got <value>` |
| `RT` | An `RT_*` constant's value, read as the World's resource key ([world.md](../world.md#resource-keys)) | `... is not an RT_* resource type: <value>` |
| `id` | An `integer` naming a record by its numeric ID | as `integer` |
| `any` | Not checked: the fake ignores it or stores it as given | none |

An argument shown `name?` may be left out.

## What every fake keeps to

- **The World is read at the call.** No fake caches state, so a change a test or a mechanic makes between ticks is what the next call sees.
- **Changes land at once.** A fake that changes the World does it before it returns and schedules nothing. A change a mechanic or a test also makes goes through the named `sim.ops` primitive ([sim.md](../sim.md#state-primitives)), so it is made the same way everywhere.
- **Returned handles are new tables.** Each call builds a fresh handle; two handles to one record are `==` ([env.md](../env.md#handles)). A handle outlives its record, and any fake given it afterwards raises.
- **Returned tables are copies.** Changing a table a fake returned changes nothing in the World.
- **Lists are in World order.** "The player's entities" and every other list a fake builds follow the order records were added to the World.
