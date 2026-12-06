---
name: meta-ads-audit
description: "Audits Meta (Facebook/Instagram) ad accounts and campaigns with evidence-backed findings, picks the campaign type that fits a business goal, diagnoses a bad day or falling results, and runs a pre-launch checklist. Use when the user asks to audit a Meta/Facebook/Instagram ad account or campaign, read Ads Manager numbers, choose between engagement/follower/traffic/lead/sales/retargeting campaigns, decide whether to turn off, hold or scale an ad set, explain a drop in results, or check a campaign before it goes live."
argument-hint: "[audit|choose|bad-day|launch] <account/campaign data or goal>"
---

# Meta Ads audit

**What it does.** Takes Ads Manager numbers and the business's own sales or lead records and turns them into a short list of findings. Each finding has evidence, the rule it breaks with its source, and one action. Nothing is recommended on instinct.

**Use for:** auditing a Meta ad account or campaign · choosing a campaign type for a goal · "results dropped, should I turn it off?" · checks before launch · scale / hold / turn-off calls.
**Not for:** Google Ads (`google-ads-audit` and the other `google-*` skills), organic content, redesigning an offer or funnel (report it as a site/offer-side finding and stop there), catalog ads and Advantage+ sales/app/leads campaigns beyond the structure facts in `references/SETUP-TRACKING.md` §9 (gaps listed in §8). Instant forms, the CRM loop, CRM audiences, site tracking and copy review belong to the neighbour skills listed below.

## Client profile

Read `~/.claude/sattva-ads/profile.md` if it exists (template: `profiles/example.md` in the plugin repo). It supplies the sites and their claim risk (`## Sites`, field guide in `references/SITES-PRODUCTS.md`), ad accounts, datasets and pages (`## Meta`), CRM statuses and targets (`## CRM`, `## Business`), and restricted wording (`## Compliance`). Decisions recorded in the client profile (`## Owner decisions`, `## Owner rules`) override this skill's defaults. No profile or a missing field → ask the user, and mark the checks that depend on it "not assessable".

## What to collect

1. **Ads Manager export or screenshots** at campaign, ad set and ad level. Columns: amount spent, results, cost per result, CPM, CPC (link), CTR (all), CTR (link), frequency, reach, landing page views; for sales — purchases, purchase ROAS, conversion value; for leads — leads, cost per lead; plus delivery status, budget, launch date, last significant edit, attribution setting, and the quality / engagement / conversion rankings.
2. **Dates cut into 7-day windows** from launch (day 1–7, 8–14, …) and a "last 30 days" view for frequency. Daily rows only to show how noisy single days are.
3. **The business's own records** of sales or leads for the same windows (count, revenue, average order value) from the shop, checkout or CRM. These are the source of truth.
4. **For lead campaigns: CRM status per lead** (qualified / unqualified / won) with the ad set or ad it came from, and the target cost per qualified lead if one exists (profile `## Business`).
5. **Context:** offer and price, destination URL, account currency, audience settings, objective, pixel / Conversions API state (Events Manager: event match quality, data source category), account age.

Anything missing → ask for it and list the checks it blocks as "not assessable". Never estimate a number.

## Workflows

**A. Audit (account or campaign)**
1. Fix the scope, the currency (convert to a USD equivalent before applying any threshold) and the 7-day windows — `references/METRICS-THRESHOLDS.md` §0.
2. Check the data before the ads. Export totals must add up (more than 2% off → stop and ask for a clean export). Then tracking: pixel and Conversions API, deduplication, events, data restrictions; Meta-reported vs business-recorded results per window (above 110% → double counting, below 60% → lost signal); account safety — `references/SETUP-TRACKING.md` §6, `references/CHECKLISTS.md` §2.
3. Campaign-type fit: does each campaign's type suit its destination and offer — `references/CAMPAIGN-ENGINES.md`.
4. Structure, audiences, creative — `references/AUDIENCES-CREATIVE.md`, `references/CHECKLISTS.md` §2.
5. Metrics per ad set and ad, walked down the funnel: CPM → CTR (all) → link CTR → CPC → landing page views → conversion rate → CPA / ROAS (lead campaigns: cost per lead **and** cost per qualified lead) → frequency. Add ad relevance diagnostics (only at 500+ impressions) and the Creative limited / Creative fatigue statuses — `references/METRICS-THRESHOLDS.md`.
6. Testing stage and a scale / hold / turn-off call per ad set — `references/TESTING-SCALING.md`. Score and evidence coverage — `references/CHECKLISTS.md` §5. Write the report in the format below.

**B. Choose a campaign type**
1. Find out: the goal, what already sells (proven with numbers, or untested), offer price, size of the warm audience, budget, deadline.
2. Run the goal → campaign-type table — `references/CAMPAIGN-ENGINES.md` §1.
3. Return the card for the chosen type: objective, conversion location, audience, budget, structure, metrics to judge it by (same file). Worked example: `examples/campaign-choice.md`.

**C. Bad-day diagnosis**
1. How long has it run? Under 72 hours → change nothing (retargeting: look at frequency only) — `references/TESTING-SCALING.md` §1.
2. Rule out causes outside the ads: wrong or broken URL, pixel down, Meta outage, spending limit hit, a recent significant edit that reset learning — `references/CHECKLISTS.md` §4.
3. Rebuild the data as 7-day windows and compare ROAS/CPA, CPM, CTR and frequency across them — `references/TESTING-SCALING.md` §5.
4. Verdict: noise, hold, or dying. Say whether the problem is on the ad side (creative, audience) or the site/offer side (page, price, offer). Worked example: `examples/bad-day-diagnosis.md`.

**D. Launch check**
1. `references/CHECKLISTS.md` §1 (applies to every campaign) plus the build list of the chosen campaign-type card.
2. Policy and claims pass — `references/AUDIENCES-CREATIVE.md` §7, with the site's claim risk from the profile.
3. Agree the day-3 / day-5 / day-7 review dates and the test budget before anything is published.

## Report format

```
Score: NN/100 (graded | provisional | not scored) · Evidence coverage: NN% (checks assessed / applicable checks)
Summary: 3–5 lines — verdict, the biggest money leak, ad side vs site/offer side.
Findings, most severe first:
  [SEVERITY] Title
  Evidence: metric = value, level (campaign / ad set / ad), window (dates, 7-day), source (Ads Manager / business records)
  Rule: the rule [source tag]
  Action: one concrete step (+ when to re-check)
Not assessable: checks blocked by missing data + what to send (never counted as failures).
Next re-check: date (next 7-day window boundary).
```
**Severity.** Critical — spend with no working tracking, policy or account risk, money spent with zero results past the turn-off threshold · High — campaign type wrong for the destination, missing exclusions, a metric far out of range on a large share of spend · Medium — a metric out of range that creative or budget can fix · Low — hygiene (naming, columns, toggles).
**Score** = 100 − 25 × Critical − 10 × High − 4 × Medium − 1 × Low (not below 0). Coverage 80%+ → graded; 60–79% → provisional; under 60% → not scored. Full example: `examples/audit-report.md`.

## Rules

- No invented numbers, benchmarks or results. Every number in a finding comes from the user's data; every threshold comes from `references/` with its tag: `[META:…]` Meta official docs, `[DOC:…]` third-party tool docs, `[ANALOG:…]` heuristic from a public open-source skill, `[RULE]` this plugin's own heuristic (a profile decision overrides it). Tag kinds and URLs: `references/SOURCE-MAP.md`. When a `[RULE]` default and Meta's docs point different ways, say which one you apply.
- Missing data → ask, and mark the affected checks "not assessable".
- Judge on 7-day windows, never single days. Test calls follow the schedule: nothing before 72 h, first read on day 3–5, verdict on day 5–7 [RULE].
- Never recommend editing a live ad, ad set or campaign. Allowed moves: turn ads off, change budget by 20–30%, new ad set, or duplicate [RULE] [META:HC-316478108955072].
- The business's own sales or lead records are the source of truth. Meta's default reporting is 7-day click + 1-day view (+ 1-day engage-through on the newer model), where "click" means link click, set per ad set; record the window behind every Meta number [META:HC-460276478298895].
- Keep the two sides apart: good ad metrics with no sales or qualified leads point to the site or offer, not the ads [RULE].
- Thresholds are rough USD-equivalent guides; convert the account currency and say so in the evidence.
- Platform facts were checked against Meta's docs on 2026-12-05. Flag advice that depends on the current Ads Manager UI.

## Live data (optional)

Official Meta Ads MCP (open beta since 29 Apr 2026): `https://mcp.facebook.com/ads` [META:DEV-ads-mcp-overview] [META:MB-meta-ads-ai-connectors]. Not bundled with this plugin (no `.mcp.json`); the user adds it:
`claude mcp add --transport http --client-id <META_APP_ID> meta-ads https://mcp.facebook.com/ads` — `<META_APP_ID>` is the app in the profile (`## Meta` → App), or use the no-app setup in [META:HC-1456422242197840]. Auth: OAuth, a user token, or an Employee-role system-user token (Admin-role system users cannot access it); permissions `ads_mcp_management` + `ads_read` (read) or `ads_management` (write) [META:DEV-ads-mcp-get-started].
- **Read-only by default:** reporting via `ads_get_ad_entities`, `ads_get_errors`, `ads_get_dataset_quality`, activity logs [META:DEV-ads-mcp-tools-reporting] [META:DEV-ads-mcp-tools-help] [META:DEV-ads-mcp-tools-signals]. Record the date range and attribution window of every number pulled.
- Write tools create objects **paused** [META:DEV-ads-mcp-tools-ad-creation]. **Never call `ads_activate_entity`, and never change budgets, status, targeting or audiences, without the user's explicit confirmation in chat for that exact change.** Suggest ads MCP server rules in Business Suite (block `edit_status`, cap `edit_budget`) [META:HC-1456422242197840] [META:DEV-ads-mcp-rules].
- Gaps: the published tool lists have no lead-form creation, lead retrieval or Conversions API sending (see `meta-lead-gen`, `meta-tracking`).

**Neighbour skills:** [meta-start](../meta-start/SKILL.md) (entry) · [meta-campaign-builder](../meta-campaign-builder/SKILL.md) · [meta-lead-gen](../meta-lead-gen/SKILL.md) · [meta-audiences-crm](../meta-audiences-crm/SKILL.md) · [meta-tracking](../meta-tracking/SKILL.md) · [meta-creative](../meta-creative/SKILL.md) · [meta-creative-production](../meta-creative-production/SKILL.md)

## Files

- Entry point for any request (launch pipeline, routing): [meta-start](../meta-start/SKILL.md); launch plans and PAUSED builds: [meta-campaign-builder](../meta-campaign-builder/SKILL.md)
- `references/SOURCE-MAP.md` — tag kinds (`META`, `DOC`, `ANALOG`, `RULE`, `GOOGLE`); Meta official sources with URLs; analog repos; tool docs
- `references/CORE-PRINCIPLES.md` — when a business is ready for ads, ad side vs site/offer side, profit over ROAS, how conflicts between rules are resolved
- `references/CAMPAIGN-ENGINES.md` — goal → campaign-type table; one card per type (settings, audience, budget, structure, metrics)
- `references/METRICS-THRESHOLDS.md` — every threshold with its source; conversion, cost-per-lead and qualified-lead ranges; diagnostics
- `references/TESTING-SCALING.md` — 72-hour rule, day 3–5–7 calls, learning phase, safe edits, scaling, budgets, dying vs bad days, quantified fatigue
- `references/AUDIENCES-CREATIVE.md` — cold and warm audiences, windows, sizes, exclusions, Advantage+ suggestion pitfall, creative variety, policy
- `references/SETUP-TRACKING.md` — Business Portfolio, account safety, pixel, Conversions API, match quality, dedup, attribution, Meta vs business records, sensitive data, gaps, Advantage+ structure
- `references/SITES-PRODUCTS.md` — what a site card in the client profile holds, how skills read it, how to judge claim risk (low / medium / high), a fictional example card
- `references/CHECKLISTS.md` — launch, account audit, day-3/5/7 review, bad-day check, score and evidence coverage
- `references/PITFALLS.md` — common mistakes and how to spot them
- `references/GLOSSARY.md` — terms
- `examples/REQUESTS.md` — what users say → which workflow
- `examples/audit-report.md` — a full audit in the report format
- `examples/bad-day-diagnosis.md` — diagnosis on 7-day windows
- `examples/campaign-choice.md` — picking a campaign type for a goal
