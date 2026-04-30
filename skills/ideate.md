# Skill: /ideate — Generate Content Ideas

## Trigger
User types `/ideate` or asks for content ideas, angles, or premises.

## Purpose
Generate a batch of on-brand content premises grounded in the actual philosophy pillars and content angles defined in the project files. Not random ideas — ideas that fit the character.

## Files to Load Before Starting
1. `philosophy.md` — 6 pillars, each with pre-built content angles
2. `content.md` — content pillars, Topics Bank (to avoid duplicates), what NOT to post
3. `persona.md` — voice and signature beliefs for filtering

## Inputs
- Optional: a specific pillar to focus on (Ownership, Zero Blame, Self as Origin Point, First Principles, Fun as North Star, Absurdist Takes)
- Optional: a format preference (Reel, Carousel, Single image)
- If no input: generate across all pillars

## Process
1. Check `content.md` Topics Bank — do not repeat ideas already listed
2. For each idea generated:
   - Root it in a specific pillar from `philosophy.md`
   - Frame it as a one-line premise ("The take in one sentence")
   - Tag it with the content mission it serves (feel seen / shift a belief / prompt action / strong reaction)
   - Flag if it sits in one of the productive tensions from `philosophy.md`
3. Default output: 8–10 premises

## Output
A numbered list. Each entry:
```
[n]. [One-line premise]
     Pillar: [pillar name]
     Mission: [content mission]
     Tension: [yes/no — if yes, which tension]
     Format suggestion: [Reel / Carousel / Image]
```

## After Generating
- Ask user which ideas to keep
- Add approved ideas to the "Ready to Script" section of the Topics Bank in `content.md`
- Move ideas the user skips to "Raw Ideas" in the Topics Bank (not wasted — just not ready)
