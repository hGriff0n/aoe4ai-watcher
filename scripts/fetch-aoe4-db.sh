#!/bin/bash
# SessionStart hook: download the aoe4-mcp index from the "aoe4-db" release of $GH_REPO
# to the path .mcp.json points at. Skips when a real copy (>1 MB) is already there.
dst="$HOME/.aoe4-mcp/index.sanitized.sqlite3"
[ "$(stat -c%s "$dst" 2>/dev/null || echo 0)" -gt 1000000 ] && exit 0
mkdir -p "$(dirname "$dst")"
gh release download aoe4-db -p index.sanitized.sqlite3 -O "$dst.tmp" --clobber && mv -f "$dst.tmp" "$dst" \
  || echo "aoe4-mcp: index download failed (is GH_REPO set?); docs server degraded" >&2
