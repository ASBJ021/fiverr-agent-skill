# Automating the Fiverr workflow

The goal: **gig packages and analytics reviews arrive on a schedule, pass automatic checks, and wait for you.** You automate the writing, pricing, and checking. You still publish gigs, talk to buyers, and deliver the work.

## What to automate, and what not to

| Step | Automate? | How |
|---|---|---|
| Collect gig ideas | Yes | `queue/ideas.txt` |
| Draft gig copy, packages, media plan | Yes | `scripts/draft-queue.sh` runs Claude headless with `fv-gig`, `fv-pricing`, `fv-media` |
| Check gigs | Yes | `scripts/check-drafts.sh` runs `gigcheck.py` and `detect.py`, and fails on leftover `[CONFIRM]` |
| Monthly audit, price review | Yes | Scheduled prompt on a CSV you export |
| Review and edit, fill in facts | **No** | Only you know what is true |
| Publish the gig, change prices | **No** | Do it in Fiverr yourself |
| Buyer messages, offers, delivery | **No** (use drafts and saved replies) | See "Why not automate buyer conversations" |

## The pipeline

```
queue/ideas.txt   (service | buyer | lowest price | keyword)
      |  scripts/draft-queue.sh   (claude -p + fv-gig, fv-pricing, fv-media)
      v
drafts/2026-11-19/gig-01/
    gig.txt  packages.md  media.md
      |  scripts/check-drafts.sh  (gigcheck.py + detect.py + [CONFIRM] scan)
      v
you fill in [CONFIRM] facts, review, and create or update the gig in Fiverr
      |
      v
copy analytics -> analytics.csv -> fv-audit -> one change per gig -> next month's queue
```

## Level 1: one command by hand

```bash
# 1. add an idea (service | target buyer | lowest price | main keyword)
echo "Object detection pipeline from your images | small teams with a dataset | 60 | object detection" >> queue/ideas.txt

# 2. prepare the gig package
scripts/draft-queue.sh queue/ideas.txt

# 3. check it
scripts/check-drafts.sh
```

Requirements: Claude Code installed and logged in (or `ANTHROPIC_API_KEY` set), Python 3, skills installed (`cp -r skills/fv-* .claude/skills/`), and `voice.md` in the repo root.

`draft-queue.sh` calls `claude -p` (headless mode) once per idea with a prompt that names the skills in order, says where to save each file, and tells Claude not to publish or contact anyone and not to invent facts. It limits tools to `Read`, `Write`, and `python3`. Flag names can change between Claude Code versions; check `claude --help`.

`check-drafts.sh` exits non-zero when `gigcheck.py` reports a FIX, when the description's slop score is above `SLOP_MAX` (default 30), or when a `[CONFIRM]` placeholder is still in the package. That last check matters: it stops a gig with a made-up gap from going out.

## Level 2: schedule it on your own machine

**macOS / Linux (cron):** prepare packages every Sunday evening.

```cron
0 19 * * 0  cd /path/to/fiverr-agent-skill && scripts/draft-queue.sh >> drafts/cron.log 2>&1 && scripts/check-drafts.sh >> drafts/cron.log 2>&1
```

Cron has a minimal environment: use full paths, put `claude` on the `PATH`, and make sure you are logged in or export `ANTHROPIC_API_KEY`. On macOS, `launchd` is more reliable than cron.

**Windows:** Task Scheduler running the same commands under WSL or Git Bash.

**Claude scheduled tasks:** create a monthly task with a prompt such as *"Use the fv-audit skill on analytics.csv, then recommend one change per gig and the date to review it. Do not change anything in Fiverr."* An unattended run that needs approval will stop, so check the task's permission settings.

## Level 3: cloud with GitHub Actions

`.github/workflows/weekly-drafts.yml` runs the preparation and attaches the output as a downloadable artifact.

1. Use a **private** repo: your voice file contains pricing and personal details.
2. Add secrets `ANTHROPIC_API_KEY` and `VOICE_MD` (the contents of your voice file). The workflow writes `voice.md` at run time.
3. Run it once with **Run workflow**, download the `fiverr-gig-packages` artifact, and check the output.
4. Adjust the cron line to your schedule.

Verify the install command and flags against Claude Code's current documentation before relying on it.

## Monthly analytics loop

Fiverr analytics do not export automatically for most sellers, so this step stays semi-manual: copy the numbers into `analytics.csv` once a month (2 minutes), then:

```bash
claude -p "Use the fv-audit skill on analytics.csv. For each gig, name the funnel stage with the biggest leak and recommend exactly one change, a metric to watch, and a review date. Save it to drafts/audit-$(date +%F).md. Do not change anything in Fiverr." \
  --allowedTools "Read" "Write" "Bash(python3:*)" --max-turns 15
```

Make one change per gig, wait two to four weeks, and compare. That is how you learn what works for your own category.

## Saved replies and templates (the safe automation for buyer messages)

Use Claude to write your saved replies once, then let Fiverr's own saved-reply feature (if your account has it) insert them:

```
/fv-inbox   Write 8 saved replies in my voice: pricing question, timeline, what I need to start, revisions, not available, scope change, delivery, thanks after review. Use placeholders for names and dates.
```

You edit and send each real message yourself, which keeps replies personal and keeps you within the rules.

## Add a human gate

- `check-drafts.sh` fails on FIX lines, high slop scores, and leftover `[CONFIRM]` placeholders. In CI, let that fail the job.
- Move packages you will use into `approved/`. Publish only from that folder.
- Read the first 120 characters of every description aloud: would a buyer know what they get?
- Re-run `pricing.py --prices ...` on the final prices before publishing.

## Why not automate buyer conversations or publishing

- **Fiverr's rules.** Fiverr restricts bots and automated access to its platform and requires that communication and payments stay on Fiverr. Auto-replies, scripted messaging, or browser automation on your account risk warnings or removal. Check the current Terms of Service before building anything that touches the platform.
- **No official seller API for gig management** is assumed here. If Fiverr offers a sanctioned integration for your account type, read its rules first and keep a human sign-off on anything customer-facing.
- **Quality.** Buyers choose sellers who read their brief. A message that does not answer their specific question loses the order, and a wrong promise in an automated reply becomes your problem in a dispute.
- **Reviews.** Nothing in this repo automates review requests or replies at scale; asking once, honestly, in a delivery note is the safe pattern.

## Safety and privacy checklist

- Keep `voice.md` and `drafts/` out of public repos (`.gitignore` covers both).
- Never commit API keys; use environment variables or CI secrets.
- Do not put buyer names, buyer files, or confidential client details in the idea queue or prompts.
- Check `drafts/*/gig-NN/run.log` when a run fails; it shows what happened.
- Keep the `--max-turns` and `--allowedTools` limits as shipped; automation should have only the permissions it needs.

## Troubleshooting

| Symptom | Likely cause | Fix |
|---|---|---|
| `claude: command not found` in cron | Minimal `PATH` | Add a `PATH=` line or use the full path to `claude` |
| Run stops and asks for permission | Tool not on the allow list | Add it to `--allowedTools` only if you trust it |
| Skills not used | Not installed for the project | `cp -r skills/fv-* .claude/skills/` |
| Gigs ignore your voice | No `voice.md` found | Put it in the repo root or `~/.claude/fiverr-voice.md` |
| Check fails on `[CONFIRM]` | Facts missing in your voice file | Fill them in (real projects, numbers, hours) and re-run |
| Prices look wrong | Hours or rate missing | Add hours per order and your hourly target to `voice.md` |
| CI fails to authenticate | Missing or wrong secret | Re-add `ANTHROPIC_API_KEY` in repo secrets |
