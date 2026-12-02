---
name: fv-inbox
description: Reply to Fiverr buyer messages and inquiries: qualify the brief, ask the right scoping questions, write custom offers, decline bad-fit or off-platform requests politely, and follow up. Use whenever the user pastes a buyer message, asks how to answer a Fiverr inquiry, wants a custom offer drafted, or needs saved replies for common questions.
---

# fv-inbox

Fast, specific, on-platform replies win orders. A good first reply shows you read the brief, narrows the scope, and makes the next step easy.

## Before you write

Read the seller voice profile (`voice.md` in the project root, else `~/.claude/fiverr-voice.md`). Get the buyer's message pasted in full, the relevant gig and package, and the seller's capacity (can they start now? by when?). Do not guess at the seller's availability, prices, or past work; use `[CONFIRM]` placeholders.

## Workflow

1. **Read the message** and classify it: *pre-sale question*, *vague brief*, *clear brief*, *request outside the gig's scope*, *price negotiation*, *off-platform request* (asks for email, WhatsApp, payment outside Fiverr), *suspicious* (unrealistic scope, phishing, requests for free samples, asks to download a file or link from a stranger), or *existing order message*.
2. **Draft the reply** (under about 120 words, first name if known, no greeting boilerplate):
   - Show you understood it: restate the goal in one sentence using their words.
   - Answer the question they asked, directly.
   - Ask 2-3 specific scoping questions that determine price and timeline (deliverables, references, deadline, files or access you need, what "done" looks like). Not a ten-question form.
   - State the next step: the package that fits, or "I'll send a custom offer once I know X".
3. **Custom offer text:** scope in bullets (what is included and what is not), price, delivery time, revisions, and what you need from the buyer to start. Price from `fv-pricing`; if the brief is vague, build in a buffer or split into a paid discovery step. Include an end date for the offer if useful and say how scope changes are handled.
4. **Handle the hard cases:**
   - *Off-platform request:* decline politely and keep everything on Fiverr. Fiverr prohibits taking communication or payment off-platform, and buyers who ask are a risk to the seller's account. Template: "I keep everything on Fiverr so we're both covered. Happy to answer here."
   - *Free sample or "test task":* offer a small paid Basic package or point to portfolio pieces instead of working free.
   - *Price negotiation:* hold the value, offer a smaller scope at a lower price, never just discount the same scope.
   - *Out of scope or not a fit:* say so kindly, and suggest what you can do or a different type of seller. A fast honest "no" protects ratings.
   - *Suspicious:* do not click links or open unknown files; do not share personal information; report to Fiverr's support.
5. **Follow-ups:** if no reply, one short nudge after 24-48 hours that adds something (a clarifying idea or an offer expiry), then stop.
6. **Saved replies:** if the seller sends the same answers often, write 5-8 saved replies (pricing, timeline, revisions, what I need, files delivered, not available, how to order) in their voice, with placeholders.

## Rules

- Never promise what the seller cannot deliver, and never invent samples, past clients, or credentials.
- Keep all contact and payment on Fiverr.
- Respond promptly in real life: response rate and time matter to the seller's standing.
- Do not auto-send messages; draft them for the seller to send.
- Run replies through `fv-human` if they sound templated.
