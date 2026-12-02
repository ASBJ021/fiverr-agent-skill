---
name: fv-profile
description: Write or improve a Fiverr seller profile: display name, description, skills list, languages, portfolio and credentials plan, and a consistent positioning across profile and gigs. Use whenever the user wants to improve their Fiverr profile, "About" text, seller level progress, or asks why buyers visit their profile but don't order.
---

# fv-profile

Buyers open a profile to answer one question: can I trust this person with my project? The profile should show a specialty, proof, and an easy next step in the first few lines.

## Before you write

1. Read the seller voice profile (`voice.md` in the project root, else `~/.claude/fiverr-voice.md`).
2. Get the current profile text pasted (display name, description, skills, languages, education, certifications), the gig titles, and the review highlights. You cannot see their logged-in account; for a public profile, use a Fiverr connector or fetch only what is public, and state what you could not see.
3. Ask who they most want to win: the **one buyer** (for example, "startups needing a robotics demo", "small shops needing a logo") and the **keywords** they want to be found for.

## Workflow

1. **Five-second test:** from the pasted profile and gig titles alone, write what a buyer would conclude the seller does. Compare with the intended positioning; the gap is the main finding.
2. **Rewrite the description** (about 600 characters; verify the current limit):
   - Line 1: who you help and the result, with the main keyword.
   - Proof: one or two true specifics (years, projects, a measurable result, tools, a named kind of client; never a confidential client name).
   - How you work: turnaround and communication style in one line.
   - Next step: what to message you with before ordering.
   - First person, plain language, no greeting, no off-platform contact details.
   Give 2-3 versions with different emphases (for example, outcome-led and experience-led).
3. **Skills and details:** choose skills that match gig keywords and are true; add languages and relevant education or certifications the seller really has. Keep a consistent set of keywords across profile, gig titles, and tags.
4. **Display name and photo:** advise on a clear, real face or a consistent logo, and a display name that is easy to recall. Do not suggest fake identities, stock photos of other people, or misleading badges.
5. **Proof assets:** list what to add (portfolio items, certifications, a short intro video) in priority order, using `fv-media`.
6. **Lint.** Save the new text as `profile.txt` and run `python skills/fv-profile/profilecheck.py profile.txt --skills "<comma-separated skills>"`. Fix every FIX line; run through `fv-human`.

## Rules

- Do not invent experience, credentials, clients, or levels. Use `[CONFIRM]` where a fact is missing.
- No claims of Fiverr badges (Level, Top Rated, Pro) unless the seller has them.
- Keep contact and payment on Fiverr.
- The seller edits their profile in Fiverr; this skill only drafts it.
