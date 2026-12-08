# Repo split: execution

How [repo-split.md](repo-split.md) gets done, into [hGriff0n/aoe4ai-watcher](https://github.com/hGriff0n/aoe4ai-watcher) (private, empty today).

The new repo is written and verified first. `aoe4-ai` changes only in the last phase, after the new repo has played real games. Until then `aoe4-ai`'s `main` keeps working as it does today, and the split can be dropped at any point before Phase 5 without touching it.

The two repos share one interface: the mod's files (`tick.schema.json`, the ready file, `cmd_<seq>_<seat>.scar`), the agent script's command line, and the IPC messages. Nothing in Phases 1–4 changes any of them, so the new watcher launches today's `harness/aoe4_agent.py` unchanged, and today's agent plays against the mod built from the new repo. That pairing is the check each phase ends on.

## Rules for the whole split

- **Source commit.** Phase 1 starts from one `aoe4-ai` `main` commit, recorded in the new repo's first PR. From then until Phase 5 merges, the moving paths (the "Moves" table in [repo-split.md](repo-split.md#what-moves)) are frozen in `aoe4-ai`. A fix they need goes to the new repo; if it is urgent for `aoe4-ai` too, it lands in both and the new repo's PR says so.
- **One mod installed.** Both repos build the same mod (`aoe4ai2.aoe4mod`, same id), so the game runs whichever checkout built it last. Building from the new repo is part of the checks; rebuilding from `aoe4-ai` is the rollback.
- **Every phase is a PR in the new repo**, reviewed and merged before the next starts, with its verification results in the PR.
- **The interface doesn't change before Phase 5.** If a phase finds it has to (a new agent argument, a new IPC message, a schema change), that's added alongside the old form, not instead of it, and today's agent is run again to show it still works.

## Phase 1: extract with history

Goal: the moving code in the new repo, history kept, behaviour identical. Only renames and path fixes.

1. Fresh clone of `aoe4-ai` at the source commit (filter-repo rewrites the clone it runs in; never the working checkout).
2. `uvx git-filter-repo` with a `--paths-from-file` listing the "Moves" table, and `--path-rename` into the [new layout](repo-split.md#new-repo-layout):
    - `harness/harness/gameshim/{channel,file_channel,commands,command_scripts,trace}.py` → `src/aoe4ai/gameshim/`
    - `harness/harness/gameshim/{watcher,session,facts,datastore,ipc,ipc_server,ipc_client}.py` → `src/aoe4ai/watcher/`
    - `harness/harness.py` → `src/aoe4ai/__main__.py`
    - `harness/tests/gameshim/` (minus `test_snapshot.py`) → `tests/`
    - `docs/schemas/tick.schema.json` → `schemas/tick.schema.json`
    - `gamemod/`, `modtest-framework/`, `.agents/skills/aoe4mod-build/`, `scripts/fetch-aoe4-db.sh`, `scripts/fetchaoedb.ps1`, the moving docs: same paths
3. On top, as ordinary commits:
    - `pyproject.toml` for the `aoe4ai` package (`src/` layout), and `config.py` with only `DOCUMENTS_ROOT`, `RUNS_DIR`, `RING_SIZE`
    - Imports from `harness.gameshim.*` / `harness.config` to `aoe4ai.*`
    - Path fixes: `MOD_ROOT` and `REPO` in `modtest-framework/tests/test_{example_mod,agent_wait,command_scripts}.py`, `SCHEMA` and `DYNIMPORT_PREFIX`, the mod's absolute in-game import path, `tests/recorder.py`'s schema path, the shared `cmd_0_1.scar` fixture path, `dump.py`'s default input
    - Watcher: `--agent-script` and `--agent-python` replace `AGENT_SCRIPT`. Both are required for now; the new repo has no agent of its own until Phase 4
    - Repo scaffolding copied from `aoe4-ai` and trimmed to what's here: `AGENTS.md`, `docs/readme.md`, `docs/styleguide/`, `docs/glossary.md` (the watcher, mod and gameshim terms), `docs/tooling.md`, `docs/testing.md`, `docs/building.md` (the mod build), `.claude/settings.json` with the `aoe4-db` fetch hook, `.claude/agents/doc-writer.md`, `.mcp.json`, `aoe4-mcp.toml`
4. Upload the `aoe4-db` asset to a release of the new repo and point its fetch scripts there. `aoe4-ai`'s copies keep using `aoe4-ai`'s release until Phase 5.
5. Push to `main` of the new repo (it is empty, so this first push has no PR; the next phases do).

Verify:

- `git log --follow` on a moved file shows its `aoe4-ai` history.
- `uv run pytest` passes in the root project and in `modtest-framework/`, with the same test counts as `aoe4-ai` at the source commit for the moved tests.
- `grep -r "harness" src tests` finds nothing but prose.

## Phase 2: today's agent on the new watcher and mod

Goal: show the moved code still drives the game, before reshaping any of it.

1. Build the mod from the new repo's checkout with the Content Editor ([aoe4mod-build](../../.agents/skills/aoe4mod-build/SKILL.md)).
2. Run the new watcher with today's agent:
    ```powershell
    uv run python -m aoe4ai --agent-script <aoe4-ai>\harness\aoe4_agent.py --agent-python <aoe4-ai>\harness\.venv\Scripts\python.exe
    ```
3. Play two games with "Agent plays Player 1" on, as #29 did: one with the watcher started before the game, one started after it (mid-game prime and fast-forward).

Verify, for each game, in the run's `agent_1/` folder and the game folder:

- `agent.log` shows `Caught up fast_forwarded=<n>` then `Wrote ready file`; the mod logs "agents ready" (first game) or pauses and resumes once the ready file lands (second game).
- `gamestate.jsonl` has the lobby and every tick in order, no gaps.
- No `errors_*.json` in the game folder.
- The game ends with `game_over` `match_end` in `agent.log`, and the watcher logs the agent's exit.

This is gate A. It runs again at the end of Phases 3 and 4.

## Phase 3: reshape into the library

> **Done** (aoe4ai-watcher PRs #2–#3). The library shipped with Facts renamed SessionState; see [interface.md](../interface.md).

Goal: the [library](repo-split.md#aoe4ai-library) and [watcher](repo-split.md#watcher-launch-script) as the plan describes them, in the new repo only. The wire interface doesn't change.

1. `TickProvider`, `TickSnapshot`, `TickFileReader` with `on_new_tick` / `on_caught_up` (from `StateChannel`, `Record`, `FileStateChannel`).
2. `CommandSender` with `disable_command_send` and the `send_disabled` trace field; `CommandScriptWriter`.
3. `Gameshim`, `CombinationGameShim`, `FileBasedGameShim` with `ready()` and the `executed_script` → `confirm` wiring.
4. `WatcherIpcClient` (from `AgentClient`, `facts.py`'s parsing and the silence timer in `aoe4-ai`'s `agent.py`, rewritten here; `aoe4-ai`'s copy stays as is).
5. `GameBackend` and `RecorderModBackend` in the watcher.
6. `docs/interface.md`: the public interface, written for an agent in another repo. Internals go in `docs/codemap/`.
7. A contract test: the argv the watcher builds for an agent parses with the client's argument parser, with every SessionState key.

Verify: `uv run pytest` in both projects; unit tests for each new piece against the `tests/recorder.py` fake game folder, including `disable_command_send` (traced, no `cmd_*` file written) and `ready()` (ready file written once). Then gate A again: today's agent on the reshaped watcher.

## Phase 4: an agent on the library

Goal: prove the library in the game before `aoe4-ai` is rewritten on it.

1. `examples/example_agent.py`: the smallest agent script on `FileBasedGameShim` and `WatcherIpcClient`. It calls `ready()` on caught-up, logs each live tick, sends one `Move` of a villager at a given tick, and exits on `game_over`. It takes `--disable-command-send`. It stays in the repo as the reference agent script for `docs/interface.md`.
2. Play three games through `python -m aoe4ai --agent-script examples/example_agent.py`:
    - **Commands sent.** `commands.jsonl` has the batch with `"send_disabled": false`; the next tick's `executed_script` names it; the villager moves; no `cmd_*` left in the game folder.
    - **Commands disabled**, while a human plays the seat. `commands.jsonl` has the batch with `"send_disabled": true` and `"file": null`; no `cmd_*` file is ever written; the human's play is untouched.
    - **Watcher started mid-game.** Fast-forward and the ready file behave as in gate A.
3. Gate A once more with today's agent.
4. Tag `v0.1.0`. This is the version `aoe4-ai` pins in Phase 5.

## Phase 5: move `aoe4-ai` onto the new repo

Starts only when Phases 1–4 are merged and `v0.1.0` is tagged. One branch in `aoe4-ai`, one PR.

1. `git submodule add https://github.com/hGriff0n/aoe4ai-watcher submodules/aoe4ai-watcher` at `v0.1.0`; `harness/pyproject.toml` gets `[tool.uv.sources] aoe4ai = { path = "../submodules/aoe4ai-watcher", editable = true }`.
2. `harness/harness.py` becomes the launcher: `python -m aoe4ai` with `aoe4_agent.py` as the agent script and this repo's defaults.
3. `agent.py` and `aoe4_agent.py` move onto `FileBasedGameShim` and `WatcherIpcClient`; `Snapshot.fold` takes `TickSnapshot`.
4. Delete the moved paths, and the old `harness.gameshim` modules nothing imports any more.
5. Docs: `docs/setup.md` (`git submodule update --init`), the `AGENTS.md` and `docs/readme.md` routing to `submodules/aoe4ai-watcher/docs/interface.md`, debugging docs, codemap and glossary entries for what left.
6. Point the `aoe4-db` fetch at the new repo's release.

Verify: `uv run pytest` in `harness/`; build the mod from the submodule; play one game with the agent sending commands and one with `disable_command_send` while you play the seat, checked as in Phase 4.

After it merges: drop the aoe4-mcp server, its fetch hook and `aoe4-ai`'s `aoe4-db` release once nothing here uses them.

## Rollback

- Phases 1–4: `aoe4-ai` is untouched. Rebuild the mod from `aoe4-ai` and run `harness.py` as today.
- Phase 5: revert its PR; the submodule pointer goes with it.
