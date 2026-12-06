# Checklists

Mark every item ✓ / ✗ / n/a / not assessable (data missing). Each ✗ becomes a finding with evidence and a source tag. Missing data is never a ✗. Score and evidence coverage: §5.

## 1. Launch checklist (any campaign type)

**Readiness**
- [ ] Destination proven, or the spend is explicitly budgeted as a learning test (`CORE-PRINCIPLES.md` §2) [RULE]
- [ ] Campaign type fits the destination: no traffic campaign → sales page, no cold sales → high-ticket, no cold engagement → limited offer or sales call — `CAMPAIGN-ENGINES.md` §1 [RULE]
- [ ] Low-ticket: warm conversion ≥ 10–20% before cold sales campaigns [RULE]
- [ ] Test budget covers ≥ 3 days at the campaign type's starting budget (sales ~90+) [RULE]

**Tracking**
- [ ] Correct Business Portfolio and ad account, not a personal account [RULE]
- [ ] Pixel on every page and tool that receives traffic; events verified in Test Events [RULE]
- [ ] CAPI connected where the platform supports it [RULE]
- [ ] No URLs, parameters or event names that signal health or financial status; dataset data source category known [META:HC-361948878201809] [META:HC-511197658391698]
- [ ] Exclusion audiences built and populated (buyers / leads / followers) [RULE]

**Campaign level**
- [ ] Objective per campaign type card; manual campaign where the card says so [RULE]
- [ ] Descriptive name (`sales testing – <offer>`, `Lead – <asset>`, …) [RULE]
- [ ] Ad set budget (ABO) with budget sharing OFF (testing, retargeting) or Advantage+ campaign budget (ex-CBO) (scaling campaign) [RULE]
- [ ] Advantage+ on/off state of budget, audience and placements matches the campaign type card (Sales/Leads open in the Advantage+ setup) [META:HC-1292656978738967] [META:HC-906206294602874]
- [ ] Special Ad Category ticked only for Financial products & services / employment / housing / social issues, elections or politics; no SIEP ads to the EU [META:DEV-occ-2025]

**Ad set level**
- [ ] Name = audience + date + theme / asset [RULE]
- [ ] Conversion location + performance goal + event per campaign type card [RULE]
- [ ] Budget per campaign type card; schedule empty unless the promotion is dated [RULE]
- [ ] Locations set; exclusions added; minimum age only for legal reasons — and 18+ for weight-loss, supplement and cosmetic ads; all languages [RULE] [META:TC-health-2026-07]
- [ ] 1–5 related interests (or a single nudge for a new pixel / product) or broad; audience meter green [RULE]
- [ ] Retargeting: "only these people", suggestion unticked [META:HC-938372127764391]
- [ ] Placements: Advantage+, except follower / engagement campaigns (Instagram only) [RULE]

**Ad level**
- [ ] Correct Page, IG and Threads identity [RULE]
- [ ] URL click-tested [RULE]
- [ ] ~6 distinct ads on one theme; variations inside ads; not near-duplicates of live ads [RULE] [META:MB-creative-diversification]
- [ ] 2 primary texts + 4 headlines + description; CTA per campaign type [RULE]
- [ ] 3 sizes uploaded; Advanced preview checked per placement [RULE]
- [ ] Every video ends with a CTA end card: visual pointer + action text in the ad language [RULE]
- [ ] Advantage+ enhancements OFF (music ON for stills); site links, overlays, promo OFF; Meta AI variations skipped [RULE]
- [ ] Compliance pass (`AUDIENCES-CREATIVE.md` §7) [RULE]
- [ ] After publishing: everything published (nothing left as draft), every upload confirmed [RULE]
- [ ] Review dates set: day 3, day 5–7 [RULE]

## 2. Account audit

**Account & safety** [RULE]
- [ ] The Business Portfolio owns the ad account; a backup admin on every asset; 2FA for every user
- [ ] Backup payment method; spending limit vs planned budgets
- [ ] Currency and time zone recorded (for conversion and window boundaries)

**Input sanity** (first)
- [ ] Export totals reconcile: ad rows sum to ad set and campaign totals; dates, currency and attribution setting match; mismatch > 2% → stop and ask [ANALOG:ryze-audit]

**Tracking**
- [ ] Pixel on every landing page and tool that receives ad traffic (site, checkout, email-platform pages) [RULE]
- [ ] Correct standard event per campaign type (Lead / CompleteRegistration / Schedule / StartTrial / Purchase with value + currency) [META:DEV-pixel-reference]
- [ ] Test Events confirms the key events fire on the right action [RULE]
- [ ] CAPI connected where the platform supports it [RULE]
- [ ] Deduplication: same `event_id` + event name on pixel and CAPI events [META:DEV-capi-dedup]
- [ ] EMQ recorded for each key CAPI event (no pass mark; send email / `fbc` where possible) [META:HC-765081237991954]
- [ ] Data source category / restrictions checked; blocked parameters reviewed [META:HC-511197658391698]
- [ ] Events Manager shows ongoing activity for the right events; no unresolved warnings
- [ ] Meta/backend ratio per 7-day window within 60–110% (`SETUP-TRACKING.md` §6) [ANALOG:ryze-audit]
- [ ] LPV > 0 wherever clicks > 0
- [ ] Not flagged: AEM event ranking or domain verification for events (no longer required) [META:HC-721422165168355]

**Lead quality** (lead generation) — `METRICS-THRESHOLDS.md` §4
- [ ] CRM lead statuses available per ad set / ad (otherwise "not assessable")
- [ ] Qualified-lead rate and cost per qualified lead per ad set, same window [ANALOG:coreyhaines]

**Campaign type and structure** [RULE]
- [ ] Each campaign's objective fits its destination and offer price
- [ ] One campaign per offer / asset; testing and scaling campaigns separate; no two testing campaigns with the same creative
- [ ] Ad set budget / Advantage+ campaign budget and sharing toggle per campaign type; "combine ad sets" not applied to deliberate test splits (our default; Meta recommends combining) [META:HC-2720085414702598]
- [ ] New ads launched as new ad sets (none appended to running ad sets)
- [ ] Recent edits to live items? "Last significant edit" column per ad set; Delivery back in Learning without a new ad set [META:HC-316478108955072]
- [ ] Learning limited on ad sets holding most of the spend → Medium finding with Meta's fixes [META:HC-269269737396981]

**Audiences** [RULE]
- [ ] Exclusions present on every sales / lead / follower / retargeting ad set
- [ ] Retargeting audiences ≥ 500–1,000 people, "only these people", sensible windows
- [ ] Country breakdown: spend going to low-CPM countries that don't buy?

**Creative** [RULE]
- [ ] One theme per ad set; ~6 varied formats including video
- [ ] Idle ads explained (near-duplicates?) vs normal one-winner delivery
- [ ] Date of the last new ad set (weekly–monthly cadence); fatigue: Creative limited / Creative fatigue status, then `TESTING-SCALING.md` §7 [META:HC-1346816142327858]
- [ ] Ad relevance diagnostics (ads with ≥ 500 impressions): below-average rankings [META:HC-403110480493160]
- [ ] Enhancements / Flex rendering readable on mobile

**Metrics** — `METRICS-THRESHOLDS.md` §2–4 per ad set and per ad, in funnel order.

**Testing state** — §3 for every ad set younger than 14 days; §4 for older ones.

## 3. Day-3 / day-5 / day-7 assessment

**Day 3 (≥ 72 full hours)** [RULE]
- [ ] Hours live counted (not calendar days)
- [ ] URL, pixel and published status OK (if not → fix first, don't judge the ads)
- [ ] CTR (all), link CTR ratio, CPM, CPC vs thresholds
- [ ] Bad metrics + 0 results → ads off · OK metrics + 0 results → wait for day 5 · results → leave alone
- [ ] Retargeting: frequency already checked after the first ~24 h

**Day 5** [RULE]
- [ ] Results since day 3? Positive → keep to day 7
- [ ] Ads with spend ≥ average cost per result and 0 results → off; low-spend ads stay on

**Day 7** [RULE]
- [ ] Good metrics but still 0 results → ads off; fix the post-click side (page / offer / profile)
- [ ] Winners identified at ad level; frequency < 2 → scale +20–30%
- [ ] Plan the next ad set (new theme); 2–4+ consistent winners → scaling campaign (`CAMPAIGN-ENGINES.md` §6b)
- [ ] Set the first 7-day window boundary for ongoing judging

## 4. Bad-day check

1. [ ] Live < 72 h? → stop, no action [RULE]
2. [ ] Any significant edit recently (targeting, creative, optimisation event, bid strategy), new ads added, a large budget change, or a pause ≥ 7 days? → a learning reset explains the noise [META:HC-316478108955072]
3. [ ] URL works, pixel fires, everything published? [RULE]
4. [ ] Meta outage or platform incident on those dates? [RULE]
5. [ ] Spend below budget → spending limit reached? [RULE]
6. [ ] Backend shows sales Meta didn't attribute (attribution window, late or failed server events, Meta/backend ratio < 60%)? [META:HC-460276478298895] [META:DEV-capi-best-practices]
7. [ ] Build W1/W2/W3 7-day windows: ROAS/CPA, CPM, CTR, frequency, spend [RULE]
8. [ ] Pattern → healthy / hold / declining (`TESTING-SCALING.md` §5) [RULE]
9. [ ] Ad metrics fine but conversions down → post-click cause (page change, price, stock, offer fatigue) [RULE]
10. [ ] Verdict says what NOT to do: no turning off after a short no-sale streak, no scaling into falling ROAS with rising frequency [RULE]

## 5. Score and evidence coverage

Two separate numbers on every audit; adapted from [ANALOG:claude-ads]. The weights are this skill's choice.

- **Evidence coverage** = assessed checks ÷ applicable checks × 100%. Applicable = every §2 item and metric threshold (`METRICS-THRESHOLDS.md` §2–4) that applies to this account, n/a excluded. Assessed = marked ✓ (passed) or ✗ (finding). "Not assessable" (missing data) lowers coverage and **never** counts as a fail.
- **Score (0–100)** = 100 − 25 × Critical − 10 × High − 4 × Medium − 1 × Low, over failed checks only (floor 0). Severity definitions: `SKILL.md` output format.
- **Gate:** coverage ≥ 80% → score "graded"; 60–79% → "provisional"; < 60% → no score, report findings plus the data to send. [ANALOG:claude-ads]
- Show the counts behind both numbers, e.g. "Score 46/100 (provisional) · coverage 71% (10 of 14 applicable checks)". No letter grades.
