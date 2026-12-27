# Channel Health Audit

Comprehensive channel health audit across four dimensions — Technical SEO, Performance,
Content Strategy, Monetisation — synthesized into a scored report card with prioritised fixes
and a 30-day action plan.

## Inputs Required

**Required:** channel URL or @handle · channel niche · channel size tier (Nano <1K, Micro
1K-10K, Small 10K-100K, Mid 100K-500K, Large 500K-1M, Mega 1M+) · primary goal (growth,
monetisation, authority, community, or hybrid).

## Map-Reduce Architecture (2×2 batching — hard limit)

**Never spawn more than 2 agents at once.** The old 4-simultaneous design is gone. Run two
batches of two, merging between them.

### Coordinator Brief (≤1,500 tokens — emit this to every worker)

```
CHANNEL: [name/handle] | NICHE: [niche] | TIER: [tier] | GOAL: [goal]
ARCHETYPE: [type from channel_profiles.yaml]
DATA: [channel metadata, recent video list with views/likes/comments/duration/date]
YOUR DIMENSION: [one of the four] | LOAD ONLY THESE SLICES: [your two files]
RETURN: score (A-F) with a benchmark citation per grade, findings as bullets, top 3 fixes with
        problem / benchmark gap / action / expected result. Mark estimates as [estimated] or
        [data unavailable].
CONSTRAINT: max 1,200 tokens. Cite benchmarks by name, never invent numbers.
```

### Batch 1 (2 agents) → Merge 1 → Batch 2 (2 agents) → Merge 2

| Agent | Dimension | Loads |
|-------|-----------|-------|
| A | Technical SEO | `references/seo/titles-keywords.md`, `references/seo/description-chapters.md` |
| B | Performance | `references/analytics/metrics-hierarchy.md`, `references/analytics/impressions-funnel.md` |
| C | Content Strategy | `references/algorithm/promotion-cadence.md`, `references/strategy/content-mix.md` |
| D | Monetisation | `references/monetization/ypp-compliance.md`, `references/monetization/rpm-cpm.md` |

**Merge 1** (after A+B): fill the score card's first two rows; note any conflict, especially
where a metadata fix (A) would change the funnel diagnosis (B).
**Merge 2** (after C+D): reconcile against Merge 1, resolving conflicts by impact on the stated
primary goal.

### Worker scopes

- **A — Technical SEO** (last 20 videos): title keyword placement and length, description
  structure (first 150 chars, links, hashtags), tag coverage, chapter presence and keyword
  density, hashtag usage, thumbnail text inferred from titles, metadata completeness.
- **B — Performance** (channel + per-video): CTR vs niche benchmarks, AVD vs the 40%
  deprioritisation threshold, funnel efficiency, traffic source distribution, subscriber
  conversion, 48h velocity if inferrable.
- **C — Content Strategy** (last 30-60 days): cadence vs tier recommendation, niche consistency
  vs topic drift, series vs standalone ratio, playlist structure, evergreen vs trending balance.
- **D — Monetisation** (channel posture): YPP eligibility and tier, stream diversification, RPM
  vs niche benchmarks, sponsorship readiness, affiliate/product gaps, membership utilisation.

## References

Workers load only their two slices above; the coordinator needs none — it merges and scores.
Numbers the coordinator may need directly: grep `references/data/benchmarks.yaml`. Archetype for
context-aware benchmarking: `templates/channel_profiles.yaml` → matching profile (`dna`,
`benchmarks`, `cadence` only).

Do **not** load `references/seo-playbook.md`, `references/analytics-guide.md`,
`references/algorithm-guide.md`, or `references/monetization-guide.md`; all superseded.

**Data retrieval:** default path is `references/integrations/fallbacks.md` — run
`execution/fetch_channel_data.py` (~16 quota units). When DataForSEO is available, batch keywords
and expect ~$0.04 (8-15 calls): SERP positioning per video topic, video info for tags and
engagement ratios, volume on title-extracted keywords for demand coverage, and bulk difficulty
for achievability at this authority level. Parameters: `references/integrations/dataforseo.md`.

## Execution Steps

1. **Collect channel data** via `execution/fetch_channel_data.py`; capture channel metadata,
   recent video list, and available public metrics.
2. **Detect the archetype**; pull that profile's `dna`, `benchmarks`, and `cadence`.
3. **Emit the coordinator brief** (≤1,500 tokens).
4. **Run Batch 1** (A and B in parallel), merge into the Technical SEO and Performance rows.
5. **Run Batch 2** (C and D in parallel), merge and resolve conflicts against Merge 1,
   prioritising impact on the stated primary goal.
6. **Calibrate scores** against the loaded benchmarks — no score without a justification.
7. **Generate the action plan**: rank fixes by impact (high/medium/low) × effort (quick win/
   moderate/heavy lift). The 30-day plan front-loads high-impact quick wins.

**Fallback:** if the Agent tool is unavailable, run all four dimensions inline in the order
A → B → C → D and note the substitution.

## Output Template

```
## Executive Summary

[Exactly three sentences. 1: current position and strongest asset. 2: the single biggest
bottleneck limiting growth. 3: the highest-leverage change available right now.]

## Score Card

| Dimension | Score | Rationale |
|-----------|-------|-----------|
| Technical SEO | [A-F] | [One-line justification citing a specific benchmark] |
| Performance | [A-F] | [as above] |
| Content Strategy / Monetisation | [A-F] / [A-F] | [as above] |
| **Overall** | **[A-F]** | **[Weighted average explanation]** |

## Top 3 Critical Fixes

### N. [Fix Title] — Impact: [High/Critical]
- **Problem**: [specific issue with data point]
- **Benchmark gap**: [current metric] vs [named benchmark]
- **Action**: [exact steps]
- **Expected result**: [projected improvement with timeframe]

*(3 fixes)*

## 30-Day Action Plan

- **Week 1 — Quick Wins**: [actions with measurable outcomes]
- **Week 2 — Foundation Fixes**: [actions]
- **Week 3 — Optimization**: [actions]
- **Week 4 — Measurement & Adjustment**: [review metrics and adjust]

## 90-Day Growth Projection

| Metric | Current (Est.) | 30-Day | 60-Day | 90-Day |
|--------|---------------|--------|--------|--------|
| Monthly views / Subscribers | [X] | [Y] | [Z] | [W] |
| Avg CTR / Avg AVD | [X%] | [Y%] | [Z%] | [W%] |
| Est. Monthly Revenue | [X] | [Y] | [Z] | [W] |

*Assumes consistent implementation and [X uploads/week] cadence.*

## Detailed Worker Reports

Full output from A (Technical SEO), B (Performance), C (Content Strategy), D (Monetisation).
```

## Quality Criteria

- Every letter grade cites a specific benchmark by name
- Executive summary is exactly 3 sentences
- All 30-day actions are specific and measurable — no "improve thumbnails"
- Growth projections conservative, grounded in current trajectory plus benchmark improvement rates
- Top 3 fixes ranked strictly by impact, not ease
- No contradictions across the four reports — conflicts resolved during merge
- Channel size tier influences every benchmark; never compare a 5K channel against 500K figures
- Anything unavailable or estimated is marked `[estimated]` or `[data unavailable]`
- **Never exceed 2 concurrent agents** — verify batch boundaries before spawning
