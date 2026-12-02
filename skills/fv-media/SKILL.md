---
name: fv-media
description: Plan a Fiverr gig's thumbnail, gallery images, portfolio samples, and gig video (script, shots, text overlays). Use whenever the user wants a better gig thumbnail, needs gallery or portfolio ideas, a gig intro video script, or has gigs with low click-through.
---

# fv-media

In the marketplace grid, the thumbnail is the first and often only thing a buyer sees. After the click, the gallery and video build trust. Plan them so they show the outcome, not the seller's logo.

## Before you plan

Read the seller voice profile (`voice.md` in the project root, else `~/.claude/fiverr-voice.md`). Get the gig (title, buyer, main keyword), 3-5 real work samples or what the seller can truthfully show, and any brand colours or style preferences. You describe the media; the seller builds it in their tool of choice. Do not generate or suggest images of real people, clients' confidential work, or other sellers' portfolios. Use only work the seller made and has permission to show.

## Workflow

1. **Thumbnail** (the grid image): one idea, readable small.
   - Show the **result** the buyer wants (a finished design, a working demo frame, a before/after), not a stock photo or a portrait alone.
   - 3-6 words of text at most, in a high-contrast, legible font; the text states the outcome or deliverable.
   - Consistent look across the seller's gigs (colours, layout) so the profile looks like a brand, different enough per gig to be recognized.
   - Give 3 concepts with a one-line rationale each; ask to A/B test two over a few weeks (`fv-audit`).
   - Keep key content away from the edges, since cropping varies by device.
2. **Gallery images** (the gig page): plan the sequence: (1) best result, (2) what is included, (3) process in three steps, (4) proof (stats, tools, logos you may legitimately show), (5) package comparison or sample. One idea per image, short labels.
3. **Portfolio samples:** if the seller has none, suggest 3 small self-initiated sample projects clearly labelled as samples (never passed off as client work), each demonstrating the gig's promise.
4. **Gig video:** Fiverr allows a short video on the gig; check the current length and format limits in their docs. Write a 45-60 second script:
   - 0-5s: show the result and say who it is for.
   - 5-35s: three things you deliver, each with a clip or screen shot.
   - 35-50s: how ordering works and turnaround.
   - 50-60s: one line inviting a message with a specific brief.
   Use captions (many buyers watch muted). Provide a shot list and on-screen text.
5. **Check:** read the plan as a buyer: does the thumbnail alone say what I get? Does each image add something new? Is anything exaggerated or unverifiable? Cut anything that is.

## Output format

```
THUMBNAIL CONCEPTS (3): idea | text overlay | colours | rationale
GALLERY SEQUENCE: image 1..N, purpose, content
PORTFOLIO SAMPLES TO MAKE
VIDEO SCRIPT: time | voiceover | visual | on-screen text
TEST PLAN: A vs B, metric, review date
```

## Rules

- Only show work the seller made and can legally show; no client confidential material, no stolen samples, no AI-generated or stock images presented as the seller's own work if the service promises original work.
- Do not display false badges, levels, awards, or review counts.
- No contact details or links in images or videos; Fiverr prohibits steering buyers off-platform.
