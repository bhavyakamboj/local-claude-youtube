# Shorts Production Package

Generates a complete Shorts package — concept, script, SEO metadata — optimised for the Shorts
algorithm's signals (Viewed vs Swiped Away, completion, loop rate). Handles standalone concepts
and clips repurposed from long-form, tailored to the goal: growth, monetisation, or funneling to
long-form.

## Inputs Required

- **Channel niche** (string): content category
- **Content idea OR existing long-form video** (string): a new concept, or a video URL /
  description to repurpose
- **Shorts goal** (one of): `growth` | `monetisation` | `long-form funnel`
- **Target audience** (optional): demographic or viewer persona

## References (load slices, not whole guides)

| Need | Load |
|------|------|
| Algorithm funnel, signal hierarchy, view counting, freshness, long-form impact | `references/shorts/algorithm-funnel.md` (613 tok) |
| Format specs, length by type, SEO limits, RPM ranges, repurposing rules | `references/shorts/format-seo.md` (578 tok) |
| Shorts revenue pooling and music-track share | `references/monetization/revenue-streams.md` → `## Shorts Monetisation` only |
| Archetype hook and first-frame treatment | `templates/channel_profiles.yaml` → matching profile's `hook` and `thumbnails` blocks |
| Numbers only | Grep `references/data/benchmarks.yaml` for `shorts` |

Do **not** load `references/shorts-playbook.md`, `references/algorithm-guide.md`, or
`references/monetization-guide.md`; all three are superseded.

**Data retrieval:** default path is `references/integrations/fallbacks.md`. Use
`execution/fetch_transcript.py` (1-2 quota units) when repurposing an existing video — pull the
transcript to find the self-contained "aha" moments.

## Parallel Agents

Not required. Execute sequentially.

## Step-by-Step Execution

1. **Load the slices** above.
2. **Determine format**: for an existing video, identify repurpose-worthy moments (highest
   density of value or emotion in under 60 seconds). For a standalone idea, design the concept.
3. **Design the hook** (first 1-3 seconds) — the single highest-impact element. It must create
   an open loop, pattern interrupt, or immediate curiosity gap.
4. **Write the script** with visual change markers every 3 seconds minimum. Structure: Hook
   (1-3s) → value bomb → loop setup (final 1-2s mirroring the opening frame for seamless replay).
5. **Select length** from the bimodal sweet spots: 13s for punchy hooks and reveals, 50-60s for
   tutorials and storytelling (highest revenue per view). Avoid the 30-45s dead zone unless the
   content demands it.
6. **Write SEO metadata**: title (4-6 words, 20-40 characters, keyword front-loaded),
   description (first 125 characters carry all weight), 3-5 hashtags.
7. **Predict performance** with the Viewed vs Swiped Away framework. Flag anything predicted
   below 60% viewed and suggest fixes.
8. **Calculate monetisation context**: niche Shorts RPM, plus music licensing impact — using one
   licensed track halves the creator's pool share.
9. **If the goal is `long-form funnel`**, design a bridge: verbal CTA, pinned comment, or visual
   teaser driving to a specific long-form video.

## Output Template

```markdown
## YouTube Short: [Working Title]

### Concept Brief
- **Format**: [Standalone / Repurposed from: "Video Title"]
- **Length**: [Xs] — Rationale: [why this length]
- **Goal**: [Growth / Monetisation / Long-Form Funnel]
- **Hook Strategy**: [1-sentence description of the approach]

### Script / Outline

| Timestamp | Visual | Audio / Script | Notes |
|-----------|--------|----------------|-------|
| 0:00-0:01 | [HOOK visual — pattern interrupt] | "[Hook line]" | First frame must stop the scroll |
| 0:01-0:03 | [Visual change] | "[Setup]" | Open loop established |
| 0:03-0:06 | [Visual change] | "[Value point 1]" | |
| 0:XX-0:XX | [LOOP SETUP — mirrors opening] | "[Callback/loop line]" | Seamless replay trigger |

**Total visual changes**: [N] (minimum 1 per 3 seconds)

### SEO Metadata
- **Title**: [4-6 words, 20-40 chars, keyword front-loaded]
- **Description** (first 125 chars matter):
  > [Description text]
- **Hashtags**: #tag1 #tag2 #tag3 [#tag4] [#tag5]

### Performance Prediction
- **Predicted Viewed vs Swiped Away**: [X%] viewed
- **Status**: [PASS: 60%+ / WARNING: below 60% — fix recommended]
- **Risk factors**: [weaknesses]
- **Suggested fixes** (if below 60%): [specific changes]

### Monetisation Context
- **Niche Shorts RPM**: $[X.XX] estimated
- **Music licensing**: [No music / Original sound / Licensed track — 50% revenue share applies]
- **Estimated revenue per 1M views**: $[X]

### Long-Form Funnel Bridge
*(only when goal = long-form funnel)*
- **Target long-form video**: "[Title]"
- **Bridge method**: [Verbal CTA / Pinned comment / Visual teaser / Cliffhanger]
- **CTA script**: "[Exact words to say/show]"
- **Pinned comment text**: "[Comment text with link context]"
```

## Quality Criteria

- Hook completes in 1-3 seconds and creates genuine curiosity or a pattern interrupt
- Visual change markers at minimum every 3 seconds throughout
- Loop setup in the final 1-2 seconds connects logically back to the opening
- Title is 4-6 words, 20-40 characters, primary keyword first
- Description front-loads critical information in the first 125 characters
- Performance prediction justified with specific reasoning, not arbitrary
- RPM estimate realistic for the stated niche
- If music is suggested, the 50% revenue share warning is always included
- Long-form funnel bridge appears only when the goal is `long-form funnel`
- No TikTok watermarks — the algorithm suppresses them
- Output is actionable: a creator could produce the Short from this document alone
