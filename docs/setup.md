Steps to take when setting up the repository after cloning; these only need to be run once.

### AoE4 MCP and Database

This project uses the [AoE4 MCP](https://github.com/heartmove/aoe4-mcp/blob/master/README.en.md) for AoE4-modding specific coding directions. The MCP answers some questions from an indexed database, kept as the `index.sanitized.sqlite3` asset of this repo's `aoe4-db` release. `scripts/fetch-aoe4-db.sh` (or `scripts/fetchaoedb.ps1` on Windows) downloads it to `~/.aoe4-mcp/`; the SessionStart hook in `.claude/settings.json` runs the shell script on every session start.

### Precommit Hooks

The repo uses [Prek](https://prek.j178.dev/quickstart/) to run and manage precommits. We deliberately use `.pre-commit-config.yaml` to hopefully make it also compatible with https://pre-commit.com/
