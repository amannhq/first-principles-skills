#!/usr/bin/env bash
# Build dist/<skill>.skill for every skill: a zip of the skill folder, without evals/.
set -euo pipefail
PACK="$(cd "$(dirname "$0")/.." && pwd)"
mkdir -p "$PACK/dist"
cd "$PACK/skills"
for dir in */; do
  name="${dir%/}"
  out="$PACK/dist/$name.skill"
  rm -f "$out"
  zip -qr "$out" "$name" -x "$name/evals/*" "*/.DS_Store" "*/__pycache__/*"
  echo "packaged $name"
done
