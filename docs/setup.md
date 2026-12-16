Steps to take when setting up the repository after cloning; these only need to be run once.

### AoE4 MCP and Database

This project uses the [AoE4 MCP](https://github.com/heartmove/aoe4-mcp/blob/master/README.en.md) for providing AoE4-modding specific coding directions. `.mcp.json` registers it as `aoe4-modding-mcp`, launched with the `aoe4-mcp` command, so that command must be on `PATH`. The server reads `aoe4-mcp.toml` from the repo root, which points `db_path` at `~/.aoe4-mcp/index.sanitized.sqlite3` (`AOE4_MCP_DB_PATH` overrides it).

The DB is the `index.sanitized.sqlite3` asset of this repository's `aoe4-db` release. Claude's SessionStart hook runs `scripts/fetch-aoe4-db.sh`, which downloads it with `gh` when no copy is there yet; run the script by hand to fetch it outside Claude.

#### Local (Windows)

Run `bash scripts/cloud-setup.sh`. It installs the pinned MCP (`AOE4_MCP_REF`) as a uv tool, which puts `aoe4-mcp` in `~/.local/bin`; no clone is needed. Close Claude sessions first: a running server locks the install and uv fails with "Access is denied". Then start a Claude session and ask it to call the `aoe4-modding-mcp` `doctor` tool. Expect `db.ready: true` and `db.sanitized: true`.


### Precommit Hooks

The repo uses [Prek](https://prek.j178.dev/quickstart/) to run and manage precommits; run `prek install` once to hook it into `git commit`. The config is `.pre-commit-config.yaml` so that [pre-commit](https://pre-commit.com/) can also run it.

The formatter hooks (`trailing-whitespace`, `end-of-file-fixer`, `pretty-format-json`) set prek's `stage_fixed`: on `git commit` their fixes are staged into the commit instead of failing it. A manual `prek run` leaves the fixes unstaged. `stage_fixed` is prek-only, so under pre-commit those hooks still fail the commit when they fix something, and pre-commit may warn about the unknown key.

Three `pygrep` hooks fail a commit whose `.scar` files break the [SCAR style guide](styleguide/scar.md#naming)'s names: a `local function` not `_PascalCase`, a top-level `local` constant without its leading `_`, or a global function without a `<Namespace>_` prefix. The generated command script fixture (`tests/fixtures/`) and the copied `dynimport.scar` are skipped.

Files the AoE4 editor writes (`.aoe4mod`, `.burnproj`, `.locdb`, `.rdo`) are excluded from all hooks, because the editor owns their formatting.

CI (`.github/workflows/precommit.yml`) re-runs the hooks (except `no-commit-to-branch`) on every pull request and push to `main`, so commits made with `--no-verify` are still checked.
