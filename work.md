# CaffinedFounder — Work Procedures

> This file defines *how* work gets done — workflows, tools, conventions, and repeatable processes. Update as new skills and automations are added.

---

## How to Use This File

| File | Purpose |
|------|---------|
| `goal.md` | The *what* — primary objective, milestones, success metrics |
| `persona.md` | The *who* — character, voice, tone, beliefs |
| `philosophy.md` | The *why* — intellectual pillars and content angles |
| `content.md` | The *what to post* — formats, structure, script rules |
| `growth.md` | The *how to grow* — Instagram tactics, phases, analytics |
| `work.md` | The *how to work* — workflows, procedures, skill registry |
| `CLAUDE.md` | Master instructions — how Claude operates across all of this |

---

## Core Workflow: From Brain Dump to Daily Posts

All content originates in `rough.md`. Everything downstream is derived from what lands there first.

---

### STAGE 1 — Brain Dump (`rough.md`)
- Open `rough.md` and write anything: half-thoughts, observations, frustrations, angles, one-liners
- No filtering at this stage — quantity over quality
- Pull from philosophy pillars in `philosophy.md` if the page is blank
- `rough.md` is the single intake point. Do not start a script without first checking it.

---

### STAGE 2 — Ideate (`/ideate`)
- Pull the strongest raw material from `rough.md`
- Run `/ideate` to expand into 8–10 on-brand premises
- Write a one-line premise for each: *"The take in one sentence"*
- Pick the best 2–3 for the week ahead
- Add unused premises to Topics Bank in `content.md`

---

### STAGE 3 — Script (`/script`)
Follow the script structure from `content.md`:
```
HOOK → TENSION → FLIP → CLOSE
```
- Target: 150–300 words for a 60-second Reel
- Voice check: raw, unfiltered, unapologetic (ref: `persona.md`)
- No hedging, no generic advice, no soft endings
- Save to `scripts/drafts/[slug].md`

**Review gate:**
- Does the hook land in the first 2 seconds?
- Does it serve at least one of the four content missions? (ref: `content.md`)
- Is it aligned with at least one philosophy pillar? (ref: `philosophy.md`)

---

### STAGE 3.5 — Virality Check (`/virality-check`)
Run every script through the virality check before recording. No exceptions.
Score across 6 signals (ref: `skills/virality-check.md`):
- Hook Strength — stops the scroll in 2 seconds
- Share Trigger — is there a "send this to someone" moment?
- Rewatch Factor — does it reward a second watch?
- Emotion Spike — does it create a reaction strong enough to comment?
- Universal Appeal — lands for a stranger with no prior context?
- Retention Architecture — does every line earn the next?

Apply all rewrites from the check before moving to Stage 4.
Target: 45/60 minimum before recording. 50+ before prioritising.

---

### STAGE 4 — Record / Produce
- *(Document production tools and setup here as they are established)*

---

### STAGE 5 — Repurpose into Carousel (`/carousel`)
After each reel script is approved, convert it into a carousel:
- Run `/carousel` on the same script
- Save to `posts/carousels/[slug].md`
- Cross-reference the source reel in the carousel file header

This is not optional — every approved reel script produces a carousel. Same idea, two formats, two algorithm signals.

---

### STAGE 6 — Package and Assign to Day (`/post-package`)
Run `/post-package` after both the reel and carousel are ready:
- Caption, hashtags, and post day for the reel
- Caption, hashtags, and post day for the carousel
- Flag the best single line for the week's quote post (Sat/Sun)

**Weekly posting schedule:**

| Day | Format | Source |
|-----|--------|--------|
| Monday | Reel | Script A |
| Tuesday | Carousel | Script A (repurposed) |
| Wednesday | Reel | Script B |
| Thursday | Carousel | Script B (repurposed) |
| Friday | Reel | Script C |
| Sat/Sun | Quote post | Best line from the week's top reel |
| Daily | Stories 2–3× | Candid moments, polls, behind-the-scenes |

**Batch 1 schedule (Apr 20 – May 8):** 9 reels posted Mon/Wed/Fri in virality-score order (best first). First post: Humans Seek Patterns, Apr 20 (confirmed posted). Carousels follow Tue/Thu from May 5. Captions fill Sat/Sun from May 9.

---

### STAGE 7 — Publish
- Post time: *(add optimal time once analytics establish a pattern)*
- Reply to all comments within the first hour
- Note if any comments reveal new content ideas → add to Topics Bank in `content.md`

**Tracker update — immediately after posting:**
Open `analytics/content-distribution-tracker.xlsx`:
1. **Content Calendar** tab → change Status from `Scheduled` to `Posted`
2. **Reel / Carousel / Caption Tracker** tab → change Status to `Posted`
3. **24 hours after posting** → enter first actuals in blue cells: Views, Likes, Comments, Saves, Shares, Watch Time %, Follower Gain
4. **7 days after posting** → enter final stable actuals for that post (rates calculate automatically)

---

### STAGE 8 — Review (Sunday)
- Follow the weekly review habit in `growth.md`
- Clear `rough.md` of anything that has been turned into a script
- Update Topics Bank in `content.md` with what worked / what to try

**Tracker update — as part of every weekly review:**
Open `analytics/content-distribution-tracker.xlsx`:
1. **Dashboard** tab → update `Current Followers` (blue cell C6) with real follower count
2. **Reel / Carousel / Caption Tracker** tabs → enter final actuals for all posts from the past week
3. **Rankings** tab → if actual performance diverges from virality-score ranking, note it in the Notes column
4. Create `analytics/YYYY-MM-DD.md` review file as normal (ref: `/weekly-review` skill)

---

## Tracker Update Protocol

The file `analytics/content-distribution-tracker.xlsx` is the live performance record. It must stay current. These are the non-negotiable update rules.

### Rule 1 — On Content Creation
Every time a new script, carousel, or caption is packaged:
- Add a row to **Content Calendar** tab (Type, Date, Title, Pillar, Score, Status: Scheduled)
- Add a row to the relevant tracker tab (**Reel Tracker** / **Carousel Tracker** / **Caption Tracker**)

### Rule 2 — On Posting
| Timing | What to enter |
|--------|--------------|
| Immediately after posting | Status → `Posted` in Content Calendar + tracker tab |
| 24 hours after posting | Views, Likes, Comments, Saves, Shares, Watch Time %, Follower Gain (blue cells) |
| 7 days after posting | Final stable actuals — rates recalculate automatically |

### Rule 3 — On Weekly Review (every Sunday)
- **Dashboard** → update `Current Followers` (cell C6, blue)
- **All tracker tabs** → enter final actuals for every post from the past week
- **Rankings** → note if actual performance diverges from virality score ranking

### Trigger Summary

| Event | What to update in tracker |
|-------|--------------------------|
| New reel packaged | Content Calendar + Reel Tracker tab |
| New carousel created | Content Calendar + Carousel Tracker tab |
| New caption created | Content Calendar + Caption Tracker tab |
| Post goes live | Status → `Posted` in both Calendar and tracker tab |
| 24h after post | First actuals in blue cells |
| 7 days after post | Final actuals |
| Weekly review | Dashboard follower count + all past-week actuals |
| Milestone reached | Dashboard → update Phase status |

---

## Active Skills

| Skill | What It Does | When to Use |
|-------|-------------|-------------|
| `/script` | Draft a full video script (Hook→Tension→Flip→Close) | Any time you need a new Reel script |
| `/ideate` | Generate 8–10 on-brand content premises from philosophy pillars | When the ideas pipeline is empty or you need a batch |
| `/post-package` | Package a finished script into caption, hashtags, post day | After a script is approved and ready to record |
| `/weekly-review` | Run the Sunday review, log analytics, update Topics Bank | Every Sunday |
| `/carousel` | Write slide-by-slide carousel content | When the idea suits a list or progression format |
| `/persona-update` | Propose and apply updates to `persona.md` | After new scripts, audience reactions, or tone shifts |
| `/virality-check` | Score a script across 6 virality signals and rewrite weak sections | After every script draft, before recording |

Skill files live in `skills/` — one `.md` file per skill with full instructions.

---

## Tools & Integrations

| Tool | Purpose | Update Trigger |
|------|---------|----------------|
| `analytics/content-distribution-tracker.xlsx` | Unified performance tracker — all content types, actuals, rates, rankings | On every new content piece created AND on every weekly review |
| `dashboard/` (Node.js server) | Cross-platform content dashboard — browse/edit all files from any device | `npm start` inside `dashboard/` folder — keep terminal open |

---

## File & Folder Conventions

```
D:\Content\CaffinedFounder\
│
├── CLAUDE.md              ← master instructions for Claude
├── goal.md                ← primary objective and milestones
├── persona.md             ← character, voice, beliefs (update regularly)
├── philosophy.md          ← intellectual pillars and content angles
├── content.md             ← content strategy, formats, script structure
├── growth.md              ← Instagram growth tactics and analytics
├── work.md                ← this file — workflows and procedures
│
├── scripts\               ← all video/reel scripts
│   ├── drafts\            ← work in progress, not yet recorded
│   └── published\         ← scripts that have gone live (archive)
│
├── posts\                 ← post-ready content by format
│   ├── reels\             ← reel concepts, hooks, captions
│   ├── carousels\         ← slide-by-slide carousel content
│   └── captions\          ← standalone captions for images/quotes
│
├── ideas\                 ← raw unfiltered ideas, topics bank overflow
│
├── assets\                ← non-text files used in content
│   └── brand\             ← logo, profile photo, color refs, fonts
│
├── analytics\             ← weekly review notes, performance logs
│
└── tasks\                 ← incoming task briefs
    └── task.md
```

### Folder Usage Rules

| Folder | What goes in | What does NOT go in |
|--------|-------------|---------------------|
| `scripts/drafts/` | Scripts being written or reviewed | Final published scripts |
| `scripts/published/` | Scripts that went live — do not edit | Drafts |
| `posts/reels/` | Hook + caption combos for reels | Full scripts (those go in `scripts/`) |
| `posts/carousels/` | Slide content as `.md` files | Images (those go in `assets/`) |
| `ideas/` | One-liners, raw angles, half-baked thoughts | Anything polished |
| `assets/brand/` | Logo, profile pic, hex codes, font files | Scripts or text content |
| `analytics/` | Weekly review notes named `YYYY-MM-DD.md` | Strategy docs (those stay in root) |

---

## Decisions Log

| Date | Decision | Why |
|------|----------|-----|
| 2026-04-19 | Split project brief into 6 focused files | Single large doc creates context bloat; focused files load lean |
| 2026-04-19 | Maslow hierarchy as growth framework for persona | Matches the character's stated ambition arc |
| 2026-04-21 | `rough.md` established as single content intake point | All ideas funnel through one file before entering the pipeline — prevents scattered sources |
| 2026-04-21 | Carousel is now a mandatory repurpose step, not optional | Every reel script becomes a carousel — reach (reel) + saves (carousel) captured automatically |
| 2026-04-21 | Weekly schedule formalised: Mon/Wed/Fri Reels, Tue/Thu Carousels, Sat/Sun Quote | Stage 5 distribution model — one script feeds multiple formats across the week |
| 2026-04-21 | `content-distribution-tracker.xlsx` established as the unified performance record | Single source of truth for all content performance — created, posted, actuals, rates, rankings. Must be updated on every content creation event and every weekly review. |
