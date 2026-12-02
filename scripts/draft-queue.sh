#!/usr/bin/env bash
# Draft a full Fiverr gig package per idea in a queue file, headless, using the fv-* skills.
# Nothing is published and no messages are sent. Output goes to drafts/<date>/gig-NN/ for you to review.
#
# Usage:
#   scripts/draft-queue.sh [queue/ideas.txt]
#
# Requirements: Claude Code installed and logged in (or ANTHROPIC_API_KEY), python3, skills installed in
# ./.claude/skills or ~/.claude/skills, and voice.md in the repo root (or ~/.claude/fiverr-voice.md).
# Check `claude --help` if a flag has changed in your version.
#
# Queue line format:  service | target buyer | lowest price (optional) | main keyword (optional)
set -euo pipefail
cd "$(dirname "$0")/.."

QUEUE="${1:-queue/ideas.txt}"
OUT="drafts/$(date +%F)"
MAX_TURNS="${MAX_TURNS:-25}"
mkdir -p "$OUT"

# Use `claude` from PATH, else the binary bundled with the newest Claude Code VS Code extension.
CLAUDE_BIN="${CLAUDE_BIN:-$(command -v claude || ls -d "$HOME"/.vscode/extensions/anthropic.claude-code-*/resources/native-binary/claude 2>/dev/null | sort -V | tail -1)}"
[ -n "$CLAUDE_BIN" ] && [ -x "$CLAUDE_BIN" ] || { echo "claude CLI not found (set CLAUDE_BIN)"; exit 1; }
[ -f "$QUEUE" ] || { echo "queue file not found: $QUEUE"; exit 1; }
[ -f voice.md ] || [ -f "$HOME/.claude/fiverr-voice.md" ] || { echo "no voice profile: copy templates/voice.md to voice.md"; exit 1; }

trim() { awk -F'|' -v n="$2" '{gsub(/^ +| +$/,"",$n); print $n}' <<<"$1"; }

n=0
while IFS= read -r line || [ -n "$line" ]; do
  case "$line" in ""|\#*) continue ;; esac
  n=$((n + 1))
  id=$(printf '%02d' "$n")
  service=$(trim "$line" 1); buyer=$(trim "$line" 2); floor=$(trim "$line" 3); kw=$(trim "$line" 4)
  dir="${OUT}/gig-${id}"
  mkdir -p "$dir"
  echo "[$id] $service"
  "$CLAUDE_BIN" -p "Prepare a Fiverr gig package.
Service: ${service}
Target buyer: ${buyer}
Lowest acceptable price: ${floor:-not given; use my voice profile}
Main keyword: ${kw:-choose the best one and say why}

Read my voice profile first. Then:
1. Use the fv-gig skill. Write the gig in the text format that skills/fv-gig/gigcheck.py documents (TITLE:, KEYWORD:, TAGS:, a line with ---, then the description) and save it to ${dir}/gig.txt. Run gigcheck.py and fix every FIX line.
2. Use the fv-pricing skill to price Basic, Standard, and Premium from my profile's hourly target and hours. Save the packages, extras, buyer requirements, and FAQ to ${dir}/packages.md.
3. Use the fv-media skill. Save the thumbnail concepts, gallery sequence, and video script to ${dir}/media.md.
Do not publish anything or contact anyone. Do not invent clients, results, years of experience, credentials, or reviews; use [CONFIRM] placeholders for anything missing from my profile." \
    --allowedTools "Read" "Write" "Bash(python3:*)" \
    --max-turns "$MAX_TURNS" \
    > "${dir}/run.log" 2>&1 \
    || echo "  run failed for idea $id; see ${dir}/run.log"
done < "$QUEUE"

echo "Prepared $n gig package(s) in $OUT"
echo "Next: scripts/check-drafts.sh $OUT"
