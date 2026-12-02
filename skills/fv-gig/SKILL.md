---
name: fv-gig
description: Write or rewrite a Fiverr gig: search-friendly title, five tags, description, three packages, FAQ, and buyer requirements, then lint it against Fiverr's conventions. Use whenever the user wants to create, improve, rename, or fix a Fiverr gig, get more impressions or orders, or asks what to put in a gig title or description.
---

# fv-gig

A gig has two jobs: get found (title, tags, first lines) and get ordered (clear deliverables, believable proof, sensible packages). Write for a buyer who is comparing six tabs and has half a minute.

## Before you write

1. Read the seller voice profile (`voice.md` in the project root, else `~/.claude/fiverr-voice.md`). Real experience, past results, and tools used come from there. Do not invent clients, results, years of experience, or reviews.
2. Pin down five things; ask one short message for whatever is missing:
   - **Service** in one line, and the **buyer** (who orders this, what they are trying to achieve)
   - **Main keyword**: the phrase a buyer would type into Fiverr search
   - **Proof**: past work, results, tools, credentials the seller can truthfully mention
   - **Capacity**: realistic delivery times and how many orders per week
   - **Limits**: what is out of scope (the cheapest way to avoid bad orders)
3. If a Fiverr connector or pasted competitor gigs are available, run `fv-research` first so the title, price, and gap are based on what already ranks.

## Workflow

1. **Title:** starts with "I will", up to 80 characters, with the main keyword near the front and the outcome or specialty after it. Write 5 options. Prefer the buyer's words over the seller's jargon.
2. **Tags:** five, different search phrases (not five variations of the same), each up to 20 characters. Include the main keyword.
3. **Description** (up to 1,200 characters, so be economical):
   - First ~120 characters: who it is for and the result, with the main keyword. This shows in listings and is what the buyer reads before deciding to open.
   - **What you get:** a short bullet list of deliverables.
   - **How it works:** 3 short steps and the typical turnaround.
   - **Why me:** one or two true proof points with numbers.
   - **Before you order:** what to message you with (specific questions), and what is out of scope.
   - Revisions stated plainly.
   - No greeting, no "I am a professional...", no off-platform contact details, no guarantees you cannot control (rankings, sales, followers).
4. **Packages:** three (Basic, Standard, Premium) built with `fv-pricing`: the same service at increasing scope, each with a clear name, a one-line description, and a delivery time. The middle one should be the one you want most buyers to pick. Suggest 2-3 useful extras (fast delivery, extra revision, source files) priced from `fv-pricing`.
5. **Buyer requirements:** 3-5 questions that give you what you need to start (links, files, goals, references), so you do not lose days to back-and-forth.
6. **FAQ:** 4-6 questions buyers actually ask (what do you need from me, what is not included, can you do X, how do revisions work, what file formats).
7. **Lint.** Save as `gig.txt` in the format `gigcheck.py` documents and include a `KEYWORD:` line, then run `python skills/fv-gig/gigcheck.py gig.txt`. Fix every FIX line. Run the text through `fv-human`.
8. **Gallery plan:** hand off to `fv-media` for thumbnail, images, and the gig video.

## Output format

```
GIG TITLE OPTIONS (5), pick + why
TAGS
DESCRIPTION (with character count)
PACKAGES (name | what is included | delivery | price from fv-pricing)
EXTRAS
REQUIREMENTS
FAQ
LINT RESULT
```

## Rules

- Everything stated about the seller must come from the seller. Use `[CONFIRM]` placeholders instead of guessing.
- Keep to Fiverr's rules: all communication and payment stay on the platform; no contact details, links to your own payment, or promises to deal outside Fiverr.
- Limits (title, description, tags, packages) change; `rules.json` holds the values the linter uses, so update it when Fiverr does.
- Write the gig; the seller publishes it.
