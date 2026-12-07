#!/usr/bin/env bash
# Rebuild dist/dr-opinion-growth-studio.zip (the file you upload in Claude.ai > Customize > Skills).
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
SKILL="$ROOT/plugins/dr-opinion-growth-studio/skills/dr-opinion-growth-studio"
mkdir -p "$ROOT/dist"
rm -f "$ROOT/dist/dr-opinion-growth-studio.zip"
find "$SKILL" -name __pycache__ -prune -exec rm -rf {} +
(cd "$(dirname "$SKILL")" && zip -qr "$ROOT/dist/dr-opinion-growth-studio.zip" dr-opinion-growth-studio -x '*.DS_Store')
echo "Built dist/dr-opinion-growth-studio.zip"
