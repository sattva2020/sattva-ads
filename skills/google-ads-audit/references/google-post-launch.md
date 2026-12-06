# Post-launch control protocol

Google facts checked 2026-12-06 (`[GOOGLE:…]`, tag → URL in [google-source-map.md](google-source-map.md)). `[RULE]` = this plugin's practitioner heuristic. Numeric thresholds are practitioner heuristics, not Google benchmarks; amounts in USD. This file expands the control-day table of `google-campaign-builder` (pipeline §5) into checks; the stop rule is the same.

## 1. Principle [RULE]

New campaigns need weeks to settle; most early losses come from impatience, not from bad settings. In the first 14 days only errors are fixed: broken tracking, disapprovals, wrong settings, junk search terms. Everything else waits for data. The account owner approves every change that touches spend.

## 2. Control days

Date range for every look: since activation, plus the day's own range where stated. Record each look in the launch log: date, numbers, decision, next look [RULE].

| Day | Look at | Act only if | Do not |
|---|---|---|---|
| **1–3** | date range "today / yesterday"; impressions per ad group; statuses campaign → ad group → keyword → ad; disapprovals and limited assets; first search terms; test lead from each language version reached the CRM with a click ID | zero impressions (`google-diagnosis.md` §2), disapproval, a setting that differs from the plan, obvious junk terms → negatives via `google-keywords` | search your own ads on Google; change bids, budget, geo or keywords because "nothing yet"; apply recommendations |
| **5** | spend pace vs daily budget; search terms (daily review continues); CPC vs allowed CPC; first leads in the CRM | CPC far above allowed with junk terms → negatives first, not bids; Manual CPC with no impressions → cap +≤ 20% | judge conversion rate on a handful of clicks |
| **7** | first full week: spend, clicks, CPC, leads, cost per lead; lead quality from sales on every lead; Ads conversions vs CRM; learning status ended [GOOGLE:HC-13020501] | tracking mismatch → fix tracking; otherwise only clear errors | judge on 1–2 leads; restructure campaigns |
| **14** | 2 weeks vs allowed cost per lead; first qualified leads (only leads older than the qualification delay); search-term junk share; impression share lost to budget / rank | stop rule hit → propose pause; one optimisation change (keyword pause, bid step, ad test) | stack changes; scale |
| **30** | cost per qualified lead vs allowed; lead → qualified rate per campaign; search terms (switch to weekly review if a week passes with little to add); full audit with the score (`google-audit-checks.md`) | one change per campaign from the audit's top finding | scale before the scaling gate (`google-campaign-builder`) |

**Stop rule (a proposal to the owner, never automatic):** spend ≥ 3 × allowed cost per qualified lead with 0 qualified leads, or ≥ 2 × allowed cost per lead with 0 leads → propose pause with evidence [RULE]. Visual remarketing: ≥ 5 × allowed cost per lead with 0 click and view-through conversions (`google-diagnosis.md` §4) [RULE].

## 3. Change rules [RULE]

- **One variable at a time**; at most two changes at once if they are unrelated. With 3+ changes nobody can tell what worked.
- **Steps ≤ 20%** for budget, max CPC and target CPA / ROAS; then wait 1–2 weeks or one conversion cycle, whichever is longer. Google says budget and target changes do not trigger the Learning status, while new or changed bid strategies, added or removed campaigns, ad groups or keywords and significant goal changes do [GOOGLE:HC-13020501]; we still cap steps because large jumps change the traffic mix and make results unreadable.
- Keyword additions and removals are batched into one weekly change (each batch can start a Learning status) [GOOGLE:HC-13020501].
- Never edit locations or languages of a live campaign to "test"; a new market or language is a new campaign (`google-campaign-builder`).
- Never delete campaigns, ad groups, keywords, ads, audiences or conversion actions; pause them.
- One or two good weeks are not a pattern; scale only through the scaling gate.

## 4. After day 30: maintenance rhythm [RULE]

| Phase | Review | Content |
|---|---|---|
| Months 1–3 | weekly, on the previous full week | search terms, statuses, cost per lead and per qualified lead, one change |
| Months 3–6, stable | every 2 weeks | the same + keyword, location, device and hour reports for one material finding |
| Stable 6+ months | monthly, early in the month for the previous month | full audit with the score; search terms; unit-economics recheck with real rates |

A segment (keyword, location, device, hour) is material only when it carries a meaningful share of spend or conversions; one deviating metric is not a reason to act; look for two signals pointing the same way. On Manual CPC, adjust the segment bid by ≤ 20%; on Smart Bidding, prefer excluding a clearly wasted segment over bid adjustments [RULE].
