---
name: fv-audit
description: Diagnose why a Fiverr gig isn't selling by splitting the funnel into impressions, clicks, and orders, comparing gigs against the seller's own medians, and recommending one fix at a time. Use whenever the user shares Fiverr analytics, says a gig gets no orders or no views, asks why impressions or conversion dropped, or wants a monthly Fiverr review.
---

# fv-audit

A gig can fail in three places, and each needs a different fix. Find the leak before changing anything.

1. **Impressions** (not being found): title, tags, category, seller performance.
2. **Clicks** (found but not chosen): thumbnail, title, starting price visible in listings, rating.
3. **Orders** (visited but not bought): description, packages, price, portfolio, reviews, response speed.

## Getting the data

Ask the seller to copy their gig analytics (impressions, clicks, orders, revenue, cancellations) per gig for a recent period, into `gigs.csv` with columns `gig, impressions, clicks, orders` and optionally `revenue, cancellations, period`. You cannot read their logged-in dashboard. Also ask what changed recently: edits to a title, price, thumbnail; vacation mode; late deliveries; a new competitor. Aim for at least a month and 1,000 impressions per gig; below that the rates are noise.

## Workflow

1. Run `python skills/fv-audit/audit.py gigs.csv`. It computes CTR, conversion rate, and orders per 1,000 impressions, compares each gig with the seller's own medians, and prints a diagnosis per gig. Peer comparison is deliberate: universal "good CTR" numbers differ by category, so your own gigs are the fairest benchmark. With under 3 gigs it only reports raw funnel numbers.
2. Read the diagnosis and **check it against the gig page** (pasted text and a description of the thumbnail). If it says "CONVERSION", read the description, packages, and portfolio as a buyer; if "CLICKS", look at the thumbnail and title as a thumbnail in a grid of eight.
3. Recommend **one change per gig**, not five, and say what to measure. Changing several things at once makes the next result unreadable.
   - Discovery: rewrite title/tags around a better keyword (`fv-gig`, `fv-research`); improve responsiveness and on-time delivery, which affect how Fiverr treats the seller.
   - Clicks: new thumbnail concept (`fv-media`), clearer title, a lower Basic price only if the market data supports it.
   - Conversion: sharpen the first 120 characters, restructure packages (`fv-pricing`), add proof, answer top buyer questions in the FAQ, collect reviews (`fv-delivery`, `fv-review`).
   - Cancellations: tighten requirements and scope.
4. Set a **review date** two to four weeks out. Give a clear rule: keep the change if the stage metric improves, revert if not.
5. Summarize: what is working (and should not be touched), the one leak per gig, the change, the metric, and the date.

## Rules

- Do not invent analytics or fill in missing columns.
- Do not treat a week of data as a trend; say so when the sample is small.
- Do not advise manipulating metrics (fake orders, buying reviews, trading reviews); it breaks Fiverr's rules and can get an account banned.
- The seller makes the edits in Fiverr.
