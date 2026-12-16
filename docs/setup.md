Steps to take when setting up the repository after cloning; these only need to be run once.

### AoE4 MCP and Database

This project uses the [AoE4 MCP](https://github.com/heartmove/aoe4-mcp/blob/master/README.en.md) for AoE4-modding specific coding directions. The MCP answers some questions from an indexed database, kept as the `index.sanitized.sqlite3` asset of this repo's `aoe4-db` release. `scripts/fetch-aoe4-db.sh` (or `scripts/fetchaoedb.ps1` on Windows) downloads it to `~/.aoe4-mcp/`; the SessionStart hook in `.claude/settings.json` runs the shell script on every session start.

Install the pinned MCP with `uv tool install "aoe4-mcp @ git+https://github.com/heartmove/aoe4-mcp@b897bce649d59f2ad7800b005eb70c162e39bc26"`. `aoe4-mcp.toml` at the repo root points `db_path` at `~/.aoe4-mcp/index.sanitized.sqlite3`, where the hook puts the DB; to use an existing copy instead, set `AOE4_MCP_DB_PATH` to it.

### Precommit Hooks

The repo uses [Prek](https://prek.j178.dev/quickstart/) to run and manage precommits; run `prek install` once to hook it into `git commit`. The config is `.pre-commit-config.yaml` so that [pre-commit](https://pre-commit.com/) can also run it.

The formatter hooks (`trailing-whitespace`, `end-of-file-fixer`, `pretty-format-json`) set prek's `stage_fixed`: on `git commit` their fixes are staged into the commit instead of failing it. A manual `prek run` leaves the fixes unstaged. `stage_fixed` is prek-only, so under pre-commit those hooks still fail the commit when they fix something, and pre-commit may warn about the unknown key.

Three `pygrep` hooks fail a commit whose `.scar` files break the [SCAR style guide](styleguide/scar.md#naming)'s names: a `local function` not `_PascalCase`, a top-level `local` constant without its leading `_`, or a global function without a `<Namespace>_` prefix. The generated command script fixture (`tests/fixtures/`) and the copied `dynimport.scar` are skipped.

Files the AoE4 editor writes (`.aoe4mod`, `.burnproj`, `.locdb`, `.rdo`) are excluded from all hooks, because the editor owns their formatting.

CI (`.github/workflows/precommit.yml`) re-runs the hooks (except `no-commit-to-branch`) on every pull request and push to `main`, so commits made with `--no-verify` are still checked.
