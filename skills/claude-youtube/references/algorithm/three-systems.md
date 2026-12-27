# Three-System Architecture & Satisfaction Signals

YouTube operates three distinct recommendation systems, each with its own signal hierarchy:

| System | Primary Surface | Core Signals |
|--------|----------------|--------------|
| **Browse** | Home feed, Subscriptions | Personalization, satisfaction, freshness |
| **Search** | Search results | Query relevance, metadata, engagement |
| **Shorts** | Shorts feed | Completion rate, loops, freshness |

- Each system ranks and serves content independently
- A video can perform well in one system and poorly in another
- `[2025]` Beaupre (January 2025): YouTube is a "per-viewer prediction engine", satisfaction-weighted

## 4-Layer Testing Cascade

Videos are tested through progressively wider audiences:

1. **Core audience** -- Subscribers and frequent viewers
2. **Expanded** -- Similar interest profiles
3. **Broader** -- Wider demographic/topic match
4. **High authority** -- Trending/viral distribution

- Advancement to the next layer depends on performance relative to predictions at each stage

## Satisfaction Signals (Ranked)

| Signal | Weight Notes |
|--------|-------------|
| **Shares** | Strongest per-action signal |
| **Repeat viewing** | Indicates high satisfaction |
| **Session continuation** | Viewer stays on platform |
| **Saves** | Bookmarking intent |
| **Surveys** | Direct satisfaction measurement |
| **Likes** | Standard positive signal |
| **Comments** | Weighted for time investment |

- **Quality Click Ratio**: clicks that convert to satisfied viewing, not just any click

## Engagement Signals

- **50+ comments replied** within 2 hours = **15-20% higher reach**
- Comment replies in the first 2 hours are critical for the testing cascade

## Core Mindset: Algorithm = Audience

Source: MrBeast methodology (validated at 100M+ views/video scale)

Whenever you hear "algorithm," replace it with "audience." The algorithm is simply a
measurement of human behavior. If people click and watch your content, YouTube will
promote it. There is no secret hack -- only understanding what your specific audience
wants and delivering it better than anyone else.

**Practical implication:** Stop optimizing for "the algorithm" and start studying human
psychology. Why do people click? Why do they leave? Why do they share? Every decision
(thumbnail, title, script, pacing) should answer these questions.

## Key Constraints & Gotchas

- **Quality Click Ratio** matters more than raw CTR -- clickbait that doesn't convert hurts ranking
- **Comment replies are time-sensitive** -- the 2-hour window is critical for the 15-20% reach boost
- Do not compare Browse performance against Search performance -- they are different systems with different baselines
