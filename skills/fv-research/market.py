#!/usr/bin/env python3
"""Summarize a set of competitor Fiverr gigs: price band, review-weighted pricing, delivery
time, title keywords, and gaps. Local, no network.

Input CSV (header required; extra columns ignored). You paste or type what you can see on
public gig pages; do not scrape Fiverr.
  title, price, rating, reviews, delivery_days [, seller, level]

  price: the Basic (starting) price as a number. rating: 0-5. reviews: count.

Usage:
  python market.py gigs.csv [--json]

Reading the output:
  - price band: where most gigs sit; your Basic price should be a choice inside or near it.
  - review split: established gigs (many reviews) vs newcomers; newcomers usually price lower.
  - keywords/phrases: what the market puts in titles; the gaps are what nobody emphasizes.
Small samples (under 15 gigs) are flagged: treat them as hints.
"""
import csv
import json
import re
import statistics
import sys
from collections import Counter
from pathlib import Path

STOP = set("i will a an the and or for to of in on with your you my me by from at is are be this that it as into".split())


def num(x):
    try:
        return float(str(x).replace(",", "").replace("$", "").replace("€", "").strip())
    except ValueError:
        return None


def q(vals, p):
    v = sorted(vals)
    if not v:
        return None
    k = (len(v) - 1) * p
    f = int(k)
    c = min(f + 1, len(v) - 1)
    return round(v[f] + (v[c] - v[f]) * (k - f), 2)


def run(path):
    rows = list(csv.DictReader(open(path, newline="", encoding="utf-8-sig")))
    gigs = []
    for r in rows:
        gigs.append({"title": (r.get("title") or "").strip(), "price": num(r.get("price")),
                     "rating": num(r.get("rating")), "reviews": num(r.get("reviews")) or 0,
                     "delivery": num(r.get("delivery_days"))})
    prices = [g["price"] for g in gigs if g["price"] is not None]
    est = [g["price"] for g in gigs if g["price"] is not None and g["reviews"] >= 100]
    new = [g["price"] for g in gigs if g["price"] is not None and g["reviews"] < 20]
    deliv = [g["delivery"] for g in gigs if g["delivery"] is not None]
    words, bigrams = Counter(), Counter()
    with_num = 0
    for g in gigs:
        t = re.sub(r"^i will\s+", "", g["title"], flags=re.I).lower()
        w = [x for x in re.findall(r"[a-z0-9+#.-]+", t) if x not in STOP and len(x) > 1]
        words.update(set(w))
        bigrams.update(set(zip(w, w[1:])))
        if re.search(r"\d", g["title"]):
            with_num += 1
    n = len(gigs)
    out = {
        "gigs": n,
        "price": {"min": min(prices) if prices else None, "q1": q(prices, .25), "median": q(prices, .5),
                  "q3": q(prices, .75), "max": max(prices) if prices else None},
        "price_established_100plus_reviews_median": q(est, .5) if est else None,
        "price_newcomers_under_20_reviews_median": q(new, .5) if new else None,
        "median_delivery_days": q(deliv, .5) if deliv else None,
        "title_top_words": [(w, c) for w, c in words.most_common(12)],
        "title_top_phrases": [(" ".join(b), c) for b, c in bigrams.most_common(8) if c > 1],
        "titles_with_numbers_pct": round(100 * with_num / n) if n else 0,
        "warnings": [],
        "suggestions": [],
    }
    if n < 15:
        out["warnings"].append(f"only {n} gigs: treat these as hints, not a market study")
    if out["price"]["q1"] is not None:
        out["suggestions"].append(
            f"most Basic prices sit between {out['price']['q1']} and {out['price']['q3']} (median {out['price']['median']}); "
            "choose where inside or beside that band you will stand, and say why in the gig")
    if new and est and q(new, .5) < q(est, .5):
        out["suggestions"].append("newcomers price below established sellers: a launch price below the median is normal while you collect reviews; plan when to raise it")
    if deliv:
        out["suggestions"].append(f"median delivery is {q(deliv, .5)} days: a clearly faster option can be a differentiator if you can truly deliver it")
    if out["titles_with_numbers_pct"] < 25 and n:
        out["suggestions"].append("few titles contain numbers or specifics: a specific outcome or deliverable count in your title may stand out")
    common = [w for w, c in words.most_common(5)]
    if common:
        out["suggestions"].append("everyone's titles share: " + ", ".join(common) + ". Include the ones that match your service; differentiate with the specialty nobody lists")
    return out


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if not args:
        print(__doc__)
        sys.exit(1)
    r = run(args[0])
    if "--json" in sys.argv:
        print(json.dumps(r, indent=2))
        return
    p = r["price"]
    print(f"{r['gigs']} gigs | price min {p['min']} q1 {p['q1']} median {p['median']} q3 {p['q3']} max {p['max']}")
    print(f"established (100+ reviews) median: {r['price_established_100plus_reviews_median']} | newcomers (<20): {r['price_newcomers_under_20_reviews_median']}")
    print(f"median delivery: {r['median_delivery_days']} days | titles with numbers: {r['titles_with_numbers_pct']}%")
    print("title words:", ", ".join(f"{w}({c})" for w, c in r["title_top_words"]))
    if r["title_top_phrases"]:
        print("title phrases:", ", ".join(f"{w}({c})" for w, c in r["title_top_phrases"]))
    for w in r["warnings"]:
        print("  NOTE", w)
    for s in r["suggestions"]:
        print("  ->", s)


if __name__ == "__main__":
    main()
