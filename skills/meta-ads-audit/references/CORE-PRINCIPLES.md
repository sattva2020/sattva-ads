# Operating principles

Short rules the audit and the builders apply before any metric. Thresholds live in `METRICS-THRESHOLDS.md`; this file says how to read them.

## 1. Separate ad problems from landing / offer problems

- An ad has two jobs: reach the right people and earn the click. Everything after the click — landing page, offer, price, proof, checkout, follow-up — is a separate system with its own failure modes. [RULE]
- Read the funnel in order: impressions without clicks → ad or audience; clicks without conversions → page, offer or price. [RULE]
- Ad-side metrics in range (CPM, CTR, link CTR, frequency) but few leads or sales → the problem is after the click. Report it as a landing/offer finding; do not prescribe new ads or new audiences for it. [RULE]
- In practice most "the ads stopped working" cases turn out to be post-click issues. Treat this as a prior to check, not as a statistic. [RULE]
- Fixing the offer or page while keeping the same ads can raise ROAS sharply; replacing only the weakest-CTR ads is usually enough on the ad side. [RULE]
- The audit names post-click problems and the evidence for them; redesigning the offer is outside this skill.

## 2. Tracking and a working destination before spend

Start paid traffic only when one of these holds: [RULE]
1. The destination already converts (known conversion rate, acceptable margin including upsells) → buy high-intent traffic; or
2. The spend is explicitly budgeted as a learning test, after the destination follows good practice.

- Tracking first: pixel (and CAPI where possible) firing the right event, verified in Test Events, before any conversion campaign goes live — `SETUP-TRACKING.md`. [RULE]
- Untested destination → validate it with cheap traffic (organic, engagement, traffic, follower campaigns) before lead or sales campaigns. [RULE]
- Advertise the most proven part of the business first; an unlaunched offer only as a budgeted learning test. [RULE]
- Low-ticket offers: warm traffic should convert at ≥ 10–20% (ideally > 20%) before cold sales campaigns; cold rarely beats 3–5%. [RULE]
- Customer lists, lookalikes or a long social history are not prerequisites; broad targeting with strong creative and a working destination is enough to start. [RULE]

## 3. Buy the intent you need

- Cost rises with intent: engagement, follower and traffic campaigns are cheap and low-intent (you nurture afterwards); lead campaigns sit in the middle; sales campaigns buy the highest intent at the highest price. Retargeting runs on warm audiences at any stage. [RULE]
- The optimisation goal decides who Meta finds: optimise for engagement and you get engagers, not buyers. Cheap engagement traffic will not buy cold. [RULE]
- Cold sales campaigns only for low-price, low-risk offers; high-ticket offers go through lead capture and nurture or warm retargeting. [RULE]

## 4. Creative does the targeting

- Meta reads the creative (image, on-image text, caption, headline, spoken words, people shown) to decide who sees it; audience settings only nudge. Meta: Andromeda retrieval (Dec 2024) plus GEM ranking; similar creatives are grouped as variations of one [META:ENG-andromeda-2024] [META:MB-creative-diversification].
- Structure tunes delivery and cost; results come from good creative for the right offer. [RULE]
- Let the ads define the audience: one theme (persona, pain, desire, situation) per ad set, expressed several ways in several formats — `AUDIENCES-CREATIVE.md` §6. [RULE]

## 5. Profit over ROAS

- There is no universal ROAS target; each activity must pay back directly or through the funnel. ROAS > 1.0 means revenue above ad spend, before COGS and tax. [RULE]
- Judge absolute profit: 1,000 spent at ROAS 2 beats 100 spent at ROAS 5. ROAS usually falls as spend rises; accept that while total profit grows. [RULE]
- Ignore a ROAS spike driven by a single sale. [RULE]

## 6. Judge on backend data

- Real leads and sales come from the shop, CRM or email platform, not from Meta. Recompute ROAS and cost per result from backend records against spend, adjusting for organic pushes in the same period. [RULE]
- Meta reports only in-window conversions: default 7-day click + 1-day view (+ 1-day engage-through), click = link click. Record the attribution setting next to every number. [META:HC-460276478298895]
- Lead generation: CRM lead statuses show real quality — cost per qualified lead, not CPL alone (`METRICS-THRESHOLDS.md` §4). [ANALOG:coreyhaines]
- Pixel-independent metrics (CPM, CTR, link CTR, CPC, frequency) stay valid when tracking is broken; use them to judge the ads while tracking is fixed. [RULE]

## 7. Give delivery time; don't tinker

- Leave new ads alone for 72 full hours; first decision at day 3, test verdict at day 5–7 (`CHECKLISTS.md` §3). [RULE]
- Do not edit live ads, ad sets or campaigns; significant edits restart learning. New ideas go into a new ad set. [RULE] [META:HC-316478108955072]
- Judge running ad sets on 7-day windows; 2–4 weak days on a proven ad set is noise, not decline (`CHECKLISTS.md` §4). [RULE]
- Frequent audience changes keep delivery from stabilising. [RULE]

## 8. Resolved threshold choices

Where sources or rules of thumb disagree, this skill uses the value in the middle column everywhere.

| Topic | Rule used | Basis |
|---|---|---|
| When to judge a new test | Day 3 = first look (turn off only ads with bad metrics and no results); day 5–7 = test verdict; 7-day windows = performance verdict after testing | [RULE] |
| CTR (all) | < 2% fail; 2–3% pass but improve; ≥ 3% target; also compare with the account's own average | [RULE] |
| CPC | > 3 fail; 2.50–3 borderline; < 2.50 target (USD-equivalent) | [RULE] |
| CPM | < 40 USD-equivalent is the bar; < 20 ideal; one account's local-currency figures are not thresholds | [RULE] |
| Frequency | Campaign level, last 30 days: < 2 room to scale, 2–3 hold, > 3 reduce; retargeting judged over its own audience window | [RULE] |
| Scaling step | ≤ 20–30% budget increase per step, steps ≥ 2–3 days apart | [RULE] |
| Learning phase | Testing: don't chase exiting learning, just avoid resets. Scaled ad sets with most spend in Learning limited → Medium finding with Meta's fixes | [RULE] [META:HC-269269737396981] |
| "Combine ad sets" recommendation | Don't apply it to deliberate test splits (our default); for non-test fragmentation combining is a valid option | [RULE] [META:HC-2720085414702598] |
| Attribution wording | Meta's: 7-day click + 1-day view (+ engage-through); record the setting per number | [META:HC-460276478298895] |
| Meta vs backend conversions | Ratio 60–110% normal; < 60% check tracking (High below 30–50%); > 110% check deduplication | [ANALOG:ryze-audit] |
| Before/after in health ads | Meta's current policy: cosmetic before/after allowed when targeted 18+ — `AUDIENCES-CREATIVE.md` §7 | [META:TC-health-2026-07] |
