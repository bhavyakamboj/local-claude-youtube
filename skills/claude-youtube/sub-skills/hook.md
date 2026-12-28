# First-30-Second Hook Writer

Generates five distinct hook variants for a video's opening 30 seconds, each using a
different psychological mechanism, rated for drop-off risk and optimised traffic source.

## Inputs Required

| Input | Required | Description |
|-------|----------|-------------|
| Topic | Yes | Video subject matter |
| Channel niche | Yes | Content category (tech, fitness, finance, etc.) |
| Hook style preference | No | Bias toward a specific style |
| Channel size | No | Calibrates the decision guide (default: small) |
| Video format | No | Long-form, Short, tutorial, commentary (default: long-form) |

## References (load slices, not whole guides)

| Need | Load |
|------|------|
| Hook structure, benchmarks, promise delivery | `references/scripting/hooks-benchmarks.md` (475 tok) — read the `## Hook Structure (First 30 Seconds)`, `## Hook Benchmarks`, and `## Deliver on the Promise Immediately` sections |
| Pattern interrupt types, hook window by format | `references/scripting/retention-patterns.md` → `## Pattern Interrupts` and `## Optimal Video Length by Format` |
| Channel-archetype hook style + delivery window | `templates/channel_profiles.yaml` → the matching profile's `hook` block |
| Hook benchmark numbers only | Grep `references/data/benchmarks.yaml` for `hook_benchmarks` (under `retention:`) |

Do **not** read `references/retention-scripting-guide.md`; it is superseded.

**Data retrieval:** default path is `references/integrations/fallbacks.md` (yt-dlp →
execution scripts → free-web-search → manual). When DataForSEO is available, its `## Sub-Skill ->
DataForSEO Module Mapping` table names the modules this skill uses; top-ranking video titles
for the keyword come from `serp_youtube_organic_live_advanced`.

## Parallel Agents

Not required. Single sequential workflow.

## Execution Steps

1. **Load the slices** listed above. Do not load any other reference.
2. **Analyse the topic**: core tension, surprising angle, common misconception, emotional
   stakes, audience pain point.
3. **Generate 5 hook variants**, each a complete 30-second script (~75 words at spoken pace).
4. **Rate each hook**: drop-off risk, optimal traffic source, psychological mechanism.
5. **Build the decision guide**: map hook types to channel sizes and content types.
6. **Apply preference weighting**: if a style preference was given, note which variant aligns
   and explain the tradeoff of preferred vs recommended.

## Output Template

```
## Topic Analysis

- **Core tension**: [fundamental conflict or question]
- **Surprising angle**: [what most people get wrong]
- **Audience pain point**: [problem viewers are solving]
- **Emotional stakes**: [what they gain or lose]

---

## Hook Variant N: [Type]

**Mechanism**: [Name] — [one sentence on how it works]

> [Full 30-second spoken script, ~75 words]
> [Line 1: the opening move]
> [Lines 2-3: credibility or intensification]
> [Lines 4-5: pivot to promise]

- **Word count**: [X] (~30 seconds)
- **Drop-off risk**: [Low/Medium/High] — [one-sentence justification]
- **Optimized for**: [Browse/Search/Suggested] — [why this traffic source]
- **Best when**: [scenario]
- **Avoid when**: [scenario where it backfires]

---

(Repeat for all five variants, in this order.)

## Decision Guide

### By Channel Size
| Channel Size | Recommended Hook | Reasoning |
|-------------|-----------------|-----------|
| Nano (<1K) | [Type] | [Why] |
| Micro (1K-10K) | [Type] | [Why] |
| Small (10K-100K) | [Type] | [Why] |
| Mid (100K-500K) | [Type] | [Why] |
| Large (500K+) | [Type] | [Why] |

### By Content Type
| Content Type | Primary Hook | Secondary Hook | Avoid |
|-------------|-------------|----------------|-------|
| Tutorial/How-to | [Type] | [Type] | [Type + why] |
| Commentary/Opinion | [Type] | [Type] | [Type + why] |
| Review | [Type] | [Type] | [Type + why] |
| Entertainment | [Type] | [Type] | [Type + why] |
| Educational | [Type] | [Type] | [Type + why] |
| Vlog | [Type] | [Type] | [Type + why] |

### By Traffic Source Goal
| Traffic Source | Best Hook Types | Why |
|---------------|----------------|-----|
| Search | [Types] | [Explanation] |
| Browse/Home | [Types] | [Explanation] |
| Suggested | [Types] | [Explanation] |

## Recommendation

**For this video**: [variant number and name] — [2-sentence justification from topic,
niche, channel context]

**Runner-up**: [second choice] — [when to use it instead]
```

### The Five Variants

| # | Type | Mechanism | Opening move |
|---|------|-----------|--------------|
| 1 | Shock/Contradiction | Cognitive dissonance — a counterintuitive claim conflicts with existing belief, creating an information gap | Confident counterintuitive claim, no hedging |
| 2 | Problem-Agitation | Pain amplification — names a recognised problem, intensifies it, offers the video as relief | "You've tried X and it didn't work" |
| 3 | Story-Open | Narrative transportation — drops the viewer mid-scene, engaging story processing that resists disengagement | In medias res, no setup |
| 4 | Curiosity-Gap | Information gap theory — reveals enough to make the viewer aware of what they don't know | Tease the answer without giving it |
| 5 | Social Proof | Authority bias + stakes — leads with credibility, then pivots to what's at stake | Specific result, number, or proof point |

## Quality Criteria

- Each hook is a complete, speakable 30-second script: ~75 words (65-85 acceptable)
- All five types represented: Shock/Contradiction, Problem-Agitation, Story-Open,
  Curiosity-Gap, Social Proof
- Each hook names its psychological mechanism with a one-sentence explanation
- Drop-off risk ratings justified, not arbitrary
- Traffic source recommendations align with the loaded reference principles
- Decision guide covers all channel sizes AND all six content types
- No two hooks share an opening structure or first-sentence pattern
- Natural spoken language, not written prose
- The curiosity-gap hook must NOT give away the answer within 30 seconds
- The story-open hook starts in medias res — never "Let me tell you about a time when..."
- Never open with "Hey guys welcome back" — a measurable retention killer
