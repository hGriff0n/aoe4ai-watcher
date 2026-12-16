# Tooling Cheatsheet

Quirks of this Windows machine and its tools that earlier agent sessions lost time rediscovering.

## Shells

- Use Bash (Git Bash) for git, `gh` and the buildscripts. Every hook and script here is bash, except `scripts/civ_audit.py` (Python, run through the Mod test runner's environment, [building.md](building.md#civ_auditpy)) and `scripts/fetchaoedb.ps1` (PowerShell, [below](#fetchaoedbps1)).
- In Bash, write paths as `/c/Users/...`. Backslash paths get mangled: `C:\Users\x` becomes `C:Usersx`.
- To list a directory, use `ls` or Glob. Read fails on directories.

## Paths for MCP servers and Node

MCP tools and Node resolve POSIX paths against `C:\`, so `/tmp/foo.png` becomes `C:\tmp\foo.png` and fails with ENOENT. Pass paths inside the worktree, or Windows paths. `cygpath -w` can print forward slashes (`C:/tmp/foo.png`), so swap them for backslashes: `p=$(cygpath -w /tmp/foo.png); p="${p//\//\\}"`.

## Git and GitHub

- Stage files explicitly with `git add <paths>` before committing. A file created with Write can end up intent-to-add only, and the commit then reports "no changes added to commit".
- Write PR bodies to a file and run `gh pr create --body-file <file> < /dev/null`. Piping a heredoc into `--body-file -` has hung until the tool timeout.
- Compare against `origin/main`, not `main`. The local `main` in a worktree can be far behind.

## Scripts

Buildscripts are bash, using `jq` for JSON. Match the style of the existing `scripts/*.sh`, and don't add Python or Node scripts there unless specifically instructed; `civ_audit.py` and `fetchaoedb.ps1` are the exceptions.

### `fetchaoedb.ps1`

A copy of aoe4world's `Extract-AOE4Patch.ps1` (from `aoe4world/data`), kept as PowerShell rather than ported. It unpacks the installed game's `Attrib.sga`, `LocaleEnglish.sga` and `UIArt.sga` into `%TEMP%\aoe4-fetchaoedb\<game version>\` (`attrib\` as JSON, `locale\`, race icons) and points the junction `%TEMP%\aoe4-fetchaoedb\latest` at it. Every default path is under `%TEMP%\aoe4-fetchaoedb\` (`$SourceRoot`), never the repo.

- Needs `dotnet` and [AOEMods.Essence](https://github.com/aoemods/AOEMods.Essence/releases), either extracted to `%TEMP%\aoe4-fetchaoedb\AOEMods.Essence\` or passed with `-AOEModsEssenceDir`. Temp cleanup can delete the default copy, so passing a stable folder is safer.
- Run from PowerShell: `.\scripts\fetchaoedb.ps1 -GamePath 'C:\Program Files (x86)\Steam\steamapps\common\Age of Empires IV'`. The version comes from `RelicCardinal.exe`.
- Its output is raw attrib data, not aoe4world's `all.json`.
