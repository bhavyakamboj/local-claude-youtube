# Retention-Engineered Script

Generates a full video script engineered for retention: hook-promise-stakes opening,
pattern interrupts, forward hooks, and strategic CTAs, calibrated to target length and
audience type.

## Inputs Required

| Input | Required | Description |
|-------|----------|-------------|
| Topic | Yes | Video subject |
| Target length | Yes | Desired duration, minutes |
| Channel type | Yes | Educational, entertainment, vlog, review, tutorial |
| Audience persona | Yes | Who is watching (age, knowledge level, why they clicked) |
| Key points | Yes | Core information/arguments, as bullets |
| Tone | No | Casual, professional, energetic, conversational (default: conversational) |
| CTA goal | No | Subscribe, product, community, custom (default: subscribe) |

## References (load slices, not whole guides)

| Need | Load |
|------|------|
| Hook structure, viewer loss, promise | `references/scripting/hooks-benchmarks.md` → `## Viewer Loss Data`, `## Hook Structure`, `## Deliver on the Promise Immediately` |
| Interrupts, energy, length by format | `references/scripting/retention-patterns.md` → `## Pattern Interrupts`, `## Energy Patterns`, `## Optimal Video Length by Format` |
| Graph diagnosis, CTA timing, open loops | `references/scripting/graphs-ctas.md` → `## Retention Graph Diagnosis`, `## CTA Placement & Conversion` |
| Archetype hook style, length target | `templates/channel_profiles.yaml` → profile's `hook`, `cadence` blocks |
| Threshold numbers only | Grep `references/data/benchmarks.yaml` for `retention`, `video_length` |

Do **not** read `references/retention-scripting-guide.md` or `references/algorithm-guide.md`;
both superseded. Load `references/algorithm/promotion-cadence.md` only if asked why retention
affects distribution.

**Data retrieval:** default path is `references/integrations/fallbacks.md`. Use
`execution/fetch_transcript.py` (1-2 quota units) when modelling an existing video's script.

## Parallel Agents

Not required. Single sequential workflow.

## Execution Steps

1. **Load the slices** listed above.
2. **Calculate structure** from target length: Hook 0:00-0:30 · Intro 0:30-2:00 · Mid-CTA at
   the ~25% mark · Retention re-hook at ~60% · Outro = final 60 seconds. Remaining time is
   divided among content blocks.
3. **Map key points to chapters**, ordered by engagement potential — strongest points early
   and late, weaker points mid-script surrounded by pattern interrupts.
4. **Write the hook block**: 3-part hook (Grab, Promise, Stakes) targeting >70% retention at
   the 30-second mark.
5. **Write the intro**: bridge hook → content. Context, stakes, viewer outcome.
6. **Write content blocks**: each opens with a pattern interrupt, delivers value, ends with a
   micro-summary and a forward hook.
7. **Insert pattern interrupts** every 60-90 seconds, each tagged with its type.
8. **Place CTAs**: soft mid-CTA at ~25%, hard CTA in the outro. Never place the only CTA at
   the end — only 16% of viewers reach the final 10%.
9. **Write outro**: hard CTA, end screen cue, next-video tease.
10. **Annotate retention risks**: scan for drop-off danger zones, mark each with a warning and
    mitigation.
11. **Add pacing notes** as editor directions throughout.

## Output Template

```
## Script Metadata

- **Topic**: [topic]
- **Target length**: [X] minutes ([Y] words at ~150 words/minute)
- **Channel type**: [type]
- **Audience**: [persona summary]
- **Estimated word count**: [total]

---

## HOOK (0:00 — 0:30) | Target: >70% retention at 0:30

### Grab (0:00 — 0:05)
[Opening line — the single most important sentence in the video]
[PACING: Deliver fast. No intro graphics. Start mid-thought or mid-action.]

### Promise (0:05 — 0:15)
[Specific, tangible outcome the viewer gets]

### Stakes (0:15 — 0:30)
[Why it matters. What they lose by clicking away.]

⚠️ RETENTION RISK: [If applicable]

---

## INTRO (0:30 — 2:00) | Context + Credibility

[CAMERA CHANGE]
[Context: why this topic, why now, why from this creator]
[Viewer outcome restatement: "By the end of this video, you'll..."]
[PACING: Moderate. Establish trust but don't linger.]

---

## CONTENT BLOCK N: [Chapter Title] (X:XX — X:XX)

[GRAPHIC: Chapter title card]
[Pattern interrupt: opening line that resets attention]
[Core content — spoken-word style: short sentences, direct address, rhetorical questions]
[B-ROLL CUE: what appears on screen]
[Micro-summary] → [Forward hook: "But that's only half the picture..."]
⚠️ RETENTION RISK: [If applicable]

---

## MID-CTA (~25% mark, approximately X:XX)

[CAMERA CHANGE] [Soft CTA, tied to content just delivered, 10-15 seconds max]
> "If you're finding this useful, hit subscribe — I break down [niche topic] like this every [cadence]."

---

## RETENTION RE-HOOK (~60% mark, approximately X:XX)

[CAMERA CHANGE] [Why the remaining content is the most valuable part]
⚠️ RETENTION RISK: [60% mark is a common drop-off cliff — this must feel like a second hook]

---

## OUTRO (final 60 seconds)

### Hard CTA (15 seconds)
> "[Specific CTA: subscribe, comment a specific thing, check the link in the description]"

### End Screen Cue (15 seconds)
[GRAPHIC: End screen overlay]
> "If you liked this, you'll want to watch [related video topic] — I'll put it right here."
[Point to end screen card position]

### Next Video Tease (15 seconds)
[Brief compelling preview. Create a mini curiosity gap.]

[PACING: Keep energy up through the final second. No "thanks for watching" wind-down.]

---

## Pattern Interrupt Log

| Timestamp | Type | Description |
|-----------|------|-------------|
| X:XX | [CAMERA CHANGE] | [Note] |

**Total pattern interrupts**: [X] | **Average interval**: [X] seconds

## Retention Risk Map

| Timestamp | Risk Level | Issue | Mitigation |
|-----------|------------|-------|------------|
| X:XX | ⚠️ High | [Description] | [Solution] |

## Editor Notes

- [Pacing guidance for specific sections]
- [Music/sound design suggestions]
- [Cut rhythm recommendations]
- [Thumbnail moment candidates with timestamps]
```

Repeat CONTENT BLOCKS for every chapter assigned in step 3.

## Quality Criteria

- Word count matches target length at ~150 words/minute, within 10% tolerance
- Hook contains all three elements: Grab (0-5s), Promise (5-15s), Stakes (15-30s)
- Pattern interrupts every 60-90 seconds — verify against the interrupt log timestamps
- Every content block ends with BOTH a micro-summary AND a forward hook
- Mid-CTA appears at approximately the 25% mark, not earlier
- Retention re-hook appears at approximately the 60% mark
- Production cue tags use the exact bracket format: `[CAMERA CHANGE]`, `[B-ROLL CUE]`,
  `[GRAPHIC]`, `[SOUND EFFECT]`, `[UNEXPECTED STAT]`
- At least 3 retention risk points identified, each with a mitigation
- Reads as natural spoken language — short sentences, contractions, direct address
- Outro contains no filler ("thanks for watching", "don't forget to") — energy to the final second
- Never open with "Hey guys welcome back"
- Do not pad content to cross the 8-minute mid-roll threshold — retention loss from padding
  costs more than the revenue gain
