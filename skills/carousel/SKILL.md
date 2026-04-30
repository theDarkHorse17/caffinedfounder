---
name: carousel
description: >
  Convert existing @caffinedfounder reel scripts into full carousel production packages with
  slide-by-slide text, design specs (fonts, colours, layout), captions, and hashtags. Use this
  skill whenever the user says "carousel", "turn this into slides", "make a carousel from [script]",
  "carousel version of [reel]", "slide it out", or references converting any reel script into
  a swipeable format. Also trigger when the user mentions carousels in their content calendar,
  asks about repurposing reel content, or wants to create a save-optimised post from an existing script.
---

# /carousel — Convert a Reel Script into a Carousel Production Package

## Purpose

Take a finished reel script (Hook → Tension → Flip → Close) and reshape it into a carousel post
optimised for saves and shares. Carousels give the same idea more room to breathe — each slide
isolates one thought so people screenshot, bookmark, and send to friends.

The reel gets you reach. The carousel gets you saves. Same idea, two algorithm signals.

---

## Before Starting

Load these files for context:

1. `persona.md` — voice and tone (raw, unfiltered, unapologetic)
2. `philosophy.md` — confirm which pillar the script serves
3. `posts/reels/00-PRODUCTION-STYLE-GUIDE.md` — colour palette and brand consistency

---

## Input

The user provides one of:
- A script filename from `scripts/drafts/` or `scripts/published/`
- A reel production segment filename from `posts/reels/`
- The script content pasted directly

If no specific script is given, ask which one to convert.

---

## Conversion Process

### Step 1: Extract the Core Framework

Read the script and identify:
- The **hook line** — becomes Slide 1
- The **key tension points** — each becomes its own slide
- The **flip/reframe** — this is the carousel's pivot moment (usually slide 5-7)
- The **close line** — becomes the final slide

### Step 2: Decide Slide Count

Let the content determine the count (5-10 slides):
- Scripts with a single metaphor or binary comparison → 5-7 slides
- Scripts with a progression, list, or multi-step argument → 7-10 slides
- Never pad. If a thought doesn't earn its own slide, it doesn't get one.

### Step 3: Write Each Slide

Rules per slide:
- **One idea per slide.** If you need a comma, you might need two slides.
- **Max 2 lines of text per slide.** Preferably one punchy line.
- **Each slide should hit even if read alone** — people screenshot individual slides.
- **No filler slides.** No "Let me explain...", no "Here's the thing...", no transitions.
- **Slide 1 is a scroll-stopper** — statement, never a question. Polarise or provoke.
- **Last slide is a truth to carry** — something worth saving. Never "follow for more."

### Step 4: Voice Check

Apply the persona filter:
- Raw — says the uncomfortable thing without softening
- Unfiltered — no corporate speak, no qualifiers
- Unapologetic — does not ask permission for beliefs
- Short sentences for impact, longer for expansion
- Starts with a statement, never a question

---

## Design Specifications

### Slide Dimensions
- **Aspect ratio:** 1:1 (1080 x 1080px) — Instagram carousel standard
- **Safe zone:** Keep all text within the centre 80% to avoid edge cropping

### Typography

| Element | Font | Colour | Size | Position |
|---------|------|--------|------|----------|
| Slide 1 (Hook) | Gothic Blackletter | Cream `#F5F0E8` | Large — fills 50%+ of width | Centre frame, vertically centred |
| Body slides (key phrase) | Montserrat Bold | White `#FFFFFF` | Medium-Large | Centre frame |
| Body slides (supporting line) | Montserrat Regular | White `#FFFFFF` at 80% opacity | Medium | Below key phrase, 16px gap |
| Last slide (Close) | Gothic Blackletter | Cream `#F5F0E8` | Large | Centre frame |
| Slide number | Montserrat Light | White `#FFFFFF` at 40% opacity | Small (12px) | Bottom-right corner |

### Background

| Slide Type | Background | Notes |
|------------|-----------|-------|
| Slide 1 (Hook) | Deep navy `#0A1628` or your blue curtain photo | Dark = text pops. Photo option adds personal touch |
| Body slides | Alternating: Dark charcoal `#1A1A2E` and Deep navy `#0A1628` | Subtle alternation creates rhythm without distraction |
| Pivot slide (Flip) | Slightly lighter: `#2D2D44` | Visual signal that the energy is shifting |
| Last slide (Close) | Same as Slide 1 — Deep navy `#0A1628` | Bookend effect. Feels intentional. |

### Accent Rules
- **Bold one key word or phrase per slide** — the word the eye should land on first
- Use Muted Gold `#C4A35A` sparingly (max 1-2 slides) for the single most important word in the carousel
- Never use bright red or bright yellow (brand rule)
- Swipe indicator dots: White `#FFFFFF` at 30% opacity, bottom-centre

### Layout Patterns

**Pattern A — Single Line (most slides):**
```
[                          ]
[                          ]
[     KEY PHRASE HERE      ]
[                          ]
[                          ]
[                       1/7]
```

**Pattern B — Two Lines (when needed):**
```
[                          ]
[     KEY PHRASE HERE      ]
[     supporting line      ]
[                          ]
[                          ]
[                       3/7]
```

**Pattern C — Hook/Close (first and last):**
```
[                          ]
[   GOTHIC BLACKLETTER     ]
[   HOOK OR CLOSE LINE     ]
[                          ]
[                          ]
[                       1/7]
```

---

## Caption Format

Use the same template as reels, adapted:

```
[One-line caption — from the FLIP or CLOSE, the most quotable line]

Introspection [X]/365

[Engagement prompt — a question that invites saves or debate]

Save this if [specific reason to bookmark]. Share with someone who [specific person].

#[5 hashtags using the rotation rules: 1 large, 2 medium, 2 small]
```

The extra "Save this if..." line is carousel-specific — it tells people what to do with the post.
Carousels live and die on save rate, so make the save CTA explicit but not desperate.

---

## Output Format

```markdown
# CAROUSEL: [Title]
**Source Script:** `scripts/drafts/[filename].md`
**Pillar:** [Philosophy pillar]
**Slide Count:** [N]
**Introspection #:** [X]/365

---

## SLIDE 1 — HOOK
**Text:** [The scroll-stopper line]
**Font:** Gothic Blackletter
**Colour:** Cream `#F5F0E8`
**Background:** Deep navy `#0A1628`
**Layout:** Pattern C — centred, large

## SLIDE 2
**Text:** [Line]
**Bold word:** [which word gets emphasis]
**Font:** Montserrat Bold
**Colour:** White `#FFFFFF`
**Background:** Dark charcoal `#1A1A2E`
**Layout:** Pattern A

## SLIDE 3
**Text:** [Line]
**Bold word:** [which word gets emphasis]
**Font:** Montserrat Bold
**Colour:** White `#FFFFFF`
**Background:** Deep navy `#0A1628`
**Layout:** Pattern A

[... continue for all slides ...]

## SLIDE [N] — CLOSE
**Text:** [The truth to carry]
**Font:** Gothic Blackletter
**Colour:** Cream `#F5F0E8`
**Background:** Deep navy `#0A1628`
**Layout:** Pattern C — centred, large

---

## CAPTION (copy-paste ready)

```
[Caption text with engagement prompt and hashtags]
```

---

## DESIGN NOTES
- [Any carousel-specific production notes — e.g., "Slide 4 could use gold accent on 'fragility'"]
- [Notes on which slides are most screenshot-worthy]
- [Save-trigger analysis — why would someone bookmark this?]
```

---

## After Completing

1. Save the output to `posts/carousels/[slug].md`
2. Confirm the save path with the user
3. If a matching reel exists in `posts/reels/`, note the cross-reference (same idea, two formats)

---

## Quality Checklist

Before delivering, verify:
- [ ] Slide 1 would stop someone mid-scroll (polarising or curiosity-gap)
- [ ] No slide has more than 2 lines of text
- [ ] Every slide hits independently (screenshot test)
- [ ] The flip/pivot moment has a visual signal (lighter background)
- [ ] Last slide is worth saving on its own
- [ ] Voice is raw, unfiltered — no hedging anywhere
- [ ] Caption includes explicit save CTA
- [ ] Hashtags follow the 1-large, 2-medium, 2-small rotation
- [ ] Total slide count feels earned — no padding
