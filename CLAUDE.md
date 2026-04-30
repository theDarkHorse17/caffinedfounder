# CLAUDE.md — CaffinedFounder

Master instruction file. Read this at the start of every session. Each supporting file is kept lean and focused — load what is relevant to the task at hand.

---

## File Map

### Root Docs (always relevant)

| File | What it holds | Load when... |
|------|--------------|--------------|
| `rough.md` | Raw brain dump — the single source for all content ideas | Always check before any ideation or scripting session |
| `goal.md` | Primary objective, milestones, success metrics | Any session involving targets or strategy |
| `persona.md` | Character, voice, tone, beliefs | Writing scripts, copy, captions, or reviewing voice |
| `philosophy.md` | Intellectual pillars, content angles, tensions | Generating ideas, checking if content is on-brand |
| `content.md` | Formats, script structure, voice rules, topics bank, weekly schedule | Creating or reviewing any content |
| `growth.md` | Instagram tactics, growth phases, analytics | Strategy, scheduling, or reviewing performance |
| `work.md` | Workflows, procedures, skill registry, folder map | Understanding how work gets done, adding new workflows |

### Folder Structure

| Folder | Purpose |
|--------|---------|
| `scripts/drafts/` | Scripts in progress — being written or reviewed |
| `scripts/published/` | Scripts that went live — reference only, do not edit |
| `posts/reels/` | Hook + caption combos ready to record |
| `posts/carousels/` | Carousel slide content as `.md` files |
| `posts/captions/` | Standalone captions for image/quote posts |
| `ideas/` | Raw unfiltered ideas, topics bank overflow |
| `assets/brand/` | Logo, profile photo, hex codes, font files |
| `analytics/` | Weekly review notes, named `YYYY-MM-DD.md` |
| `tasks/` | Incoming task briefs |

---

## Project Identity

**@caffinedfounder** — an Instagram profile building toward 10,000 followers by 31 December 2026.

The character: a protagonist-energy founder finding meaning through radical ownership, raw honesty, and first-principles thinking. Motto: *"Have fun as much as you can."* Full profile in `persona.md`.

---

## How Claude Operates Here

### Before Starting Any Task
1. Read `goal.md` — confirm the task serves the mission
2. Check `work.md` — is there an existing workflow to follow?
3. Load the relevant file(s) from the map above

### When Writing Scripts or Content
1. Load `persona.md` for voice and tone
2. Load `philosophy.md` for the intellectual angle
3. Load `content.md` for structure and format rules
4. Apply the script skeleton: **Hook → Tension → Flip → Close**
5. Voice check: raw, unfiltered, unapologetic, no hedging

### When Working on Growth or Strategy
1. Load `goal.md` for the milestone context
2. Load `growth.md` for the tactical framework

### After Completing a Task
- If a new workflow was established → add it to `work.md`
- If a new recurring theme or belief emerged from scripts → update `persona.md`
- If a new tool or integration was set up → log it in `work.md`
- If a significant decision was made → add it to the Decisions Log in `work.md`
- If a new reel, carousel, or caption was created → add it to `analytics/content-distribution-tracker.xlsx`: new row in **Content Calendar** tab + corresponding row in the relevant tracker tab (Reel / Carousel / Caption Tracker)
- If a major progress report or weekly review was completed → update `analytics/content-distribution-tracker.xlsx`: **Dashboard** current follower count (cell C6) + all past-week actuals in the relevant tracker tabs

---

## Persona Update Protocol

`persona.md` is a living document. Update it when:
- A new script reveals a recurring belief or angle not yet captured
- Audience responses reveal what resonates most
- The character's tone or focus shifts
- A new story or experience defines the character further

Do not let `persona.md` go stale. It should reflect who @caffinedfounder *is right now*, not who he was at launch.

---

## Active Skills

All skill files live in `skills/`. Invoke by typing the trigger command.

| Skill | File | Trigger |
|-------|------|---------|
| Script Writer | `skills/script.md` | `/script` |
| Idea Generator | `skills/ideate.md` | `/ideate` |
| Post Packager | `skills/post-package.md` | `/post-package` |
| Weekly Review | `skills/weekly-review.md` | `/weekly-review` |
| Carousel Builder | `skills/carousel.md` | `/carousel` |
| Persona Updater | `skills/persona-update.md` | `/persona-update` |
| Virality Check | `skills/virality-check.md` | `/virality-check` |

---

## Splitting This File

If `CLAUDE.md` grows beyond ~150 lines, split into focused modules:

```
CLAUDE.md                ← this file (keep lean, pointers only)
claude-content.md        ← detailed content creation rules
claude-growth.md         ← detailed growth and analytics procedures
claude-production.md     ← video production workflow
```

Add a one-line pointer here for each split file.

---

## Sync Rules

- When `goal.md` changes → review milestones in `growth.md` for alignment
- When `persona.md` changes → check `philosophy.md` and `content.md` for consistency
- When a new skill is added → register it in both `work.md` and the Active Skills section above
- When this file is split → update all pointers here and cross-reference in `work.md`
- When any new content is created (reel, carousel, caption) → update `analytics/content-distribution-tracker.xlsx` immediately — Content Calendar + relevant tracker tab
- When a weekly review or milestone update happens → update Dashboard follower count and all actuals in `analytics/content-distribution-tracker.xlsx`
