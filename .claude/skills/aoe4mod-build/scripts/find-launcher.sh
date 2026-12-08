#!/usr/bin/env sh
# Prints the path to the AoE4 Content Editor's EssenceLauncher.exe, searching every Steam library
# of a Linux Steam install (native or Flatpak). Exits 1 if it isn't found.
rel='steamapps/common/Age of Empires IV Content Editor/EssenceLauncher.exe'
found=$(
    for steam in "$HOME/.steam/steam" "$HOME/.local/share/Steam" "$HOME/.var/app/com.valvesoftware.Steam/.local/share/Steam"; do
        echo "$steam"
        vdf="$steam/steamapps/libraryfolders.vdf"
        [ -f "$vdf" ] && sed -n 's/^[[:space:]]*"path"[[:space:]]*"\(.*\)"/\1/p' "$vdf"
    done | while IFS= read -r lib; do
        [ -f "$lib/$rel" ] && echo "$lib/$rel"
    done | head -n 1
)
[ -n "$found" ] || { echo 'EssenceLauncher.exe not found in any Steam library' >&2; exit 1; }
echo "$found"
