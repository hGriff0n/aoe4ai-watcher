This repo is how a program sees and drives a running AoE4 game: the recorder mod (`gamemod/aoe4ai2/`), the `aoe4ai` Python package (`src/aoe4ai/`: the gameshim library and the Watcher that launches an agent script per game), and the Mod test runner (`modtest-framework/`).

### Agent interface

The public contract for an agent script in another repo (launch, arguments, IPC messages and the `aoe4ai` library) is [interface.md](interface.md). Agent-side code needs nothing else from this repo.

#### Architecture

[architecture.md](./architecture.md) is the top-level guide to how the code is organized and how the parts are used together.

### Code Documentation

Source code documentation is in `docs/codemap/`, following the source's folder structure. Each folder has a `readme.md` with routing for the directory.

- Recorder mod and engine data dump mod: [codemap/gamemod/](codemap/gamemod/readme.md)
- The `aoe4ai` package (Watcher, Game backend, IPC, TickProvider, CommandSender, Gameshim, Traces): [codemap/aoe4ai/](codemap/aoe4ai/readme.md)
- Mod test runner: [codemap/modtest-framework/](codemap/modtest-framework/readme.md)
- Scripts: the civ coverage audit, [codemap/scripts/civ-audit.md](codemap/scripts/civ-audit.md)
- The tick and lobby file format: [schemas/tick.schema.json](../schemas/tick.schema.json)

### Style Guides

`docs/styleguide/` has one file per language (`python.md`, `scar.md`) plus `general.md`.

### Glossary

For definitions of project terms, read [glossary.md](./glossary.md).

### Build, run and test

- One-time setup after cloning: [setup.md](./setup.md)
- Building the mods, the package and the Mod test runner, running the Watcher, and running `scripts/`: `docs/building.md`
- Running and writing tests: [testing.md](./testing.md)
- Tool and shell quirks: [tooling.md](./tooling.md)

### Plans

`docs/plans/` holds plans for work not done yet: [todo.md](plans/todo.md) is the backlog and [optimizations.md](plans/optimizations.md) the only place optimization plans go. Plans are scratchpads and go stale as work lands: don't read them to learn how the system works or what it does today. For that, read the codemap, `docs/interface.md` and the code; read a plan only when working on that plan.

### Research

`docs/research/` holds research notes and data the code relies on; `docs/research/readme.md` routes them. They are not authoritative: read them when a codemap page links them or when planning how to close a gap.
