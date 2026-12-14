window.GUIDANCE = {
 "findings": [
  {
   "id": "unallocated",
   "severity": "warning",
   "match": "of the split is unallocated|cap unallocated",
   "title": "Part of the budget is not allocated",
   "effect": "The build is not affected. The unallocated money is simply not planned to be spent.",
   "meaning": "The campaigns add up to less than the approved platform split or monthly cap.",
   "causes": [
    "A campaign was reduced or held at $0 (for example a market waiting on its tracking gate) and the money was not moved.",
    "A rounding or $/day-to-monthly conversion left a small gap.",
    "The split was approved before the final line items were set."
   ],
   "steps": [
    "Decide where the money goes. Either hold it as a reserve or add it to the lowest-CPA campaign.",
    "If you add it to a scale campaign, keep the increase inside the scale rule (no more than about 20% a week).",
    "Update the budgets in the plan and run the build again, or note in the client sign-off that spend will land below the approved amount."
   ],
   "contact": "Strategy lead decides where the money goes. Account lead tells the client if spend will land under the approved amount."
  },
  {
   "id": "creative_missing",
   "severity": "warning",
   "match": "creative not supplied",
   "title": "Creative is missing for some ads",
   "effect": "Those ads are built PAUSED. Everything else builds normally.",
   "meaning": "The plan lists the ad but no final creative has been supplied, so the agent will not let it go live.",
   "causes": [
    "The creative is still in production or in client review.",
    "The files were delivered in the wrong spec (size, length or format).",
    "A new concept was added to the plan after the creative brief was written."
   ],
   "steps": [
    "Ask for the final files and a delivery date.",
    "Check the files against the platform specs before they are uploaded.",
    "Once received, set the ad's creative_status to existing, replace the placeholder text, and run the build again.",
    "If the date will slip, decide whether to launch without these ads. The test lane will then run with fewer concepts."
   ],
   "contact": "Creative team for the final files and a delivery date. Activation / Ad Ops team to confirm specs and the upload date."
  },
  {
   "id": "placeholders",
   "severity": "warning",
   "match": "unresolved .*placeholders",
   "title": "Brand or competitor names are not filled in",
   "effect": "Ad groups that use them are built PAUSED. Everything else builds normally.",
   "meaning": "Some keywords or ad text still contain a placeholder such as {{brand_name}} or {{competitor_1}}.",
   "causes": [
    "The variables section of the plan is empty, or a name is spelled differently from the placeholder.",
    "The competitor list has not been approved yet (competitor terms often need legal or client sign-off).",
    "The plan was copied from an earlier launch and the new names were not added."
   ],
   "steps": [
    "Open the variables section of the plan and fill in brand_name and each competitor name.",
    "Check the spelling matches the placeholder exactly.",
    "For competitor terms, get approval first, then run the build again until the warning clears."
   ],
   "contact": "Strategy lead for the competitor list. Account lead for the brand name and any client approval of competitor terms."
  },
  {
   "id": "gate",
   "severity": "warning",
   "match": "gate not verified",
   "title": "A market is held back until its tracking is verified",
   "effect": "That campaign is built PAUSED and its budget is not spent.",
   "meaning": "The campaign sits behind a gate and cannot run until its tracking checks pass. The gate exists because the UK once spent $15K with zero reported conversions.",
   "causes": [
    "The test signup has not yet been seen in analytics with the right traffic source.",
    "The conversion tag does not fire from that market.",
    "Local pricing or currency is missing on the landing page.",
    "The checks listed in the warning have not been run yet."
   ],
   "steps": [
    "Run each check listed in the warning and record the result.",
    "Fix whatever fails, then run the checks again.",
    "When all pass, set tracking_verified to true, give the campaign a small starting budget, and run the build again.",
    "Raise the budget gradually after a clean first read."
   ],
   "contact": "Activation / Ad Ops team to run the tracking checks. Analytics / Measurement team to confirm the signup shows in analytics with the right source. Account lead to ask the client's web team for local pricing."
  },
  {
   "id": "brand_stress",
   "severity": "warning",
   "match": "Brand-haircut scenario",
   "title": "The plan could miss its CPA target if brand search is not truly incremental",
   "effect": "The build is not affected, but the forecast has a weak spot.",
   "meaning": "Brand search often reaches people who would have signed up anyway. If only part of brand trials are truly incremental, the blended CPA rises above the ceiling.",
   "causes": [
    "No holdout test has been run on brand search.",
    "Brand has a very low CPA and carries a large share of the forecast trials.",
    "The incrementality assumption in the plan is deliberately cautious."
   ],
   "steps": [
    "Run a brand holdout, for example pausing brand search in one region for a few weeks, to measure how much of it is incremental.",
    "If the result shows more is incremental, update incrementality_haircut in the plan and run the build again.",
    "Until then, show the client the forecast as a range, or shift some budget to lines with proven results."
   ],
   "contact": "Analytics / Measurement team to design the holdout. Account lead to agree the forecast range with the client."
  },
  {
   "id": "over_split",
   "severity": "error",
   "match": "exceeds platform split",
   "title": "A platform is planned above its approved budget",
   "effect": "The build is blocked. No launch files are written.",
   "meaning": "The campaign budgets on this platform add up to more than the approved split.",
   "causes": [
    "A campaign was raised without lowering another one.",
    "A typo in a budget, such as an extra zero.",
    "The client changed the split but the plan was not updated."
   ],
   "steps": [
    "Compare the planned total with the approved split shown in the message.",
    "Lower budgets to fit, or get a larger split approved in writing.",
    "If you are scaling a winner, fund it by moving budget from another campaign.",
    "Run the build again."
   ],
   "contact": "Strategy lead to fix the plan. Account lead to get written approval if the client wants a larger split."
  },
  {
   "id": "over_cap",
   "severity": "error",
   "match": "exceeds monthly cap",
   "title": "Total spend is above the monthly cap",
   "effect": "The build is blocked. No launch files are written.",
   "meaning": "All campaign budgets together are more than the monthly cap.",
   "causes": [
    "Budgets were increased across several campaigns without checking the total.",
    "A flex reserve was added on top of the full cap.",
    "The cap was lowered but the plan was not updated."
   ],
   "steps": [
    "Check the total against the cap shown in the message.",
    "Lower budgets until the total fits, or get the cap raised in writing.",
    "Run the build again."
   ],
   "contact": "Account lead to confirm the cap with the client. Strategy lead to cut or re-split the budgets."
  },
  {
   "id": "shared_budget",
   "severity": "error",
   "match": "shared budgets are not allowed",
   "title": "A campaign is on a shared budget",
   "effect": "The build is blocked. No launch files are written.",
   "meaning": "Every campaign must own its budget. Adding the UK to a shared budget once cut every US campaign by about 31%.",
   "causes": [
    "The plan was copied from an account that uses shared budgets.",
    "It was meant to let money flow to whichever campaign performs best."
   ],
   "steps": [
    "Remove the shared_budget field from the campaign.",
    "Give each campaign its own monthly budget.",
    "If you want flexibility, use a separate flex reserve line instead.",
    "Run the build again, and after import confirm each campaign shows its own Standard budget."
   ],
   "contact": "Strategy lead to restructure the budgets. Activation / Ad Ops team to confirm the Standard budgets after import."
  },
  {
   "id": "zero_budget",
   "severity": "error",
   "match": "monthly_budget must be > 0",
   "title": "A campaign has a zero or negative budget",
   "effect": "The build is blocked. No launch files are written.",
   "meaning": "Only a gated campaign may sit at $0. Any other campaign needs a positive budget.",
   "causes": [
    "The budget was set to $0 to switch a campaign off instead of using a gate.",
    "A typo or a subtraction that went below zero."
   ],
   "steps": [
    "If the campaign should wait, add a gate with its checks and keep the budget at $0.",
    "Otherwise set a positive monthly budget.",
    "Run the build again."
   ],
   "contact": "Strategy lead to decide whether the campaign runs now or waits behind a gate."
  },
  {
   "id": "adset_sum",
   "severity": "error",
   "match": "ad set budgets sum to",
   "title": "Ad set budgets do not add up to the campaign budget",
   "effect": "The build is blocked. No launch files are written.",
   "meaning": "In a campaign where each ad set has its own budget, the ad set budgets must add up to the campaign budget.",
   "causes": [
    "An ad set was added or removed without rebalancing.",
    "A rounding difference in the split."
   ],
   "steps": [
    "Add up the ad set budgets and compare with the campaign budget shown in the message.",
    "Adjust one or the other until they match.",
    "Run the build again."
   ],
   "contact": "Strategy lead to rebalance the budgets. Activation / Ad Ops team if the ad set structure changed."
  },
  {
   "id": "test_concept",
   "severity": "error",
   "match": "a test ad set must hold exactly 1 concept",
   "title": "A test ad set has more than one concept",
   "effect": "The build is blocked. No launch files are written.",
   "meaning": "In the test lane every ad set holds one concept, so each idea gets a clean read.",
   "causes": [
    "Two ads were put in one ad set to save budget.",
    "A variation of the same idea was added as a second ad."
   ],
   "steps": [
    "Move the extra ad into its own ad set with an equal budget, or remove it from the test.",
    "If it is only a variation, keep the main version for the test and try the variation in the next round.",
    "Run the build again."
   ],
   "contact": "Strategy lead for the test design. Creative team if a choice between concepts is needed."
  },
  {
   "id": "ad_count",
   "severity": "error",
   "match": "RSA needs",
   "title": "A Google ad has too few headlines or descriptions",
   "effect": "The build is blocked. No launch files are written.",
   "meaning": "A Google responsive search ad needs at least 3 headlines and 2 descriptions.",
   "causes": [
    "The ad copy is not finished.",
    "Lines were removed while shortening other text."
   ],
   "steps": [
    "Add the missing headlines or descriptions to the ad group.",
    "Keep each headline within 30 characters and each description within 90.",
    "Run the build again."
   ],
   "contact": "Creative team (copywriter) for the missing lines."
  },
  {
   "id": "ad_length",
   "severity": "error",
   "match": "headline over 30 chars|description over 90 chars",
   "title": "Ad text is over Google's length limit",
   "effect": "The build is blocked. No launch files are written.",
   "meaning": "Google allows 30 characters per headline and 90 per description, spaces included. Longer text is rejected on import.",
   "causes": [
    "Copy written for another channel was reused.",
    "A last-minute edit made the line longer."
   ],
   "steps": [
    "Shorten the line shown in the message and count the characters, spaces included.",
    "Run the build again."
   ],
   "contact": "Creative team (copywriter) to rewrite the line."
  },
  {
   "id": "forecast_outside",
   "severity": "error",
   "match": "Forecast blended CPA .* is outside",
   "title": "The forecast CPA is outside the target range",
   "effect": "The build is blocked. No launch files are written.",
   "meaning": "The blended CPA the plan forecasts is outside the target range, so the plan does not pay for itself on paper or the assumptions are unrealistic.",
   "causes": [
    "Assumed CPAs are not based on last month's analytics-tool CPAs.",
    "The budget mix leans toward expensive campaigns.",
    "The target changed but the plan was not updated."
   ],
   "steps": [
    "Check each assumed_cpa uses last month's analytics-tool CPA, not the platform's own reported CPA.",
    "Shift budget toward lower-CPA lines, within the scale limits.",
    "If the CPAs are real and high, agree a new target with the client, then run the build again."
   ],
   "contact": "Strategy lead to rework the mix. Analytics / Measurement team to confirm the CPA figures. Account lead if the target needs to change."
  }
 ],
 "fallback": {
  "error": {
   "id": "fallback_error",
   "title": "This check needs review",
   "effect": "The build is blocked. No launch files are written.",
   "meaning": "The agent found a problem that does not have specific guidance yet.",
   "causes": [
    "The plan breaks a rule the agent enforces. Read the message for the detail."
   ],
   "steps": [
    "Read the message and fix the plan item it names.",
    "Run the build again."
   ],
   "contact": "Strategy lead to review before launch."
  },
  "warning": {
   "id": "fallback_warning",
   "title": "This warning needs review",
   "effect": "The build continues, but the item is flagged.",
   "meaning": "The agent flagged something that does not have specific guidance yet.",
   "causes": [
    "A plan item is incomplete or unverified. Read the message for the detail."
   ],
   "steps": [
    "Read the message and decide whether it needs fixing before launch."
   ],
   "contact": "Strategy lead to review before launch."
  }
 }
};
