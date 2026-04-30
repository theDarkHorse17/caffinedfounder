# Skill: /weekly-review — Sunday Analytics Review

## Trigger
User types `/weekly-review` or asks to do the weekly review.

## Purpose
Run the structured Sunday review habit from `growth.md`. Log the findings, update the Topics Bank, and flag if the follower trajectory is off-pace for the milestone in `goal.md`.

## Files to Load Before Starting
1. `growth.md` — weekly review habit steps, analytics to track, milestone targets
2. `goal.md` — milestone table (to calculate pace)
3. `content.md` — Topics Bank to update

## Inputs (prompt the user for these)
Ask the user for:
1. Current follower count
2. Top 1–2 posts this week (by reach and saves) — title or description
3. What made those posts work (their observation)
4. Any new ideas that came from comments or engagement
5. Any format or topic that flopped — what did not land

## Process
1. Calculate pace: Is current follower count on track for the next milestone in `goal.md`?
   - If behind: flag clearly and suggest adjustment
   - If on track: confirm and note
2. Identify patterns from the top posts
3. Log everything in a dated review file
4. Update Topics Bank in `content.md` based on what worked and new ideas

## Output — Three Actions

### 1. Create `analytics/YYYY-MM-DD.md`
```markdown
# Weekly Review — [DATE]

## Follower Count
Current: [n]
Next milestone: [milestone] by [date]
Pace status: [On track / Ahead / Behind — X followers off pace]

## Top Posts This Week
1. [Post description] — [what made it work]
2. [Post description] — [what made it work]

## What Did Not Land
[Format or topic that underperformed — brief note]

## New Ideas from Engagement
[Ideas surfaced from comments or DMs]

## Adjustments for Next Week
[Content plan tweaks based on findings]
```

### 2. Update `content.md` Topics Bank
- Move ideas from "Raw Ideas" to "Ready to Script" if engagement validated the angle
- Add new ideas from comments to "Raw Ideas"
- Move completed topics to "Done" with the date

### 3. Update `analytics/content-distribution-tracker.xlsx`
This is mandatory on every weekly review. No exceptions.

**Dashboard tab:**
- Cell C6 (blue) → enter the current real follower count

**Reel / Carousel / Caption Tracker tabs:**
- For every post that went live this week: enter final actuals in the blue cells
  - Views, Likes, Comments, Saves, Shares, Watch Time %, Follower Gain
  - Rates (Like Rate, Save Rate, Share Rate etc.) calculate automatically

**Rankings tab:**
- If any post's actual performance is significantly above or below its virality-score rank, note it in the Notes column
- This is how you calibrate the virality scoring system over time

**Content Calendar tab:**
- Confirm all posted content shows Status = `Posted`

## Pace Calculation Guide
Use `goal.md` milestone table:
| Milestone | Target Date | Followers |
|-----------|------------|-----------|
| Foundation | May 2026 | ~500 |
| Early traction | Aug 2026 | ~2,500 |
| Mid-point | Oct 2026 | ~5,000 |
| Final push | Dec 2026 | ~10,000 |

Calculate weekly followers needed: (next milestone followers - current) ÷ weeks remaining.
