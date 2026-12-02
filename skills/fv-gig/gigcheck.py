#!/usr/bin/env python3
"""Lint a Fiverr gig draft against common Fiverr conventions. Local, no network.

Input file format (plain text):

  TITLE: I will build a custom robot arm pick-and-place demo in ROS 2
  KEYWORD: robot arm
  TAGS: ros 2, robot arm, pick and place, moveit, robotics demo
  ---
  <description body: everything after the line with three dashes>

Usage:
  python gigcheck.py gig.txt [--keyword "robot arm"] [--json]

The KEYWORD: line (or --keyword on the command line, which wins) is the one phrase buyers
would search for. Without either, the script guesses from the title and says so.

Limits live in rules.json (title 80 chars, description 1,200, 5 tags). Fiverr changes
these; verify against the current seller documentation and update rules.json.
"""
import json
import re
import sys
from collections import Counter
from pathlib import Path

RULES = json.loads((Path(__file__).parent / "rules.json").read_text())
L = RULES["limits"]
STOP = set("i will a an the and or for to of in on with your you my me by from at is are be this that it as into".split())
VERBS = set("build create design write do make develop provide edit fix program setup set deliver produce code train translate record animate".split())


def parse(text):
    head, _, body = text.partition("\n---")
    title = re.search(r"^TITLE:\s*(.+)$", head, re.M)
    tags = re.search(r"^TAGS:\s*(.+)$", head, re.M)
    kw = re.search(r"^KEYWORD:\s*(.+)$", head, re.M)
    return (title.group(1).strip() if title else "",
            [t.strip() for t in tags.group(1).split(",") if t.strip()] if tags else [],
            body.strip(),
            kw.group(1).strip() if kw else None)


def guess_keyword(title):
    t = re.sub(r"^i will\s+", "", title, flags=re.I)
    words = [w for w in re.findall(r"[a-z0-9+#.-]+", t.lower()) if w not in STOP]
    while words and words[0] in VERBS:
        words.pop(0)
    return " ".join(words[:3])


def lint(text, keyword=None):
    title, tags, desc, file_kw = parse(text)
    keyword = keyword or file_kw
    issues, ok, notes = [], [], []
    kw_guessed = keyword is None
    kw = (keyword or guess_keyword(title)).lower().strip()
    if kw_guessed:
        notes.append(f"keyword guessed as '{kw}'; add a KEYWORD: line or pass --keyword to be precise")

    # Title
    if not title:
        issues.append("no TITLE: line found")
    else:
        if not title.lower().startswith(L["title_prefix"].lower()):
            issues.append(f"title should start with '{L['title_prefix']}'")
        if len(title) > L["title_max"]:
            issues.append(f"title is {len(title)} chars: over the {L['title_max']} limit")
        else:
            ok.append(f"title {len(title)}/{L['title_max']} chars")
        if kw and kw not in title.lower():
            issues.append(f"keyword '{kw}' missing from the title; buyers search for it and the title weighs heavily")
        if len(re.findall(r"[A-Z]{4,}", title)) > 0:
            issues.append("ALL-CAPS word in title")
        if re.search(r"[!?]{2,}|\$\$", title):
            issues.append("punctuation spam in title")

    # Tags
    if len(tags) > L["tags_max"]:
        issues.append(f"{len(tags)} tags: Fiverr allows {L['tags_max']}")
    if len(tags) < 5:
        issues.append(f"only {len(tags)} tags: use all {L['tags_max']} with different search phrases")
    for t in tags:
        if len(t) > L["tag_max_chars"]:
            issues.append(f"tag '{t}' is {len(t)} chars: limit {L['tag_max_chars']}")
    if len({t.lower() for t in tags}) != len(tags):
        issues.append("duplicate tags")
    if tags and kw and not any(kw in t.lower() or t.lower() in kw for t in tags):
        issues.append(f"none of the tags contains the main keyword '{kw}'")
    if tags and all(len(t.split()) == 1 for t in tags):
        notes.append("all tags are single words; multi-word phrases match how buyers search")

    # Description
    n = len(desc)
    if n == 0:
        issues.append("no description (text after the --- line)")
    else:
        if n > L["description_max"]:
            issues.append(f"description is {n} chars: over the {L['description_max']} limit by {n - L['description_max']}")
        elif n < L["description_min_recommended"]:
            issues.append(f"description is {n} chars: thin; explain deliverables, process, and who it's for")
        else:
            ok.append(f"description {n}/{L['description_max']} chars")
        first = desc[: L["first_visible_chars"]].lower()
        if kw and kw not in first:
            issues.append(f"keyword '{kw}' is not in the first {L['first_visible_chars']} characters of the description")
        for pat in RULES["weak_openers"]:
            if re.match(r"\s*" + pat, desc, re.I):
                issues.append("description opens with a generic greeting or self-description: lead with the buyer's problem and your result")
                break
        if not re.search(r"(^|\n)\s*([-*•✓]|\d+[.)])\s+\S", desc):
            issues.append("no bullet list of deliverables ('what you get'): buyers scan for it")
        if not re.search(r"\brevisions?\b", desc, re.I):
            issues.append("revisions are not mentioned: state what's included")
        if not re.search(r"\b(message me|send me|before (you )?order|tell me|share (your|the)|ask me)\b", desc, re.I):
            issues.append("no invitation to message before ordering with a specific question to answer")
        if not re.search(r"\d", desc):
            issues.append("no numbers (turnaround, quantity, years, results): specifics build trust")
        words = re.findall(r"[a-z']{4,}", desc.lower())
        if words:
            top, cnt = Counter(w for w in words if w not in STOP).most_common(1)[0]
            if cnt / len(words) > 0.06 and cnt > 5:
                issues.append(f"'{top}' appears {cnt} times: reads like keyword stuffing")

    blob = " ".join([title, " ".join(tags), desc])
    for pat in RULES["off_platform_patterns"]:
        m = re.search(pat, blob, re.I)
        if m:
            issues.append(f"off-platform contact or payment reference '{m.group(0).strip()[:30]}': Fiverr prohibits this and it can get a gig removed")
            break
    for pat in RULES["overclaim_patterns"]:
        m = re.search(pat, blob, re.I)
        if m:
            issues.append(f"risky claim '{m.group(0)[:30]}': unverifiable guarantees and superlatives hurt trust and can break rules")
    if re.search(r"(.)\1{4,}", blob):
        issues.append("repeated characters (decoration spam)")
    return {"title": title, "tags": tags, "chars": n, "keyword": kw, "issues": issues, "ok": ok, "notes": notes}


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if not args:
        print(__doc__)
        sys.exit(1)
    kw = None
    if "--keyword" in sys.argv:
        kw = sys.argv[sys.argv.index("--keyword") + 1]
        if kw in args:
            args.remove(kw)
    src = sys.stdin.read() if args[0] == "-" else Path(args[0]).read_text()
    r = lint(src, kw)
    if "--json" in sys.argv:
        print(json.dumps(r, indent=2))
        return
    for i in r["issues"]:
        print("  FIX ", i)
    for o in r["ok"]:
        print("  ok  ", o)
    for n in r["notes"]:
        print("  note", n)
    if not r["issues"]:
        print("  no issues")


if __name__ == "__main__":
    main()
