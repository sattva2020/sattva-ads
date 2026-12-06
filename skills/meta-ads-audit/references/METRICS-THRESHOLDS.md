# Metrics and thresholds

Every number below is a rough guide in USD-equivalent, not a law. `[RULE]` = the plugin's own working threshold; `[META:…]` / `[ANALOG:…]` → `SOURCE-MAP.md`. Where a plugin default and Meta disagree, both are stated and the default is named; the overview table is in `CORE-PRINCIPLES.md` §8.

## 0. Before applying any threshold

1. **Currency.** Convert the account currency to USD-equivalent at the current rate and write the rate in the report (e.g. "EUR→USD 1.08"). [RULE]
2. **Level and window.** Frequency: campaign level, last 30 days. Performance verdicts: 7-day windows. Test decisions: 72 h / day 3–5 / day 5–7 (`TESTING-SCALING.md` §1). [RULE]
3. **Own baseline.** Compare with the account's own averages as well; an offer the market has seen for years can carry a lower CTR without any creative problem. [RULE]
4. **Budget pacing.** A daily budget is a 7-day average: Meta may spend up to about 1.75× on one day and at most 7× in a week; a campaign shorter than 7 days never exceeds daily budget × days. [META:HC-1364841787225722]
5. **Underspend on a new account** may be Meta's daily spending limit rather than a set-up fault. Meta publishes no figure for it. [META:HC-1342874532544030]
6. **Attribution.** Write the attribution setting next to every Meta conversion number (default 7-day click + 1-day view, + 1-day engage-through). [META:HC-460276478298895]
7. **Data sanity first.** Run the opening sanity check and the Meta/backend ratio (`SETUP-TRACKING.md` §6) before reading any metric.

## 1. Funnel order to read

Read top to bottom and stop at the first stage that breaks: CPM → CTR (all) → link CTR → CPC → landing page views → page conversion rate → CPA / CPL / ROAS → frequency. [RULE]

Column preset for audits ("Testing check"), all campaign types: budget, amount spent, reach, frequency, CPM, CPC (link and all), CTR (all), CTR (link), landing page views, purchase ROAS. Add by campaign type: post comments and messaging conversations started (engagement); leads, cost per lead, cost per LPV (leads/traffic); website purchases conversion value (sales). [RULE]

## 2. Core thresholds

| Metric | Healthy | Watch | Act | Notes | Source |
|---|---|---|---|---|---|
| CPM | < $20 (follower campaigns especially) | $20–40 | > $40 | A profitable campaign with high CPM stays on; test new creative next to it. For conversion-optimised ad sets Meta calls CPM an unreliable performance signal [META:HC-1364841787225722] | [RULE] |
| CPM suspiciously low | usual $4–14 | — | ~$1–2 | Usually delivery drifting to low-purchasing-power countries → Country breakdown | [RULE] |
| CTR (all) | ≥ 3% (> 5% strong) | 2–3% "improve" | < 2% | Under the floor: the creative does not stop the scroll, or the interest hint is wrong | [RULE] |
| Link CTR | ≥ 50% of CTR (all) | — | < 50% of CTR (all) | The hook works but the message does not persuade → rewrite copy / angle. Skip for follower campaigns | [RULE] |
| CPC (link) | < $2.50 (typical $0.50–3) | $2.50–3 | > $3 | High CPC alongside strong ROAS is fine. CPC = CPM ÷ CTR in effect, so fix those two first | [RULE] |
| Frequency (campaign, 30 d) | < 2 with results → room to scale | 2–3 hold | > 3 | Cost per result tends to bottom out at 2–3, sits higher at 1, rises fast after 3 | [RULE] |
| ROAS | profitable after all costs | ~1–1.2 (break-even, buying customers) | < 1 sustained | No universal target — judge absolute profit. In-window only (default 7-day click + 1-day view [META:HC-460276478298895]); recompute from the backend | [RULE] |

- CTR uses two lines on purpose: 2% is the floor below which something is clearly wrong; 3% is the working target. Report < 2% as a fail and 2–3% as "improve". [RULE]
- Local-currency figures in a particular account (e.g. a EUR account with CPM around €25 on sales) are context for that account, not new thresholds. [RULE]

## 3. Conversion-rate benchmarks

Starting points for "is the page or offer the problem?"; adjust once the account has its own history. [RULE]

| Situation | Benchmark |
|---|---|
| Cold traffic → purchase, front-end product under $10 | ~9% typical; 15–20% is a strong page |
| Bundle around $20–30 | 4–5% acceptable |
| Front-end product $20–100 | 2–5% |
| Cold traffic, low-ticket, realistic best case | 3–5% |
| Warm-traffic conversion to reach before spending on cold sales ads | ≥ 10–20%, ideally > 20% |
| Order bump take rate | ≥ ~50% |
| Post-checkout upsell take rate | ≥ 25% |
| LPV → lead (free resource, webinar) | ~50% |
| IG profile visit → follow | ≥ 5% |

- Compute conversion rate on page views, not unique visitors. [RULE]
- Scroll-depth check with any heatmap tool: ≥ 75% get past the top sections, 30–50% reach the offer section, < 10% reach the very bottom (if more do, they are searching — add proof higher up). [RULE]

## 4. Cost per result by campaign type

**Traffic — cost per LPV:** < $1 excellent · $1–3 normal · > $3 inefficient unless the destination itself sells a high-ticket item. [RULE]

**Leads — cost per lead, cold traffic, USD:** [RULE]

| Lead type | Strong | Normal | Expensive but workable | Investigate |
|---|---|---|---|---|
| Free resource / email sign-up | $1–3 | $3–6 | $6–10 | > $10 |
| Webinar registration | $3–7 | $7–15 | $15–25 | > $25 (usually the funnel) |
| Booked call, offer under ~$3k | $15–40 | $40–80 | $80–150 | — |
| Booked call, offer $3k–20k+ | $50–120 | $120–250 | $250–400 (needs a strong close rate) | — |

- Run the unit economics before calling a CPL too high. Example (Northwind Massage Rollers, B2B): €1,000 buys 100 distributor enquiries; 2 orders at €10,000 each → very profitable; 2 orders at €100 → not. [RULE]

**Lead quality from CRM statuses (lead-gen audits).** CPL alone is never the verdict; judge CPL together with lead quality.
- Qualified-lead rate = ad-sourced leads with a qualified status ÷ all ad-sourced leads, per ad set / ad, same 7-day window. CPQL = spend ÷ qualified leads = CPL ÷ qualified rate. Which statuses count as "qualified" is the client's definition (client profile → `## CRM`; missing → ask) — record it in the evidence. [ANALOG:coreyhaines]
- Target CPQL comes from the client's unit economics (close rate × deal value). The plugin has no default number. No target → report CPQL and rate, verdict "not assessable". [RULE]
- Analog bands [ANALOG:coreyhaines]: qualified rate < 40% → change creative/audience; 40–60% → monitor; ≥ 60% → fine. CPQL > 1.5× target → change. No verdict before spend ≥ 3× target CPQL. Ready to scale: ≥ 5 qualified leads, rate ≥ 60%, CPQL ≤ target, ≥ 14 days live. Practitioner heuristics — label them as such.
- Cheap CPL with a low qualified rate = the ad or form pulls the wrong people (ad-side problem); good rate but no sales = the sales process (offer-side problem). [RULE]

**Engagement:** acceptable cost per comment / DM = your own conversation-to-sale rate × close rate × AOV. No default number. [RULE]
**Followers:** compare cost per follower with what a follower is worth downstream (a few USD per follower is common). [RULE]
**Sales:** "tested" = spend ≥ current average cost per result with 0 results (`TESTING-SCALING.md` §4). Every sale has a floor cost; when CPA ≈ product price, raise AOV (bundle, bump, higher-priced product). [RULE]

## 5. Diagnostics table

| Symptom | Likely cause | Action | Source |
|---|---|---|---|
| CPM > $40 | Audience too narrow; creative the system rates poorly; peak season (Q4 / Black Friday can run ~2× Q1) | Widen countries / age / interests; new native-looking creative in a new ad set; pause in peak if unprofitable | [RULE] |
| One ad's CPM far above its siblings | That creative is rated poorly | Turn that ad off; add new creative | [RULE] |
| CPM ~$1–2, clicks, no sales | Delivery to low-income countries | Country breakdown; duplicate the campaign without them (don't edit the live one) or a cheaper local offer | [RULE] |
| CTR (all) < 2–3% | Hook doesn't stop the scroll (no motion, faces, contrast); stills only | Diverse creative incl. video | [RULE] |
| Link CTR < 50% of CTR (all) | Weak message or offer framing | Rewrite copy; add relevance / urgency | [RULE] |
| High CTR, cheap clicks, few LPVs | People leave before the page loads | Check creative promise vs page; page speed | [RULE] |
| Clicks, LPV = 0 | Dataset missing or not firing | Ads off, fix tracking, then duplicate the campaign | [RULE] |
| Good CPM / CTR, few sales | Offer side (page, offer, AOV) | Conversion rate vs §3; heatmap; offer fix | [RULE] |
| Frequency > 3 | Saturation | Lower budget, or new audience / creative | [RULE] |
| Frequency ~1.x with results | Headroom | Scale +20–30% per step | [RULE] |
| Lead / funnel campaigns show ROAS ~0 | Sales land after the attribution window | Backend-tagged ROAS before any decision | [META:HC-460276478298895] |
| Meta/backend ratio > 110% | Double counting: missing `event_id` dedup, duplicate dataset/events, view / engage-through credit | Check dedup (event_id + event name, 48 h) and Test Events; don't scale on Meta counts | [ANALOG:ryze-audit] [META:DEV-capi-dedup] |
| Meta/backend ratio < 60% | Lost signal: pixel/CAPI gaps, blocked events, data restrictions, window | Tracking checklist (`CHECKLISTS.md` §2); under 30–50% treat as a tracking fault | [ANALOG:ryze-audit] |
| Cheap CPL, low qualified rate (CRM) | Wrong people: creative call-out, audience, form too easy | Change creative / category; judge on CPQL (§4) | [ANALOG:coreyhaines] |
| Delivery = Creative limited / Creative fatigue | Cost per result above past ads (< 2× / ≥ 2×) | New, materially different creative in a new ad set | [META:HC-1346816142327858] |
| CPR +25% vs best 7-day window plus CTR −20% / hook −20% / CPM +30% (CPM-adjusted) | Creative fatigue (eligible ads) | Replace the creative; frequency ≥ 2.5 and rising only confirms | [ANALOG:ryze-fatigue] — `TESTING-SCALING.md` §7 |
| Below-average quality / engagement / conversion ranking (≥ 500 impressions) | Creative (quality), hook (engagement), page or audience after the click (conversion) | Fix the stage the ranking names; rankings are not auction inputs and don't exist under 500 impressions | [META:HC-403110480493160] |
| ROAS falling while scaling | The cheapest buyers are already reached | Judge absolute profit | [RULE] |
| ROAS lower than usual | One stage moved | Compare conversion rate (page), CTR (creative), CPM (audience) to find it | [RULE] |
| An ad gets little or no delivery | Near-duplicate of another live ad in the account | Make concept / format / message different, or merge as a variation | [META:MB-creative-diversification] |

## 6. Breakdowns and warnings

- **Country breakdown:** shows delivery, reach and sales per country. Exclude a country only on enough data (e.g. 30k+ reached with ~0 sales next to 13k reached with 11 sales). Breakdown averages are not proof on their own — the system optimises marginal cost; judge at campaign level under campaign budget, at ad set level with several ads [META:HC-770303663944673]. Run any exclusion as a test in a duplicate campaign. [RULE]
- **Dynamic creative breakdown** (text / headline / image-video): reuse the winning captions, headlines and media in the next ads. [RULE]
- **"Combine ad sets" / fragmentation recommendation.** Default [RULE]: ignore it when the split is a deliberate test and never apply it mid-test. Meta recommends combining similar ad sets so they leave learning sooner [META:HC-2720085414702598] — for fragmented non-test ad sets with the same audience and event, list combining as an option.
- **High-CPM or "poor creative" warning on a profitable campaign:** keep it running, test new creative next to it. A Creative limited / Creative fatigue status together with rising cost and falling ROAS: act. [RULE] [META:HC-1346816142327858]
- **Hourly / daily swings** are normal by design; decide on 7-day windows. [META:HC-1364841787225722]
- **Verification prompts that don't apply** (e.g. financial-services verification for a business that sells none): ignore. [RULE]
- **Trend view:** Reports → trend chart with purchase ROAS and purchases per day separates noise from trend. [RULE]
