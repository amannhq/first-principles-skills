#!/usr/bin/env bash
# Copy the shared fact guide into every skill's references/ folder.
# The pack carries no raw source pages: each skill holds its own rules and source material in SKILL.md.
set -euo pipefail
PACK="$(cd "$(dirname "$0")/.." && pwd)"
for dir in "$PACK"/skills/*/; do
  mkdir -p "$dir/references"
  cp "$PACK/shared/facts-in-software.md" "$dir/references/facts-in-software.md"
  rm -f "$dir/references/rules-raw.md" "$dir/references/source-text.md"
done
echo "synced facts-in-software.md into $(ls -d "$PACK"/skills/*/ | wc -l | tr -d ' ') skills"
