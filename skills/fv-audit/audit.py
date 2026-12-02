#!/usr/bin/env python3
"""Diagnose where each Fiverr gig loses buyers: impressions, clicks, or orders. Local, no network.

Input CSV (header required; extra columns ignored). Copy from Fiverr's gig analytics:
  gig, impressions, clicks, orders [, revenue, period, cancellations, reviews]

  Use one row per gig per period. Several periods for the same gig are summed per gig.

Usage:
  python audit.py gigs.csv [--json]

For each gig:
  CTR  = clicks / impressions      (does the thumbnail + title earn the click?)
  CVR  = orders / clicks           (does the page convince the buyer to order?)
  OPI  = orders per 1,000 impressions  (overall funnel)
Compared with YOUR other gigs' medians (and flagged only when there is a clear gap), because
universal benchmarks vary by category. Diagnosis points to the next skill to use.
With fewer than 3 gigs or under ~1,000 impressions per gig, results are noisy and flagged.
"""
import csv
import json
import statistics
import sys
from collections import defaultdict


def num(x):
    try:
        return float(str(x).replace(",", "").replace("$", "").replace("%", "").strip())
    except ValueError:
        return 0.0


def run(path):
    rows = list(csv.DictReader(open(path, newline="", encoding="utf-8-sig")))
    agg = defaultdict(lambda: {"impressions": 0, "clicks": 0, "orders": 0, "revenue": 0.0, "cancellations": 0})
    for r in rows:
        g = (r.get("gig") or "gig").strip()
        a = agg[g]
        a["impressions"] += num(r.get("impressions"))
        a["clicks"] += num(r.get("clicks"))
        a["orders"] += num(r.get("orders"))
        a["revenue"] += num(r.get("revenue"))
        a["cancellations"] += num(r.get("cancellations"))
    out = []
    for g, a in agg.items():
        imp, cl, od = a["impressions"], a["clicks"], a["orders"]
        out.append({"gig": g, "impressions": int(imp), "clicks": int(cl), "orders": int(od),
                    "revenue": round(a["revenue"], 2),
                    "ctr": round(100 * cl / imp, 2) if imp else None,
                    "cvr": round(100 * od / cl, 2) if cl else None,
                    "orders_per_1k_impressions": round(1000 * od / imp, 2) if imp else None,
                    "cancel_rate": round(100 * a["cancellations"] / od, 1) if od else None})
    med = lambda k: statistics.median([o[k] for o in out if o[k] is not None]) if any(o[k] is not None for o in out) else None
    m_imp, m_ctr, m_cvr = med("impressions"), med("ctr"), med("cvr")
    warn = []
    if len(out) < 3:
        warn.append("fewer than 3 gigs: no meaningful peer medians; read the numbers as raw funnel facts")
    for o in out:
        d = []
        if o["impressions"] < 1000:
            warn.append(f"{o['gig']}: under 1,000 impressions; rates are noisy")
        if len(out) >= 3:
            if m_imp and o["impressions"] < 0.5 * m_imp:
                d.append("DISCOVERY: far fewer impressions than your other gigs. Work on keyword in title and tags, category, response rate and delivery performance (fv-gig, fv-research)")
            if m_ctr and o["ctr"] is not None and o["ctr"] < 0.7 * m_ctr:
                d.append("CLICKS: impressions turn into clicks less than on your other gigs. Test the thumbnail and title (fv-media, fv-gig)")
            if m_cvr and o["cvr"] is not None and o["cvr"] < 0.7 * m_cvr:
                d.append("CONVERSION: clicks do not become orders. Review the description, package ladder, price, portfolio, and reviews (fv-gig, fv-pricing, fv-review)")
        if o["impressions"] and o["clicks"] and o["orders"] == 0 and o["clicks"] >= 30:
            d.append("NO ORDERS after 30+ clicks: look at price vs market, thin proof, unclear deliverables, or the first 120 characters of the description")
        if o["cancel_rate"] is not None and o["cancel_rate"] > 10:
            d.append("CANCELLATIONS above 10%: tighten requirements and scope so the wrong buyers do not order (fv-gig, fv-inbox)")
        if not d:
            d.append("no clear funnel gap versus your other gigs" if len(out) >= 3 else "need more gigs or periods for a diagnosis")
        o["diagnosis"] = d
    out.sort(key=lambda o: -(o["orders_per_1k_impressions"] or 0))
    return {"gigs": out, "medians": {"impressions": m_imp, "ctr": m_ctr, "cvr": m_cvr}, "warnings": warn}


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if not args:
        print(__doc__)
        sys.exit(1)
    r = run(args[0])
    if "--json" in sys.argv:
        print(json.dumps(r, indent=2))
        return
    m = r["medians"]
    print(f"medians: impressions {m['impressions']}, CTR {m['ctr']}%, CVR {m['cvr']}%\n")
    for o in r["gigs"]:
        print(f"{o['gig']}: {o['impressions']:,} imp, {o['clicks']} clicks ({o['ctr']}% CTR), "
              f"{o['orders']} orders ({o['cvr']}% CVR), {o['orders_per_1k_impressions']} orders/1k imp, revenue {o['revenue']}")
        for d in o["diagnosis"]:
            print("   ->", d)
    for w in sorted(set(r["warnings"])):
        print("  NOTE", w)


if __name__ == "__main__":
    main()
