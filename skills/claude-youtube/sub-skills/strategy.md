# Channel Positioning + Content Pillars

Builds a 90-day channel strategy — positioning statement, content pillar framework, niche
viability analysis, upload cadence, and milestone plan — matched to the creator's archetype.

**Inputs.** Required: creator background (skills, expertise, on-camera comfort) · target audience
(demographics, interests, problems) · niche or micro-niche · current channel state (subs, video
count, monthly views, upload frequency, time creating). Optional: competitive landscape ·
resource level (solo / small team 2-3 / full team 4+, default solo) · primary goal (growth).

## References (load slices, not whole guides)

| Need | Load |
|------|------|
| Hub/Hero/Help, evergreen mix, positioning, phased expansion, playlists | `references/strategy/content-mix.md` (771 tok) |
| Cadence (vidIQ 5.08M channels), notification cap, promotion thresholds, 2024-25 timeline | `references/algorithm/promotion-cadence.md` (610 tok) |
| Channel health thresholds for the viability verdict | `references/analytics/metrics-hierarchy.md` → `## Channel Health Indicators` |
| Archetype mix, cadence, trajectory, failure modes | `templates/channel_profiles.yaml` → profile (`dna`, `mix`, `cadence`, `trajectory`, `failures`) |
| Numbers only | Grep `references/data/benchmarks.yaml` for `strategy`, `cadence`, `cpm_rpm` |

Do **not** load `references/algorithm-guide.md`, `references/analytics-guide.md`, or a whole
`templates/*-channel.md`; all superseded.

**Data retrieval:** default path `references/integrations/fallbacks.md` — reference benchmarks
plus free-web-search. **DataForSEO** (when present, ~$0.03 / 8-12 calls): niche viability across 10-15
keywords (high volume + informational intent is a strong niche signal) · competition depth on 3-5
core keywords (mega-channel dominance vs diversity) · 12-month trend direction · pillar clusters
· CPC as a CPM proxy. Tool names and costs: `references/integrations/dataforseo.md`.

## Parallel Agents

Not required. Single sequential workflow.

## Execution Steps

1. **Load the slices** above.
2. **Detect the archetype**; pull the profile's `dna`, `mix`, `cadence`, `trajectory`, `failures`.
3. **Craft the positioning statement**: one sentence on the creator's unique angle, applying
   micro-niche-then-expand with planned expansion milestones.
4. **Build content pillars**: 3-5 using Hub/Hero/Help, each with a name, purpose, cadence, and
   example ideas.
5. **Assess niche viability** from live DataForSEO volume, CPC, and trend data when available;
   otherwise estimate CPM range, competition density, content lifespan, and months to
   monetisation.
6. **Set upload cadence** from channel size tier, resource level, and the cadence study data,
   with specific reasoning.
7. **Define milestones**: measurable targets at 30, 60, and 90 days, each tied to actions.

## Output Template

```
## Positioning Statement

> "[Creator] helps [target viewer] achieve [outcome] through [unique angle/format] that
> [differentiator from competitors]."

### Positioning Breakdown
- **Unique angle**: [what makes this perspective different]
- **Target viewer**: [a specific person, not a demographic — e.g. "first-time homebuyers
  overwhelmed by conflicting advice"]
- **Differentiation**: [what competitors do NOT offer]
- **Micro-niche start / Expansion path**: [narrow start] / [how it broadens at 10K, 50K, 100K]

---

## Content Pillar Framework (Hub / Hero / Help)

### Pillar N: [Pillar Name] — [Hub/Hero/Help]
- **Purpose**: [audience building, authority, search traffic]
- **Format**: [tutorial, commentary, review, list, etc.]
- **Posting frequency**: [X per week/month] · **Target traffic source**: [Search/Browse/Suggested]
- **Example videos**: 3 working titles, each with a one-line concept

*(3-5 pillars)*

### Pillar Balance Check

`Pillar | Type | Monthly Videos | % of Output` — total must reach 100%

**Balance assessment**: [is the ratio right for this size and goal? Recommended ~70% Hub, 15%
Help, 15% Hero for growth-stage channels]

---

## Niche Viability Analysis

| Factor | Assessment | Detail |
|--------|-----------|--------|
| **Estimated CPM range** | $[X] — $[Y] | [Source: niche benchmarks] |
| **Competition density** | [Low/Medium/High/Saturated] | [Established channels, barrier to entry] |
| **Content lifespan** | [Evergreen-heavy / Mixed / Trend-dependent] | [% driving views 6+ months later] |
| **Audience demand** | [Growing/Stable/Declining] | [Trend direction, audience size signals] |
| **Monetisation timeline** | [X-Y months to YPP] | [Current state + proposed cadence] |
| **Sponsorship / Diversification** | [Low/Med/High] / [2-3 options] | [Brand interest; courses, products, affiliates] |

**Viability verdict**: [Strong/Moderate/Challenging] — [one sentence: biggest risk and biggest
opportunity]

---

## Upload Cadence Recommendation

**Recommended cadence**: [X long-form per week] + [Y Shorts per week]

### Justification
- **Channel size tier**: [what the data says for this tier] · **Resource level**: [sustainable
  output here]
- **5M-channel cadence study finding**: [specific data point supporting this cadence]
- **Quality threshold**: [minimum bar — better to post less at higher quality]

### Weekly Production Schedule
`Day | Activity | Output` *(one row per production day)*

---

## 30/60/90 Day Milestones

### Day 30
| Milestone | Target | Action Required |
|-----------|--------|----------------|
| Videos published | [X] | [Stick to cadence] |
| Subscribers | [+X from current] | [Specific growth action] |
| Avg views / Avg CTR | [X] / [X%] | [SEO + promotion; thumbnail/title work] |
| Channel identity | [Established] | [Consistent branding, banner, about page] |

### Day 60
`Milestone | Target | Action Required` across: total videos / subscribers · top-performing video
views (identify what works, double down) · avg AVD (script and pacing) · community signals
(comments/video avg)

### Day 90
Same columns across: total videos / subscribers / monthly views · monetisation status [YPP
eligible / on track] · content system [documented, repeatable workflow]

---

## Channel Archetype Reference

**Detected type**: [Type name] | **Profile**: `templates/channel_profiles.yaml` -> `profiles.[key]`
| **Guidance applied**: [2-3 bullets on how the profile shaped this strategy]
```

## Quality Criteria

- Positioning statement is exactly one sentence with all four elements: creator, viewer,
  outcome, differentiator
- Pillars follow Hub/Hero/Help, each explicitly labeled with exactly 3 example video ideas
- The balance check flags imbalances (e.g. all Hub, no Help)
- Viability includes a CPM range grounded in reference data
- Cadence cites the 5M-channel cadence study or equivalent loaded data
- All 30/60/90 milestones are numeric and measurable — no "grow audience" — and realistic for the
  stated channel size and resource level
- The expansion path names specific subscriber thresholds for broadening
- The strategy references the detected archetype with specific guidance, and addresses the
  archetype's known failure modes rather than ignoring them
