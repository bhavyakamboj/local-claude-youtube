# Monetize

Audits all seven YouTube revenue streams against the creator's channel size, niche, and
audience, then builds a 90-day activation roadmap with specific revenue targets. Bridges
YouTube-native monetisation with external revenue to maximise total creator income.

## Inputs Required

**Required:** channel size (subscribers) · niche · current revenue streams (which are active) ·
monthly views.
**Optional:** audience demographics (age range, geography, gender split, interests) · existing
products or services.

## References (load slices, not whole guides)

| Need | Load |
|------|------|
| YPP tiers, FTC disclosure, strike policy, July 2025 inauthentic-content rule | `references/monetization/ypp-compliance.md` (520 tok) |
| RPM/CPM by niche, geographic and seasonal factors | `references/monetization/rpm-cpm.md` (365 tok) |
| Stream parameters, brand deal rates, Shorts pooling, external fees | `references/monetization/revenue-streams.md` (992 tok) — read only the `##` sections needed: `## Brand Deals`, `## Channel Memberships`, `## Shorts Monetisation` (when Shorts views are material), `## External Revenue Streams` (funnels) |
| Archetype revenue ranking | `templates/channel_profiles.yaml` → matching profile's `monetisation` list |
| Numbers only | Grep `references/data/benchmarks.yaml` for `ypp`, `revenue_streams`, `cpm_rpm` |

Do **not** load `references/monetization-guide.md` or `references/analytics-guide.md`; both
superseded. **Data retrieval:** default path `references/integrations/fallbacks.md` — no
DataForSEO dependency; this skill works from user-stated numbers plus the reference benchmarks.

## Parallel Agents

Not required. Execute sequentially.

## Step-by-Step Execution

1. **Load the slices** above.
2. **Determine YPP tier**: none, expanded (500 subs + 3K watch hours or 3M Shorts views/90 days),
   or full (1K subs + 4K watch hours or 10M Shorts views/90 days). List unlocked features, the
   ~1-month review time, and the 2-step-verification / no-active-strikes / linked-AdSense
   requirements common to both tiers.
3. **Estimate current monthly ad revenue**: monthly views × niche RPM ÷ 1000. RPM is post-45%-cut
   and always below CPM.
4. **Revenue gap analysis across all 7 streams** (AdSense display, Shorts ad share, Memberships,
   Super Chat/Thanks, Shopping affiliate, Brand deals, External funnels): status
   (active/available/locked), potential at current scale, and the gap.
5. **Build the priority activation roadmap**, ranked by potential at current scale, effort, and
   time to first dollar. Small channels prioritise brand deals and external funnels over ad
   revenue; large channels optimise ad revenue while layering memberships and shopping.
6. **Calculate a brand deal rate card** using CPM-equivalent pricing (cost per 1,000 views on a
   sponsored video), with a negotiation floor and ceiling. Include the FTC checklist — the
   paid-promotion toggle alone is NOT sufficient.
7. **Design the external funnel**: best product type for the niche, then map video → landing page
   → email capture → offer with conversion rates at each stage.
8. **Build the 90-day plan** with specific milestones and revenue targets per month.

## Output Template

```markdown
## Monetisation Strategy: [Niche] Channel

**Channel size**: [N] subscribers | **Monthly views**: [N] | **Current streams**: [list]

### 1. Current State

| Metric | Value |
|--------|-------|
| YPP Tier | [None / Expanded / Full] |
| Active / Available / Locked streams | [List] / [List] / [List + what is needed] |
| Estimated monthly ad revenue | $[N] ([N] views x $[RPM] RPM) |

### 2. Revenue Gap Analysis

| Stream | Status | Current $/mo | Potential $/mo | Gap | Priority |
|--------|--------|-------------|----------------|-----|----------|
| AdSense (long-form) | [Active/Available/Locked] | $[N] | $[N] | $[N] | [High/Med/Low] |
| Shorts ad share · Memberships · Super Chat/Thanks · Shopping affiliate · Brand deals · External funnels | ... | ... | ... | ... | ... |
| **Total** | | **$[N]** | **$[N]** | **$[N]** | |

### 3. Priority Activation Roadmap

- **Activate first** (highest ROI at current scale): **[Stream]** — why now, what to do,
  expected revenue timeline
- **Activate second / third**: **[Stream]** — why, what, when
- **Hold for later** (requires more scale): [Stream] — unlock at [N] subscribers / [N] monthly views

### 4. Brand Deal Rate Card

| Metric | Value |
|--------|-------|
| Average views per video | [N] |
| CPM rate (niche benchmark) | $[N] |
| **Negotiation floor / Target / Ceiling** | $[N] / $[N] / $[N] per integration |

**Rate justification**: [why this rate fits the niche, engagement, and audience]

**FTC Disclosure Checklist**:
- [ ] "Paid promotion" toggle enabled (necessary but NOT sufficient on its own)
- [ ] Verbal disclosure within the first 15-30 seconds
- [ ] "#ad" or "Sponsored by [Brand]" in the title or first line of description
- [ ] Visual disclosure on screen 10+ seconds, and visible before the "Show More" fold
- [ ] Separate disclosure per sponsored element; double disclosure if AI-generated

### 5. External Funnel Design

**Recommended product**: [Course / Community / Digital download / Consulting] — [why it fits]

**Funnel architecture**: YouTube Video (awareness) -> link in description / pinned comment
  -> Landing Page (interest) -> Email Capture (lead) -> Email Sequence (nurture, 3-5 emails)
  -> Offer Page (conversion)

| Stage | Rate | Monthly volume |
|-------|------|----------------|
| Video viewers to landing page | [1-3%] | [N] |
| Landing page to email | [20-40%] | [N] |
| Email to purchase | [2-5%] | [N] |
| **Estimated monthly product revenue** | | **$[N]** |

**Price point recommendation**: $[N] — [rationale]

### 6. 90-Day Revenue Action Plan

- **Month 1 — Foundation**: [action items] → target $[N]
- **Month 2 — Activation**: [action items] → target $[N]
- **Month 3 — Optimisation**: [action items] → target $[N]
- **Total 90-day target**: $[N] (up from $[current] — [X%] increase)
```

## Quality Criteria

- YPP tier classification accurate against the stated subscriber count and watch hours
- RPM estimates use realistic niche-specific benchmarks, not inflated averages
- All 7 streams analysed, including locked ones with their unlock requirements stated
- Revenue potential conservative and grounded in actual scale
- Brand deal rates use CPM-equivalent calculation, not arbitrary numbers
- FTC checklist complete and current — including the toggle-alone insufficiency and the
  $53,088-per-violation exposure falling on both creator and brand
- Funnel conversion rates use industry benchmarks, not optimistic projections
- 90-day plan has specific, measurable targets; priority order accounts for channel size (small
  channels prioritise brand deals and products)
- The gap table clearly shows current vs potential income
- Never advise templated or mass-produced content — the July 2025 "Inauthentic content" policy
  puts monetisation at risk
