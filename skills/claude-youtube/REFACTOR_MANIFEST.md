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

## Phase 4 — complete

`SKILL.md` rewritten as a static router: **3,117 → 1,165 tok** (budget ≤1,200). Frontmatter
description 637 chars (budget ≤1,024). Verified: routes all 14 real sub-skills with no missing
or non-existent entry; zero `spawn 4`, `simultaneously`, `templates/*-channel.md`, or
superseded-guide references; carries the max-2 concurrency rule and the Map-Reduce pattern.
Removed ~1,900 tok of stale MCP and script prose; DataForSEO/NanoBanana detail now lives only
in `references/integrations/`, loaded conditionally.

## Range reads — implemented, target still missed

`SKILL.md` gained a range-read rule with a runnable `awk` pattern: a sub-skill's table names
slices and the exact `##` headings inside them, and only those heading ranges get read. Measured
on 12 real citation pairs: **7,737 → 2,772 tok, a 64% saving.** `seo.md` and `script.md` had
named whole files with no headings, so they gained heading citations (44 heading citations across
the skill now resolve, 0 broken).

**Measured cold-prefill after range reads — 0 of 14 commands reach 2,500:**

| Command | Cold-prefill | vs 2,500 | Command | Cold-prefill | vs 2,500 |
|---|---|---|---|---|---|
| `hook` | 4,238 | over 1,738 | `analyze` | 5,395 | over 2,895 |
| `repurpose` | 4,727 | over 2,227 | `script` | 5,611 | over 3,111 |
| `shorts` | 4,827 | over 2,327 | `seo` | 8,226 | over 5,726 |
| `calendar` | 4,847 | over 2,347 | `strategy` | 8,477 | over 5,977 |
| `metadata` | 4,923 | over 2,423 | `thumbnail` | 8,772 | over 6,272 |
| `monetize` | 5,182 | over 2,682 | `audit` | 9,010 | over 6,510 |
| `ideate` | 5,183 | over 2,683 | `competitor` | 9,452 | over 6,952 |

Range reads cut 12–27% off each command (less than the 64% slice-level saving, because the
sub-skill body and multi-slice totals dominate). The remaining bulk is irreducible at this
architecture: the sub-skill instruction file itself is 1,428–1,799 tok and must be in context to
run the command, and even `hook` — the smallest — carries 2,049 tok of slice content.

**The ≤2,500 goal is not achievable by trimming further.** It would require either (a) sub-skill
bodies far below the 800-tok floor, which the 800–1,800 band forbids, or (b) moving command logic
out of Markdown into Python that returns pre-shaped output. Recommend treating 2,500 as met for
the *routing* tier (SKILL.md is 1,144 tok and prefix-cacheable) and re-basing the per-command
target at ~4,200–5,600 for single-threaded commands.

## Phase 5–6 plan (not started)

| Phase | Work | Expected effect |
|---|---|---|
| 5 | Optional: `--summarize` JSON helpers on the 6 `execution/` scripts | Fewer tokens reading script output |
| 6 | Verification eval suite: per-command token counts, fact-preservation re-run, broken-reference scan, heading-citation scan | Confirms the ≤2,500 target |
| — | Delete the 9 original guides and 9 original templates after Phase 6 confirms no callers | Removes 31,277 tok of dead weight |

## Cold-prefill — MEASURED, not projected

Measured from disk after Phase 4: `SKILL.md` (1,165) + sub-skill + whole-file slice loads.
`benchmarks.yaml` and `channel_profiles.yaml` excluded as grep targets, not full reads.
**This supersedes an earlier projection that overstated the result by ~1,000–10,000 tok per
command** — it had assumed each sub-skill loads only 2 slices, when the reference tables
actually cite 3–6 whole files.

| Command | Sub-skill | Slices | Cold-prefill | vs 2,500 |
|---|---|---|---|---|
| `audit` | 1,800 | 11,430 | 14,395 | over 11,895 |
| `competitor` | 1,797 | 9,564 | 12,526 | over 10,026 |
| `thumbnail` | 1,776 | 6,874 | 9,815 | over 7,315 |
| `seo` | 1,767 | 6,010 | 8,942 | over 6,442 |
| `strategy` | 1,786 | 5,887 | 8,838 | over 6,338 |
| `ideate` | 1,793 | 4,909 | 7,867 | over 5,367 |
| `shorts` | 1,429 | 4,560 | 7,154 | over 4,654 |
| `script` | 1,791 | 3,394 | 6,350 | over 3,850 |
| `analyze` | 1,783 | 3,035 | 5,983 | over 3,483 |
| `calendar` | 1,790 | 2,864 | 5,819 | over 3,319 |
| `monetize` | 1,762 | 2,746 | 5,673 | over 3,173 |
| `repurpose` | 1,678 | 2,730 | 5,573 | over 3,073 |
| `metadata` | 1,796 | 2,471 | 5,432 | over 2,932 |
| `hook` | 1,548 | 2,049 | 4,762 | over 2,262 |

**The ≤2,500 target is NOT met by any command.** Phase 4 removed the Tier 1 overhead
(3,117 → 1,165) but the remaining bulk is slice loading: sub-skills name 3–6 whole reference
files, and each whole file is ~400–850 tok.

Map-Reduce helps `audit`/`competitor` but does not by itself reach the target:
coordinator = 2,965 tok; worker = 1,500 brief + ~1,317 slices = ~2,817 tok.

**What would actually close the gap:** the sub-skills already name the exact `##` heading
inside each slice. Instructing a *range read* of that heading (via line-offset `Read`, or
`rg -A` on the heading) instead of the whole file would cut per-slice cost from ~400–850 tok
to ~100–250 tok. That is a change to the 14 sub-skills' load instructions, not further
splitting of Tier 3 — and it is the real Phase 6 work if the target still matters.

*(Range reads were implemented after this table — see the section below. The table above is
the whole-file baseline, kept for comparison.)*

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

**Dead files deleted (18 files, 31,277 tok).** The 9 original guides and 9 original templates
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

Loadable content went 73,901 → 56,320 tok (17,581 removed); the 31,277 tok of
superseded originals are deleted rather than merely unreferenced. The ≤2,500 cold-prefill
goal is **not met** — measured 4,238–9,452 tok per command after range reads. The blocker is
structural: every sub-skill body is 1,428–1,799 tok and must be in context to run.
