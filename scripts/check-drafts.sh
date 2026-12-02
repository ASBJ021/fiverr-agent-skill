#!/usr/bin/env bash
# Run the local Fiverr checks on every gig package in a drafts folder. No network, no Claude needed.
# Exits non-zero if any gig has a FIX line, a [CONFIRM] placeholder left, or a slop score over the threshold.
#
# Usage:
#   scripts/check-drafts.sh [drafts/2026-11-19]     (default: newest folder under drafts/)
#   SLOP_MAX=30 scripts/check-drafts.sh
set -uo pipefail
cd "$(dirname "$0")/.."

DIR="${1:-$(ls -d drafts/*/ 2>/dev/null | sort | tail -1)}"
SLOP_MAX="${SLOP_MAX:-30}"
[ -n "${DIR:-}" ] && [ -d "$DIR" ] || { echo "no drafts folder found"; exit 1; }

# First python3 on PATH that actually runs (skips broken installs, e.g. an Intel-only build on Apple Silicon).
PY="${PYTHON:-}"
if [ -z "$PY" ]; then
  for c in $(type -ap python3) /opt/homebrew/bin/python3 /usr/bin/python3; do
    "$c" -c '' 2>/dev/null && { PY="$c"; break; }
  done
fi
[ -n "$PY" ] || { echo "no working python3 found (set PYTHON)"; exit 1; }

status=0
for g in "$DIR"/gig-*/; do
  [ -d "$g" ] || continue
  echo "=== $g"
  if [ -f "$g/gig.txt" ]; then
    out=$("$PY" skills/fv-gig/gigcheck.py "$g/gig.txt")
    echo "$out" | grep -E "FIX|ok |note" || true
    echo "$out" | grep -q "FIX" && status=1
    desc=$(sed -n '/^---/,$p' "$g/gig.txt" | tail -n +2)
    slop=$(printf '%s' "$desc" | "$PY" skills/fv-human/detect.py - | head -1)
    echo "$slop"
    score=$(echo "$slop" | sed -E 's/slop score ([0-9]+).*/\1/')
    if [ "${score:-0}" -gt "$SLOP_MAX" ]; then echo "  slop score over $SLOP_MAX"; status=1; fi
  else
    echo "  missing gig.txt"; status=1
  fi
  if grep -rq "\[CONFIRM\]" "$g" 2>/dev/null; then
    echo "  [CONFIRM] placeholders remain: fill in real facts before publishing"
    grep -rn "\[CONFIRM\]" "$g" --include=*.txt --include=*.md | head -5
    status=1
  fi
done

[ $status -eq 0 ] && echo "All gigs passed." || echo "Some gigs need work."
exit $status
