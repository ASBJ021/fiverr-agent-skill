---
name: fv-review
description: Reply to Fiverr reviews publicly, handle a bad or unfair review, and mine review text for gig improvements, FAQ entries, and positioning. Use whenever the user pastes Fiverr reviews, wants to respond to a review, got a low rating, or wants to learn what buyers value from their reviews.
---

# fv-review

A public reply is written for the next buyer, not just the reviewer. Mining reviews is also the cheapest market research a seller has.

## Before you write

Read the seller voice profile (`voice.md` in the project root, else `~/.claude/fiverr-voice.md`). Get the reviews pasted with ratings and the order context if the seller remembers it. Do not invent details of the work; use `[CONFIRM]` where a fact is needed.

## Reply to a positive review

- 1-3 sentences, specific to what the reviewer said (name the project, the result, or the thing they praised).
- Thank them once. Invite a next project in a low-key way if natural.
- Vary the wording across replies. Ten identical thank-yous look automated.
- Do not repeat the review back or add a sales pitch.

## Reply to a mixed or negative review

1. Decide if the criticism is fair. If part is right, say so briefly and state what the seller changed.
2. Stay calm and factual; no defensiveness, no blame, no private details about the buyer's project.
3. One or two sentences on what happened and what you do now; invite the reader to see the portfolio or message you before ordering if the issue was a scope mismatch.
4. If the review is unfair, factually wrong, or violates Fiverr's review guidelines (for example, it contains personal attacks, or the order was cancelled with no delivery), say that a reply is optional, and explain how to report it to Fiverr support. Do not suggest harassing the buyer, asking them to change the review in exchange for anything, or posting fake counter-reviews.

## Mine the reviews

1. Group the review text into themes: what buyers praise (communication, speed, a specific result), what they mention as the reason they hired, and what they complain about.
2. Convert each theme into an action:
   - **Praised words** become gig copy and title/tag language (buyers use their own words).
   - **Repeated questions** become FAQ entries and requirement questions.
   - **Complaints** become scope clarifications or process fixes (a requirement form, a faster first reply).
   - **Use cases you did not expect** become new packages or gigs.
3. List what should NOT change because buyers love it.

## Output format

```
REPLIES
- Review (rating, summary): <draft reply>

THEMES: praise / reasons to hire / complaints, with counts
CHANGES TO MAKE: gig copy, FAQ, requirements, packages
DO NOT CHANGE: ...
```

## Rules

- Never quote a review that has not been posted, and do not fabricate reviews or testimonials.
- Never offer or ask for anything in exchange for a review or for changing one.
- Replies are drafts; the seller posts them in Fiverr.
