# Agent workflow

- Base work only on the issue's base branch (`origin/main` unless the issue says otherwise). Other branches and worktrees are other agents' unmerged, unreviewed work: don't cherry-pick, copy, or build on them. Read one only if the issue links it.
- Before changing code, find the docs for the area you're touching through `docs/readme.md` and read them, along with `docs/styleguide/general.md` for general style, `docs/styleguide/<lang>.md` language-specific style, and `docs/glossary.md` for names.
- Before stating how something works, check both the docs and the code. If they disagree, trust the code and note the mismatch in the PR. `docs/plans/` is not a source for how things work: plans go stale as work lands.
- Acceptance criteria that ask for verification are met by running what the issue ships, plus standard tools, and reporting the results in the PR. Don't add commands, flags, columns, hashes, or test modes that exist only for verification. If a criterion seems to need one, say so in the PR instead.
- Before opening the PR, run the `doc-writer` agent with the issue's doc requirements.
- Measurements and findings go in the PR, never in `docs/`.
- Before fighting a shell, path or git problem, check `docs/tooling.md`; it lists the quirks earlier sessions hit.
- The agent script contract (its command line, the IPC messages), the mod's files (`schemas/tick.schema.json`, the ready file, `cmd_<seq>_<seat>.scar`) are an interface other repos build on. A change to them is added alongside the old form, not instead of it.
- `docs/interface.md` is the entry point for agents in other repos, which read only it and what it links to. Keep it complete and its links narrow, as `.claude/agents/doc-writer.md` says.
- `main` takes merge commits only (the GitHub setting allows nothing else): aoe4-ai pins this repo's commits as a submodule, and a squash or rebase would leave a pinned SHA unreachable from `main`. Never rewrite `main`'s history.

## Work from an aoe4-ai orchestrator

Work may come from an aoe4-ai orchestrator, as a subagent running in `aoe4-ai/submodules/aoe4ai-watcher` on a branch named after the aoe4-ai branch. Then:

- Follow this repo's rules above.
- Commit and push to that branch.
- Reply with the last commit's SHA, or with `blocked: <repo>: <change needed>` plus the evidence.
- Never edit the parent repo.
