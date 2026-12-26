# Agent workflow

- Base work only on the issue's base branch (`origin/main` unless the issue says otherwise). Other branches and worktrees are other agents' unmerged, unreviewed work: don't cherry-pick, copy, or build on them. Read one only if the issue links it.
- Before changing code, find the docs for the area you're touching through `docs/readme.md` and read them, along with `docs/styleguide/general.md` for general style, `docs/styleguide/<lang>.md` language-specific style, and `docs/glossary.md` for names.
- Before stating how something works, check both the docs and the code. If they disagree, trust the code and note the mismatch in the PR. `docs/plans/` is not a source for how things work: plans go stale as work lands.
- Acceptance criteria that ask for verification are met by running what the issue ships, plus standard tools, and reporting the results in the PR. Don't add commands, flags, columns, hashes, or test modes that exist only for verification. If a criterion seems to need one, say so in the PR instead.
- Every change under `docs/` is written by the `doc-writer` agent: delegate what to record instead of editing `docs/` yourself. A non-trivial code change has docs to update; delegate them before opening the PR.
- Every loose end you leave behind goes to `doc-writer` too: an idea, an open question, a guess you had to make, a follow-up you won't do now. It finds each one's home through the `readme.md` indexes. When none fits, it asks where the item goes: put the question to the user and delegate again with the answer.
- Measurements and findings go in the PR. In `docs/` only a research note keeps them.
- Before fighting a shell, path or git problem, check `docs/tooling.md`; it lists the quirks earlier sessions hit.
- The agent script contract (its command line, the IPC messages), the mod's files (`schemas/tick.schema.json`, the ready file, `cmd_<seq>_<seat>.scar`) are an interface other repos build on. A change to them is added alongside the old form, not instead of it. The library API, the config file and the trace files that `docs/interface.md` describes are part of the same interface, but may change without keeping the old form when the aoe4-ai change that adapts to it lands with it; the PR lists each break.
- `docs/interface.md` is the entry point for agents in other repos, which read only it and what it links to. Keep it complete and its links narrow, as `docs/styleguide/docs/interface.md` says.
- `main` takes merge commits only (the GitHub setting allows nothing else): Never rewrite `main`'s history.

## Work from an aoe4-ai orchestrator

Work may come from an aoe4-ai orchestrator, as a subagent running in `aoe4-ai/submodules/aoe4ai-watcher` on a branch named after the aoe4-ai branch. Then:

- Follow this repo's rules above.
- Commit and push to that branch.
- Reply with the last commit's SHA, or with `blocked: <repo>: <change needed>` plus the evidence.
- Add each question `doc-writer` asked about where an item goes to the reply, as `docs: <item>: <question>`, so the main session can answer it.
- Never edit the parent repo.
