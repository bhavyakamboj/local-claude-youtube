# Fallback Paths: Execution Scripts, Free Web Search & Manual Input

The default path for every sub-skill. Read this instead of the MCP integration files when
the optional servers are not configured.

## Priority Order

1. **`yt-dlp`** -- free, no API key. Prefer it for any YouTube metadata, transcripts, or
   channel info the execution scripts cannot supply.
2. **Execution scripts** in `execution/` -- YouTube Data API v3, costs Data API quota.
3. **`free-web-search` skill** -- for web research when DataForSEO is unavailable.
   Check whether it is installed locally. If absent, ask the user to install it from
   https://github.com/vksco/free-web-search; do not use built-in WebSearch.
4. **Manual input from the user** -- ask them to paste YouTube Studio numbers when
   web research is not required or they do not want to install the skill.

Never block a workflow because an optional MCP server is unavailable.

## DataForSEO unavailable

When a DataForSEO tool call fails or the tool is absent:

| Need | Fallback |
|------|----------|
| YouTube SERP for a keyword | `free-web-search` `[keyword] youtube`, then review the top results manually for view counts, title patterns, and Shorts vs long-form mix |
| Search volume / difficulty / intent | Google Trends (YouTube Search filter) for direction; `references/data/benchmarks.yaml` for niche benchmarks |
| Trend seasonality | Google Trends manually; label the output as directional, not measured |
| Video metadata / comments / transcript | `execution/fetch_channel_data.py`, `execution/search_competitor_videos.py`, `execution/fetch_transcript.py` |
| Competitor thumbnails | `free-web-search` `[keyword] youtube` and manually review thumbnail patterns |

State in the output which inputs are measured versus estimated.

## NanoBanana unavailable

Deliver the text-based thumbnail brief only -- focal point, expression, text overlay, hex
palette, composition, and the 168x94px mobile check. It is detailed enough for any designer
to execute. See `references/integrations/nanobanana.md` for the generation path when the
server is present.

## Execution scripts

Scripts require YouTube API credentials. Before calling any script:

1. Check whether the `YOUTUBE_API_KEY` environment variable exists
2. If missing, give the user setup instructions instead of failing silently
3. For Analytics API scripts, check that an OAuth token exists

If credentials are absent, ask the user to provide data manually -- YouTube Studio
screenshots or a description of their metrics both work.

| Script | Purpose | Quota Cost |
|--------|---------|-----------|
| `execution/fetch_channel_data.py` | Channel stats + last N videos via Data API v3 | ~16 units |
| `execution/fetch_video_analytics.py` | Private analytics (own channel, OAuth) | ~5 units |
| `execution/search_competitor_videos.py` | Search competitor videos (expensive) | 100 units/search |
| `execution/fetch_transcript.py` | Video transcript extraction | 1-2 units |
| `execution/utils/quota_tracker.py` | Tracks the 10K unit/day quota | 0 units |
| `execution/utils/youtube_auth.py` | API key + OAuth handler | 0 units |

## Quota guardrails

- Data API quota is **10K units/day**, resetting at Pacific midnight
- `search_competitor_videos.py` costs **100 units per search** -- at most ~100 searches/day
- Budget `fetch_channel_data.py` at ~16 units per call, `fetch_transcript.py` at 1-2 units
- Never re-fetch data already retrieved in the same session

## Never available

No API exposes competitor **private** analytics -- retention, RPM, and CTR for another
channel are inaccessible through any path. Estimate from public signals (view counts,
engagement ratios, upload cadence) and say so explicitly.
