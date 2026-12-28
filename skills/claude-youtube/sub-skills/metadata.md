# Metadata Package

Generates a complete copy-paste-ready upload package: title variants, full description, tags,
hashtags, chapters, thumbnail brief, card/end screen placement, publish settings, and a
pre-publish SEO checklist. This is the final pre-publish gate.

## Inputs Required

**Required:** video title (working, to be optimised) · description or content summary · niche ·
target keyword.
**Optional:** video duration (card/end screen timing) · existing chapter timestamps.

## References (load slices, not whole guides)

| Need | Load |
|------|------|
| Title limits, truncation, clickbait penalty | `references/seo/titles-keywords.md` (701 tok) → `## Title Optimization` |
| Description structure, chapters, hashtags, captions | `references/seo/description-chapters.md` (614 tok) |
| Cards and end screen timing/CTR | `references/seo/schema-endcreens.md` (286 tok) |
| Archetype title rules and character targets | `templates/channel_profiles.yaml` → matching profile's `titles` block |
| Numbers only (all limits) | Grep `references/data/benchmarks.yaml` for `seo` |

Do **not** load `references/seo-playbook.md`; it is superseded.

**Data retrieval:** default path is `references/integrations/fallbacks.md`. When DataForSEO is
present, batch and expect ~$0.004 (2-3 calls): volume on candidate tags, bulk difficulty to skip
tags exceeding the channel's authority, and a SERP check on the title pattern.

## Parallel Agents

Not required. Execute sequentially.

## Step-by-Step Execution

1. **Load the slices** above.
2. **Analyse the target keyword**: placement potential in titles and descriptions; identify 2-3
   secondary keywords and long-tail variations.
3. **Generate 3 title variants**: search-optimised (keyword-forward, clear intent),
   browse-optimised (curiosity, emotional trigger), hybrid (keyword inside compelling framing).
   All under 100 characters with the primary keyword in the first 40.
4. **Write the full description** (max 5,000 characters): primary keyword in the first 25 words,
   compelling first 2 lines (visible before "Show More"), timestamps, relevant links, channel
   boilerplate. Hashtags go at the bottom of the description, never in the title.
5. **Generate 10-15 tags** in priority order: exact target keyword, then variations, then
   broader topic tags. Total under 500 characters.
6. **Select 3-5 hashtags**, most specific first, broadest last.
7. **Format chapters** starting at 0:00, minimum 3. Refine provided timestamps, or create
   placeholders from the content summary.
8. **Write a one-line thumbnail brief**: subject/focal point, emotion/expression, text overlay
   (3-4 words max), dominant colour scheme.
9. **Plan cards and end screens**: cards at ~20% and ~70% of video length; recommend which
   video to link (related content or series next); end screen over the final 20 seconds with a
   video suggestion and subscribe element.
10. **Recommend publish settings**: optimal day/time for the niche, audience setting, category,
    language.
11. **Compile the pre-publish checklist.**

## Output Template

````markdown
## Upload Metadata Package: "[Working Title]"

**Target keyword**: [Primary keyword]
**Secondary keywords**: [Keyword 2], [Keyword 3]

### TITLE OPTIONS (3 variants)

| Type | Title | Chars |
|------|-------|-------|
| Search-optimised | [Keyword-forward, clear intent] | [N] |
| Browse-optimised | [Curiosity-driven, emotional] | [N] |
| Hybrid (recommended) | [Keyword + compelling frame] | [N] |

**Recommendation**: Use [type] because [reasoning].

### FINAL DESCRIPTION (copy-paste ready)

[First 2 lines — visible before "Show More". Primary keyword in first 25 words. Compelling hook.]

[Paragraph 2 — expanded context, secondary keywords included naturally]

TIMESTAMPS: 0:00 Introduction · [MM:SS Chapter title]

RESOURCES MENTIONED: [Resource]: [link placeholder]

CONNECT: [Social link placeholders]

ABOUT THIS CHANNEL: [1-2 sentence channel boilerplate]

#hashtag1 #hashtag2 #hashtag3 [#hashtag4] [#hashtag5]

**Character count**: [N] / 5000

### TAGS (copy-paste, comma-separated)

[exact target keyword], [variation 1], [variation 2], [long-tail 1], [long-tail 2], [related 1], [related 2], [broader 1], [broader 2], [broader 3], [channel name]

**Character count**: [N] / 500

### HASHTAGS

#[specific1] #[specific2] #[mid-range] #[broader] #[broadest]

### CHAPTERS

0:00 Introduction · [MM:SS] [Chapter title — descriptive, keyword-aware]

**Chapter count**: [N] (minimum 3 required)

### THUMBNAIL BRIEF

> **Subject**: [focal point] · **Emotion**: [expression or mood] · **Text overlay**: [3-4 words max]
> **Dominant colours**: [2-3 colours, high contrast] · **Composition**: [weighted side, rule of thirds]

### CARDS & END SCREENS

**Card 1** (at [MM:SS] — ~20% mark): link to "[Related video]" | CTA: "[Teaser]" | trigger after
[the content moment that creates curiosity about the related topic]

**Card 2** (at [MM:SS] — ~70% mark): link to "[Related video or playlist]" | CTA: "[Teaser]" |
trigger after [relevant content moment]

**End screen** (final 20 seconds, starts at [MM:SS]): Element 1 = Best for viewer, Element 2 =
Subscribe button. Verbal CTA: "[exact words to say during the end screen]"

### PUBLISH SETTINGS

| Setting | Value | Rationale |
|---------|-------|-----------|
| Publish day / time | [Day] / [HH:MM tz] | [Niche audience behaviour; peak activity] |
| Audience | [Not made for kids / Made for kids] | |
| Category / Language | [Category] / [Language] | |
| Visibility / Premiere | [Public / Unlisted / Scheduled] / [Yes / No] | [Rationale] |

### PRE-PUBLISH SEO CHECKLIST

- [ ] Primary keyword in title (first 40 characters) and in first 25 words of description
- [ ] Description under 5000 characters
- [ ] Timestamps start at 0:00 with minimum 3 chapters
- [ ] Tags under 500 characters total
- [ ] Custom thumbnail uploaded (not auto-generated)
- [ ] Hashtags in description body (not in title)
- [ ] Cards at ~20% and ~70%; end screen covers final 20 seconds with video + subscribe
- [ ] Subtitles/captions uploaded or auto-generated reviewed
- [ ] Audience setting correct (kids/not kids); category selected
- [ ] Verbal CTA matches end screen timing
````

## Quality Criteria

- All 3 title variants genuinely distinct in strategy, not minor word swaps; primary keyword in
  the first 40 characters of every variant
- Description places the primary keyword within the first 25 words naturally, and the first 2
  lines work standalone (they appear before "Show More")
- Tags in priority order: exact keyword first, then variations, then broad terms
- Tag total under 500 characters; description total under 5000 — both verified with a count
- Chapters start at 0:00 with at least 3 entries
- Hashtags in the description, never in the title
- Card placements reference specific content moments, not arbitrary timestamps
- End screen timing accounts for the actual video duration
- Thumbnail brief specific enough for a designer with no follow-up questions
- Pre-publish checklist covers every item — none omitted
- Copy-paste sections contain no placeholder brackets, except clearly marked link placeholders
