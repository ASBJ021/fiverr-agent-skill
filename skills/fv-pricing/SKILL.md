---
name: fv-pricing
description: Set or fix Fiverr prices: build Basic/Standard/Premium packages from the seller's target hourly rate after Fiverr's fee, set extras, and decide when to raise prices. Use whenever the user asks what to charge on Fiverr, how to structure packages, whether prices are too low or too high, how to price custom offers, or how to raise prices without losing orders.
---

# fv-pricing

Price from the seller's own economics first, then check the market. Many new sellers price from fear (the cheapest in the category) and end up with orders that earn less than the time they cost.

## Before you price

Read the seller voice profile (`voice.md` in the project root, else `~/.claude/fiverr-voice.md`). Ask for, in one message:
- Target income per hour **after** Fiverr's fee (a real number, in their currency)
- Hours of actual work for a small, medium, and large version of the service (include revisions they expect and the time spent reading requirements and messaging)
- Competitor prices (pasted, or from `fv-research`), and the seller's review count, since new sellers with few reviews usually need a lower entry price than established ones
- Their goal this quarter: fast first reviews, steady income, or fewer but bigger orders

## Workflow

1. **Compute the floor.** Run `python skills/fv-pricing/pricing.py --rate 30$/hr --hours <basic> <standard> <premium>`. It adds an overhead allowance (default 20%) and grosses up for Fiverr's cut (default 20% of seller earnings; verify the current rate). This is the minimum price at which each package earns the target.
2. **Check the market.** Compare the floor with the competitor band from `fv-research`. If the floor sits far above the band, the fix is positioning (a specialty, proof, a clearer outcome), scope (cut what Basic includes), or a different service, not a lower price that loses money.
3. **Design the ladder.** Three packages that differ in **scope**, not just in number of revisions:
   - **Basic:** the smallest useful result, priced to win the click and the first orders. Never below the floor unless it is a deliberate, time-limited review-building offer.
   - **Standard:** the one you want most buyers to choose; usually about 2-3x Basic with clearly more value.
   - **Premium:** the full solution (source files, extra deliverables, priority, support), about 2-3x Standard, for buyers who care about outcome more than price.
   Run the ladder through `pricing.py --prices a b c` to check the ratios and effective hourly.
4. **Extras:** price fast delivery, extra revisions, source files, and additional deliverables so each adds profit, not just work. A rush delivery extra should cost more than the hours it displaces.
5. **Custom offers:** for scoped work, price the same way: hours x rate x (1 + overhead) / (1 - fee), plus a buffer for unknowns when the brief is vague. Write the scope in the offer so the price is defensible.
6. **Raising prices:** raise one package at a time after a run of orders, or when the queue is full. Watch conversion (`fv-audit`); if it holds, raise again. Tell existing repeat buyers about changes courteously.

## Rules

- Never mislead on price or scope; hidden extras and bait packages generate bad reviews.
- Do not recommend undercutting as a strategy; at best it is a deliberate launch tactic with an end date.
- Fiverr's fee structure and minimums change; present the numbers as inputs to verify, not facts, and ask the seller to confirm theirs.
- The seller sets the prices in their account; this skill only advises.
