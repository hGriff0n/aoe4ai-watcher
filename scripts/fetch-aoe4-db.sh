#!/bin/bash
# SessionStart hook: download the aoe4-mcp index from the "aoe4-db" release of this repo
# to the path aoe4-mcp.toml points at. Skips when a real copy (>1 MB) is already there.
# REST only (gh api): the claude.ai/code GitHub proxy rejects GraphQL, which some gh subcommands use.
# On failure, stdout lands in Claude's context so it can tell the user why the server has no DB.
dst="$HOME/.aoe4-mcp/index.sanitized.sqlite3"
[ "$(stat -c%s "$dst" 2>/dev/null || echo 0)" -gt 1000000 ] && exit 0
mkdir -p "$(dirname "$dst")"
err=$( {
  id=$(gh api 'repos/{owner}/{repo}/releases/tags/aoe4-db' \
    --jq '.assets[] | select(.name=="index.sanitized.sqlite3") | .id') && [ -n "$id" ] \
    && gh api -H "Accept: application/octet-stream" "repos/{owner}/{repo}/releases/assets/$id" > "$dst.tmp" \
    && [ "$(stat -c%s "$dst.tmp")" -gt 1000000 ]
} 2>&1 ) && { mv -f "$dst.tmp" "$dst"; exit 0; }
rm -f "$dst.tmp"
echo "WARNING: aoe4-modding-mcp has no index DB, so its search tools will return missing_db."
echo "Downloading release asset aoe4-db/index.sanitized.sqlite3 from ${GH_REPO:-the origin repo} to $dst failed."
echo "gh output: ${err:-<none; asset missing or download too small>}"
echo "Tell the user this (potentially caused by GH_REPO not set or gh auth failing, but likely due to aoe4ai-watcher, which holds the db asset release, being a private repo) before relying on aoe4-modding-mcp."
