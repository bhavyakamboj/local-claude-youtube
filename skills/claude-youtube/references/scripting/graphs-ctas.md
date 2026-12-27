# Retention Graph Diagnosis, CTAs & Outlier Analysis

Machine-readable copy of every number here: `references/data/benchmarks.yaml` (`retention.suspension_bridge`, `retention.sawtooth`).

## Retention Graph Diagnosis

| Pattern | Visual Shape | Diagnosis | Fix |
|---------|-------------|-----------|-----|
| **Sharp cliff** | 20%+ lost in first 15s | Hook failure | Rebuild 0:00-0:15 |
| **Steady decline** | Gradual downward slope | Normal/expected | Optimize pacing |
| **Mid-video valley** | Dip at 40-60% mark | Pacing issue | Add pattern interrupt or reorder content |
| **Spikes/bumps** | Upward blips | Rewatch moments | Create more of these intentionally |
| **Suspension bridge** | High retention through open loops | Excellent scripting | **68% higher completion** |
| **Sawtooth** | Zigzag from pattern interrupts | Active re-engagement | **43% higher completion** |

## CTA Placement & Conversion

### Viewer Reach Data

- Only **16%** of viewers reach the final 10% of a video
- At **~1 min mark**: ~60% of viewers still watching
- At **~4 min mark**: ~35% of viewers still watching

### Best Practices

| Strategy | Impact |
|----------|--------|
| Place CTA after first value delivery (1-3 min) | Catches majority of viewers |
| Embedded CTAs (visual + verbal) | **380% conversion increase** over verbal-only |
| With CTA: 1 sub per 33 views | **2.5x better** than without CTA (1 per 83 views) |
| "Join the family" vs "subscribe" | **150% growth boost** |

### Dual CTA Strategy

- **First CTA** at ~1 min = reaches ~60% of viewers
- **Second CTA** at ~4 min = reaches ~35% of viewers
- Never save the only CTA for the end (only 16% see it)

## Ruthless Pacing & Final Payoff

Source: MrBeast methodology (validated at 100M+ views/video scale)

- Remove every dull moment. Have critical friends roast your video to find dead spots.
- Use different camera angles and fast cuts to maintain visual stimulation.
- Ensure a **strong payoff at the end** (reveal, winner, result) so viewers have a compelling reason to stay until the last second -- this directly boosts AVD.

## The 100-Video Rule

Source: MrBeast methodology

Your first videos will be terrible. Commit to making 100 videos and improving one
specific thing each time -- script, editing, camera presence, pacing. Micro-improvements
compound exponentially. Do not expect results before video ~50.

## Outlier Analysis Method

Don't rely on guesswork. Look for outlier videos from smaller channels that suddenly get
10x-1000x their normal views. Analyse what made that specific video work. Study A/B
thumbnail tests from successful creators in your niche.

## Key Constraints & Gotchas

- **Only 16% reach the final 10%** of a video -- any CTA placed only at the end is seen by a fraction of viewers
- **The suspension bridge pattern (open loops)** delivers the highest completion rate improvement (68%) -- prioritize open-loop scripting over other techniques
