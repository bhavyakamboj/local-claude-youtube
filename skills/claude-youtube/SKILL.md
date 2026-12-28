---
name: youtube
description: >
  YouTube creator skill. Channel audits, video SEO, retention-engineered
  scripts, hook writing, thumbnail briefs, content strategy, content
  calendars, Shorts optimisation, analytics interpretation, monetisation
  planning, competitor research, cross-platform repurposing, upload metadata
  packages, and data-driven video ideas. Triggers on: "youtube", "channel",
  "video", "views", "subscribers", "watch time", "shorts", "thumbnail",
  "CTR", "retention", "monetize", "script", "hook", "upload", "youtube
  audit", "video ideas", "content calendar", "competitor analysis",
  "repurpose video", "youtube seo", "youtube strategy", "youtube analytics".
argument-hint: "<audit|seo|script|hook|thumbnail|strategy|calendar|shorts|analyze|repurpose|monetize|competitor|metadata|ideate> [niche | channel URL/@handle | topic]"
tools:
  - Read
  - Write
  - Bash
  - Edit
  - Grep
  - Glob
  - Agent
---

# Claude YouTube

Router for 14 sub-skills. Load exactly one sub-skill, range-read only the
reference slices it names, never pre-load a whole reference directory.

## Command Router

| Command | Load | Also triggers on |
|---|---|---|
| `audit` | `sub-skills/audit.md` | channel health, isn't growing |
| `seo` | `sub-skills/seo.md` | rank higher, keyword research |
| `script` | `sub-skills/script.md` | script my video |
| `hook` | `sub-skills/hook.md` | improve my intro, first 30 seconds |
| `thumbnail` | `sub-skills/thumbnail.md` | improve CTR, design thumbnail |
| `strategy` | `sub-skills/strategy.md` | content plan, positioning |
| `calendar` | `sub-skills/calendar.md` | upload schedule |
| `shorts` | `sub-skills/shorts.md` | short video, vertical video |
| `analyze` | `sub-skills/analyze.md` | why are views dropping |
| `repurpose` | `sub-skills/repurpose.md` | turn into Shorts, extract clips |
| `monetize` | `sub-skills/monetize.md` | revenue, brand deals |
| `competitor` | `sub-skills/competitor.md` | spy on channel |
| `metadata` | `sub-skills/metadata.md` | title and description |
| `ideate` | `sub-skills/ideate.md` | what should I make next |

Commands are `/youtube <command>`. Unclear match → ask one clarifying
question. Request spanning several commands → run them sequentially, passing
each output as the next input.

## Before Invoking a Sub-Skill

Collect: **niche** (specific, not "tech") · **size tier** · **primary goal**
(growth / monetisation / authority / community). For `audit`, `analyze`, and
`competitor`, also collect the channel URL or @handle. If any is missing, ask.

Classify the channel into one of 9 archetypes and read that profile's block
from `templates/channel_profiles.yaml`. Never open `templates/*-channel.md`.

## Concurrency — Hard Limit

**Never run more than 2 agents at once.** `audit` and `competitor` use
2×2 Map-Reduce: coordinator brief → batch of 2 → merge → batch of 2 → merge.
Workers use only their slices and return ≤1,200 tokens; otherwise run inline.

## References — Range-Read, Never Whole Files

A sub-skill's reference table names slices and, after `→` or "read the",
the exact `##` headings inside them. **Read only those heading ranges.**
Do not open a slice whole, and never a whole reference directory.

```bash
awk '/^## Hook Structure/{f=1} f&&/^## /&&!/Hook Structure/{exit} f' <file>
```

Repeat per heading; join consecutive headings into one range. Whole-file
reads are correct only when no heading is named. Cuts slice cost ~64%.

Numbers live in `references/data/benchmarks.yaml` — grep by key, never read
whole. MCP tool details live in `references/integrations/`, loaded only when
that tool is present; the default data path is
`references/integrations/fallbacks.md`. For web research, use the locally
installed `free-web-search` skill; if it is unavailable, ask the user to
install it from https://github.com/vksco/free-web-search. Do not use built-in
WebSearch or load superseded guides named in sub-skill exclusions. Scripts
need `YOUTUBE_API_KEY` (plus OAuth for analytics); if absent, ask the user to
paste data rather than failing.

## Quality Gates

1. **Specificity** — actionable for THIS channel; no "post consistently"
   without a cadence for their tier.
2. **Data grounding** — every benchmark from a reference slice; never invent
   numbers. Say "benchmark unavailable" instead.
3. **Completeness** — every section in the sub-skill's output template present.

On failure: name the gate, re-read the relevant range, regenerate only the
failing sections, re-check. Still failing after 2 attempts → deliver with
explicit caveats.

Output markdown by default (`metadata` → copy-paste plain text, `calendar` →
table, `audit` → scored report). End with "Next Steps" pointing to the
logical next sub-skill.