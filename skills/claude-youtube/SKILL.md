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
tools:
  - Read
  - Write
  - Bash
  - WebSearch
  - Edit
  - Grep
  - Glob
  - Agent
---

# Claude YouTube

Router for 14 sub-skills. Load exactly one sub-skill, load only the reference
slices it names, and never pre-load a whole reference directory.

## Command Router

| Command | Load | Triggers |
|---|---|---|
| `/youtube audit` | `sub-skills/audit.md` | "audit my channel", "channel health", "isn't growing" |
| `/youtube seo` | `sub-skills/seo.md` | "video SEO", "rank higher", "keyword research" |
| `/youtube script` | `sub-skills/script.md` | "write a script", "script my video" |
| `/youtube hook` | `sub-skills/hook.md` | "write a hook", "improve my intro", "first 30 seconds" |
| `/youtube thumbnail` | `sub-skills/thumbnail.md` | "thumbnail brief", "improve CTR", "design thumbnail" |
| `/youtube strategy` | `sub-skills/strategy.md` | "channel strategy", "content plan", "positioning" |
| `/youtube calendar` | `sub-skills/calendar.md` | "content calendar", "upload schedule" |
| `/youtube shorts` | `sub-skills/shorts.md` | "Shorts", "short video", "vertical video" |
| `/youtube analyze` | `sub-skills/analyze.md` | "analyze metrics", "why are views dropping" |
| `/youtube repurpose` | `sub-skills/repurpose.md` | "repurpose video", "turn into Shorts", "extract clips" |
| `/youtube monetize` | `sub-skills/monetize.md` | "monetize", "revenue", "brand deals" |
| `/youtube competitor` | `sub-skills/competitor.md` | "competitor analysis", "spy on channel" |
| `/youtube metadata` | `sub-skills/metadata.md` | "upload metadata", "title and description" |
| `/youtube ideate` | `sub-skills/ideate.md` | "video ideas", "what should I make next" |

Unclear match → ask one clarifying question. Request spanning several
commands → run them sequentially, passing each output as the next input.

## Before Invoking a Sub-Skill

Collect: **niche** (specific, not "tech") · **size tier** · **primary goal**
(growth / monetisation / authority / community). For `audit`, `analyze`, and
`competitor`, also collect the channel URL or @handle. If any is missing, ask.

Classify the channel into one of 9 archetypes and read that profile's block
from `templates/channel_profiles.yaml`. Never open `templates/*-channel.md`.

## Concurrency — Hard Limit

**Never run more than 2 agents at once.** `audit` and `competitor` use
2×2 Map-Reduce: coordinator brief → batch of 2 → merge → batch of 2 → merge.
Each worker gets only its own slices and returns ≤1,200 tokens. All other
sub-skills run inline. No Agent tool → run the dimensions sequentially.

## References — Load Slices, Not Guides

Each sub-skill lists the exact slices it needs, often down to a `##` heading.
Load only those. Numbers live in `references/data/benchmarks.yaml` (grep by
key, don't read whole). MCP tool details live in `references/integrations/`,
loaded only when that tool is actually present; the default data path is
`references/integrations/fallbacks.md` (yt-dlp → execution scripts →
WebSearch → ask the user). Never load a superseded guide named in a
sub-skill's "do not load" line.

Scripts need credentials: check `YOUTUBE_API_KEY` (and an OAuth token for
analytics) first; if absent, ask the user to paste their data rather than
failing silently.

## Quality Gates

1. **Specificity** — actionable for THIS channel; no "post consistently"
   without a cadence for their tier.
2. **Data grounding** — every benchmark cited from a reference slice; never
   invent numbers. Say "benchmark unavailable" instead.
3. **Completeness** — every section in the sub-skill's output template
   present.

On failure: name the gate, re-read the relevant slice, regenerate only the
failing sections, re-check. Still failing after 2 attempts → deliver with
explicit caveats.

Output markdown by default (`metadata` → copy-paste plain text, `calendar` →
table, `audit` → scored report). End with a "Next Steps" section pointing to
the logical next sub-skill.