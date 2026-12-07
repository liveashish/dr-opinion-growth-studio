#!/usr/bin/env bash
# Smoke test: environment check, images (Odia + English), reel, calendar, approval pack.
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
S="$ROOT/plugins/dr-opinion-growth-studio/skills/dr-opinion-growth-studio/scripts"
cd "$ROOT/tests"; rm -rf out; mkdir -p out
python3 "$S/check_env.py"
python3 "$S/render_post.py" specs/posts.json --out out
python3 "$S/render_post.py" specs/reel.json --out out
python3 "$S/make_reel.py" --slides out/R1.png out/R2.png out/R3.png out/R4.png --out out/reel.mp4
python3 "$S/build_calendar.py" specs/calendar.json --out out/calendar.xlsx
python3 "$S/build_approval_pack.py" specs/pack.json --out out/approval-pack.pdf
echo "ALL OK: see tests/out/"
