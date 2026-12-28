# API Access Tiers, Quota & Competitor Gap Analysis

Machine-readable quota values: `references/data/benchmarks.yaml` (`api_quota.*`, `strategy.outlier_definition`).

## API Access Tiers

| Data Type | API | Auth | Notes |
|-----------|-----|------|-------|
| Public data | Data API v3 | API key | **10K units/day** quota |
| Search queries | Data API v3 | API key | **100 units** per search call |
| Own analytics | Analytics API | OAuth | Channel owner only |
| Bulk export | Reporting API | OAuth | Channel owner only |
| Competitor public data | Data API v3 | API key | No private metrics |
| Keyword trends | DataForSEO Google Trends | API key | `type: youtube` parameter |
| SERP data | DataForSEO YouTube SERP API | API key | -- |
| Transcripts | MCP servers | Varies | Third-party tools |

### Limitations

- **No competitor private data** accessible via any API
- Data API quota resets daily at Pacific midnight

## Competitor Keyword Gap Analysis

### Workflow

1. Identify **3-5 competitors** in your niche
2. Export their top-performing videos
3. Identify **outliers** (3-10x their average views)
4. Reverse-engineer why outliers performed
5. Check comments for **unaddressed questions**
6. Use YouTube Analytics **"What your audience watches"** report

### Tools

| Tool | Use Case |
|------|----------|
| `/youtube competitor` | Keyword, format and audience gap analysis with outlier detection |
| `execution/fetch_channel_data.py` | Competitor channel stats and recent videos (~16 Data API units) |
| `execution/search_competitor_videos.py --flag-outliers` | Flags videos at 3x+ channel average (100 Data API units per search) |
| YouTube Analytics | "What your audience watches" report (own channel) |

## Key Constraints & Gotchas

- Data API quota is 10K units/day; search costs 100 units per call (max 100 searches/day)
- Competitor private analytics (retention, RPM, CTR) are never accessible
