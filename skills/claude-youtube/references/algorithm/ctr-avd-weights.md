# CTR Benchmarks, AVD & Watch-Time Weighting

Machine-readable copy of every number in this file: `references/data/benchmarks.yaml`
(`ctr.*`, `retention.avd`). Grep that file when you only need the figure.

## CTR by Traffic Source `[2025]`

Source: Focus Digital (single-agency report), December 2025

| Traffic Source | Average CTR |
|---------------|-------------|
| Search | 12.5% |
| Suggested | 9.5% |
| Browse | 3.5% |
| External | 2.8% |

## CTR Performance Tiers

| CTR Range | Assessment |
|-----------|------------|
| Below 3% | Fix needed |
| 4-6% | Average |
| 7-10% | Good |
| 10%+ | Exceptional |

## Average View Duration (AVD)

Source: Retention Rabbit, 150M+ minutes analyzed

- **Average AVD**: 23.7%
- **Only 16.8%** of videos surpass 50% AVD
- **Below 40% AVD** = deprioritized by the algorithm
- **50%+ AVD = 3x more likely** to be recommended (see `references/analytics/metrics-hierarchy.md`)

## Context-Adaptive Weighting

Watch time is weighted differently depending on device and content type:

| Context | Watch Time Weight |
|---------|------------------|
| TV / CTV | Higher |
| Mobile | Lower (relative to TV) |
| Podcasts | Higher |
| Music | Lower (relative to podcasts) |

## Key Constraints & Gotchas

- **Browse CTR is naturally low** (3.5%) -- do not compare it against Search CTR (12.5%); they are different systems
- **AVD below 40% triggers deprioritization** -- retention is non-negotiable
- **TV/CTV watch time is weighted higher** -- optimize for lean-back viewing if targeting living room audiences
