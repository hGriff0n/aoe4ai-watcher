---
name: aoe4mod-build
description: Use when you need to build or export an `.aoe4mod` package through the Age of Empires IV Content Editor.
---

# AoE4 Mod Build

Build exactly one AoE4 mod package by invoking the installed Content Editor launcher directly.

## Procedure

0. On native Linux (not WSL), warn the user that this skill has no Linux build command yet: `EssenceLauncher.exe` would need to run through Proton or Wine, and the skill must be updated with a command or script for that. Do not improvise one, and stop after step 3.
1. Resolve the requested `.aoe4mod` path against the current workspace.
2. Find the launcher with the script for the platform, from this skill's `scripts/` directory. It searches every Steam library and prints the `EssenceLauncher.exe` path:

   - Windows (PowerShell, Git Bash, or WSL): `powershell.exe -NoProfile -File scripts/find-launcher.ps1`
   - Linux: `sh scripts/find-launcher.sh`

   A nonzero exit means the Content Editor isn't installed through Steam; ask the user for the launcher path.
3. Show both resolved paths and stop if either is missing.
4. Construct the command for the active shell, substituting the resolved Windows path for the mod file.

   PowerShell:

   ```powershell
   & '<launcher_path>' --build_mod '<absolute-Windows-path-to.aoe4mod>' --auto_close_burn_window
   ```

   Git Bash or another MSYS shell:

   ```bash
   MSYS2_ARG_CONV_EXCL='*' '<launcher_path>' --build_mod '<absolute-Windows-path-to.aoe4mod>' --auto_close_burn_window
   ```

   In WSL, convert the launcher path with `wslpath -u '<launcher_path>'` and keep the absolute Windows mod-file argument:

   ```bash
   '<wsl_launcher_path>' --build_mod '<absolute-Windows-path-to.aoe4mod>' --auto_close_burn_window
   ```

5. Execute the command from the `.aoe4mod` file's parent directory and wait for it to exit. Preserve and report the exit code and relevant output. A nonzero exit means the mod was not successfully built.

## Boundaries

This skill is limited to the `--build_mod` workflow. Do not invoke a Python wrapper, add generation flags, or add unrelated Content Editor arguments.

## Quick Reference

| Check | Required result |
|---|---|
| Mod target | Existing file named `<mod>.aoe4mod` |
| Launcher | Existing `EssenceLauncher.exe` found in a Steam library |
| Arguments | `--build_mod <mod> --auto_close_burn_window` |
| Completion | Process exited with code `0` |

## Common Mistakes

- Treating `.aoe4mod` as a directory instead of an XML descriptor file.
- Running more than one shell variant instead of selecting the active shell.
- Reintroducing the removed Python generation wrapper or YAML directory argument.
- Reporting success before the launcher process exits.
