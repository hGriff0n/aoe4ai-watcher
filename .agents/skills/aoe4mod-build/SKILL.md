---
name: aoe4mod-build
description: Use when you need to build or export an `.aoe4mod` package through the Age of Empires IV Content Editor.
---

# AoE4 Mod Build

Build exactly one AoE4 mod package by invoking the installed Content Editor launcher directly.

## Procedure

1. Resolve the requested `.aoe4mod` path against the current workspace. Also require the launcher at `F:\Program Files (x86)\Steam\steamapps\common\Age of Empires IV Content Editor\EssenceLauncher.exe`.
2. Resolve the launcher's location at `steamapps\common\Age of Empires IV Content Editor\EssenceLauncher.exe` directory. The steamapps directory is likely at `F:\Program Files (x86)\Steam`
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

   In WSL, use the launcher path below with the same absolute Windows mod-file argument:

   ```bash
   '/mnt/<launcher_path>' --build_mod '<absolute-Windows-path-to.aoe4mod>' --auto_close_burn_window
   ```

6. Execute the command from the `.aoe4mod` file's parent directory and wait for it to exit. Preserve and report the exit code and relevant output. A nonzero exit means the mod was not successfully built.

## Boundaries

This skill is limited to the `--build_mod` workflow. Do not invoke a Python wrapper, add generation flags, or add unrelated Content Editor arguments.

## Quick Reference

| Check | Required result |
|---|---|
| Mod target | Existing file named `<mod>.aoe4mod` |
| Launcher | Existing `EssenceLauncher.exe` at the documented path |
| Arguments | `--build_mod <mod> --auto_close_burn_window` |
| Completion | Process exited with code `0` |

## Common Mistakes

- Treating `.aoe4mod` as a directory instead of an XML descriptor file.
- Running more than one shell variant instead of selecting the active shell.
- Reintroducing the removed Python generation wrapper or YAML directory argument.
- Reporting success before the launcher process exits.
