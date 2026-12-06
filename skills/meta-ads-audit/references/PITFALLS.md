# Pitfalls

Common mistakes, how to spot them in an account, and what to do instead. Grouped by area; numbers are stable IDs for findings. `[RULE]` = plugin default; other tags → `SOURCE-MAP.md`.

## Wrong campaign for the job

| # | Mistake | How it shows in the account | Do instead | Source |
|---|---|---|---|---|
| 1 | Blaming the ads for an offer-side problem | CPM, CTR, link CTR, frequency all in range; page conversion below the price-tier benchmark | Fix page / offer / AOV; leave the ad set-up alone | [RULE] |
| 2 | Traffic objective pointed at a checkout or product page | Objective Traffic, destination = checkout / product page | Sales objective, or traffic to a content page with its own call to action | [RULE] |
| 3 | Cold sales ads for a high-ticket offer | Four-figure offer, cold audience, Sales objective | Leads / webinar → follow-up, or sales ads to warm audiences only | [RULE] |
| 4 | Cold engagement ads selling a paid product or a call | Engagement objective + paid destination + cold audience | Sales / Leads objective, or a free next step | [RULE] |
| 34 | Copying big-brand ads that skip the basics | Small account running feature-only or meme ads | Keep desire / justification / belief copy until the warm audience is large | [RULE] |
| 36 | Boosted organic posts inside a sales campaign | Sales campaign with tiny-budget boosted posts mixed in | Keep them as separate campaigns; both can run | [RULE] |

## Editing and judging too early

| # | Mistake | How it shows | Do instead | Source |
|---|---|---|---|---|
| 5 | Editing live ads / ad sets | Delivery back in "Learning" without a new ad set; edits in history | Finish set-up before publishing; duplicate to change | [META:HC-316478108955072] |
| 6 | Adding new ads to a running ad set | Ad creation dates later than the ad set start | New ads always go in a new ad set | [META:HC-316478108955072] |
| 7 | Killing on 1–4 bad days | Switched off after a zero-sale run while 7-day ROAS > 1 | Decide on 7-day windows | [RULE] |
| 8 | Judging before 72 h | Ads off less than 3 days after launch | Leave everything for 72 full hours | [RULE] |
| 9 | Killing ads Meta hasn't spent on | Ads off at $0–3 spend | Leave reserve ads on; kill at ≥ 1× CPA spent with 0 results | [RULE] |
| 10 | Forcing spend away from the one winner | Complaints that 1–2 ads take all the spend | Normal behaviour; add a new ad set with new creative | [RULE] |
| 27 | Applying the "combine ad sets" recommendation mid-test | Deliberate test ad sets merged during the test | Default: ignore it for intentional splits. For non-test fragmentation Meta's advice to combine is fine | [RULE] [META:HC-2720085414702598] |

## Budget and scaling

| # | Mistake | How it shows | Do instead | Source |
|---|---|---|---|---|
| 11 | Large budget jumps | Big jumps (Meta: effect depends on size — $100 → $1,000 may reset) or steps more often than every 2–3 days | Default step +20–30% | [RULE] [META:HC-316478108955072] |
| 12 | Starving new ad sets while ROAS is positive | New ad set at a fraction of the standard test budget | Full test budget per ad set (default ≈ USD 30/day for sales) | [RULE] |
| 24 | Chasing the ROAS ratio instead of profit | Cutting a high-spend 2× campaign for a small 5× one | Compare absolute profit | [RULE] |
| 25 | Scaling campaign built on one winner | Scaling campaign holding a single ad | Keep scaling the testing ad set until 2–4+ consistent winners | [RULE] |
| 26 | Switching off the testing originals when the scaling campaign starts | Testing ads paused at the scaling launch | Leave them on; lower their budget if they lag | [RULE] |
| 35 | Low AOV against a fixed cost per sale | CPA ≈ product price despite healthy CTR / CPM | Bundles, bumps, a higher-priced product | [RULE] |

## Audiences

| # | Mistake | How it shows | Do instead | Source |
|---|---|---|---|---|
| 13 | Missing exclusions | No excluded custom audience on sales / lead / follower / retargeting ad sets | Exclude buyers, leads, followers, converters | [RULE] |
| 14 | Retargeting through an Advantage+ suggestion | Reach larger than the custom audience; audience sits in the suggestion box | Use it as a control ("only these people"), drop the suggestion | [META:HC-938372127764391] |
| 15 | Retargeting a tiny audience | < 500–1,000 people; frequency near 10 within 1–2 days | Grow the pool or wait; budget about $1/day per 1,000 people | [RULE] |
| 28 | Stacking or mixing interests | 10+ interests or unrelated types in one ad set; audience meter in the red | 1–5 related interests or one hint, then broad | [RULE] |
| 33 | Leakage to low-CPM countries | CPM ~$1–2, high reach, no sales | Country breakdown; test a duplicate without them (breakdown averages alone are no proof) | [RULE] [META:HC-770303663944673] |

## Creative

| # | Mistake | How it shows | Do instead | Source |
|---|---|---|---|---|
| 16 | Near-duplicate creative | Same image with a colour / text tweak as separate ads; ads with ~0 delivery | Merge as variations; vary concept + format + message | [META:MB-creative-diversification] |
| 17 | One style only / stills only | Every ad static, or every ad polished | Core format mix, video included | [RULE] |
| 18 | Too many ads for the budget | e.g. 9 ads with 5 texts + 5 headlines at $20/day | About 6 ads, 2 texts + 4 headlines | [RULE] |
| 19 | Several problems or personas in one ad set | Ads in one ad set name unrelated problems / people | One category per ad set | [RULE] |
| 20 | Advantage+ creative enhancements left on | Random overlays, caption fragments used as hooks, broken mobile render | All off except music; re-check after a format change | [RULE] |

## Tracking and data

| # | Mistake | How it shows | Do instead | Source |
|---|---|---|---|---|
| 21 | Running ads with broken tracking | Clicks but LPV = 0; no events in Events Manager | Ads off, fix pixel + CAPI, duplicate the campaign | [RULE] |
| 22 | Judging lead / funnel campaigns by in-platform ROAS | ROAS ~0–0.3 on webinar / lead campaigns | Backend-tagged revenue vs spend | [META:HC-460276478298895] |
| 23 | Trusting Meta counts over the backend | Decisions on Meta purchases while the backend differs | Backend is the source of truth; Meta/backend ratio < 60% → lost signal, > 110% → double counting | [ANALOG:ryze-audit] |
| 29 | Wrong URL / unpublished pages or forms | Spend and clicks, no LPV / results for days; items still in draft | Click-test every URL; confirm everything is published | [RULE] |
| 31 | Health- or finance-revealing event data | Data-restriction notices; restricted data source category; Purchase / Lead events missing | Neutral URLs and names; check the category first — custom events are blocked until reviewed under a restriction | [META:HC-511197658391698] |

## Account and compliance

| # | Mistake | How it shows | Do instead | Source |
|---|---|---|---|---|
| 30 | Personal ad account / no 2FA | Ad account outside a Business Portfolio; users without 2FA | Business Portfolio, 2FA for everyone, a backup admin | [META:HC-216940652189296] |
| 32 | Policy breaches from templates or AI output | Body-shaming or fat-pinching close-ups, cure or device-only results claims, weight-loss / supplement / cosmetic ads not limited to 18+, "are you…?" personal-attribute copy, licensed music (cosmetic before/after allowed at 18+) | Compliance pass; the advertiser is responsible | [META:TC-health-2026-07] [META:TC-personal-attributes] |
