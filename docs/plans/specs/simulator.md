# Simulator spec (goal run)

You are building the first pass of the Simulator: the game engine that advances the Mod test runner's World tick by tick, the part [mod-test-runner.md](./mod-test-runner.md) explicitly left out ("No simulation"). The Simulator is the core every run is built on; the runner's Lua host and the Arena harness (aoe4-ai's `docs/plans/specs/arena-harness.md`) are both clients of it. The aim is that a test can set up a World, issue commands, say "run 5 ticks" and assert on what the game would have done, with or without a mod loaded on top, and get the same game either way. Don't build ahead of that.

The work comes in three stages, each a separate goal run on its own branch, stacked on the one before. The goal condition names the stage and the base branch.

Read first: [AGENTS.md](../../../AGENTS.md), [docs/readme.md](../../readme.md), [the glossary](../../glossary.md) (use its terms exactly), the [general](../../styleguide/general.md) and [Python](../../styleguide/python.md) style guides, the runner's codemap (`docs/codemap/modtest-framework/`, on the base branch) including its assumed-behaviors table, [recorder-issues.md](../../research/replay-files/recorder-issues.md), then `docs/plans/handoff/` on the base branch if it exists: a previous session stopped before Done and left it.

This spec is on `main`. The base branches don't have it, so after switching branches read it with `git show origin/main:docs/plans/specs/simulator.md`.

## Branches

Each run does **one stage**, named in the goal condition with its **base branch**: PR #12's `claude/mod-test-runner-impl-rega6t` for stage 1, and the previous stage's branch after that. Work on the session's own branch, reset onto the base before the first commit, and open the PR against the base with the stage's decisions in its description. Don't change the base branch; if an earlier stage needs a fix, make it on this branch and say so in the PR. Stage 1's branch (PR #13) already has the engine-and-clients shape below; a later stage builds on it rather than reintroducing a Runner-owned clock.

## Ground rules

- **Progress and decisions live in git, not in files.** Work in small tracer commits. Start the subject of the commit that finishes a milestone with `S<stage>.M<n> done:` (e.g. `S1.M2 done:`). Every choice this spec didn't make (an API name, a data field, an approximated rule) goes in the body of the commit that makes it, with why and how to undo it. At each stage's Done, collect that stage's decisions into its PR description.
- **Handoff only when stopping early.** `docs/plans/handoff/` is not committed during normal work. Write it only when the session stops before the stage's Done: `progress.md` (the stage, its base branch, milestone checkboxes, current task, an exact next step naming files and functions, failing or unwritten tests) and `decisions.md` (the current stage's decisions so far, gathered from commit bodies). A session that resumes from it keeps it current if it stops again, and deletes it in the commit that reaches that stage's Done.
- **One stage per run.** Stop at the stage's Done. Don't start the next stage.
- **No game.** The cloud environment has no AoE4. Nothing here may need the game to verify.
- **Numbers come from blueprint data, not recordings.** Costs, build, train and research times, HP, population, sight, speeds, weapons and armor come from the game's base data (below). The recordings in [recorder-issues.md](../../research/replay-files/recorder-issues.md) were mostly made with cheats on (instant build, instant research, extra resources), so **their durations and amounts are not evidence**. Use them only for what doesn't depend on a cheat: which events fire, in what order, on which tick relative to each other, and which IDs their payloads name.
- **Fidelity is not the goal of this run.** Get the mechanics' structure right and drive them from the data. Where the data doesn't answer a question, approximate and record it (see Provenance). An in-game probe settles it later.
- **Deterministic.** The same World and commands give the same result on every run. No randomness; if a rule seems to need it, take the mean and record it.
- **Handoff via an Opus subagent** if the session is about to end without having written the handoff (credits or context running out). Run:

```
Use the Agent tool (subagent_type: general-purpose, model: opus) with this prompt:
"Read the Ground rules of docs/plans/specs/simulator.md (use `git show origin/main:docs/plans/specs/simulator.md`), docs/plans/handoff/* if it exists, `git log <base branch>..HEAD` with bodies, `git diff <base branch> --stat`, and run `uv run pytest` from modtest-framework/. Write docs/plans/handoff/progress.md and decisions.md as the Ground rules describe. Do not write code. Commit as 'WIP: handoff' and push."
```

## Stack

Everything goes in the existing `modtest-framework/` uv project. Python 3.12+, `lupa`, pytest, as PR #12 has them. The stdlib `sqlite3` module reads the base data at build time. Add no dependency without recording why as a decision.

## Where it lives

- A `modtest.sim` package. It reads and changes the World and the blueprint data and **never imports `env`, `fakes` or lupa**. Keep that boundary; it's what lets the Simulator move to its own package later.
- **The Simulator is the engine; everything else is a client of it.** It owns the World's clock and the tick loop: `Simulator.step(ticks)` is the only thing that advances game time. Each tick applies the due commands, runs the mechanics, delivers the tick's GE_* events to its subscribers, then runs its after-tick hooks. The Arena drives a bare Simulator; the mod test runner is a Lua host built on one.
- **The Runner always has a Simulator** (one with no mechanics unless the test passes its own). It loads the mod and provides the SCAR environment, and plugs into the engine: the mod's listeners subscribe to its events, the mod's due rules run as an after-tick hook, and the mod's command calls go to it. `runner.step()` is `simulator.step()`, and an event a test fires goes through the Simulator too. The driver keeps startup hooks, `Rule_*` scheduling and delivery into Lua, but no clock.
- **Three layers.** The Simulator is the bottom one: its mechanics plus the shared state primitives in `modtest.sim.ops` (`spawn_squad`, `set_resource`, `set_pos`, destroy, ...), the only code that changes game state once a game runs. Its clients are the middle one: the Lua host's fakes and driver, and the Arena. The test runner is the top one, the fixture layer: it builds the starting World, injects events, steps time and inspects the result.
- **One code path per state change.** A SCAR fake, a mechanic or a test that changes the same state (spawning or destroying a squad, setting a stockpile, moving a squad, creating a building) goes through the same primitive, never straight to the World. A test keeps the layers from drifting: the same commands through a bare Simulator and through a Runner with a mod loaded give the same World, events and Input stream.
- **Tests follow Arrange, Act, Assert.** Arrange builds the starting World: the World's builders create records and set blueprint overrides, and every change to a record after it's built, in Arrange or Act, goes through a primitive (add one when none fits; the World's own tests are the only exception). Act issues commands, steps time and injects events; an injected event is meant to drive the simulation, as the game's would. Assert inspects the World, the events and the Input stream. Once a game runs, no client or fixture writes the World directly.
- **Mechanics** are modules in `modtest.sim`, one per mechanic (`production`, `research`, `accounting`, ...), registered by name ([general style guide](../../styleguide/general.md), section 2). A test turns on the mechanics it wants; with none on, the Simulator does nothing and PR #12's tests keep their no-simulation behavior. Don't call them "systems": the glossary uses System 1 and System 2 for the Agent.
- **Commands** reach the Simulator as Input stream entries: one engine-level command per entry, stamped with the tick it's applied on. There are two sources, and both make the same entries:
  - the mod: the runner's capture already records command calls (`LocalCommand_*`, `Command_*`). The Simulator turns the ones its mechanics handle into entries.
  - a test, through a small Python API on the Simulator (e.g. `sim.command(player, ...)`).

  This is the seam the Arena's player interface uses. The Simulator keeps the list of entries it applied; don't give it a file format.
- The World stays plain data. Add the fields mechanics need (queues, progress, carried resources, owned upgrades) to its records, not a parallel store.

## Blueprint data

PR #12's `src/modtest/data/environment.json.gz` lists every blueprint as `[pbg_type, name, pbgid, path]` with no attributes. Extend it rather than adding a file:

- `modtest.dump` reads the aoe4 MCP's index DB (`~/.aoe4-mcp/index.sanitized.sqlite3`, downloaded at session start by `scripts/fetch-aoe4-db.sh`) with `sqlite3`, and adds an attributes entry per blueprint, joined on the blueprint name. The base data is the aoe4world-style record `find_base_data` returns with `include_details`, keyed by `attribName`, e.g. for `unit_villager_1_abb`: `costs` (`food`, `wood`, `stone`, `gold`, other civ resources, `popcap`, `time`), `producedBy`, `age`, `civs`, `classes`, `hitpoints`, `weapons`, `armor`, `sight`, `movement.speed`. Technologies and buildings have their own categories; check their shapes the same way.
- Each stage adds only the fields its mechanics read, and the generator says which. Tests read only the committed file and never need the DB or the MCP. Regenerating needs both the dump and the DB.
- A blueprint with no base-data record (dummies, `*_free_*`, viz entities) has no attributes. A mechanic that needs one raises naming the blueprint and field, unless the test supplied the value. When the order that needs it is one the test didn't give directly (a rally point that makes a spawned squad walk, a drop-off trip), the error also names that order and where it came from.
- Tests can override any attribute on a blueprint, so a test can say "this unit takes 2 ticks" without depending on the real number.

## Provenance

PR #12's codemap has an assumed-behaviors table. Extend it. Every mechanic behavior is one of:

- **data**: driven by a named base-data field;
- **observed**: seen in the game, with its source (a recorder run that doesn't depend on a cheat, the spike, or in-game notes this spec quotes);
- **assumed**: inferred, with what to probe in-game.

For each mechanic, the codemap lists the data fields it reads and the assumed rules it applies.

## Stage 1: production, research, accounting

**Declared, not simulated, in this stage:** buildings and squads spawned complete by the test with no placement check, each player's resources, population cap and age. PR #12's World already has `add_entity`, `add_squad` and `Player.resources`, `max_population` and `age`. Add what's missing for declaring a building as complete and a player's owned upgrades.

- **Production:** a building's queue of squads. Queuing checks `producedBy` and age, deducts the cost and adds the item to the queue; cancelling refunds it. The front item counts down its train time and spawns its squad beside the building when done. It waits while the player lacks population for it (recorder `game_0013` saw squads wait on the cap; the order is the evidence, not the timing). The new squad's members are entities, as PR #12's object semantics require.
- **Research:** the same queue for upgrades, with research time and cost from the data. On completion the player owns the upgrade. Apply an upgrade's effects only to properties a stage-1 mechanic reads (cost, time, HP) and only where the data gives them structurally. List the rest as assumed: owned, no effect yet.
- **Accounting:** resources out on queue, back on cancel, population used by squads and freed when they're destroyed, population cap from the test's declaration. Every change goes through one place, so later mechanics (gathering, refunds, income) add to it rather than editing resources directly.
- **Events:** emit the GE_* events these produce, with the payload fields the recordings show: `GE_BuildItemComplete` (with `spawnedSquad`), `GE_UpgradeStart`, `GE_UpgradeComplete`, and `GE_UpgradeCancelled`, which the game also fires next to `GE_UpgradeComplete` on completion ([Misleading events](../../research/replay-files/recorder-issues.md#misleading-events)).
- **Commands:** whatever the stage needs for train, research and cancel, from the mod (`LocalCommand_EntityBuildSquad` and its relatives; check names and parameters with the aoe4 MCP's `find_api` and official SCAR usage) and from tests.

Milestones:

1. **Data:** blueprint attributes for this stage in the data file, test overrides, the Simulator skeleton with mechanic registration and the Input stream. Tests show that a Simulator with no mechanics changes nothing.
2. **Mechanics:** production, research and accounting, with tests per mechanic over several ticks.
3. **Runner integration:** the Runner as a client of the Simulator, the mod's command calls applied, events reaching the mod, and the parity test above. One end-to-end test with `gamemod/aoe4ai2`: queue a unit, step until it's done, and assert the mod's scratch output shows it.
4. **Docs:** extend the runner's codemap for `modtest.sim` and the data file, the assumed-behaviors table, and "Writing mod tests" in [testing.md](../../testing.md). Run the `doc-writer` agent as AGENTS.md says.

## Stage 2: construction, gathering, movement, age-up

Declared buildings, resources and age still work. This stage makes them reachable through play.

- **Movement:** straight-line movement at the data's speed toward a target position, with no pathfinding, collision or formations. Arriving ends the move. Squads stay together.
- **Construction:** placing a building checks the placement rules (map bounds, overlap with other footprints, and whatever civ rules the data or official SCAR expose; approximate and record the rest), deducts the cost and creates the building incomplete. Builders who reach it raise its progress at the data's build time, scaled by builder count (assumed). It starts at about 10% HP and rises as it's built (observed before the cheat in `game_0010`). Emit `GE_ConstructionStart`, `GE_ConstructionComplete` and `GE_ConstructionCancelled` (with its refund) in the order the recordings show.
- **Gathering:** villagers assigned to a resource node gather at a rate, carry up to a limit, walk to the nearest drop-off and deposit through accounting. Rates and carry limits come from the data if it has them; otherwise approximate and record them. Depleted nodes stay on the map (observed: [A killed animal stays as a 0 HP node](../../research/replay-files/recorder-issues.md#a-killed-animal-stays-as-a-0-hp-node)).
- **Age-up:** the generic path where completing an age landmark grants the next age on the following tick, with `GE_UpgradeComplete` for `feudal_age`, `castle_age` or `imperial_age` ([Age is only available from events](../../research/replay-files/recorder-issues.md#age-is-only-available-from-events)). Which landmark grants which age comes from the data, not the name (observed: names don't give it). Wing upgrades, dynasties and other civ paths are out of scope unless the data covers them directly; list them as assumed.
- Squads that complete production now move to the building's rally point if it has one.

Milestones: 1. data and movement; 2. construction; 3. gathering; 4. age-up; 5. a test that plays from a town center and villagers to a completed building and a trained unit; 6. docs as in stage 1.

## Stage 3: combat

- Attack commands only: no automatic target acquisition, no AI. An attacking squad moves into range, then deals damage at the weapon's rate, reduced by armor, as the data gives them. Projectiles hit at once (assumed).
- Death: HP reaches 0, the squad or entity is destroyed through the World, population is freed, and `GE_DamageReceived`, `GE_SquadKilled` and `GE_EntityKilled` fire in the order the recordings show. `GE_SquadKilled` doesn't imply an enemy: self-kills look the same (observed).
- Buildings take damage and can be destroyed the same way.
- Damage and death go through primitives from the start, so a fake, a mechanic and a test that deal damage or kill do it the same way. Whether damage to a site still under construction persists while it's built is unknown; list it as assumed. A site destroyed before completion is refunded only when its player deletes it (cancel), never when it's killed.

Milestones: 1. data; 2. attack and damage; 3. death and events; 4. a test where two players' units fight and one side dies; 5. docs as in stage 1.

## Done

Every milestone of the stage has its `S<n>.M<m> done:` commit, `uv run pytest` passes from `modtest-framework/` with its output shown in the transcript, `docs/plans/handoff/` is gone, and a PR against the base branch is open with the stage's decisions in its description.

## Out of scope

Pathfinding, collision, formations, fog changes and line of sight (PR #12's test-set visibility stays), automatic target acquisition and any AI, civ-unique mechanics the base data doesn't drive (Mongol packing, Jeanne's levels, Galata and Hippodrome spawners, Chinese officials and dynasties, Abbasid wings), relics, trade, naval, loading recorded games as a World, the Arena and any Agent, and anything that needs the game to verify.
