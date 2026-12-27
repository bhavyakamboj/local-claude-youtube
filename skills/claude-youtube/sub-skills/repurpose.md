# Repurpose

Transforms one YouTube video into a complete cross-platform distribution package: Shorts
extraction plus blog, LinkedIn, X/Twitter, email, podcast, and Community adaptations — each
natively formatted for its platform rather than copy-pasted from the transcript.

## Inputs Required

- **Video title** (string): published or working title
- **Video description or full script** (string): description, bullet summary, or full
  transcript/script
- **Target platforms** (list): which to generate (defaults to all)
- **Available resources** (optional): editor, blog, email list, podcast feed
- **Video duration** (optional): total length, for timestamp calculations
- **Video chapters/timestamps** (optional): existing chapter markers

## References (load slices, not whole guides)

| Need | Load |
|------|------|
| All platform workflows and the universal rules | `references/strategy/repurposing-workflows.md` (382 tok) |
| Shorts extraction specs, hook-value bomb-CTA, clipping yield | `references/shorts/format-seo.md` → `## Repurposing to/from Shorts` and `## Format & Specs` |
| Shorts hook window and loop mechanics | `references/shorts/algorithm-funnel.md` → `## Signal Hierarchy` |
| Blog embed and Key Moments schema | `references/seo/schema-endcreens.md` (286 tok) |
| Numbers only | Grep `references/data/benchmarks.yaml` for `shorts.format` |

Do **not** load `references/repurposing-guide.md` or `references/shorts-playbook.md`; both are
superseded.

**Data retrieval:** default path is `references/integrations/fallbacks.md`. Use
`execution/fetch_transcript.py` (1-2 quota units) to pull the transcript when only a URL is
given.

## Parallel Agents

Not required. Execute sequentially.

## Step-by-Step Execution

1. **Load the slices** above.
2. **Analyse the video**: core message, key insights, quotable moments, emotional peaks, and
   standalone segments that work without full context.
3. **Extract 3-5 Shorts candidates**: timestamp range, hook quality (does the first 1-3 seconds
   work standalone?), Shorts-native title, and a hook rewritten for vertical scroll-stop. Order
   posting by hook strength and topic independence. Target the "hook-value bomb-CTA" structure —
   it outperforms continuous clips by 74%.
4. **Generate a blog outline**: map chapters to H2/H3 headings, target a real SEO keyword, plan
   YouTube embed placement with `?t=` timestamps for Google Key Moments markup.
5. **Write the LinkedIn post**: professional angle, 150-word hook plus 3 key takeaways,
   insight-driven tone with no clickbait.
6. **Write the X/Twitter thread**: a hook tweet that stands alone, 4-6 insight tweets each with
   independent value, and a CTA tweet linking back. Every tweet under 280 characters.
7. **Write the email newsletter block**: 2 subject line A/B variants, preview text (40-90
   characters), a 200-word distillation, and a link CTA.
8. **Create the podcast outline** for audio-only: remove visual-dependent segments, add verbal
   context where the video relied on screen content, suggest discussion or interview framing.
   Only suitable for interview/discussion formats.
9. **Write the Community post**: image concept (poll, behind-the-scenes, or key frame), caption,
   and a CTA — published same-day as the video for the cross-promotion signal.

## Output Template

```markdown
## Repurposing Package: "[Video Title]"

### 1. Shorts Extraction (3-5 clips)

| # | Timestamp | Hook Quality | Post Order | Title |
|---|-----------|-------------|------------|-------|
| 1 | [MM:SS-MM:SS] | [Strong/Medium/Weak] | [1st/2nd] | [Shorts title, 20-40 chars] |

**Clip N — "[Title]"**
- **Hook rewrite** (first 1-3s): "[scroll-stopping opening line]"
- **Why this clip**: [what makes it standalone-worthy]
- **Loop setup**: [how the final 1-2s connects back to the opening]

**Posting schedule**: Post the strongest hook first, space remaining clips 2-3 days apart.

### 2. Blog Post

**Target keyword**: [Primary SEO keyword] | **Estimated word count**: [N]

1. **[H2: Introduction]** — [2-sentence summary, embed video here]
2. **[H2: Section from chapter]** — [key points, embed at ?t=XXs]
3. **[H2: Conclusion / CTA]** — [summary + link to related content]

**Embed strategy**: YouTube embeds with `?t=` timestamps at each major section; structured data
for Google Key Moments.
**Internal links**: [2-3 related posts]

### 3. LinkedIn Post

> [150-word hook paragraph — professional angle, insight-driven]
>
> 3 Key Takeaways:
> 1. [Takeaway with professional context]
> 2. [Takeaway]
> 3. [Takeaway]
>
> [CTA: link to video or engagement question]

**Best posting time**: [weekday, time range]

### 4. X/Twitter Thread

**Tweet 1 (Hook)**: > [standalone insight, under 280 chars]

**Tweets 2-N (Insights)**: > [independent value, under 280 chars] *(4-6 tweets)*

**Final Tweet (CTA)**: > [CTA with video link, under 280 chars]

**Thread length**: [N] tweets | **Best posting time**: [day/time]

### 5. Email Newsletter

**Subject Line A**: [curiosity-driven]
**Subject Line B**: [benefit-driven]
**Preview text**: [40-90 characters]

> [200-word distillation of video value]
>
> [CTA button text]: Watch the full breakdown -> [video link]

### 6. Podcast Episode Outline

**Episode title**: [audio-optimised] | **Estimated duration**: [N minutes]

1. **Intro** ([M:SS]): [what listeners will learn]
2. **Segment N** ([M:SS]): [topic — add verbal context for visual-dependent parts]
3. **Outro** ([M:SS]): [key takeaway + CTA to the YouTube video for visual content]

**Adaptation notes**: [what changed from video format and why]

### 7. Community Post (Same-Day Publish)

**Image concept**: [poll option / key frame / behind-the-scenes]
**Caption**: > [2-3 sentences + CTA driving to the video]

**Post type**: [Image / Poll / Text] | **Timing**: within 1 hour of the video going live
```

## Quality Criteria

- Each platform's content is natively formatted, not a copy-paste of the transcript
- Shorts clips have genuine standalone value — they make sense without the full video
- Shorts hooks are rewritten for vertical scroll-stop, not lifted from the video
- Blog post has specific embed timestamps and targets a real SEO keyword
- LinkedIn tone is professional and insight-driven, never clickbaity
- Every tweet is under 280 characters and delivers independent value
- Email is a 200-word distillation, not a summary of the whole video
- Podcast outline explicitly handles visual-dependent segments with verbal alternatives
- Community post designed for same-day publishing
- All CTAs link back to the original video with platform-appropriate context
- No watermarks on any cross-posted content — the algorithm suppresses them
