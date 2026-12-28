# Analyze

Interprets raw channel analytics — screenshots, CSV exports, or described metrics — into a
structured diagnosis of channel health with a prioritised action plan. Maps data points to
algorithm signals, identifies funnel leaks, classifies retention patterns, and produces a
maximum of 5 high-impact actions.

## Inputs Required

- **Channel analytics data** (any format): YouTube Studio screenshots, CSV/spreadsheet, or
  described metrics (views, CTR, watch time, retention %, traffic sources, subscriber changes,
  revenue)
- **Time period** (optional): date range (defaults to last 28 days)
- **Channel niche** (optional): for benchmarking against niche averages
- **Specific concerns** (optional): areas needing focused attention

## References (load slices, not whole guides)

| Need | Load |
|------|------|
| Metrics hierarchy, vanity metrics, traffic source health, channel health thresholds | `references/analytics/metrics-hierarchy.md` (484 tok) |
| Impressions funnel phases and the diagnostic matrix | `references/analytics/impressions-funnel.md` (217 tok) |
| Retention graph pattern classification and fixes | `references/scripting/graphs-ctas.md` → `## Retention Graph Diagnosis` |
| Niche RPM benchmarks for revenue analysis | `references/monetization/rpm-cpm.md` (365 tok) |
| API metric names, dimensions, and limits | `references/analytics/youtube-apis.md` (364 tok) |
| Numbers only | Grep `references/data/benchmarks.yaml` for `ctr`, `retention`, `impressions_funnel`, `cpm_rpm` |

Do **not** load `references/analytics-guide.md` or `references/algorithm-guide.md`; both are
superseded.

**Data retrieval:** default path is `references/integrations/fallbacks.md` — the user's own
data plus free-web-search for contextual benchmarks. `execution/fetch_video_analytics.py` (~5 quota
units, OAuth, own channel only) when credentials exist. When DataForSEO is present, expect
~$0.008 (2-4 calls):

**DataForSEO** (when present, ~$0.008 / 2-4 calls): SERP presence for key videos
(`serp_youtube_organic_live_advanced` — low views with no SERP presence = SEO problem; top-5 SERP
with low views = keyword demand problem) · video deep-dive for metadata, engagement, tags
(`serp_youtube_video_info_live_advanced`) · keyword demand validation
(`dataforseo_labs_google_keyword_overview` — low-demand keywords explain low search traffic).

## Parallel Agents

Not required. Execute sequentially.

## Step-by-Step Execution

1. **Load the slices** above.
2. **Extract all available metrics**, normalised to one format regardless of input type.
3. **Build the funnel diagnosis**: Impressions → CTR → Views → Watch Time. Calculate each
   conversion step, find the biggest drop-off, cross-reference the CTR and watch-time
   benchmarks. Use the diagnostic matrix to name the failure mode (high impressions + low CTR =
   thumbnail/title; high CTR + low AVD = clickbait signal; low impressions + high CTR = too
   niche).
4. **Classify retention graph patterns** where retention data exists, using the reference's
   names: sharp cliff (hook failure), steady decline (normal), mid-video valley (pacing),
   spikes/bumps (rewatch moments), suspension bridge (open loops), sawtooth (pattern
   interrupts). Give timestamps where visible.
5. **Analyse traffic source distribution**: percentage per source, flag over-reliance above 60%
   from a single source, and map to algorithm signals — is YouTube actively recommending this
   channel? Cross-reference SERP presence when DataForSEO is available to explain search share.
6. **Identify performance outliers**: best and worst by views, CTR, watch time; extract the
   topic, format, length, thumbnail style, title structure, and timing patterns behind each.
7. **Revenue analysis** when revenue data exists: compare channel RPM to niche benchmarks and
   identify which video types earn disproportionately more, and why.
8. **Synthesise** into a priority action list of maximum 5 items, ranked by impact-to-effort.

## Output Template

```markdown
## Channel Analytics Report

**Period**: [Date range]
**Data sources**: [Screenshots / CSV / Described metrics]

### 1. Funnel Diagnosis

| Stage | Value | Benchmark | Status |
|-------|-------|-----------|--------|
| Impressions | [N] | — | [Trend: up/down/flat] |
| CTR | [X%] | [Niche avg: Y%] | [Above/Below/At benchmark] |
| Views | [N] | — | [Trend] |
| Avg Watch Time | [M:SS] | — | [Trend] |
| Avg % Viewed | [X%] | [Niche avg: Y%] | [Above/Below] |

**Primary funnel leak**: [stage with the biggest drop-off]
**Diagnosis**: [why this leak is happening — specific, evidence-based]

### 2. Retention Patterns

| Video | Pattern Type | Key Moment | Interpretation |
|-------|-------------|------------|----------------|
| "[Title]" | [Cliff/Valley/Bump/Suspension bridge/Sawtooth/Steady decline] | [Timestamp] | [What happened and why] |

**Recurring pattern**: [call out if multiple videos share the same issue]
**Fix**: [specific action for the dominant pattern]

### 3. Traffic Source Health

| Source | Share | Trend | Health Signal |
|--------|-------|-------|---------------|
| Browse Features | [X%] | [Up/Down/Flat] | [Algorithm actively recommending / not recommending] |
| YouTube Search | [X%] | ... | ... |
| Suggested Videos | [X%] | ... | ... |
| External | [X%] | ... | ... |
| Shorts Feed | [X%] | ... | ... |

**Over-reliance warning**: [flag any source above 60%]
**Algorithm health**: [is YouTube pushing this channel?]

### 4. Content Performance Outliers

**Top performers**: `Video | Views | CTR | Watch Time | Why It Worked`
**Underperformers**: same columns, with "Why It Underperformed"

**Patterns**: [common traits of winners vs losers — topic, format, length, thumbnail, timing]

### 5. Revenue Analysis
*(only if revenue data is provided)*

| Metric | Value | Niche Benchmark |
|--------|-------|-----------------|
| Channel RPM | $[X.XX] | $[Y.YY] |
| Monthly Revenue | $[N] | — |
| Top Earning Video | "[Title]" — $[N] | — |

**High-RPM content types**: [formats/topics earning disproportionately more]
**Revenue opportunity**: [untapped potential given current traffic]

### 6. Priority Action List

| # | Action | Why | How to Measure | Timeline |
|---|--------|-----|----------------|----------|
| 1 | [Highest impact action] | [Evidence from data] | [Specific metric] | [This week / This month] |

*(max 5, ordered by expected improvement per hour of effort)*
```

## Quality Criteria

- Every diagnosis tied to specific data points, never generic advice
- The funnel diagnosis names exactly one primary leak, with evidence
- Retention patterns use the classification names from the loaded reference
- Traffic source percentages sum to approximately 100%
- Over-reliance warnings trigger at 60%+ from a single source
- Outlier analysis explains WHY, not just WHAT
- Action list capped at 5 items — no padding with low-impact actions
- Each action includes a measurable outcome and a timeline
- Revenue analysis uses realistic niche RPM benchmarks from the loaded slice
- If data is incomplete, state what is missing and how it limits the analysis
