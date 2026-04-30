# Skill: /persona-update — Update the Persona

## Trigger
User types `/persona-update` or asks to update the persona after a script, audience reaction, or tone shift.

## Purpose
Keep `persona.md` current. The persona is a living document — it should reflect who @caffinedfounder *is right now*, not who he was at launch. This skill reviews the current state and proposes specific, targeted edits.

## Files to Load Before Starting
1. `persona.md` — current state in full
2. `philosophy.md` — to check consistency with intellectual pillars
3. `content.md` — to check consistency with voice rules

## Inputs (prompt the user for the trigger)
Ask the user what prompted the update — one or more of:
1. A new recurring belief or angle surfacing in recent scripts
2. Audience reactions revealing what resonates (comments, saves, shares, DMs)
3. A shift in the character's tone, energy, or focus
4. A new story or experience that defines the character further

## Process
1. Read the full current `persona.md`
2. Identify the specific section(s) affected by the new information:
   - Who Is @caffinedfounder? (opening description)
   - Core Motto
   - The Arc (Maslow framework)
   - Dreams & Ambitions
   - Voice & Tone
   - Signature Beliefs
3. Draft the proposed edit — specific text, not vague suggestions
4. Check the proposed edit against `philosophy.md` for consistency
5. Present the diff to the user: what changes, what stays
6. Only write to `persona.md` after user confirms

## Output — Before Writing
Show the user:
```
PROPOSED CHANGE TO: [section name]

CURRENT:
[existing text]

PROPOSED:
[new text]

REASON:
[why this reflects the new information]
```

If multiple sections need updating, show each one separately before writing anything.

## After User Confirms
- Apply the approved edits to `persona.md`
- Check `philosophy.md` and `content.md` for any consistency updates needed (per sync rules in `CLAUDE.md`)
- Note the date and reason in the How the Persona Evolves section at the bottom of `persona.md`
