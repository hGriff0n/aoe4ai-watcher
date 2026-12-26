This repo is how a program sees and drives a running AoE4 game: the recorder mod (`gamemod/aoe4ai2/`), the `aoe4ai` Python package (`src/aoe4ai/`: the gameshim library and the Watcher that launches an agent script per game), and the Mod test runner (`modtest-framework/`).

### Agent interface

The public contract for an agent script in another repo (launch, arguments, IPC messages and the `aoe4ai` library), and the route to what is known about the game, is [interface.md](interface.md). Agent-side code needs nothing else from this repo.

#### Component versions

The version lock, bumping a component's `VERSION` and the test that catches a stale lock entry, in this repo or any that installs `aoe4ai`, are in [component-versions.md](component-versions.md).

#### Architecture

[architecture.md](./architecture.md) is the top-level guide to how the code is organized and how the parts are used together.

### Game knowledge

What AoE4 writes under its Documents folder (the session logs, `DataCRCNNN.txt`, `scarlog.*.txt`) and what each file holds is [game-files.md](game-files.md).

### Code Documentation

`docs/codemap/` documents the source code, one folder per source folder; start at [codemap/readme.md](codemap/readme.md). A doc may repeat the context it needs to stand alone, such as an opening line that echoes its index entry.

### Style Guides

`docs/styleguide/` has one file per language (`python.md`, `scar.md`) plus `general.md`. `docs/styleguide/docs/` holds guides for writing docs, mirroring `docs/`: `docs/<x>.md` follows `styleguide/docs/<x>.md`, and a file under `docs/<x>/<y>/` follows `styleguide/docs/<x>/<y>.md`, falling back to `styleguide/docs/<x>.md`.

### Glossary

For definitions of project terms, read [glossary.md](./glossary.md).

### Build, run and test

- One-time setup after cloning: [setup.md](./setup.md)
- Building the mods, the package and the Mod test runner, running the Watcher, and running `scripts/`: [building.md](./building.md)
- Running and writing tests: [testing.md](./testing.md)
- Tool and shell quirks: [tooling.md](./tooling.md)

### Plans and research

`docs/plans/` holds work not done yet and `docs/research/` what we don't know yet. Both are scratchpads that go stale as work lands: read a plan when working on it, and a note when a codemap page links it or when planning how to close a gap.

Where an idea, open question, guess or follow-up goes:

| What | Goes in |
|---|---|
| Committed work | The backlog, [plans/readme.md](plans/readme.md), usually with a GitHub issue; one too big for an entry gets a spec in `plans/specs/` |
| An optimization not committed to | [plans/optimizations.md](plans/optimizations.md) |
| Any other idea not committed to | [plans/ideas.md](plans/ideas.md) |
| A bug or gap in shipped code that research found and nobody has fixed | [plans/known_bugs.md](plans/known_bugs.md), linking the evidence in the research folder |
| A guess a fake or Simulator mechanic implements | A row of [assumed-behaviors.md](codemap/modtest-framework/assumed-behaviors.md) |
| A guess other shipped code relies on | A note in the codemap doc for that code, next to the behavior it shapes, plus an entry for checking it in `unknown_gameplay.md` or `scratch.md` below, so the check isn't lost |
| A known game fact, gameplay or meta-gameplay, including a game file and what it holds | A doc linked from [interface.md](interface.md#game-knowledge): game files in [game-files.md](game-files.md). A codemap doc that relies on the fact links there instead of restating it |
| A game behavior nobody knows | [research/unknown_gameplay.md](research/unknown_gameplay.md) |
| A research idea or exploration not committed to | [research/scratch.md](research/scratch.md) |
| A question someone has committed to probing | Its own folder under `docs/research/` |

### Decisions

`docs/adr/` holds one record per major decision or reversal of established practice; they are listed in [adr/readme.md](adr/readme.md).
