# campaign-builder

Turns one YAML plan into launch-ready files for Google Ads Editor and Meta Ads Manager,
after checking the plan against the guardrails that the last 2 months of data taught us.

    pip install pyyaml pytest
    python build.py plans/2026-12_rebuild.yaml --out output/
    pytest -q

## Approved plan (December 2026)
`plans/2026-12_rebuild.yaml` is the final recommendation that was approved. The $/day and $/month table is in
[`docs/final_recommendation.md`](docs/final_recommendation.md). Budgets use a 30-day basis (`budget_days: 30`),
so the generated daily budgets match that table exactly. Two forecasts, both in the launch summary:
cautious (today's CPAs, no improvement) and best case (pre-break CPAs, Meta $245 / Google $258).

## Test scenarios (the dropdown in the front end)
Ten plans show how the agent behaves on success, warning and blocked cases. Each one is the clean launch plan with a single change,
so you can see exactly which rule fires. `tests/test_scenarios.py` checks that every plan does what its label says.

| Plan | What changes | Result |
|---|---|---|
| Approved December plan | The plan that was approved | Builds, 8 warnings |
| Clean launch | Everything supplied and verified, budget fully allocated | Builds, 0 warnings, nothing paused |
| Missing creative | 3 new ads have no creative | Builds, those 3 ads PAUSED |
| Unfilled placeholders | Brand and competitor names left blank | Builds, 2 ad groups PAUSED |
| Unverified UK gate | UK tracking checks not passed | Builds, UK PAUSED at $0 |
| Weak brand stress test | No holdout, so only half of brand trials assumed incremental | Builds, 1 warning: stress-test CPA breaks $280 |
| Over the spend cap | Meta Advantage+ raised to $60,000 | Blocked, 2 errors (Meta split, $120K cap) |
| Shared budget | A Google campaign on a shared budget | Blocked, 1 error |
| Headline too long | A headline over 30 characters | Blocked, 1 error |
| Forecast outside target | Advantage+ assumed at $420 CPA, blended CPA $332 | Blocked, 1 error (and 1 warning) |

Blocked plans write only `launch_summary.md` and exit with code 1. Warnings never stop a build: the affected items come out PAUSED.

Add your own: copy a plan into `plans/scenarios/`, add an entry (label, note, expected error and warning counts) to
`plans/scenarios/scenarios.yaml`, then run `python scripts/make_plans_js.py` and `pytest -q`. That rebuilds the front end's plan picker in `docs/` and `frontend/`.

## Warnings and errors come with next steps
Every finding the agent raises is explained, not just listed. Each one shows what it means, its effect on the launch (blocked, or built PAUSED),
likely causes, numbered next steps and which team to contact. Findings of the same kind are grouped, so three ads with missing creative appear as one card with three affected items.
You see it in the app's Validation tab and in the `What to do next` section of `launch_summary.md`.

The guidance lives in one file, [`guidance/findings.yaml`](guidance/findings.yaml), used by both `build.py` and the app. Team names in it are examples; rename them to match your agency.
After editing it run `python scripts/make_plans_js.py` and `pytest -q`. A test fails if any finding the agent can raise has no specific guidance.

## Reuse for the next launch (5 steps)
1. `cp plans/2026-12_rebuild.yaml plans/2027-01_scale.yaml`
2. Edit `launch_month`, budgets, `assumed_cpa` (use last month's PostHog-basis CPA, not platform CPA), ads, keywords.
3. Fill `variables:` (brand_name, competitors) and `landing_url`, `pixel_id`.
4. `python build.py plans/2027-01_scale.yaml` - errors block the build, warnings come out PAUSED.
5. Import the two CSVs, use preview/check-changes in each tool, then enable.

## Guardrails enforced (each one comes from something in the data)
| Rule | Why |
|---|---|
| No shared budgets | Adding UK to the shared budget cut every US campaign ~31% and UK converted 0 |
| Platform split and $120K cap | Hard stop. Approved split is Meta $69,150 / Google $49,950 ($119,100 total) |
| Forecast blended CPA must land in $250-280 | Plan has to pay for itself on paper |
| utm_source = facebook / google on every URL | PostHog is the source of truth and reconciles on utm_source |
| Test lane: 1 concept per ad set (ABO) | Clean reads; CBO starves new ads |
| Geo gate: unverified -> PAUSED, $0 budget | UK spent $15K with zero reported conversions; $0 is only allowed on a gated campaign |
| RSA limits (30/90 chars), >=3 headlines, >=2 descriptions | Caught a 32-char headline during the first run |
| Placeholders / missing creative -> PAUSED | Nothing half-finished goes live |

## Limits (be upfront in the demo)
- Dry-run only: it writes files, it does not call the Meta/Google APIs. A `--push` mode would need
  OAuth + a developer token; the plan schema already carries everything the API calls need.
- Column names follow the Editor / Ads Manager import formats from memory; do one import with
  preview first and, if a column is rejected, export an existing campaign and match its header.
- PMax asset groups cannot be bulk uploaded.

## Front end

Browser app for choosing a plan, watching the build steps and downloading the output files. No login needed:

https://arjha10-max.github.io/CampaignLauncher/

Source is in `docs/` (served by GitHub Pages from `main` /docs). It runs the same checks and produces the same files as `build.py`.
