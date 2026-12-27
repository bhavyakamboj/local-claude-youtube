# Refactor Manifest — Lazy-Load Architecture

Tracks every original file in `skills/claude-youtube/` and where its content now lives.
Token figures use the bytes/4 heuristic.

**Status:** Phase 1 (inventory) and Phase 2 (data extraction + reference split) complete.
Phase 3 (sub-skill rewrite), Phase 4 (SKILL.md compression), Phase 5 (execution helpers),
and Phase 6 (verification) are pending. **No original file has been deleted or rewritten
yet** — every caller still points at the original paths, so the skill is behaviourally
unchanged at this commit.

---

## Baseline

| Group | Files | Tokens |
|-------|-------|--------|
| `SKILL.md` | 1 | 3,117 |
| `sub-skills/` | 14 | 29,086 |
| `references/` (9 guides) | 9 | 16,122 |
| `templates/` | 9 | 15,155 |
| `execution/` | 6 | 10,420 |
| **Total** | **39** | **73,901** |

Cold-prefill per command today is 6,700–12,100 tokens (`audit` worst at ~12,100: SKILL.md
+ sub-skill + 4 guides loaded by 4 parallel agents). Target is under 2,500.

---

## Phase 2 additions

### New: `references/data/benchmarks.yaml` — 4,137 tok

Every sourced benchmark in one greppable file, keyed by domain: `ctr`, `retention`,
`promotion_thresholds`, `impressions_funnel`, `video_length`, `cadence`, `shorts`,
`cpm_rpm`, `ypp`, `revenue_streams`, `seo`, `thumbnail`, `strategy`, `new_channel`,
`api_quota`, `channel_type_benchmarks`, `universal`. A `meta.sources` block names the
origin of each benchmark family. Sub-skills can grep this file instead of loading a guide
when they only need a number.

### New: atomic references — 24 files, 13,094 tok

| Original file | Tokens | Destination files (tokens) |
|---|---|---|
| `references/algorithm-guide.md` | 1,612 | `algorithm/three-systems.md` (682), `algorithm/ctr-avd-weights.md` (385), `algorithm/promotion-cadence.md` (610) |
| `references/analytics-guide.md` | 1,520 | `analytics/metrics-hierarchy.md` (484), `analytics/impressions-funnel.md` (217), `analytics/rpm-cpm.md` (506), `analytics/youtube-apis.md` (364) |
| `references/monetization-guide.md` | 1,508 | `monetization/ypp-compliance.md` (520), `monetization/rpm-cpm.md` (365), `monetization/revenue-streams.md` (992) |
| `references/retention-scripting-guide.md` | 2,042 | `scripting/hooks-benchmarks.md` (475), `scripting/retention-patterns.md` (706), `scripting/graphs-ctas.md` (733) |
| `references/seo-playbook.md` | 1,501 | `seo/titles-keywords.md` (701), `seo/description-chapters.md` (614), `seo/schema-endcreens.md` (286) |
| `references/thumbnail-ctr-guide.md` | 1,695 | `thumbnail/ctr-benchmarks.md` (377), `thumbnail/design-ab-testing.md` (848), `thumbnail/title-formulas-policies.md` (395) |
| `references/shorts-playbook.md` | 1,319 | `shorts/algorithm-funnel.md` (613), `shorts/format-seo.md` (578) |
| `references/repurposing-guide.md` | 1,641 | `strategy/content-mix.md` (771), `strategy/repurposing-workflows.md` (382), `strategy/integration-architecture.md` (478) |

Every file is ≤848 tokens, uses `##` headings for ripgrep targeting, and carries a pointer
to its `benchmarks.yaml` keys. Two files exceed the 800-token guideline slightly:
`monetization/revenue-streams.md` (992) and `thumbnail/design-ab-testing.md` (848) — both
are single coherent topics whose tables would fragment unnaturally. Flagged for Phase 3
review rather than split further.

Content moves, not deletions. Where a fact appeared in two guides (CTR by niche, RPM by
niche, strike system, Shorts repurposing), it is now stated once in its owning domain and
cross-referenced by name.

### New: `references/integrations/` — 3 files, 4,548 tok

| Original | Tokens | Destination |
|---|---|---|
| `references/dataforseo-integration.md` | 3,282 | `integrations/dataforseo.md` (3,153) |
| `SKILL.md` lines 175–191 (NanoBanana section) | ~330 | `integrations/nanobanana.md` (529) |
| `SKILL.md` lines 193–210 (script credentials + quota table) | ~450 | `integrations/fallbacks.md` (866) |
| DataForSEO fallback prose duplicated across 9 sub-skills | — | `integrations/fallbacks.md` (consolidated) |

`fallbacks.md` is the new default path: yt-dlp → execution scripts → WebSearch → manual
user input, with a per-need fallback table for the DataForSEO-absent case and the quota
guardrails. The two MCP files are conditional loads, read only after a tool call succeeds.

### New: `templates/CHANNEL_TEMPLATE_SKELETON.md` (627 tok) + `templates/channel_profiles.yaml` (9,178 tok)

| Original files | Tokens | Destination |
|---|---|---|
| `templates/education-channel.md` | 1,233 | `channel_profiles.yaml` → `profiles.education` |
| `templates/entertainment-channel.md` | 1,397 | → `profiles.entertainment` |
| `templates/tutorial-channel.md` | 1,461 | → `profiles.tutorial` |
| `templates/vlog-channel.md` | 1,528 | → `profiles.vlog` |
| `templates/review-channel.md` | 1,605 | → `profiles.review` |
| `templates/commentary-channel.md` | 1,670 | → `profiles.commentary` |
| `templates/niche-authority-channel.md` | 1,992 | → `profiles.niche_authority` |
| `templates/personal-brand-channel.md` | 2,117 | → `profiles.personal_brand` |
| `templates/shorts-first-channel.md` | 2,149 | → `profiles.shorts_first` |

The 9 templates shared an identical 10-section skeleton and repeated the same universal
numbers in every file (12+/month cadence, 40-60% dual-format boost, 8-min mid-roll, the
7-stream monetisation list). The skeleton now holds the shared shape and output rules; each
profile holds `dna`, `traffic_mix`, `mix`, `cadence`, 10 `titles` formulas, `thumbnails`,
`hook`, ranked `monetisation`, `trajectory`, `failures`, and a 3-item `deltas` list. Both
YAML files parse cleanly under PyYAML; all 9 profiles carry every required section.

Reading one archetype costs the skeleton (627) plus one profile's deltas instead of a
1,233–2,149 token template.

### Files not touched in Phase 2

`SKILL.md`, all 14 `sub-skills/*.md`, all 9 original guides, all 9 original templates, and
all 6 `execution/` scripts are unchanged. They are superseded, not yet rewired.

---

## Fact-preservation audit

Automated check across the 9 original guides vs the 28 new files: every numeric token
(`$`, `%`, `x`, ranges) and every `[2025]` currency tag.

```
distinct numeric/tag tokens  originals=274  new=314
tokens present in originals but missing from new files: 0
```

All formulas, thresholds, source attributions (vidIQ 5.08M channels, Retention Rabbit
150M+ minutes, Focus Digital Dec 2025, Backlinko, HubSpot, BrightEdge, Wistia, Adobe,
AIR Media-Tech, 10xCreator, AmpiFire, YouTube Creator Academy, JI Digital, Beaupre,
Tubefilter/Digital i, Edelman, MrBeast), and all edge cases survive.

---

## Phase 3–6 plan (not started)

| Phase | Work | Expected effect |
|---|---|---|
| 3 | Rewrite 14 sub-skills to 800–1,800 tok: replace "read guide X fully" with targeted anchor loads into the atomic files; collapse DataForSEO/NanoBanana prose to a one-line conditional pointing at `integrations/`; convert `audit` and `competitor` from 4 parallel agents to 2×2 batched Map-Reduce with a ≤1,500-token coordinator brief; point template loads at `channel_profiles.yaml` deltas | Cold-prefill under 2,500 per command |
| 4 | Compress `SKILL.md` to ≤1,200 tok, static and byte-identical for prefix caching: routing table for 14 commands, max-2 concurrency rule, ≤1,024-char frontmatter description; move MCP and script prose out | Tier 1 cache hit on every call |
| 5 | Optional: `--summarize` JSON helpers on the 6 `execution/` scripts | Fewer tokens reading script output |
| 6 | Verification eval suite: token counts per command, fact-preservation re-run, broken-reference scan | Confirms the ≤2,500 target |
| — | Delete the 9 original guides and 9 original templates once Phase 3 rewires every caller | Removes 31,277 tok of dead weight |

Deleting the originals is deliberately deferred: until Phase 3 lands, the sub-skills still
reference the old paths, and removing them first would break the skill.
