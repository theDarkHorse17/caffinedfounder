# Skill: /post-package — Package a Script for Posting

## Trigger
User types `/post-package` or asks to prepare a script for posting.

## Purpose
Take a finished, approved script draft and produce everything needed to publish it as an Instagram Reel — caption, hashtags, recommended post day, and the hook line for the video itself.

## Files to Load Before Starting
1. `growth.md` — hashtag strategy, content calendar, algorithm signals
2. `content.md` — caption voice rules, format guidelines
3. `persona.md` — voice check for caption

## Inputs
- The script file path (from `scripts/drafts/`) OR paste the script content directly

## Process
1. Read the script
2. Extract or write:
   - **Caption** — one-liner pulled from the CLOSE or FLIP section. Must stand alone without context. Raw, no softening.
   - **Hook line** — the HOOK from the script, exactly as written (this is what goes on screen in the first 2 seconds)
   - **Hashtag set** — 3–5 hashtags per `growth.md` strategy:
     - 1 large (500k–1M posts)
     - 2 medium (50k–500k posts)
     - 2 small (under 50k posts)
     - Rotate — do not reuse the exact same set as previous posts
   - **Post day** — recommend from the content calendar in `content.md` based on the pillar the script draws from
   - **Engagement prompt** — one question for the caption or Story to drive comments (optional but useful for algorithm signal)

## Output
```
HOOK LINE:
[exact hook line from script]

CAPTION:
[one-liner caption]

HASHTAGS:
#[tag1] #[tag2] #[tag3] #[tag4] #[tag5]

RECOMMENDED POST DAY: [Monday / Wednesday / Friday]

ENGAGEMENT PROMPT (optional):
[question to add to caption or Story]
```

## After Completing
- Save the package to `posts/reels/[slug].md`
- The script in `scripts/drafts/` stays until it is recorded and live
- Once published, move the script to `scripts/published/`

## Tracker Update — Required After Every Package
Open `analytics/content-distribution-tracker.xlsx` and add:

**Content Calendar tab** — new row:
- Post # (next sequential number)
- Date (the recommended post date)
- Title (script name)
- Content Type / Pillar (from the script header)
- Virality Score (from the virality check)
- Introspection # (from the package)
- Status: `Scheduled`

**Reel Tracker tab** — new row (columns A–J at minimum):
- #, Video Name, Post Date, Pillar, Virality Score, Music Tier, Introspection #
- Predicted Views, Predicted Saves, Predicted Shares (from virality check calibration)
- Leave blue actual-data columns blank — fill in after posting

This keeps the tracker live and prevents content from being created without a corresponding performance record.
