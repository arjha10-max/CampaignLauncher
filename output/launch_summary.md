# Launch summary: B2B SaaS (mock account) (2026-12)

Cap $120,000 | Meta $69,150 | Google $49,950 | CPA target $250-$280

## Budget and forecast

| Platform | Campaign | Monthly $ | Daily $ | Assumed CPA | Trials |
|---|---|---:|---:|---:|---:|
| meta | Prospecting_A+_US_Scale | 49,500 | 1,650 | 250 | 198 |
| meta | Prospecting_Test_US_ABO | 9,900 | 330 | 328 | 30 |
| meta | Retargeting_US_14d | 9,750 | 325 | 433 | 23 |
| google | Search_NonBrand_US | 33,000 | 1,100 | 310 | 106 |
| google | Search_Brand_US | 9,000 | 300 | 154 | 58 |
| google | PMax_US | 7,950 | 265 | 338 | 24 |
| google | Search_NonBrand_UK (gated, paused) | 0 | 0 | 300 | 0 |

**Base case:** $119,100 -> 439 trials -> **$271 blended CPA**
**Brand 50% non-incremental:** 410 trials -> $291 CPA
**Every CPA +10%:** 399 trials -> $298 CPA

**Best case (pre-break CPAs, Meta $245 / Google $258):** 476 trials -> $250 CPA; if those are 10% worse: $275 CPA

## Validation

- No errors.
- WARN: Total $119,100 leaves $900 of the $120,000 cap unallocated
- WARN: meta/Prospecting_Test_US_ABO/UGC_Founder_v3_NewHook: creative not supplied -> built PAUSED
- WARN: meta/Prospecting_Test_US_ABO/Static_Agents_vs_Manual: creative not supplied -> built PAUSED
- WARN: meta/Retargeting_US_14d/Retargeting_Second_Creative: creative not supplied -> built PAUSED
- WARN: google/Search_NonBrand_US/Alternatives_Competitor: unresolved {{placeholders}} -> built PAUSED
- WARN: google/Search_Brand_US/Brand_Core: unresolved {{placeholders}} -> built PAUSED
- WARN: google/Search_NonBrand_UK: gate not verified -> built PAUSED. Checks: UK test signup visible in PostHog with utm_source=google; Google conversion fires from a UK IP; UK pricing/currency on landing page
- WARN: Brand-haircut scenario CPA $291 breaks the $280 ceiling

## What to do next

### Part of the budget is not allocated (1 warning)

- **Effect on this launch:** The build is not affected. The unallocated money is simply not planned to be spent.
- **What it means:** The campaigns add up to less than the approved platform split or monthly cap.
- **Affected:**
  - Total $119,100 leaves $900 of the $120,000 cap unallocated
- **Likely causes:**
  - A campaign was reduced or held at $0 (for example a market waiting on its tracking gate) and the money was not moved.
  - A rounding or $/day-to-monthly conversion left a small gap.
  - The split was approved before the final line items were set.
- **Next steps:**
  1. Decide where the money goes. Either hold it as a reserve or add it to the lowest-CPA campaign.
  2. If you add it to a scale campaign, keep the increase inside the scale rule (no more than about 20% a week).
  3. Update the budgets in the plan and run the build again, or note in the client sign-off that spend will land below the approved amount.
- **Who to contact:** Strategy lead decides where the money goes. Account lead tells the client if spend will land under the approved amount.

### Creative is missing for some ads (3 warnings)

- **Effect on this launch:** Those ads are built PAUSED. Everything else builds normally.
- **What it means:** The plan lists the ad but no final creative has been supplied, so the agent will not let it go live.
- **Affected:**
  - meta/Prospecting_Test_US_ABO/UGC_Founder_v3_NewHook: creative not supplied -> built PAUSED
  - meta/Prospecting_Test_US_ABO/Static_Agents_vs_Manual: creative not supplied -> built PAUSED
  - meta/Retargeting_US_14d/Retargeting_Second_Creative: creative not supplied -> built PAUSED
- **Likely causes:**
  - The creative is still in production or in client review.
  - The files were delivered in the wrong spec (size, length or format).
  - A new concept was added to the plan after the creative brief was written.
- **Next steps:**
  1. Ask for the final files and a delivery date.
  2. Check the files against the platform specs before they are uploaded.
  3. Once received, set the ad's creative_status to existing, replace the placeholder text, and run the build again.
  4. If the date will slip, decide whether to launch without these ads. The test lane will then run with fewer concepts.
- **Who to contact:** Creative team for the final files and a delivery date. Activation / Ad Ops team to confirm specs and the upload date.

### Brand or competitor names are not filled in (2 warnings)

- **Effect on this launch:** Ad groups that use them are built PAUSED. Everything else builds normally.
- **What it means:** Some keywords or ad text still contain a placeholder such as {{brand_name}} or {{competitor_1}}.
- **Affected:**
  - google/Search_NonBrand_US/Alternatives_Competitor: unresolved {{placeholders}} -> built PAUSED
  - google/Search_Brand_US/Brand_Core: unresolved {{placeholders}} -> built PAUSED
- **Likely causes:**
  - The variables section of the plan is empty, or a name is spelled differently from the placeholder.
  - The competitor list has not been approved yet (competitor terms often need legal or client sign-off).
  - The plan was copied from an earlier launch and the new names were not added.
- **Next steps:**
  1. Open the variables section of the plan and fill in brand_name and each competitor name.
  2. Check the spelling matches the placeholder exactly.
  3. For competitor terms, get approval first, then run the build again until the warning clears.
- **Who to contact:** Strategy lead for the competitor list. Account lead for the brand name and any client approval of competitor terms.

### A market is held back until its tracking is verified (1 warning)

- **Effect on this launch:** That campaign is built PAUSED and its budget is not spent.
- **What it means:** The campaign sits behind a gate and cannot run until its tracking checks pass. The gate exists because the UK once spent $15K with zero reported conversions.
- **Affected:**
  - google/Search_NonBrand_UK: gate not verified -> built PAUSED. Checks: UK test signup visible in PostHog with utm_source=google; Google conversion fires from a UK IP; UK pricing/currency on landing page
- **Likely causes:**
  - The test signup has not yet been seen in analytics with the right traffic source.
  - The conversion tag does not fire from that market.
  - Local pricing or currency is missing on the landing page.
  - The checks listed in the warning have not been run yet.
- **Next steps:**
  1. Run each check listed in the warning and record the result.
  2. Fix whatever fails, then run the checks again.
  3. When all pass, set tracking_verified to true, give the campaign a small starting budget, and run the build again.
  4. Raise the budget gradually after a clean first read.
- **Who to contact:** Activation / Ad Ops team to run the tracking checks. Analytics / Measurement team to confirm the signup shows in analytics with the right source. Account lead to ask the client's web team for local pricing.

### The plan could miss its CPA target if brand search is not truly incremental (1 warning)

- **Effect on this launch:** The build is not affected, but the forecast has a weak spot.
- **What it means:** Brand search often reaches people who would have signed up anyway. If only part of brand trials are truly incremental, the blended CPA rises above the ceiling.
- **Affected:**
  - Brand-haircut scenario CPA $291 breaks the $280 ceiling
- **Likely causes:**
  - No holdout test has been run on brand search.
  - Brand has a very low CPA and carries a large share of the forecast trials.
  - The incrementality assumption in the plan is deliberately cautious.
- **Next steps:**
  1. Run a brand holdout, for example pausing brand search in one region for a few weeks, to measure how much of it is incremental.
  2. If the result shows more is incremental, update incrementality_haircut in the plan and run the build again.
  3. Until then, show the client the forecast as a range, or shift some budget to lines with proven results.
- **Who to contact:** Analytics / Measurement team to design the holdout. Account lead to agree the forecast range with the client.

## Manual steps (cannot be bulk-uploaded)

1. Fix and verify Meta Pixel + Conversions API on the signup flow *before* enabling anything (dedupe on event_id).
2. Build PMax asset groups, brand exclusions and audience signals in the Google Ads UI.
3. Create the shared-budget-free setup: confirm every Google campaign shows its own Standard budget after import.
4. Replace `landing_url`, `pixel_id` and `variables` in the plan; supply creative for ads marked PAUSED.
5. In Editor and Ads Manager use *Check changes / preview* before posting. Nothing here pushes live.
