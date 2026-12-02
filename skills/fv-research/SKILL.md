---
name: fv-research
description: Research a Fiverr niche before building or repricing a gig: competitor price band, delivery times, title keywords, review patterns, and the gap you can own. Use whenever the user asks which services to sell on Fiverr, whether a niche is saturated, how competitors price, what keywords to target, or wants a competitor analysis of specific sellers.
---

# fv-research

Decide what to sell and how to stand out from evidence, not guesses. The output feeds `fv-gig`, `fv-pricing`, and `fv-profile`.

## Getting the data

- If a Fiverr connector is available in this session (for example, tools that find freelancers, read public seller profiles, gigs, and reviews), use it first, and say what it returned.
- Otherwise ask the user to paste what they can see on public gig pages (title, starting price, rating, review count, delivery days) into a CSV, 15-30 gigs from the first pages of search for the target keyword. You cannot see the logged-in Fiverr search, and nothing here should scrape Fiverr; the user copies what is public.
- For deeper reading, ask for pasted 3-5 star and 1-2 star review text from two or three top gigs, and the seller's gig description.

## Workflow

1. **Frame the question:** a service idea, a keyword, or an existing gig that is not selling. Ask for the seller's real skills so the research does not drift toward things they cannot deliver.
2. **Market summary:** save the rows to `gigs.csv` (`title, price, rating, reviews, delivery_days, seller, level`) and run `python skills/fv-research/market.py gigs.csv`. It reports the price band, newcomer vs established price medians, median delivery, the title words and phrases the market uses, and gaps.
3. **Read what buyers say.** From the pasted reviews, pull out what buyers praise (communication, speed, a specific outcome) and what they complain about (late delivery, ignored briefs, generic work). Complaints are the opening: promise the thing competitors fail at, only if the seller can deliver it.
4. **Find the gap.** State 2-3 positioning options, each with the evidence behind it: a specialty nobody lists, a clearer deliverable, a faster or slower-but-deeper option, a niche audience. Rate each by fit with the seller's skills, demand evidence, and competition level.
5. **Recommend:** the best option, the main keyword and four supporting search phrases, a Basic price direction (from `fv-pricing`), and a short list of competitor gigs worth studying (not copying) with why.
6. **Be honest about uncertainty:** you do not have Fiverr's search volumes or conversion data. Say what the data shows and what it cannot show, and suggest a cheap test (launch one gig, watch impressions and clicks in `fv-audit`).

## Rules

- Do not copy competitors' gig text, images, or portfolios. Learn the structure; write original work.
- Do not claim search volume, demand, or earnings figures you do not have.
- Never recommend a niche that requires skills the seller does not have or services that break Fiverr's rules.
- Keep the research notes: a `research.md` the seller can re-read before every gig update.
