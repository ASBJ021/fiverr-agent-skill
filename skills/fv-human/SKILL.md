---
name: fv-human
description: Humanize Fiverr copy (gig descriptions, profile text, buyer messages, delivery notes) so it sounds like one real seller and not like generic freelancer boilerplate or AI. Strips stock phrases and invisible characters, scores the text on five checks, and rewrites flagged lines. Use on any draft before it ships, or when copy sounds templated, salesy, or robotic.
---

# fv-human

Buyers read dozens of gigs a session and have learned to skip "Dear Sir, I am a passionate professional". Specific, plain, human copy stands out. Two stages: a mechanical pass (scripts) and a voice pass (you).

## Workflow

1. Read the seller voice profile (`voice.md` in the project root, else `~/.claude/fiverr-voice.md`). Without it, ask for two real messages or a paragraph the seller wrote, so there is a voice to aim at.
2. **Mechanical pass.** Save the draft and run:
   - `python skills/fv-human/humanize.py draft.txt > clean.txt` strips invisible characters, straightens curly quotes, turns em dashes into commas, and removes or replaces stock phrases, including Fiverr ones ("dear sir", "100% satisfaction", "look no further", "quality work at affordable price"). The report on stderr lists changes.
   - `python skills/fv-human/detect.py clean.txt` returns a 0-100 slop score from five local heuristics: stock phrases, dash/label density, flat sentence rhythm, triplet and "not X but Y" frames, and repeated openers.
3. **Voice pass.** For every flagged line, rewrite rather than swap words:
   - Replace claims ("high quality", "professional") with evidence (a number, a tool, a result, a turnaround).
   - Use the seller's real way of saying things; contractions are fine. Break three-item lists and "not just X but Y" frames.
   - In buyer messages, answer the actual question in the first sentence; cut warm-up.
   - Keep placeholders like `[CONFIRM]` as they are.
4. Re-run `detect.py` and aim under 20. Stop when it sounds right, not only when the score drops.
5. Report: score before and after, a one-line summary of the changes, and the final text. Never change facts, prices, numbers, or promises. If a line only works because it is vague, ask the seller for the real detail.

## Notes

- `detect.py` and `humanize.py` are local heuristics, not calls to a detector service, and a low score does not prove a person wrote the text.
- `--keep-dashes` leaves em dashes alone for sellers who use them deliberately.
- Add the seller's own pet peeves to `slop.json`.
- Keep gig text within Fiverr's limits after rewriting: re-run `fv-gig/gigcheck.py`.
