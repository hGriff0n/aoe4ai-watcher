#!/bin/bash
# Paste into the claude.ai/code environment's "Setup script" field (cached between sessions).
# Also run by .github/workflows/claude.yml, and by hand for local setup (docs/setup.md).
set -e
AOE4_MCP_REF=b897bce649d59f2ad7800b005eb70c162e39bc26  # heartmove/aoe4-mcp master, 2026-05-27
uv tool install --python 3.12 "aoe4-mcp @ git+https://github.com/heartmove/aoe4-mcp@$AOE4_MCP_REF"
# GitHub runners already have uv's bin dir (~/.local/bin) on PATH; the claude.ai/code VM may not.
command -v aoe4-mcp >/dev/null || ln -sf "$(uv tool dir --bin)/aoe4-mcp" /usr/local/bin/aoe4-mcp
