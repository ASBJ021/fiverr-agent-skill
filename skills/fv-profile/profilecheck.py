#!/usr/bin/env python3
"""Lint a Fiverr seller profile description. Local, no network.

Input: plain text of the profile description (the "About" text on your profile).

Usage:
  python profilecheck.py profile.txt [--skills "ros 2, python, computer vision"] [--json]

Limit used: about 600 characters for the description (verify in Fiverr's current docs;
configured in ../fv-gig/rules.json as profile_description_max).
"""
import json
import re
import sys
from pathlib import Path

RULES = json.loads((Path(__file__).parent.parent / "fv-gig" / "rules.json").read_text())
MAX = RULES["limits"]["profile_description_max"]


def lint(text, skills=None):
    t = text.strip()
    issues, ok = [], []
    n = len(t)
    if n > MAX:
        issues.append(f"{n} chars: over the {MAX} limit by {n - MAX}")
    elif n < 250:
        issues.append(f"{n} chars: thin; say who you help, how, and proof")
    else:
        ok.append(f"{n}/{MAX} chars")
    first = t[:160]
    if re.match(r"\s*(hello|hi|hey|welcome|dear|greetings)\b", first, re.I):
        issues.append("opens with a greeting: use the first line for who you help and the result")
    if re.search(r"\b(passionate|hard[- ]working|dedicated|motivated|results[- ]driven|highly skilled)\b", t, re.I):
        issues.append("generic self-description words (passionate, dedicated, ...): replace with a specific fact")
    if not re.search(r"\d", t):
        issues.append("no numbers (years, projects, results, turnaround)")
    if not re.search(r"\b(i|my|i'm|i've)\b", t, re.I):
        issues.append("not in the first person: a profile reads best as one person talking")
    if not re.search(r"\b(help|build|design|write|edit|develop|create|deliver|fix|automate|train|translate)\w*\b", t, re.I):
        issues.append("no clear verb for what you do for buyers")
    if not re.search(r"\b(message|ask|tell me|share|brief)\b", t, re.I):
        issues.append("no easy next step for the buyer (what to message you with)")
    for pat in RULES["off_platform_patterns"]:
        m = re.search(pat, t, re.I)
        if m:
            issues.append(f"contact or payment reference '{m.group(0).strip()[:30]}': keep communication on Fiverr")
            break
    for pat in RULES["overclaim_patterns"]:
        m = re.search(pat, t, re.I)
        if m:
            issues.append(f"risky claim '{m.group(0)[:30]}'")
    if skills:
        missing = [s for s in skills if s.lower() not in t.lower()]
        if missing:
            issues.append("skills not mentioned in the profile text: " + ", ".join(missing))
    return {"chars": n, "issues": issues, "ok": ok}


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if not args:
        print(__doc__)
        sys.exit(1)
    skills = None
    if "--skills" in sys.argv:
        raw = sys.argv[sys.argv.index("--skills") + 1]
        skills = [s.strip() for s in raw.split(",") if s.strip()]
        if raw in args:
            args.remove(raw)
    src = sys.stdin.read() if args[0] == "-" else Path(args[0]).read_text()
    r = lint(src, skills)
    if "--json" in sys.argv:
        print(json.dumps(r, indent=2))
        return
    for i in r["issues"]:
        print("  FIX ", i)
    for o in r["ok"]:
        print("  ok  ", o)
    if not r["issues"]:
        print("  no issues")


if __name__ == "__main__":
    main()
