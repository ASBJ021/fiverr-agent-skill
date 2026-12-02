# fiverr-agent-skill

Ten Claude skills for Fiverr sellers. They write, price, research, and diagnose; **you publish, send, and deliver.** Nothing here logs in to Fiverr, scrapes it, sends messages, or automates an account.

Sibling of [linkedin-agent-skill](../linkedin-agent-skill) and [youtube-agent-skill](../youtube-agent-skill). All content is original.

## Skills

| Command | What it does |
|---|---|
| `/fv-gig` | Writes a gig: 80-character "I will" title options, five tags, description, packages, requirements, FAQ, linted |
| `/fv-pricing` | Prices Basic/Standard/Premium from your target hourly rate after Fiverr's fee; checks the package ladder |
| `/fv-profile` | Rewrites your seller profile description and positioning; five-second visitor test |
| `/fv-research` | Competitor and niche research: price band, delivery times, title keywords, gaps to own |
| `/fv-inbox` | Replies to buyer inquiries, scopes briefs, writes custom offers, declines off-platform requests |
| `/fv-delivery` | Kickoff, requirement chasing, delivery notes, revisions, late-delivery messages, honest review requests |
| `/fv-review` | Replies to reviews, handles bad ones, mines reviews for gig improvements |
| `/fv-media` | Thumbnail concepts, gallery sequence, portfolio samples, gig video script |
| `/fv-human` | Strips freelancer boilerplate and AI tells, scores copy, rewrites in your voice |
| `/fv-audit` | Diagnoses where a gig leaks: impressions, clicks, or orders, and picks one fix |

## Local tools

Python 3, standard library only, no network.

- `skills/fv-gig/gigcheck.py`: lints title (starts with "I will", up to 80 characters, keyword), tags (five, up to 20 characters), description (up to 1,200 characters, keyword in the first 120, deliverables list, revisions, numbers), off-platform contact or payment references, and overclaims
- `skills/fv-pricing/pricing.py`: computes the price needed for your target hourly rate after Fiverr's cut and an overhead allowance; checks the Basic/Standard/Premium ratios
- `skills/fv-profile/profilecheck.py`: lints the profile description (about 600 characters)
- `skills/fv-research/market.py`: summarizes pasted competitor gigs (price quartiles, newcomer vs established, delivery, title words and phrases)
- `skills/fv-audit/audit.py`: CTR, conversion, orders per 1,000 impressions per gig, compared with your own medians, with a diagnosis per gig
- `skills/fv-human/humanize.py` and `detect.py`: strip invisible characters and stock phrases; 0-100 slop score

Data files: `fv-gig/rules.json` (limits, off-platform and overclaim patterns), `fv-human/slop.json`, `templates/voice.md`.

## Install

```bash
cp -r skills/fv-* ~/.claude/skills/            # personal skills
# or: mkdir -p .claude/skills && cp -r skills/fv-* .claude/skills/   # one project
```

Or add the repo as a plugin: `/plugin marketplace add <your-github-user>/fiverr-agent-skill`, then `/plugin install fiverr-agent-skill`. Without Claude Code you can paste one `SKILL.md` into a chat; the Python tools will not run there.

## First step: fill in your seller voice

Copy `templates/voice.md` to `~/.claude/fiverr-voice.md` (or `voice.md` in your project root) and fill it in. Every skill reads it. Real projects, numbers, hours per order, and your target hourly rate are what make gigs, prices, and replies fit you. See `templates/examples/` for three filled-in, fictional profiles (a robotics developer, a logo designer, a video editor).

## Guides

- [docs/HOWTO.md](docs/HOWTO.md): install, voice profile, first gig, the seller routine, troubleshooting
- [docs/AUTOMATION.md](docs/AUTOMATION.md): schedule gig drafting and checks, with a human approval gate, and why messaging and publishing stay manual
- `scripts/draft-queue.sh` and `scripts/check-drafts.sh`: the automation entry points; `queue/ideas.txt` is the idea queue

## Honest limits

- Fiverr's rules and limits (title length, description length, tag count, fee percentage, gallery and video specs) change. They live in `skills/fv-gig/rules.json` and the `--fee` default in `pricing.py`. Check Fiverr's current seller documentation and update them.
- The linters are heuristic: they catch common mistakes, not everything that matters. They do not know Fiverr's ranking algorithm, and nobody outside Fiverr does.
- `market.py` works on the gigs you paste. It gives hints from a small sample, not search volumes or demand.
- The skills never invent clients, results, experience, credentials, or reviews. Missing facts become `[CONFIRM]` placeholders; `check-drafts.sh` fails until they are filled in.
- No review manipulation, no off-platform communication or payment, no fake badges. The skills refuse these because they break Fiverr's rules and risk your account.
- The slop detector uses local heuristics, not a detector service.

## Quick tour

```bash
python3 skills/fv-gig/gigcheck.py gig.txt --keyword "robot arm"
python3 skills/fv-pricing/pricing.py --rate 40 --hours 2 5 10 --prices 50 120 300
python3 skills/fv-research/market.py gigs.csv
python3 skills/fv-audit/audit.py analytics.csv
```

## License

MIT
