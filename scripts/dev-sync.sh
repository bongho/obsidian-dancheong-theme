#!/usr/bin/env bash
# Copy the theme into a test vault so Obsidian hot-reloads it.
#   scripts/dev-sync.sh <vault>
# A symlinked theme folder loads but is NOT hot-reloaded (measured on
# Obsidian 1.9.14); a real folder reloads within ~250 ms of the write.
set -euo pipefail

vault="${1:?usage: dev-sync.sh <vault>}"
repo="$(cd "$(dirname "$0")/.." && pwd)"
dest="${vault%/}/.obsidian/themes/Dancheong"

if [ -L "$dest" ]; then
	echo "refusing: $dest is a symlink (no hot reload); remove it first" >&2
	exit 1
fi
mkdir -p "$dest"
cp "$repo/theme.css" "$repo/manifest.json" "$dest/"
echo "synced to $dest"
