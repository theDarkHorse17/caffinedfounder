# Skill: /script — Draft a Video Script

## Trigger
User types `/script` or asks to write a script for a topic or premise.

## Purpose
Draft a complete video script for @caffinedfounder following the project's structure, voice, and philosophical pillars. Produces a finished draft ready for review, not a rough outline.

## Files to Load Before Starting
1. `persona.md` — voice, tone, signature beliefs
2. `philosophy.md` — pillars and content angles to draw from
3. `content.md` — script structure, voice rules, content missions

## Inputs
- A one-line premise OR a topic/pillar name
- Optional: target length (default is 60-second Reel = 150–300 words)

## Process
1. Confirm the premise maps to at least one philosophy pillar from `philosophy.md`
2. Confirm it serves at least one content mission from `content.md`
3. Write the script using the skeleton:
   ```
   HOOK       — 3–8 words. Statement, not a question. Creates a gap.
   TENSION    — Expand the idea. Real, specific, personal. Why does it matter?
   FLIP       — The counterintuitive turn. Where the philosophy lands.
   CLOSE      — A truth or provocation to carry. Never generic advice or CTA.
   ```
4. Run voice check against these rules (from `content.md`):
   - Starts with a statement, not a question
   - No hedging ("I think maybe..." → cut)
   - Speaks to one specific person
   - Short sentences for impact, longer for expansion
   - Does not end on advice — ends on truth or provocation

## Output
- Full script with sections clearly labelled (HOOK / TENSION / FLIP / CLOSE)
- Word count
- Which philosophy pillar(s) it draws from
- Which content mission(s) it serves
- Save location: `scripts/drafts/[slug].md`

## Voice Guardrails
- Raw, unfiltered, unapologetic — not polished
- No toxic positivity, no bro-motivational energy, no victim framing
- Protagonist energy — he narrates life like the main character of a story worth watching
