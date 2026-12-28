# Ideate

Generates 10 video ideas ranked by a composite score of search demand, CTR potential,
production feasibility, and niche fit. Each carries a complete brief — keyword analysis,
traffic strategy, hook angle, thumbnail concept, revenue potential — so the creator moves
straight from ideation to production.

## Inputs Required

- **Channel niche** (string): content category
- **Recent top-performing videos** (list, optional): titles and view counts
- **Audience pain points** (list, optional): known problems, frustrations, questions
- **Trending topics** (list, optional): current trends in the niche or culture
- **Competitor top videos** (list, optional): titles and view counts from competitors
- **Content to avoid** (optional): topics or formats to exclude

## References (load slices, not whole guides)

| Need | Load |
|------|------|
| Algorithm signals, testing cascade, promotion thresholds | `references/algorithm/three-systems.md` (682 tok) |
| Keyword research, title rules, video-trigger keywords | `references/seo/titles-keywords.md` → `## Keyword Research Tools`, `## YouTube Search vs Google Search` |
| RPM/CPM tiers by niche | `references/monetization/rpm-cpm.md` (365 tok) |
| Evergreen vs trending, niche positioning | `references/strategy/content-mix.md` → `## Evergreen vs Trending Mix` |
| Numbers only | Grep `references/data/benchmarks.yaml` for `cpm_rpm`, `ctr`, `video_length` |

Do **not** load `references/algorithm-guide.md`, `references/seo-playbook.md`, or
`references/analytics-guide.md`; all superseded.

**Data retrieval:** default path `references/integrations/fallbacks.md` — free-web-search "[niche]
trending topics" plus Google Trends with the YouTube Search filter. **DataForSEO** (when present,
batch all keywords, ~$0.01 / 5-8 calls):

**DataForSEO** (when present, batch all keywords, ~$0.01 / 5-8 calls): trend discovery on 3-5
seeds over 12 months (`kw_data_google_trends_explore`) · keyword ideas and suggestions
(`dataforseo_labs_google_keyword_ideas` / `_suggestions`) · YouTube SERP competition per keyword
(`serp_youtube_organic_live_advanced` — rank count, view counts, mega-channel vs small-creator
dominance, Shorts ratio, title patterns) · real volume and difficulty
(`kw_data_google_ads_search_volume`, `dataforseo_labs_bulk_keyword_difficulty`) · intent mapping
(`dataforseo_labs_search_intent`: informational → search-first, commercial → monetisation).

## Parallel Agents

Not required. Execute sequentially.

## Step-by-Step Execution

1. **Load the slices** above.
2. **Analyse top-performing videos** (if provided) for topic patterns, title structures,
   formats, and audience signals — build ideas on proven success.
3. **Map audience pain points to searchable topics** — each pain point is validated demand;
   convert into specific video concepts.
4. **Assess trending topics**: separate flash trends (publish this week) from sustained trends
   (rising over months). Flag seasonal deadlines.
5. **Analyse competitor top videos** (if provided) for proven topics with room for a better
   or different take.
6. **Generate 10 ideas**, each with an optimal traffic strategy: Search-first (specific keyword
   intent), Browse-first (CTR and watch time to trigger recommendations), or Trending (current
   interest spikes).
7. **Assess keyword viability** per idea. With DataForSEO, use real volume and difficulty;
   otherwise assess competition (Low/Medium/High from existing content volume and channel
   authority of rankers), volume tier (Low <1K, Medium 1K-10K, High 10K+), and Trends direction
   (Rising/Stable/Declining).
8. **Craft a hook angle** per idea — one sentence capturing the curiosity gap or value
   proposition.
9. **Design a thumbnail concept** per idea — a 15-word visual description a designer can start
   from.
10. **Estimate content length** from topic depth, niche norms, and search intent (how-to queries
    need completeness; opinion can be shorter).
11. **Assess revenue potential** — RPM tier from advertiser demand for the specific topic, since
    topics within one niche attract very different CPMs.
12. **Assign urgency** and rank all 10 by composite score.

## Output Template

```markdown
## Video Ideas: [Niche]

**Generated from**: [data sources used — top videos, pain points, trends, competitor data]
**Ideas ranked by**: Search Demand x CTR Potential x Production Feasibility x Niche Fit

### Idea N: [Working Title]

| Attribute | Value |
|-----------|-------|
| **Title** | [Keyword-optimised, max 100 chars] |
| **Traffic strategy** | [Search-first / Browse-first / Trending] |
| **Keyword** | [Primary keyword] |
| **Competition** | [Low / Medium / High] |
| **Search volume tier** | [Low (<1K) / Medium (1K-10K) / High (10K+)] |
| **Trends direction** | [Rising / Stable / Declining] |
| **Content length** | [Estimated minutes] |
| **RPM tier** | [Low ($2-5) / Medium ($5-12) / High ($12-30) / Premium ($30+)] |
| **Urgency** | [Trending: this week / Evergreen: any time / Seasonal: deadline noted] |
| **Composite score** | [N/40] |

**Hook angle**: [one sentence — curiosity gap or value proposition]
**Thumbnail concept**: [15-word visual description — subject, emotion, text, colours]
**Why this idea**: [1-2 sentences connecting to the creator's data]
**Source**: [top video pattern, pain point, trend, or competitor gap]

*(Repeat for all 10 ideas)*

### Ranking Summary

| Rank | Title | Strategy | Score | Urgency |
|------|-------|----------|-------|---------|
| 1 | [Title] | [Strategy] | [N/40] | [Flag] |

*(all 10)*

### Production Priority

- **Make this week**: [Trending or Seasonal ideas with approaching deadlines]
- **Next in queue**: [top 2-3 evergreen ideas by score]
- **Backlog**: [remaining ideas]

### Content Calendar Suggestion

| Week | Video | Strategy | Rationale |
|------|-------|----------|-----------|
| Week 1 | [Title] | [Strategy] | [Why this week] |
```

## Quality Criteria

- All 10 ideas distinct in topic and angle — no near-duplicates
- Every title under 100 characters and includes the target keyword
- Traffic strategies justified by topic type (how-to = search-first, opinion = browse-first,
  news = trending); at least 3 different strategies across the 10
- Competition assessment reflects realistic analysis, not arbitrary labels
- Volume tiers use the defined thresholds: Low (<1K), Medium (1K-10K), High (10K+)
- Trends direction based on observable patterns, not guesses
- Hook angles create genuine curiosity gaps or clear value propositions, not generic statements
- Thumbnail concepts specific enough to start (15 words: subject, emotion, text, colours)
- Content length estimates match niche norms and topic depth
- RPM tiers reflect advertiser demand for the specific topic, not just the niche average
- Urgency flags used correctly: Trending only when genuinely time-sensitive, Seasonal only with
  a stated deadline
- Composite scores internally consistent — higher-scored ideas clearly stronger
- Ideas attribute their source input data explicitly, not generic niche filler
- Content calendar accounts for production complexity and alternates strategies
