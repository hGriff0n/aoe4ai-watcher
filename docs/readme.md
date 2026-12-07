This repo is how a program sees and drives a running AoE4 game: the recorder mod (`gamemod/aoe4ai2/`), the `aoe4ai` Python package (`src/aoe4ai/`: the gameshim library and the Watcher that launches an agent script per game), and the Mod test runner (`modtest-framework/`).

### Agent interface

The public contract for an agent script in another repo (launch, arguments, IPC messages and the `aoe4ai` library) is [interface.md](interface.md). Agent-side code needs nothing else from this repo.

### Code Documentation

Source code documentation is in `docs/codemap/`, following the source's folder structure. Each folder has a `readme.md` with routing for the directory.

- Recorder mod and engine data dump mod: [codemap/gamemod/](codemap/gamemod/readme.md)
- Internals of the Watcher, Game backend, IPC, TickProvider, CommandSender, Gameshim and Traces: [codemap/harness/gameshim.md](codemap/harness/gameshim.md)
- Mod test runner: [codemap/modtest-framework/](codemap/modtest-framework/readme.md)
- The tick and lobby file format: `schemas/tick.schema.json`

### Style Guides

`docs/styleguide/` has one file per language (`python.md`, `scar.md`) plus `general.md`.

### Glossary

For definitions of project terms, read `docs/glossary.md`.

### Build, run and test

- Building the mods, the package and the Mod test runner, and running the Watcher: `docs/building.md`
- Running and writing tests: `docs/testing.md`
- Tool and shell quirks: `docs/tooling.md`

### Research

`docs/research/globals.zip` is the engine's global-environment dump the Mod test runner's data file is built from ([env.md](codemap/modtest-framework/env.md#the-data-file)). It is data, not documentation.
