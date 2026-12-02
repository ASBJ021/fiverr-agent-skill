---
name: fv-delivery
description: Handle a Fiverr order from start to finish: kickoff message, requirements follow-up, delivery message, revision handling, scope-creep replies, late-delivery messages, and an honest request for a review. Use whenever the user has a live Fiverr order, wants to write a delivery note, respond to a revision request or an unhappy buyer, or ask a buyer for a review.
---

# fv-delivery

Reviews and repeat orders are built in the order, not in the gig description. The aim is clear scope, early communication, and a delivery that makes the buyer's next step obvious.

## Before you write

Read the seller voice profile (`voice.md` in the project root, else `~/.claude/fiverr-voice.md`). Get the order's gig, package, requirements the buyer submitted, deadline, and any messages so far. Do not invent what has been delivered or promised.

## Messages you may need

1. **Kickoff** (within a few hours of the order): thank them once, confirm what you understood, list anything still missing, state when you will deliver or share a first draft. Keep it to a short paragraph and a short list.
2. **Missing requirements:** one message listing exactly what is needed, why, and the date by which the delivery slips if it is not provided. Be friendly and specific; do not wait silently.
3. **Progress update** (for longer orders): what is done, what is next, any decision the buyer should make now.
4. **Delivery message:** one line on what is delivered and how to open it; what the file(s) contain; how it meets the brief (point back to their goal); how to request a revision, and what a revision covers; a clear, honest invitation to leave a review if they are happy.
5. **Revision request:** acknowledge the exact feedback, state what will change and by when. If the request is within scope, do it quickly and cheerfully. If it is outside scope, say so kindly and offer an extra or a new order with a price. Do not hide scope creep by absorbing it repeatedly, and do not refuse revisions that were promised.
6. **Late delivery:** tell the buyer before the deadline, with a new date and a reason in one sentence. Offer the extension through Fiverr's tools so the order stays compliant.
7. **Unhappy buyer:** acknowledge, ask what outcome they need, fix what is fixable, and if it cannot be fixed offer a partial refund or cancellation through Fiverr rather than arguing. Keep every message calm, specific, and written as if Fiverr support will read it.
8. **Review request:** ask once, honestly, after a delivery the buyer is clearly happy with. For example, mention that reviews help a small business. Never offer anything in exchange for a review, never ask for a five-star rating specifically, and never pressure or review-trade; this violates Fiverr's rules and can lead to removal.
9. **Repeat orders:** after a good delivery, mention one relevant next step (a larger package, a maintenance retainer) without pushing.

## Workflow

1. Identify which message is needed and read the order context.
2. Draft the message in the seller's voice (under about 120 words unless it is the delivery note).
3. Add `[CONFIRM]` placeholders for dates, files, or prices you do not know.
4. Run through `fv-human` if it reads like a template.

## Rules

- Keep all communication and payments on Fiverr.
- Under-promise on timing; deliver early when you can.
- Do not blame the buyer, even when it is their fault; be factual.
- Draft for the seller to send; do not send anything yourself.
