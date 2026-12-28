# Thumbnail Brief + A/B Concepts

Produces a detailed thumbnail design brief with three A/B test variants, a title-thumbnail
synergy analysis, and niche-specific CTR benchmarks.

## Inputs Required

| Input | Required | Description |
|-------|----------|-------------|
| Video title | Yes | Chosen title or top candidate |
| Topic | Yes | Subject for visual concept ideation |
| Channel niche | Yes | Category for benchmark context |
| Visual style | No | Existing brand style (colours, face prominence, text style) |
| Channel size | No | Sets realistic CTR targets (default: small) |
| Competitor thumbnails | No | URLs or descriptions for differentiation |

## References (load slices, not whole guides)

| Need | Load |
|------|------|
| Niche CTR benchmarks, lifecycle, mobile legibility | `references/thumbnail/ctr-benchmarks.md` (377 tok) |
| Design rules, face psychology, specs, A/B protocol | `references/thumbnail/design-ab-testing.md` (848 tok) — read `## Visual Design Rules`, `## A/B Testing`, `## Information Split Rule` |
| Title formulas, suppression triggers and strikes | `references/thumbnail/title-formulas-policies.md` (395 tok) |
| Archetype thumbnail formula + CTR target | `templates/channel_profiles.yaml` → matching profile's `thumbnails` block |
| Title/description rules | `references/seo/titles-keywords.md` → `## Title Optimization` |
| Numbers only | Grep `references/data/benchmarks.yaml` for `ctr`, `thumbnail` |

Do **not** read `references/thumbnail-ctr-guide.md` or `references/seo-playbook.md`; both are
superseded.

**Data retrieval:** default path is `references/integrations/fallbacks.md` — free-web-search
`[keyword] youtube` and review thumbnail patterns manually. When DataForSEO is available,
`serp_youtube_organic_live_advanced` returns competitor `thumbnail_url` fields (use
`serp_youtube_video_info_live_advanced` on the top 3-5 to check whether dominant thumbnails
come from authority channels or small creators); full procedure in
`references/integrations/dataforseo.md`.

## Thumbnail Image Generation (conditional)

Load `references/integrations/nanobanana.md` **only** when the NanoBanana MCP `generate_image`
tool is present in the session. It carries the settings, the 4-call workflow (primary + 3
variants), and prompt-engineering tips. Otherwise deliver the text brief only.

## Parallel Agents

Not required. Single sequential workflow.

## Execution Steps

1. **Load the slices** listed above.
2. **Analyse the title**: what information it already communicates. The thumbnail must add
   NEW information — never duplicate the title.
3. **Determine focal strategy**: face-driven, object-driven, text-driven, comparison, or
   transformation.
4. **Build the primary brief** with enough detail that a designer executes without questions.
5. **Create 3 A/B variants**, each changing ONE meaningful variable.
6. **Run the synergy check** against the information split rule.
7. **Set benchmarks** from the loaded slices for this niche and channel size.

## Output Template

```
## Title-Thumbnail Analysis

- **Title**: [the video title]
- **Title communicates**: [information the title already provides]
- **Thumbnail must add**: [complementary information/emotion]
- **Information split**: [title handles X, thumbnail handles Y — no overlap]

---

## Primary Thumbnail Brief

### Focal Point
- **Primary subject**: [what the eye hits first]
- **Position**: [rule-of-thirds placement, e.g. "Subject right-third, looking left toward text"]
- **Size**: [share of frame, e.g. "60% of frame"]

### Expression/Emotion (if face-based)
- **Target emotion**: [specific — not "surprised" but "genuine disbelief, raised eyebrows, open mouth"]
- **Eye direction**: [at camera, at object, at text]
- **Avoid**: [e.g. "No fake surprise, no closed-mouth smiles"]

### Text Overlay
- **Text**: [3 words maximum — ideally 1-2] · **Font style**: [bold sans-serif, handwritten]
- **Font size**: [relative to frame — legible at 168x94px mobile size]
- **Position**: [must not overlap the face/focal point]
- **Color**: [high contrast against background — exact pairing] · **Stroke/shadow**: [outline specs]

### Color Palette
- **Primary / Secondary / Contrast**: [hex + name] — [role: background, accent/text, pop element]
- **Color psychology**: [why these work for this niche/emotion]

### Composition
- **Layout**: [rule-of-thirds description] · **Depth**: [foreground/background, blur]
- **Negative space**: [where and how much — target 30-40% of the area]
- **Visual flow**: [entry point to exit point]

### Mobile Legibility Check
- **At 168x94px**: [what must still be visible] · **Remove at small size**: [noise elements]
- **Text size minimum**: [must pass the "arm's length phone" test]

### DO NOT Include
- [element to avoid and why] *(at least 3 items)*

---

## A/B Test Variants

### Variant A: [Concept Name]
- **What changes from primary**: [ONE variable — colour, text, expression, composition]
- **Why test this**: [hypothesis] · **Target segment**: [new, returning, search, browse]
- **Predicted CTR direction**: [higher/lower and why]

### Variant B / Variant C
(Same four fields each.)

### A/B Testing Protocol
- **Duration**: up to 2 weeks per the reference · **Sample size**: [minimum impressions]
- **Primary metric**: watch time share (not raw CTR) · **Secondary**: AVD, to confirm clicks
  aren't misleading

---

## Title + Thumbnail Synergy Check

| Rule | Status | Detail |
|------|--------|--------|
| Information split (no duplication) | [PASS/FAIL] | [title says vs thumbnail shows] |
| Emotional alignment | [PASS/FAIL] | [tone matches] |
| Curiosity amplification | [PASS/FAIL] | [together exceed either alone] |
| Text overlap check | [PASS/FAIL] | [thumbnail text doesn't repeat title words] |
| Mobile readability | [PASS/FAIL] | [both work at mobile size] |

**Synergy verdict**: [Strong/Moderate/Weak] — [assessment]. [If FAIL: specific fix]

---

## Benchmark Context

| Metric | This Niche Benchmark | Target | Source |
|--------|---------------------|--------|--------|
| Average CTR | [X%] | [Y%] | benchmarks.yaml `ctr.by_niche` |
| Niche top tier | [X%] | — | `ctr.performance_tiers` |
| CTR by channel size ([tier]) | [X%] | [Y%] | `ctr.lifecycle` |

**What the thumbnail must achieve**: [specific CTR target with context]
```

## Quality Criteria

- Text overlay 3 words maximum — reject any brief with more (the reference cap is 5)
- Colour palette uses exact hex codes, not just colour names
- The primary brief is specific enough for a designer with no follow-up questions
- Each A/B variant changes exactly ONE variable
- The synergy check evaluates all 5 rules and flags failures with fixes
- Mobile legibility explicitly addressed (168x94px test)
- "DO NOT Include" contains at least 3 specific items
- CTR benchmarks cite niche-specific numbers from the loaded slices
- No brief may duplicate information already in the title
- All composition directions use actionable spatial language ("subject occupies right third,
  3px white stroke on text") — never "make it look good"
