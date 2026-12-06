# Testing, learning, scaling, bad days

`[RULE]` = plugin default (own practice); `[META:…]` / `[ANALOG:…]` → `SOURCE-MAP.md`. Decisions recorded in the client profile (`## Owner decisions`, `## Owner rules`) override these defaults.

## 1. The 7-day test

One schedule for every new test. "Standards" = the thresholds in `METRICS-THRESHOLDS.md` §2. [RULE]

| Time live | What you see | Decision |
|---|---|---|
| 0–72 full hours | anything | Change nothing — no switching off, no reacting, no celebrating. Count full hours (launch Monday evening → Thursday evening) |
| 0–72 h, retargeting only | frequency after the first ~24 h | The one allowed early change: adjust budget to frequency |
| Day 3–5 | Metrics below standard and no results | Switch the ads off; the creative failed — note what the metrics say |
| Day 3–5 | Metrics at standard, no results yet | Keep to day 5 (+48 h), especially for a proven offer |
| Day 3–5 | Results, even modest | Leave it; decide at day 5 at the earliest |
| Day 5–7 | Metrics at standard, still no results | Switch off; the problem is on the offer side (page, offer; for follower campaigns: bio, pinned and recent posts) |
| Day 5–7 | Some ads converting | Off: ads with spend ≥ average cost per result and 0 results. On: low-spend reserve ads ($2–3) |
| Day 7+ | Learning finished | Keep winners, add budget, switch off fatigued ads; low-spend ads may stay on |
| After the test | Running / scaling ad sets | Decide on consecutive 7-day windows (§5), never on single days |

- In short: day 3 may only kill on bad metrics **and** no results; the test verdict falls at day 5–7; everything after that uses 7-day windows. [RULE]
- Minimum test budget: sales ≈ USD 30/day × at least 3 days ≈ USD 90 (USD 50/day → USD 150). Convert to the account currency. [RULE]
- Before calling a test failed, rule out outside causes: wrong URL (can burn several days of budget), unpublished pages or forms, tracking, a Meta outage. [RULE]

## 2. Learning phase

- **When it ends.** When delivery stabilises: about 50 results, normally within a week of the last significant edit. If ~50 that week is unlikely → **Learning limited**. A week on its own never ends learning. Shops ads: 17 website + 5 Meta purchases. Status shows in the Delivery column, then "Active". [META:HC-112167992830700] [META:HC-269269737396981]
- **Learning limited.** Meta: not a penalty, but the budget isn't spent as efficiently; fixes are combining ad sets, widening the audience, raising budget or bid, or a more frequent optimisation event [META:HC-269269737396981]. Default [RULE]: in testing, don't chase it — small test budgets often stay learning-limited and the real damage is a reset; on scaled ad sets carrying most of the spend, report it as a Medium finding with Meta's fixes.
- **Audit column:** "Last significant edit" (Delivery / ad set history) — learning counts from there. [META:HC-112167992830700]
- **In testing campaigns** learning status matters little: don't tinker, keep the minimum budget, switch losers off. [RULE]
- **Learning survives** per ad set while it stays on; an ad set paused 7 days or more loses it [META:HC-316478108955072]. New ad sets can be added at any time — there is no need to add one every week. [RULE]

## 3. Edits: safe vs reset

Default [RULE]: **do not edit a live ad, ad set or campaign** — captions, headlines, typos, countries, interests, audiences, placements, campaign settings. Duplicate instead.

| Safe (no reset) | Resets learning |
|---|---|
| Budget ±20–30% every 2–3 days — plugin step [RULE], not a Meta threshold | Any change to targeting, creative or **optimisation event** [META:HC-316478108955072] |
| Switching individual ads off | Adding new ads to an existing ad set (also muddies the data) [META:HC-316478108955072] |
| Pause and resume within < 7 days [META:HC-316478108955072] | **Changing the bid strategy**; changing the SIEP disclaimer [META:HC-316478108955072] |
| Renaming (use names as notes, e.g. "(failed – wrong link)") — not on Meta's list [RULE] | Large budget / bid / spend-limit change: size-dependent per Meta ($100 → $101 unlikely, $100 → $1,000 may reset); under campaign budget one change can reset several ad sets [META:HC-316478108955072] |
| Adding a NEW ad set to a campaign — Meta confirms it doesn't reset the others [META:HC-316478108955072] | Pause of 7 days or more [META:HC-316478108955072] |

- **Combining ad sets.** Default [RULE]: never apply a "combine ad sets" recommendation in the middle of a test — it merges the test. Meta recommends combining similar ad sets so they exit learning sooner (learnings are combined too) [META:HC-2720085414702598]; for fragmented non-test ad sets with the same audience and event, report that as an option.
- Inside a running ad set only three moves exist: switch losers off, leave winners, or switch everything off. New ads → new ad set; name a repeat test "X 2.0". [RULE]
- A change that can't be made live (exclude a country, fix tracking) → duplicate the campaign / ad set with the change; leave the live one alone. [RULE]
- "Maximum value" performance goal can't be changed on a running ad set. Start new accounts on "maximum number of conversions"; go back if costs rise without a higher AOV. [RULE]

## 4. Kill, keep, scale

**Kill rule (ad level):** spend ≥ about 1× the current average cost per result with 0 results = tested and failed. Example (Northwind, EUR): average CPA €10 → an ad at €20–25 with no sale goes off. Never switch off ads Meta has barely spent on — they are reserves delivery may move to later. [RULE]

**Spend concentrated on one ad:** Meta putting most spend on 1–2 ads per ad set is normal; don't force the others. Advanced only: duplicate the ad set and switch the winner off in the copy; watch for a CPM jump. [RULE]

**Scaling:** [RULE]
- At most +20–30% per step, every 2–3 days, while frequency < 2–3 and sales hold (e.g. 30 → 40 → hold → 55 → 65 → 100 a day).
- Scale when 7-day ROAS is strong in consecutive windows and frequency is low (e.g. 1.2).
- Accept a lower ROAS when absolute profit grows (e.g. 2.2 → 1.7 at much higher spend).
- In parallel launch new ad sets with new categories to find more winners.
- While ROAS is positive, give each new ad set the full test budget; don't shrink it because other ad sets run.
- Delivery drifting to an unexpected segment that does buy → let it run; restrict only when data show that segment doesn't buy.

**Scaling campaign (sales / leads):** start it at 2–4+ consistent winners; campaign budget; ads re-used by Post ID; testing originals stay on; raise the campaign budget slowly as ad sets are added. Detail: `CAMPAIGN-ENGINES.md` §6b. [RULE]

**Advantage+ campaign budget (ex-CBO) vs ad set budget (ex-ABO):** Meta's current names [META:HC-316478108955072]. Default [RULE]: testing = ad set budget (you force spend per category), budget sharing OFF; scaling = Advantage+ campaign budget. If campaign budget starves a test ad set → switch to ad set budget, or set a per-ad-set minimum (≥ 10% or ≥ X/day).
- Budget sharing (ad set budget only): up to 20% of the daily budget can move between ad sets, only in campaigns without a campaign budget and with daily budgets; an ad set can then spend up to (daily + shared) × 1.75 per day and (daily + shared) × 7 per week [META:HC-1388266028979935]. API: `is_adset_budget_sharing_enabled` must be passed explicitly from v24.0 and can't be switched on mid-flight [META:DEV-budget-sharing].

## 5. Bad days vs dying campaigns

- 2–4 weak days on a proven or scaling ad set do not mean it is dying. Runs of zero sales are normal, more so at low budgets; scaled campaigns still have low-ROAS days. [RULE]
- Illustration (fictional, Northwind RollPro): daily ROAS 2.8, 2.9, 5.6, 2.3, 3.0, 0.9, 0.7; then two days and €80 with no sale, followed by a day with 7 sales at ROAS 6 — every 7-day window stayed profitable.

Procedure [RULE]:
1. Under 3 days live → do nothing (§1).
2. Ignore single days. Build windows: W1 = launch → day 7, W2 = the next 7 days, W3 if available. Per window: spend, ROAS (or CPA / CPL), CPM, CTR, frequency.
3. Compare windows:

| Pattern across windows | Verdict | Action |
|---|---|---|
| ROAS profitable in consecutive windows, frequency low | Healthy | Scale +20–30% per step |
| ROAS > 1 but falling, frequency rising | Audience running out | Hold: no scaling, no kill; prepare new creative / ad set |
| CPM up AND CTR down AND ROAS clearly < 1, for ≥ 1 week across 2–3 windows | Dying | Switch off / replace |
| Low CTR / high CPC on a long-running offer vs the account's own average | Offer fatigue, not creative fatigue | Compare to own baseline; refresh the offer framing |

4. Rule out causes outside the ads: Meta outage or reporting incident (check the Meta status page and Ads Manager notices), the daily spending limit [META:HC-1342874532544030], late or broken server events and attribution-window effects (`SETUP-TRACKING.md` §4, §6) [META:DEV-capi-best-practices], a recent significant edit / learning reset [META:HC-316478108955072].
5. Don't: switch off during a no-sale run; check daily; scale an ad set whose 7-day ROAS is falling while frequency rises.

## 6. Creative refresh and fatigue

- Fatigue signs: frequency up, CPM up, CTR down, sales down; a winner whose costs creep up over time → switch it off and bring new creative. Numeric rules: §7. [RULE]
- Cadence default [RULE]: add a couple of new ads in a new ad set every week; monthly is acceptable while scroll-stop, CTR and CPM hold and you are not scaling; move faster when CPM climbs or CTR drops.
- Ads that decline slowly over months can mean the market has heard the claim before → revisit the copy levers, adding more belief / proof (`GLOSSARY.md`). [RULE]
- Learn from winners: break down visual, text overlay, angle, colours, person, wording; carry 1–2 elements into new, clearly different ads — no near-copies. [RULE]

## 7. Creative fatigue rules (quantified)

Order: Meta's status first, then the numeric rule the data size allows. The qualitative signs in §6 remain the sanity check.

1. **Meta delivery status** [META:HC-1346816142327858]: "Creative limited" = cost per result above your past ads but under 2×; "Creative fatigue" = 2× or more. Exposure of the same image / video across all campaigns of the Page counts, so a re-used winner can fatigue elsewhere. Either status → new, materially different creative in a new ad set.
2. **Eligible ads** (≥ $300 spend, ≥ 10 days live, ≥ 20 results) [ANALOG:ryze-fatigue]: compare the ad's best rolling 7-day window with the last 7 days. Fatigued when cost per result is up ≥ 25% **plus** one of: CTR −20%, hook rate −20%, CPM +30%. Adjust for CPM first: subtract the account-wide CPM change over the same dates (seasonality, e.g. Q4) before judging CPM or cost per result. Frequency ≥ 2.5 and rising supports a verdict; it never creates one.
3. **Small accounts under that floor** (≥ $50 spend and ≥ 1,000 impressions in the last 7 days) [ANALOG:claude-ads]: last 7 days vs last 28 days — frequency rising AND (CTR −20% OR CPA +25%). Below this floor → "not assessable"; use the §6 signs only.
- Still applies: offer fatigue ≠ creative fatigue (§5), and a slipping ad on a proven ad set is "hold", not "kill", until the 7-day windows say dying. The analog thresholds are practitioner heuristics, not Meta rules — label them in findings. [RULE]
