# JSON API docs

Experiment: write the modtest fakes' API reference ([api/](../../codemap/modtest-framework/api/readme.md)) as JSON instead of Markdown tables. [player.json](player.json) is the `Player_*` family in the trial shape; the other families stay Markdown until this is settled.

## Shape

One file per family: `{"family", "functions": {name: function}}`. A function has:

| Field | Type | Meaning |
|---|---|---|
| `args` | list of value | Arguments in order |
| `return` | list of value | Return values in order |
| `errors` | list of `{when, error}` | When the call fails, and the message it raises |
| `prereqs` | list of string | What must be true before the call, beyond `errors` |
| `invariants` | list of string | What holds after the call |
| `side-effects` | list of string | What the call changes |
| `behavior` | string | What the function does and why, in a line |
| `provenance` | string | `observed` with its source, or `assumed` ([assumed-behaviors.md](../../codemap/modtest-framework/assumed-behaviors.md)) |

A value is `{name, types, description, usage}`: `types` lists Lua types or ScarType names (`ST_PLAYER`, `ST_PBG`, `ST_SCARPOS`, ...), with a trailing `?` for optional and more than one entry for a variant; `description` says what the value is, `usage` how to use it. A missing field is empty.

## Decisions so far

- The docs describe the API as a public one. Framework rules that every fake keeps (returned tables are copies, World order, `sim.ops` routing) and implementation notes (how a name is spelled, fake bugs) stay out; they belong in the framework docs.
- Types hold only Lua and ScarType names, so they can be checked against the enum in the globals dump. Kinds such as "squad blueprint" or "an `RT_*` constant" go in `usage`.
- `description` and `usage` are both kept for now, to see which reads better.

## Open

- Whether the shared argument-type errors (a wrong handle, a non-integer) go in every function's `errors`, perhaps through a `$ref`, or count as framework behavior.
- `behavior` repeats `description` on simple getters; it may be optional there.
- Whether a Markdown page is generated from the JSON for reading, and a script checks every installed fake has an entry.
- Events and other API parts are not covered yet.
