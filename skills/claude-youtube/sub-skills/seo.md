# Video SEO Optimization

Generates complete search-optimised metadata: titles, description, tags, chapters, hashtags,
and structured data, grounded in keyword strategy.

## Inputs Required

| Input | Required | Description |
|-------|----------|-------------|
| Topic/keyword | Yes | Primary topic or target keyword |
| Channel niche | Yes | Content category for contextual optimisation |
| Target audience | Yes | Demographics, skill level, intent |
| Video content summary | Yes | What the video covers (key points, structure) |
| Secondary keywords | No | Additional keywords to weave in |
| Video length | No | Approximate duration (affects chapter planning) |

## References (load slices, not whole guides)

| Need | Load |
|------|------|
| Title limits, clickbait penalty, research | `references/seo/titles-keywords.md` → `## Title Optimization`, `## Clickbait Penalty`, `## Keyword Research Tools` |
| Description, chapters, hashtags | `references/seo/description-chapters.md` → `## Description Structure`, `## Chapters & Timestamps`, `## Hashtags` |
| Schema, cards/end screens | `references/seo/schema-endcreens.md` → `## VideoObject Schema Markup`, `## Cards & End Screens` |
| Archetype title rules, char targets | `templates/channel_profiles.yaml` → profile's `titles` block |
| Numbers only (limits, CTR gains) | Grep `references/data/benchmarks.yaml` for `seo` |

Do **not** read `references/seo-playbook.md` or `references/algorithm-guide.md`; both are
superseded. Load `references/algorithm/ctr-avd-weights.md` only when the user asks how CTR
affects distribution.

**Data retrieval:** default path is `references/integrations/fallbacks.md` — Google Trends
with the YouTube Search filter for direction, `references/data/benchmarks.yaml` for niche
baselines. When DataForSEO is available, batch keywords and expect ~$0.008 (3-5 calls):

| Step | Tool |
|------|------|
| Primary keyword validation | `dataforseo_labs_google_keyword_overview` (volume, difficulty, CPC, intent in one call) |
| Secondary/long-tail expansion | `dataforseo_labs_google_keyword_suggestions`, `dataforseo_labs_google_related_keywords` |
| YouTube SERP check | `serp_youtube_organic_live_advanced` — titles/descriptions of top ranks, title length and keyword placement of #1-5, competition depth |
| Difficulty | `dataforseo_labs_bulk_keyword_difficulty` on all candidates |
| Intent | `dataforseo_labs_search_intent` |

Full tool reference: `references/integrations/dataforseo.md`.

## Parallel Agents

Not required. Single sequential workflow.

## Execution Steps

1. **Load the slices** listed above.
2. **Keyword analysis**: use live DataForSEO data when available; otherwise derive the primary
   keyword, 3-5 secondary keywords, and 2-3 long-tail variations from the topic. Consider
   search intent (informational, navigational, transactional).
3. **Title generation**: 3 variants per the spec below, each validated against the loaded title
   rules.
4. **Description**: full 5,000-character template in the exact structure specified.
5. **Tags**: 10-15 tags within the 500-character limit, ranked by priority.
6. **Chapters**: 5 keyword-rich labels.
7. **Hashtags**: 3-5 with rationale.
8. **Schema**: VideoObject JSON-LD snippet.
9. **Self-check** against the quality criteria.

## Output Template

```
## Keyword Strategy

- **Primary keyword**: [keyword] — Search intent: [informational/navigational/transactional]
- **Secondary keywords**: [k2], [k3], [k4]
- **Long-tail variations**: [phrase 1], [phrase 2], [phrase 3]

## Title Variants

### Variant A: Search-Optimized
> [60-100 chars, primary keyword in the first 40 chars, front-loaded for search]
- **Character count**: [X] | **Keyword position**: chars [X-Y]
- **Target traffic source**: Search
- **Rationale**: [why this works for search discovery]

### Variant B: Browse/Curiosity-Driven
> [60-100 chars, curiosity hook, emotional trigger, keyword present but not leading]
- **Character count**: [X] | **Keyword position**: chars [X-Y]
- **Target traffic source**: Browse/Home feed
- **Rationale**: [why this drives clicks from impressions]

### Variant C: Hybrid (Search + Browse)
> [60-100 chars, keyword front-loaded + curiosity element]
- **Character count**: [X] | **Keyword position**: chars [X-Y]
- **Target traffic source**: Search + Browse
- **Rationale**: [why this balances both discovery paths]

**Recommended title**: [A, B, or C] — [justification from channel size and niche]

## Description

[First 150 characters: primary keyword + compelling hook — the visible preview text]

⏱ Timestamps:
00:00 - [Chapter 1: keyword-rich label]
XX:XX - [Chapters 2-5: keyword-rich labels]

[250-word body: natural keyword integration, context, value proposition. Secondary keywords
integrated organically. 2-3 short paragraphs.]

🔗 Resources & Links:
- [resource]: [URL placeholder]

📱 Connect:
- [social/website placeholders]

👉 [Call-to-action: subscribe, comment prompt, or related video link]

#[Hashtag1] #[Hashtag2] #[Hashtag3]

**Description stats**: [X] characters | Primary keyword [X] times | Secondary: [list with counts]

## Tags

| Priority | Tag | Characters | Rationale |
|----------|-----|------------|-----------|
| 1 | [exact primary keyword] | [X] | Primary target term |
| 2 | [secondary keyword] | [X] | [Rationale] |
| ... | ... | ... | ... |
| [10-15] | [broad niche tag] | [X] | Category signal |

**Total characters used**: [X] / 500

## Chapter Timestamps

| Timestamp | Label | Target Keyword |
|-----------|-------|----------------|
| 00:00 | [keyword-rich intro label] | [keyword] |
| XX:XX | [Chapters 2-5] | [keyword] |

## Hashtags

| Hashtag | Type | Rationale |
|---------|------|-----------|
| #[Hashtag1] | Niche-specific | [Why] |
| #[Hashtag2] | Topic-specific | [Why] |
| #[Hashtag3] | Broad discovery | [Why] |
| #[Hashtag4-5] | (optional) | [Why] |

## VideoObject Schema (JSON-LD)

{
  "@context": "https://schema.org",
  "@type": "VideoObject",
  "name": "[Recommended title]",
  "description": "[First 150 chars of description]",
  "thumbnailUrl": "[placeholder]",
  "uploadDate": "[YYYY-MM-DD]",
  "duration": "[PT#M#S format]",
  "contentUrl": "[video URL placeholder]",
  "embedUrl": "[embed URL placeholder]",
  "interactionStatistic": {
    "@type": "InteractionCounter",
    "interactionType": { "@type": "WatchAction" },
    "userInteractionCount": 0
  }
}
```

## Quality Criteria

- All three titles are 60-100 characters with the primary keyword in the first 40 characters
- The description's first 150 characters contain the primary keyword and a compelling hook
- Tags total 500 characters or fewer; exactly 10-15 tags provided
- Each tag has a clear rationale — no filler tags
- The 250-word body reads naturally, not as keyword stuffing (2-4x density is the ceiling)
- Chapter labels each contain a relevant keyword while remaining descriptive
- Hashtags limited to 3-5 (exceeding 15 makes YouTube ignore ALL of them)
- JSON-LD is valid schema.org VideoObject markup
- All keyword frequency claims verifiable by counting occurrences in the output
- Recommendations align with the loaded reference slices, not generic SEO folklore
