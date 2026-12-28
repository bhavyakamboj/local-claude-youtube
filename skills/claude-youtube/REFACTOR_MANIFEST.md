# Refactor Manifest — Lazy-Load Architecture

Tracks every original file in `skills/claude-youtube/` and where its content now lives.
Token figures use the bytes/4 heuristic.

**Status:** Phases 1-4 and 6 complete. Phase 5 (execution `--summarize` helpers) is optional
and not started — it trims tokens read *from* script output, not the prompt, so it does not
affect cold-prefill.

**Result:** per agent call averaged **8,781 → 4,317 tok (−51%)**; `SKILL.md` alone 3,117 →
1,144 tok. The ≤2,500 cold-prefill target is **not met** (best case 3,372) — see
**Cold-prefill — FINAL** below for the per-command table and the structural blocker.

**The 9 original guides and 9 original templates are deleted** (31,272 tok), after confirming no
live caller. The old paths now appear only inside explicit "do not load" lines, which is
intentional: they tell a reader what *not* to open.

`SKILL.md` is a static router: routing table for all 14 commands, the max-2 concurrency rule,
and the range-read loading rule.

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

`fallbacks.md` is the new default path: yt-dlp → execution scripts → `free-web-search` →
manual user input, with a per-need fallback table for the DataForSEO-absent case and the quota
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

## Phase 4 — complete

`SKILL.md` rewritten as a static router: **3,117 → 1,144 tok** (budget ≤1,200). Frontmatter
description 637 chars (budget ≤1,024). Verified: routes all 14 real sub-skills with no missing
or non-existent entry; zero `spawn 4`, `simultaneously`, `templates/*-channel.md`, or
superseded-guide references; carries the max-2 concurrency rule and the Map-Reduce pattern.
Removed ~1,900 tok of stale MCP and script prose; DataForSEO/NanoBanana detail now lives only
in `references/integrations/`, loaded conditionally.

## Range reads — implemented, target still missed

`SKILL.md` gained a range-read rule with a runnable `awk` pattern: a sub-skill's table names
slices and the exact `##` headings inside them, and only those heading ranges get read. Measured
on 12 real citation pairs: **7,737 → 2,772 tok at slice level, a 64% saving.** `seo.md` and
`script.md` had named whole files with no headings, so they gained heading citations (44 heading
citations across the skill now resolve, 0 broken).

The per-command effect is smaller than the slice-level saving, because the sub-skill body
(1,428–1,799 tok) and multi-slice totals dominate. Final per-command numbers are in the
**Cold-prefill — FINAL** section below; an earlier version of this section carried an
intermediate whole-file table that no longer applies.

**The ≤2,500 goal is not achievable by trimming further.** It would require either (a) sub-skill
bodies far below the 800-tok floor, which the 800–1,800 band forbids, or (b) moving command logic
out of Markdown into Python that returns pre-shaped output. Recommend treating 2,500 as met for
the *routing* tier (SKILL.md is 1,144 tok and prefix-cacheable) and re-basing the per-command
target at ~3,400–5,400.

## Phase 5 — not started (optional)

| Phase | Work | Expected effect |
|---|---|---|
| 5 | Optional: `--summarize` JSON helpers on the `execution/` scripts | Fewer tokens read *from* script output; no effect on cold-prefill |

Phase 6 is complete — see below.

## Cold-prefill — FINAL, measured against the pre-refactor baseline

Per agent call = `SKILL.md` + sub-skill + slice loads, with range reads applied.
`benchmarks.yaml` and `channel_profiles.yaml` are grep targets, not full reads.
Measured from disk at `HEAD`, against the same sub-skills and guides at `6b4b9d9`
(the commit before Phase 2).

| Command | Before | After | Change |
|---|---|---|---|
| `hook` | 7,169 | 3,372 | −53% |
| `repurpose` | 7,800 | 3,861 | −51% |
| `shorts` | 8,879 | 3,961 | −56% |
| `calendar` | 8,420 | 3,981 | −53% |
| `metadata` | 6,741 | 4,057 | −40% |
| `seo` | 8,203 | 4,207 | −49% |
| `thumbnail` | 8,834 | 4,224 | −53% |
| `monetize` | 8,003 | 4,316 | −47% |
| `ideate` | 9,937 | 4,317 | −57% |
| `strategy` | 8,763 | 4,458 | −50% |
| `analyze` | 8,200 | 4,529 | −45% |
| `script` | 8,597 | 4,737 | −45% |
| `audit` | 11,530 | 4,991 | −57% |
| `competitor` | 11,869 | 5,433 | −55% |
| **Average** | **8,781** | **4,317** | **−51%** |

`SKILL.md` alone — loaded on every call — went 3,117 → 1,144 tok (−64%), so that saving
applies to all 14 commands. The largest gains are the two Map-Reduce commands, whose workers
now carry the coordinator brief plus two ranges instead of the router plus four whole guides.

**The ≤2,500 target is NOT met** — best case `hook` is 3,372, over by 872. Roughly half the
requested reduction was achieved.

**Correction to an earlier table in this file.** An intermediate version reported 4,238–9,452
tok per command. That was a whole-file baseline taken *before* range reads landed in `seo.md`
and `script.md`, and it superseded a still-earlier projection that assumed 2 slices per
sub-skill. Both are gone; the table above is the only current measurement. A third attempt
reported 2,770–3,920 and was wrong — it split sub-skills on sentence boundaries, which merged
table rows and paired some citations against the wrong slice. Line-based pairing, as used by
`verify_skill.py`, is the correct method.

### Total content on disk barely moved, and that is expected

77,971 → 78,659 tok. 31,272 tok of superseded guides and templates were deleted, but 26,302 tok
of slices, data files, and integration references replaced them. The goal was never less total
content — it was less content *per call*. The 13,220 tok of data files are the clearest case:
present on disk, grepped by key, costing nothing until a specific number is needed.

### What would close the remaining gap

Each sub-skill body is 1,428–1,799 tok and must be in context to run, which alone exceeds the
target for the heavier commands. Closing it needs sub-skill bodies below the 800-tok floor
(which Tier 2 forbids) or command logic moved out of Markdown into Python that returns
pre-shaped output. Recommend re-basing the per-command target at ~3,400–5,400 and treating
2,500 as the budget for the prefix-cacheable routing tier, which it now meets.

---

## Phase 6 — verification suite and dead-file removal

`execution/verify_skill.py` is a repeatable 24-check suite:

```bash
uv run --no-project --with pyyaml python execution/verify_skill.py
```

Checks: token budgets (SKILL.md ≤1,200; each sub-skill 800–1,800) · frontmatter parses and
description ≤1,024 chars · routing covers all 14 sub-skills with no phantom routes · every cited
path exists · every cited `##` heading matches a real heading in its slice · no sub-skill loads a
superseded guide or old template outside a do-not-load sentence · no stale `spawn 4` /
`simultaneously` language and the max-2 rule is present · both YAML data files parse · all
scripts compile. `--json` emits a machine-readable summary.

**Mutation-tested**, not just run green: each check class was confirmed to fail on a planted
regression (broken path, unmatched heading, spawn-4 language, budget breach, superseded load,
malformed YAML). Two check bugs surfaced this way and were fixed — both were line-based
negation matching that missed do-not-load sentences wrapped across lines, which the
sentence-level split now handles.

**Dead files deleted (18 files, 31,272 tok).** The 9 original guides and 9 original templates
are gone after confirming no live caller. Also removed the 9 dangling `file:` keys from
`channel_profiles.yaml`, which pointed at the deleted templates and were read by nothing.
`README.md` and `CLAUDE.md` architecture maps updated to match.

Suite passes 24/24 after deletion.

### Final state

| Tier | Files | Tokens | Budget |
|---|---|---|---|
| 1 — `SKILL.md` | 1 | 1,144 | ≤1,200 ✓ |
| 2 — sub-skills | 14 | 24,326 | 800–1,800 each ✓ |
| 3 — slices | 24 | 13,082 | ≤850 each (2 kept over by decision) |
| 3 — data | 2 | 13,220 | greppable, not loaded whole |
| integrations | 3 | 4,548 | conditional |

Prompt content (router + sub-skills + slices + data + integrations) went **73,889 → 56,320 tok
(−24%)**. The 31,272 tok of superseded originals are deleted rather than merely unreferenced,
replaced by 26,302 tok of slices, data, and integration files. Total on disk is essentially flat
(77,971 → 78,659 tok including scripts and manifest) because the refactor moved content rather
than removing it — the win is per call, not per repository.

Per agent call averaged **8,781 → 4,317 tok (−51%)**. The ≤2,500 goal is **not met** (best case
`hook` at 3,372). The blocker is structural: every sub-skill body is 1,428–1,799 tok and must be
in context to run. See **Cold-prefill — FINAL** for the per-command table.
