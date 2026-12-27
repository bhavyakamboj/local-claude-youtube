# Refactor Manifest — Lazy-Load Architecture

Tracks every original file in `skills/claude-youtube/` and where its content now lives.
Token figures use the bytes/4 heuristic.

**Status:** Phases 1-3 complete. Phase 4 (SKILL.md compression), Phase 5 (execution helpers),
and Phase 6 (verification) are pending.

**The 9 original guides and 9 original templates are still on disk but no longer loaded.**
Every sub-skill now points at the atomic slices; the old paths appear only inside explicit
"Do **not** load" lines. They are retained until Phase 4/6 confirm no caller remains, then
deleted — 31,277 tokens of dead weight.

`SKILL.md` is untouched so far, so it still describes the superseded architecture (4
simultaneous agents, old reference table). Phase 4 replaces it.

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

## Phase 3: sub-skill rewrite

All 14 sub-skills rewritten to load atomic slices instead of whole guides. Two structural
changes:

**Targeted loading.** Every sub-skill gained a "References (load slices, not whole guides)"
table mapping each *need* to one file plus the specific `##` heading inside it, and an explicit
"Do **not** load" line naming the superseded guide. DataForSEO and NanoBanana prose collapsed
to a short conditional that loads `references/integrations/*` only when the tool is present;
`references/integrations/fallbacks.md` is the default path everywhere.

**2×2 Map-Reduce for `audit` and `competitor`.** The old "spawn 4 parallel agents, all
simultaneously" instruction is replaced by:

```
Coordinator emits brief (<=1,500 tok)
  -> Batch 1: 2 agents in parallel (audit: A=SEO, B=Performance | competitor: A=Top video, B=Keyword gap)
  -> Merge 1
  -> Batch 2: 2 agents in parallel (audit: C=Strategy, D=Monetisation | competitor: C=Format, D=Audience)
  -> Merge 2, resolving conflicts against Merge 1
```

Each worker loads only its own two slices and returns a <=1,200-token report. Both files carry
an explicit "Never exceed 2 concurrent agents" quality criterion and an inline fallback that runs
the four dimensions sequentially when the Agent tool is unavailable.

Output templates, quality criteria, and every instruction are preserved — only the loading
strategy and concurrency model changed. Sub-skill total: 29,086 → 24,279 tokens (-16%).

### Per-file token counts (target band 800-1,800)

| Sub-skill | Tokens | Sub-skill | Tokens |
|---|---|---|---|
| analyze | 1,783 | metadata | 1,796 |
| audit | 1,799 | monetize | 1,761 |
| calendar | 1,789 | repurpose | 1,677 |
| competitor | 1,797 | script | 1,790 |
| hook | 1,535 | seo | 1,767 |
| ideate | 1,792 | shorts | 1,428 |
| strategy | 1,786 | thumbnail | 1,775 |

All 14 land inside the band. Eight files (analyze, audit, calendar, ideate, metadata, monetize,
strategy, thumbnail) sit within ~40 tokens of the ceiling, so any future addition to them
breaches the budget — trim before adding.

### Smoke checks passed

- **Broken references:** zero. Every `references/`, `templates/`, and `execution/` path cited in
  a sub-skill exists on disk.
- **Old guides:** every mention of the 9 superseded guides is inside an explicit
  "Do **not** load" line. No sub-skill instructs a reader to open one.
- **Old templates:** no sub-skill cites a `templates/*-channel.md` file; all use
  `channel_profiles.yaml`.
- **Stale concurrency language:** no remaining "spawn 4" or "simultaneously" instructions.

### Oversized Tier 3 files — deferred by decision

`monetization/revenue-streams.md` (992 tok) and `thumbnail/design-ab-testing.md` (848 tok) exceed
the 800-token guideline. Splitting them would fragment single coherent tables, so they stay as-is.
Their callers already reference specific headings rather than the whole file — `monetize.md` names
`## Brand Deals`, `## Channel Memberships`, `## Shorts Monetisation`, and
`## External Revenue Streams`; `thumbnail.md` names `## Visual Design Rules`, `## A/B Testing`,
and `## Information Split Rule`. **Revisit only if Phase 6 cold-prefill still misses budget.**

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

## Phase 4–6 plan (not started)

| Phase | Work | Expected effect |
|---|---|---|
| 4 | Compress `SKILL.md` to ≤1,200 tok, static and byte-identical for prefix caching: routing table for 14 commands, max-2 concurrency rule, ≤1,024-char frontmatter description, atomic reference table, script/MCP prose removed | Tier 1 cache hit on every call; removes the ~1,900 tok of stale MCP and script prose |
| 5 | Optional: `--summarize` JSON helpers on the 6 `execution/` scripts | Fewer tokens reading script output |
| 6 | Verification eval suite: per-command token counts, fact-preservation re-run, broken-reference scan, and a check that no sub-skill still cites an old guide | Confirms the ≤2,500 target |
| — | Delete the 9 original guides and 9 original templates after Phase 6 confirms no callers | Removes 31,277 tok of dead weight |

## Cold-prefill projection

Per-command cold-prefill after Phase 3, assuming SKILL.md is compressed to the 1,200-token
target in Phase 4:

| Command | SKILL.md | Sub-skill | Slices loaded | Projected |
|---|---|---|---|---|
| `hook` | 1,200 | 1,535 | 1,181 (2 slices) + benchmarks grep | ~3,900 |
| `shorts` | 1,200 | 1,428 | 1,191 (2 slices) | ~3,800 |
| `seo` | 1,200 | 1,767 | 1,601 (3 slices) | ~4,600 |
| `audit` (coordinator) | 1,200 | 2,056 | ~400 (merge only) | ~3,700 |
| `audit` (worker) | 0 | brief 1,500 | ~1,100 (2 slices) | ~2,600 |
| `competitor` (worker) | 0 | brief 1,500 | ~1,250 (2 slices) | ~2,750 |

**The Map-Reduce split is what makes the target reachable for `audit` and `competitor`:** each
worker sees the ≤1,500-token brief plus two slices, not SKILL.md plus the coordinator plus four
guides. Single-threaded commands sit above 2,500 because their sub-skill and slices are both
large; closing that gap is Phase 4's job (SKILL.md 3,117 → 1,200) and, if still short, Phase 5.
