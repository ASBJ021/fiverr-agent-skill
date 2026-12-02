#!/usr/bin/env python3
"""Price Fiverr packages from your target hourly rate, and sanity-check existing prices.
Local, no network.

Usage:
  # compute suggested prices from hours per package
  python pricing.py --rate 40 --hours 2 5 10

  # evaluate prices you already have
  python pricing.py --rate 40 --hours 2 5 10 --prices 50 120 300

  # change the platform fee or add extra overhead hours (communication, revisions)
  python pricing.py --rate 40 --hours 2 5 10 --fee 0.20 --overhead 0.25

Options:
  --rate      target hourly income AFTER Fiverr's fee, in your currency
  --hours     hours of real work per package (Basic Standard Premium). Include revisions you expect.
  --fee       Fiverr's cut of the seller's earnings (default 0.20, i.e. 20%; verify the current rate)
  --overhead  extra time as a fraction of hours for messages, requirements, and delivery (default 0.20)
  --prices    your current package prices to evaluate

Fiverr's minimum gig price is low and buyers also pay a service fee on top of the price; that
fee does not come out of your earnings. Check Fiverr's current fee documentation.
"""
import json
import sys


def arg_list(flag, cast=float):
    if flag not in sys.argv:
        return []
    out = []
    for a in sys.argv[sys.argv.index(flag) + 1:]:
        if a.startswith("--"):
            break
        out.append(cast(a))
    return out


def arg(flag, default):
    return float(sys.argv[sys.argv.index(flag) + 1]) if flag in sys.argv else default


def main():
    if "--rate" not in sys.argv or "--hours" not in sys.argv:
        print(__doc__)
        sys.exit(1)
    rate, fee, ovh = arg("--rate", 0), arg("--fee", 0.20), arg("--overhead", 0.20)
    hours = arg_list("--hours")
    prices = arg_list("--prices")
    names = ["Basic", "Standard", "Premium", "Package 4"][: len(hours)]
    rows, notes = [], []
    for i, (n, h) in enumerate(zip(names, hours)):
        real_h = h * (1 + ovh)
        needed_gross = real_h * rate / (1 - fee)
        row = {"package": n, "work_hours": h, "hours_incl_overhead": round(real_h, 2),
               "min_price_for_target": round(needed_gross, 0)}
        if prices and i < len(prices):
            p = prices[i]
            net = p * (1 - fee)
            row.update({"your_price": p, "net_after_fee": round(net, 2),
                        "effective_hourly": round(net / real_h, 2),
                        "vs_target": "ok" if net / real_h >= rate else "below target"})
        rows.append(row)
    # ladder sanity
    ref = [r.get("your_price", r["min_price_for_target"]) for r in rows]
    if len(ref) >= 3:
        r1, r2 = ref[1] / ref[0], ref[2] / ref[1]
        if r1 < 1.5:
            notes.append(f"Standard is only {r1:.1f}x Basic: buyers may skip Basic or feel no reason to upgrade; widen scope or price gap")
        if r1 > 3.5:
            notes.append(f"Standard is {r1:.1f}x Basic: a big jump; consider a smaller step")
        if r2 > 3.5:
            notes.append(f"Premium is {r2:.1f}x Standard: justify with scope (source files, support, extra deliverables) or lower it")
        if r2 < 1.4:
            notes.append(f"Premium is only {r2:.1f}x Standard: little reason to upgrade")
    if rows and prices and any(r.get("vs_target") == "below target" for r in rows):
        notes.append("some packages earn less than your target hourly rate after fees: raise price, cut scope, or limit revisions")
    notes.append("price discovery: compare with `fv-research` (competitor price band), then test one change at a time and watch conversion")
    out = {"rate": rate, "fee": fee, "overhead": ovh, "packages": rows, "notes": notes}
    if "--json" in sys.argv:
        print(json.dumps(out, indent=2))
        return
    print(f"Target {rate:g}/hour after a {fee:.0%} fee, {ovh:.0%} overhead")
    for r in rows:
        line = f"  {r['package']:<9} {r['work_hours']:>5g}h work ({r['hours_incl_overhead']}h incl. overhead)  price needed: {r['min_price_for_target']:.0f}"
        if "your_price" in r:
            line += f"  | yours {r['your_price']:g} -> net {r['net_after_fee']}  = {r['effective_hourly']}/h  [{r['vs_target']}]"
        print(line)
    for n in notes:
        print("  NOTE", n)


if __name__ == "__main__":
    main()
