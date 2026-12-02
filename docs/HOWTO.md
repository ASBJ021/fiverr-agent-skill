# How to use fiverr-agent-skill

A hands-on guide, from zero to a gig you can publish. About an hour.

## 1. Install (5 minutes)

You need [Claude Code](https://claude.com/claude-code) (or any Claude setup that supports skills) and Python 3.

```bash
git clone <your-fork-or-copy> fiverr-agent-skill
cd fiverr-agent-skill

# Option A: personal skills, available everywhere
cp -r skills/fv-* ~/.claude/skills/

# Option B: this project only
mkdir -p .claude/skills && cp -r skills/fv-* .claude/skills/
```

Open Claude Code in the repo and type `/` to see the `fv-*` commands. If they do not show up, restart the session. In a plain chat window you can paste a single `SKILL.md`, but the Python tools will not run.

## 2. Write your seller voice profile (20 minutes, the most important step)

```bash
cp templates/voice.md voice.md        # project root
# or: cp templates/voice.md ~/.claude/fiverr-voice.md
```

Three filled-in (fictional) examples are in `templates/examples/`:

| Example | Seller type |
|---|---|
| `voice-robotics-developer.md` | technical, new seller with no reviews |
| `voice-logo-designer.md` | creative, Level 1 with reviews |
| `voice-video-editor.md` | service seller with volume and a clear process |

What makes it work:
- **Hours per order.** The pricing skill needs real hours for a small, medium, and large order, and your target hourly rate after fees. Without them it can only guess.
- **Proof you can truthfully use,** with a note on what is confidential. The skills will not make up clients or results.
- **Out of scope.** Writing it down is the cheapest way to avoid bad orders.
- **Two or three real messages you wrote.** Replies and delivery notes then sound like you.

## 3. Research first (15 minutes, optional but worth it)

Open two or three pages of Fiverr search for your main keyword. Copy what is public for 15-30 gigs (title, starting price, rating, review count, delivery days) into `gigs.csv`:

```csv
title,price,rating,reviews,delivery_days
I will build a ros 2 pick and place demo,120,4.9,57,5
I will ...
```

Then:

```
/fv-research   gigs.csv: I want to sell a ROS 2 robot-arm demo to startups. What is the gap?
```

You get the price band, how newcomers price compared with established sellers, the words everyone puts in titles, and two or three positioning options with evidence. If a Fiverr connector is available in your session, the skill uses it to read public profiles and gigs instead of asking you to paste.

## 4. Write the gig (20 minutes)

```
/fv-gig   Pick-and-place robot arm demo in ROS 2. Buyer: robotics startups needing an investor demo. Main keyword: ros 2 robot arm.
```

You get five title options (starting with "I will", up to 80 characters), five tags, a description (up to 1,200 characters), a package ladder priced by `fv-pricing`, buyer requirements, and an FAQ. The skill saves the text in the format `gigcheck.py` reads and fixes every FIX line it reports.

Check it yourself any time:

```bash
python3 skills/fv-gig/gigcheck.py gig.txt --keyword "ros 2 robot arm"
```

Replace every `[CONFIRM]` placeholder with a real fact before publishing. Then paste the text into Fiverr yourself.

## 5. Price it (10 minutes)

```
/fv-pricing   Target 40 per hour after fees. Hours: small 6, medium 14, large 30.
```

or directly:

```bash
python3 skills/fv-pricing/pricing.py --rate 40 --hours 6 14 30
python3 skills/fv-pricing/pricing.py --rate 40 --hours 6 14 30 --prices 90 220 480   # check existing prices
```

Treat the output as the floor. If the market band sits below it, change the positioning or the scope, not just the price. For your first gig it is reasonable to run a lower Basic price for a short time to win the first reviews, and to plan the date you raise it.

## 6. Media (20 minutes)

`/fv-media` plans three thumbnail concepts, the gallery order, sample projects to make if you have no portfolio, and a 45-60 second gig video script. Build them in Canva, Figma, or your usual tool. Only show work you made and have permission to show.

## 7. The seller routine

| When | Command | Time |
|---|---|---|
| Every inquiry | `/fv-inbox` with the buyer's message | 2 min |
| Every new order | `/fv-delivery` (kickoff, then delivery note) | 5 min |
| After reviews | `/fv-review` | 5 min |
| Monthly | `/fv-audit` with your gig analytics | 20 min |
| Quarterly | `/fv-profile`, `/fv-research` again | 30 min |

For the monthly audit, copy your gig analytics into `analytics.csv`:

```csv
gig,impressions,clicks,orders,revenue
ROS 2 demo,4200,95,3,420
Detection pipeline,900,12,0,0
```

and run `/fv-audit` (or `python3 skills/fv-audit/audit.py analytics.csv`). It separates "not found" from "not clicked" from "not ordered" and recommends one change per gig, so you can tell what worked.

## 8. Saved replies

If you answer the same questions again and again, ask `/fv-inbox` for 5-8 saved replies (pricing, timeline, revisions, what I need, delivery, not available). Paste them into Fiverr's own saved-reply feature if your account has it.

## 9. Make it yours

- Update limits (title, description, tags, profile length, fee) in `skills/fv-gig/rules.json` and the `--fee` default in `pricing.py` whenever Fiverr changes them.
- Add your pet peeves to `skills/fv-human/slop.json`.
- Add patterns you want flagged (words that get gigs rejected in your category) to `rules.json`.

## 10. Troubleshooting

| Problem | Fix |
|---|---|
| Gig copy sounds generic | Your voice file is too thin. Add real projects with numbers and two sample messages. |
| `gigcheck.py` says keyword missing | Put the exact phrase a buyer would type in the title, tags, and the first 120 characters. |
| Prices come out too high for the market | Check the hours; trim scope in Basic; sharpen your specialty. Do not simply undercut. |
| Lots of clicks, no orders | Run `/fv-audit`, then read the gig as a buyer: first 120 characters, packages, proof, price. |
| Few impressions | Keyword and tags first, then response rate and on-time delivery. Give changes a few weeks. |
| Commands do not show up | Check `~/.claude/skills/fv-gig/SKILL.md` exists, then restart the session. |

## 11. Ground rules

- All communication and payments stay on Fiverr. The skills decline to write anything that moves a buyer to email, WhatsApp, or outside payment.
- No fake reviews, review trading, incentives for reviews, or review-gating.
- No invented clients, results, credentials, or badges.
- The skills draft; you publish, send, and deliver.

Next: [AUTOMATION.md](AUTOMATION.md) shows how to automate gig drafting and checks, and what to leave manual.
