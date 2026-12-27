# Channel Template Skeleton

The 9 channel types in `templates/channel_profiles.yaml` share one section structure. Read
this file once to learn the shape, then read only the matching profile's `deltas` list --
never a whole profile unless the user asks for the full archetype brief.

## Output Structure (all 9 channel types)

| # | Section | What goes here |
|---|---------|----------------|
| 0 | Header | Archetype name, one-line description, traffic mix (from `traffic_mix`) |
| 1 | **Channel DNA** | The algorithmic thesis: which system ranks this channel, which 2-3 metrics decide it, the RPM/CPM band, and the growth-shape expectation |
| 2 | **Optimal Content Mix** | Hub / Hero / Help share table with a description per pillar; state the evergreen ratio |
| 3 | **Upload Cadence** | Solo-creator and small-team rows; long-form target length; Shorts count; mid-roll note at 8 min |
| 4 | **Title Pattern Library** | 10 numbered title formulas + the front-loading rule for this archetype |
| 5 | **Thumbnail Formula** | Layout, face treatment, text word count, palette, and the CTR target for this niche |
| 6 | **Hook Style** | Primary + secondary hook type, the delivery window in seconds, and the retention benchmark to aim for |
| 7 | **Monetisation Priority Stack** | All 7 revenue streams ranked for this archetype, each with a one-line "why this position" |
| 8 | **Growth Trajectory** | Milestone table (subs range -> timeline -> key levers), ending with the dual-format acceleration note |
| 9 | **Common Failure Modes** | Exactly 3 numbered failures, each with a bolded name, the mechanism, and a **Fix** |

## Profile Schema (`channel_profiles.yaml`)

Each profile carries `name`, `file` (the full original template), `dna`, `traffic_mix`,
`mix`, `cadence`, `titles`, `thumbnails`, `hook`, `monetisation`, `trajectory`,
`failures`, and `benchmarks`. Sections omitted from a profile's `deltas` are identical in
spirit across archetypes -- infer them from the skeleton plus the profile's `benchmarks`
block, and cite `references/data/benchmarks.yaml` for any number.

## Rules

- Every number in an output must trace to `references/data/benchmarks.yaml` or the named
  reference file. Never invent a benchmark.
- Cadence floor is 12+/month for growth-focused archetypes (vidIQ: 8x faster view growth).
- The dual-format note applies to every archetype: long-form + Shorts together accelerate
  growth 40-60%.
- Failure modes must be archetype-specific, not generic "post consistently" advice.
