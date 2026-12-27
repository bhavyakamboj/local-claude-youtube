# YouTube Analytics API & Reporting API

Machine-readable quota/limit values: `references/data/benchmarks.yaml` (`api_quota.*`).

## YouTube Analytics API

### Queryable Metrics

- `views`, `engagedViews`, `estimatedMinutesWatched`, `averageViewDuration`
- `estimatedRevenue`, `estimatedAdRevenue`, `grossRevenue`, `CPM`
- `likes`, `dislikes`, `comments`, `shares`
- `subscribersGained`, `subscribersLost`
- `cardClickRate`, `playlistViews`, `playlistStarts`

**`engagedViews`** `[2025]`: Official metric since April 2025. For long-form, equals `views`. For Shorts, captures the pre-March 2025 view counting (minimum watch time required). Use `engagedViews` for accurate Shorts performance comparison across the view counting change.

### Available Dimensions

- **Time**: `day`, `month`
- **Geography**: `country`, `province`, `city`
- **Demographics**: `ageGroup`, `gender`
- **Device**: `deviceType`, `operatingSystem`
- **Source**: `insightTrafficSourceType`
- **Content**: `video`, `playlist`, `liveOrOnDemand`, `subscribedStatus`

### Limits

- Max **200 results** per query
- Groups up to **500 videos**

## YouTube Reporting API

- Bulk CSV exports
- **24-hour** granularity
- **60-day** data availability window
- `channel_reach_basic_a1` report: thumbnail impressions and CTR

## Key Constraints & Gotchas

- Analytics API caps at 200 results per query; paginate for large datasets
- Reporting API data only available for 60 days; export regularly
