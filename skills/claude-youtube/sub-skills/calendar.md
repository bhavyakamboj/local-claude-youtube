# Content Calendar Generator

Produces a structured monthly content calendar with per-video metadata, evergreen/trending
balance checks, Shorts extraction opportunities, and seasonal awareness — translating pillars
and cadence into a ready-to-execute publishing schedule.

## Inputs Required

| Input | Required | Description |
|-------|----------|-------------|
| Content pillars | Yes | Pillar names, types (Hub/Hero/Help), posting frequency, from the strategy sub-skill |
| Upload cadence | Yes | Videos per week (long-form and Shorts) |
| Month/timeframe | Yes | Target month or date range |
| Seasonal events/launches | No | Holidays, launches, industry events, personal milestones |
| Channel niche | No | For seasonal CPM and trending context (default: inferred from pillars) |
| Creator timezone | No | For publish time optimisation (default: US Eastern) |

## References (load slices, not whole guides)

| Need | Load |
|------|------|
| Cadence and notification cap, freshness decay, 2024-25 timeline | `references/algorithm/promotion-cadence.md` (610 tok) |
| Hashtag and chapter rules for per-video metadata | `references/seo/description-chapters.md` → `## Hashtags` and `## Chapters & Timestamps` |
| Evergreen vs trending share targets, playlist strategy | `references/strategy/content-mix.md` → `## Evergreen vs Trending Mix` and `## Playlist Strategy` |
| Archetype cadence and content mix | `templates/channel_profiles.yaml` → matching profile's `cadence` and `mix` blocks |
| Seasonality and CPM windows | Grep `references/data/benchmarks.yaml` for `cpm_rpm.seasonality`, `cadence` |

Do **not** load `references/algorithm-guide.md` or `references/seo-playbook.md`; both are
superseded.

**Data retrieval:** default path is `references/integrations/fallbacks.md` — free-web-search for
seasonal trends plus the reference seasonality data. When DataForSEO is present, expect ~$0.008
(3-5 calls): `kw_data_google_trends_explore` on core keywords for the target month's seasonal
peaks and valleys, `kw_data_google_ads_search_volume` on all planned keywords to front-load
higher-volume topics, and a broader trends run to spot rising topics worth adding.

## Parallel Agents

Not required. Single sequential workflow.

## Execution Steps

1. **Load the slices** above.
2. **Map the month**: identify publishing weeks, holidays and seasonal events (provided and
   standard), and CPM-relevant periods. Use Trends data when available.
3. **Distribute pillars across weeks** by pillar frequency and cadence. Ensure no single pillar
   dominates any week.
4. **Generate per-video entries**: working title variants, metadata, production notes.
5. **Assign publish dates and times**: default to Tuesday/Wednesday/Thursday at 14:00-16:00
   local unless a niche-specific alternative is justified.
6. **Run balance checks**: evergreen/trending ratio, pillar distribution, format mix.
7. **Generate the Shorts plan**: 2-3 clip extraction opportunities per long-form video.
8. **Add seasonal notes**: CPM windows, holiday lead times, seasonal adjustments.

## Output Template

```
## Calendar Overview: [Month Year]

### Month Context
- **Publishing weeks**: [X] (Week of [date] through Week of [date])
- **Total planned videos**: [X long-form] + [X Shorts] = [X total]
- **Seasonal factors**: [Q4 CPM premium / January slump / holiday lead time / none]
- **Key dates this month**: [Holidays, events, launches — provided and standard]

---

## Monthly Grid

| Week | Mon | Tue | Wed | Thu | Fri | Sat | Sun |
|------|-----|-----|-----|-----|-----|-----|-----|
| Week 1 ([dates]) | — | [slot or —] | [slot or —] | [slot or —] | — | — | — |

**Legend**: LF = Long-form | SH = Short | LV = Live

---

## Per-Video Entries

### Video N — Week X, [Day] [Date]

| Field | Detail |
|-------|--------|
| **Pillar** | [Pillar name] ([Hub/Hero/Help]) |
| **Format** | [Long-form / Short / Live] |
| **Traffic strategy** | [Search / Browse / Trending] |
| **Target keyword** | [Primary keyword for SEO] |
| **Hook type recommendation** | [Shock / Problem-Agitation / Story / Curiosity / Social Proof] |
| **Estimated production time** | [X hours: research + script + film + edit] |
| **Publish time** | [Day, Date at HH:MM timezone] |

**Working title variants**: 1. search-optimised · 2. browse/curiosity-driven · 3. hybrid

**Thumbnail concept note**: [one sentence — focal point, emotion, text overlay idea]

**Content brief**: [2-3 sentences on coverage and viewer takeaway]

*(Continue for every video slot in the month)*

---

## Evergreen / Trending Balance Check

| Video | Type | Classification |
|-------|------|---------------|
| [Title] | [Pillar] | [Evergreen / Trending / Hybrid] |

**Balance summary**: Evergreen [X%] · Trending [X%] · Hybrid [X%]

**Assessment**: [PASS if trending is 30% or less / WARNING above 30% — with a specific swap
recommendation if WARNING]

---

## Shorts Supplement Plan

### From Video N: "[Long-form title]"
1. **Short 1**: [clip concept — segment, hook, 30-60 second scope]
2. **Short 2**: [clip concept]
3. **Short 3**: [clip concept] (optional)

*(Continue for each long-form video)*

**Shorts publishing cadence**: [timing relative to the long-form — e.g. "1 Short on publish
day, 1 two days later"]

---

## Seasonal & Timing Notes

### CPM Awareness
- **Current month context**: [premium (Oct-Dec) / average (Feb-Sep) / slump (January)]
- **Implication**: [e.g. "prioritise monetisable topics" or "use January for experimental
  growth content"]

### Holiday & Event Lead Times
| Event | Date | Lead Time Needed | Content Action |
|-------|------|-----------------|----------------|
| [Event] | [Date] | [X days/weeks before] | [Publish by date X to capture traffic] |

### January Slump Mitigation (if applicable)
- [Momentum strategy during the low-CPM period]
- [Content types that perform well despite lower ad rates]

### Q4 Premium Window (if applicable)
- [Strategy for maximising revenue during the Oct-Dec spike]
- [Topics with highest RPM potential this month]

---

## Production Timeline

| Week | Pre-Production | Production | Post-Production | Publish |
|------|---------------|------------|-----------------|---------|
| Week 1 | [Research/script] | [Film] | [Edit] | [Goes live] |
```

## Quality Criteria

- Every video slot has all fields filled — no blanks or TBD placeholders
- Exactly 3 title variants per video: search-optimised, browse-driven, hybrid
- Publish times default to Tuesday/Wednesday/Thursday 14:00-16:00 unless a niche exception is
  justified
- Evergreen/trending balance calculated and flagged if trending exceeds 30%
- Each long-form video has 2-3 Short extraction ideas — no fewer than 2
- Seasonal notes address CPM context for the target month specifically
- Holiday lead times calculated backwards from the event date, not just listed
- Production timeline realistic for the stated resource level
- No two consecutive videos from the same pillar unless cadence requires it
- The monthly grid matches the actual calendar dates for the target month
- Respect the notification cap when scheduling more than 3 uploads in a 24-hour window
