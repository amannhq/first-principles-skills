#!/usr/bin/env bash
# Install (or update) every skill into Claude Code's user skills folder, without evals/.
# Usage: scripts/install.sh [target-dir]   (default: ~/.claude/skills)
set -euo pipefail
PACK="$(cd "$(dirname "$0")/.." && pwd)"
TARGET="${1:-$HOME/.claude/skills}"
mkdir -p "$TARGET"
for dir in "$PACK"/skills/*/; do
  name="$(basename "$dir")"
  rsync -a --delete --exclude 'evals/' --exclude '.DS_Store' "$dir" "$TARGET/$name/"
  echo "installed $name -> $TARGET/$name"
done
