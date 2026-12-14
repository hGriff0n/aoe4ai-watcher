
### Mod

The mod can be built from the command line by following [.claude/skills/aoe4mod-build/SKILL.md](../.claude/skills/aoe4mod-build/SKILL.md), which runs the Content Editor's `EssenceLauncher.exe` with `--build_mod <mod>.aoe4mod --auto_close_burn_window`. The skill's `scripts/` find the launcher in any Steam library: `find-launcher.ps1` on Windows (including Git Bash and WSL) and `find-launcher.sh` on Linux. The Linux build itself isn't supported yet, since the launcher would need to run through Proton or Wine. Alternatively, the essence launcher GUI can be started from Steam to load the requested mod.

#### `aoe4ai2`

Build `gamemod/aoe4ai2/aoe4ai2.aoe4mod`. The wincondition `import`s `recorder.scar`, which `import`s `commands.scar` and `civs/civ.scar` (which `import`s every [civ plugin](codemap/gamemod/aoe4ai2/civ_plugins.md)), and `agent_wait.scar`, so all of them are packaged with the mod and come from whichever checkout built it. Any script edit needs a rebuild.

#### `aoe4dump` setup (once per checkout)

1. Set `absoluteDir` in `gamemod/aoe4dump/assets/scar/utils/dynimport.scar` to this checkout's `gamemod/aoe4dump/assets/scar/`, with forward slashes and a trailing slash. It is hardcoded; with a wrong path every skirmish stops on a `fatal` import error.
2. Build `gamemod/aoe4dump/aoe4dump.aoe4mod`.

`dump.scar` is not packaged: the built wincondition loads it from the repo's absolute path through `DynImport` each time a skirmish starts. To pick up an edit, restart the skirmish; sometimes a full game restart is needed. Edits to the wincondition stub, `dynimport.scar`, the `.rdo` files or the locdb need a rebuild.

### Mod test runner

`cd modtest-framework && uv sync` builds it: uv downloads Python 3.12 if the pinned version (`.python-version`) is missing, creates `modtest-framework/.venv` and installs the package with lupa and pytest. `uv` is the only requirement; no game install is needed. The game's environment data (`src/modtest/data/environment.json.gz`) is committed and only needs rebuilding after a new dump ([env.md](codemap/modtest-framework/env.md#the-data-file)). Running the tests is in [testing.md](testing.md#mod-tests).

### `aoe4ai` package

`uv sync` at the repo root builds it, the same way as the Mod test runner; `uv` is the only requirement. Code layout is in [codemap/aoe4ai/](codemap/aoe4ai/readme.md), running the tests in [testing.md](testing.md#package-tests).

```powershell
uv run python -m aoe4ai --config <file>
```

runs the Watcher, taking arguments from a config file. It's also possible to provide arguments via flags, overriding the equivalent argument in the config if one is also provided. If a config file is provided, it's path is also provided to client agents via the `--config-file` flag. Agents can then read agent-specific args via the `aoe4ai.client.get_agent_config` function, which fills templates such as `{AGENT_ID}` (the agent's seat) in them ([interface.md](interface.md#arguments)).

The watcher launches an Agent per agent seat for each game started with the `aoe4ai2` mod, plus a null agent that plays no seat and logs the whole game ([interface.md](interface.md#launch)). Each Agent runs as `uv run --frozen --project <script's folder> <script>`, so a script in another uv project gets that project's venv (uv looks upward from the script's folder for its `pyproject.toml`), and a standalone script gets the dependencies in its inline metadata. `--frozen` never updates the agent project's `uv.lock`; uv still syncs its venv to the lock. It can start before or after the client: it replays the log of a client session already running ([watcher.md](codemap/aoe4ai/watcher.md#tailing)), so a game loading or running when it starts still gets its Agents.

Agent traces go to this checkout's `data/runs/` unless `--data-dir` names another `data/` folder, such as the agent repo's, so its runs land where its tools read them ([codemap/aoe4ai/](codemap/aoe4ai/readme.md#watcher-options)).

### Scripts

#### `civ_audit.py`

Run `uv run --project modtest-framework python -I scripts/civ_audit.py [runs dir ...]`; it uses the Mod test runner's environment for lupa. The runs dirs default to this checkout's `data/runs`, where the Watcher writes Agent traces; the Watcher's default is the main checkout's, and an agent repo's Watcher may write to its own `data/runs`, so pass every runs dir that has games: the civ pages' "Last covered in game" comes from them. It needs the aoe4 MCP index DB from `scripts/fetch-aoe4-db.sh` ([setup.md](setup.md)). What it reports is in [codemap/scripts/civ-audit.md](codemap/scripts/civ-audit.md).
