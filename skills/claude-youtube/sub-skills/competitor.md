# Competitor Gap Analysis

Multi-dimensional competitor analysis across four dimensions — top video patterns, keyword gaps,
format gaps, audience unmet needs — revealing exploitable opportunities competitors validated but
left open.

**Inputs.** Required: competitor channels (max 3) · user's channel niche. Optional: user's channel
URL or name · user's recent video titles (keyword gap analysis).

## Map-Reduce Architecture (2×2 batching — hard limit)

**Never spawn more than 2 agents at once.** Two batches of two, merging between them.

### Coordinator Brief (≤1,500 tokens — emit this to every worker)

```
COMPETITORS: [1-3 channels, subs/tier if known] | USER NICHE: [niche]
USER CHANNEL: [url/name or "not provided"] | USER RECENT TITLES: [list or "not provided"]
OUTLIER THRESHOLD: 3-10x the competitor's channel average views
YOUR DIMENSION: [one of the four] | LOAD ONLY THESE SLICES: [your files]
PRIMARY DATA SOURCE: [DataForSEO YouTube tools if present, else execution scripts]
RETURN: findings as bullets with counts and frequencies, top 3 opportunities with evidence,
        anything estimated marked [estimated].
CONSTRAINT: max 1,200 tokens in your reply. Never lower the outlier threshold.
```

### Batch 1 (2 agents) → Merge 1 → Batch 2 (2 agents) → Merge 2

| Agent | Dimension | Loads |
|-------|-----------|-------|
| A | Top Video Analysis | `references/thumbnail/title-formulas-policies.md`, `references/thumbnail/design-ab-testing.md` |
| B | Keyword Gap | `references/seo/titles-keywords.md`, `references/strategy/integration-architecture.md` |
| C | Format Gap | `references/strategy/content-mix.md`, grep `references/data/benchmarks.yaml` for `video_length`, `shorts` |
| D | Audience Gap | `references/scripting/graphs-ctas.md` → `## Retention Graph Diagnosis` |

**Merge 1** (after A+B): align title patterns with keyword gaps — a title pattern the user
already matches is not a gap, and a keyword gap with no title-pattern demand is weak.
**Merge 2** (after C+D): reconcile against Merge 1, ranking opportunities by validated demand.

### Worker scopes

- **A — Top Video**: each competitor's top 10 by views; title patterns (structures, power words,
  number usage); thumbnail styles (face vs no-face, text overlay, colour); dominant topic clusters;
  average length of top performers.
- **B — Keyword Gap**: keywords from competitor titles/descriptions vs the user's content; what
  competitors rank for and the user does not; difficulty and volume per gap.
- **C — Format Gap**: formats (tutorial, listicle, reaction, review, vlog, comparison, case study,
  interview, challenge, documentary) performing above channel average; high performers the user has
  never attempted.
- **D — Audience Gap**: comments on the last 10-20 videos; recurring complaints, unanswered
  questions, content requests; video ideas viewers explicitly ask for.

## References

Workers load only their slices above; the coordinator needs none — it merges, ranks, and
synthesises. Outlier definition and the 3-10x range: grep `references/data/benchmarks.yaml` for
`outlier_definition`. Do **not** load `references/seo-playbook.md` or
`references/algorithm-guide.md`; both superseded.

**Data retrieval:** default path `references/integrations/fallbacks.md` —
`execution/search_competitor_videos.py` (100 quota units per search) plus free-web-search. No API
exposes competitor private analytics; estimate from public signals and mark it.

**DataForSEO** (when present, primary source, ~$0.02 / 6-10 calls): SERP mapping per competitor
keyword (B) · video deep-dive for tags and exact counts (A) · comment mining without OAuth (D) ·
transcript structure and hooks (C) · keyword expansion plus batched gap volume/difficulty and
trend validation (B). Tool names and costs: `references/integrations/dataforseo.md`.

## Execution Steps

1. **Validate competitor channels** — confirm each is in the same or adjacent niche.
2. **Emit the coordinator brief**, **run Batch 1** (A+B), **merge**, **run Batch 2** (C+D),
   **merge against Merge 1**, then **synthesise** the gap map, outliers, quick wins, and
   differentiation angles.

**Fallback:** without the Agent tool, run all four dimensions inline A → B → C → D and note it.

## Output Template

```markdown
## Competitor Gap Analysis

**Competitors analysed**: [1-3 channels] | **User's niche**: [Niche] | **Date**: [Date]

### 1. Competitor Profiles

`Attribute | [Comp 1] | [Comp 2] | [Comp 3]` across: subs/size tier · est. monthly views · upload
frequency · primary strategy · monetisation approach · avg video length

### 2. Top Video Analysis (Batch 1, Agent A)

**Top 10 by views per competitor**: `# | Title | Views | Length | Topic Cluster`
**Title patterns**: [pattern — example — frequency] · **Thumbnail patterns**: [style — frequency]
· **Dominant topic clusters**: [3-5 areas]

### 3. Content Gap Map (Batch 1, Agent B)

`Topic/Keyword | [Comp 1] | [Comp 2] | [Comp 3] | User | Opportunity` — e.g. Yes/Yes/No/**No** =
HIGH

**Top keyword gaps** (competitor ranks, user does not): **[Keyword]** — volume tier, difficulty
[Low/Med/High], relevance [High/Med]

### 4. Format Gap (Batch 2, Agent C)

`Format | [Comp 1] Avg Perf | [Comp 2] | [Comp 3] | User Uses?` — perf is Above/At/Below channel
average

**Format opportunities** (high competitor performance, user hasn't tried): **[Format]** — why it
works, adaptation suggestion

### 5. Audience Gap (Batch 2, Agent D)

**Recurring complaints**: "[complaint]" — frequency, opportunity · **Unanswered questions**:
"[question]" — video idea · **Requested content**: "[request]" — times seen [N], response
[Addressed/Ignored]

### 6. Outlier Video Analysis

Videos 3x+ above channel average: `Video | Channel | Views | Channel Avg | Multiple | Why`
**Replicability assessment**: [which strategies are adaptable, which are one-time events]

### 7. Quick Win Opportunities (top 5)

| # | Video Idea | Source | Difficulty | Impact |
|---|-----------|--------|------------|--------|
| 1 | [Title concept] | [keyword/format/audience gap] | [Easy/Med/Hard] | [High/Med] |

### 8. Differentiation Angles

1. **[Angle]**: [how this creates distinct positioning] *(3 angles)*
```

## Quality Criteria

- All 4 dimensions produce output; no section left empty or marked unavailable
- Competitor profiles use realistic estimates, not fabricated precision
- The gap map shows clear cases where competitors have coverage and the user does not; keyword
  gaps include difficulty and volume assessments, not just topic names
- Format gap compares performance relative to channel average, not absolute views
- Audience gap findings come from comment patterns, not assumptions
- Outlier videos must be 3x+ channel average — the threshold is never lowered
- Quick wins validated by at least two data points (keyword demand + audience request, or
  competitor success + format gap)
- Differentiation angles specific and actionable, never "be authentic"; never recommend copying
  competitors — identify gaps and unique positioning
- **Never exceed 2 concurrent agents** — verify batch boundaries before spawning
