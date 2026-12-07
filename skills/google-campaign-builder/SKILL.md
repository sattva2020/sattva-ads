---
name: google-campaign-builder
description: "Runs a gated Google Ads launch for high-ticket B2B lead generation: decision interview, unit-economics gate (profit per sale → allowed cost per sale → allowed cost per lead → allowed CPC, traffic-light verdict), tracking gate, landing-page check, keywords, campaign plan, ad copy, owner approval, a paused build checklist and post-launch control days. Chooses the campaign type (Search, brand, Performance Max, Demand Gen, Display, Video, AI Max), designs a precise launch (brand campaign first, tight non-brand Search, settings that must be off), geo and location options, budgets, bid strategy and the ladder to Smart Bidding, and scaling steps. Use when the user wants to launch or plan Google Ads, asks which campaign type or bid strategy to use, whether the numbers allow advertising, what budget or max CPC to set, which locations to target, when to switch to Maximize conversions or Target CPA, or how to scale, or says 'запусти Google Ads', 'план кампании Google', 'посчитай экономику', 'допустимая цена клика', 'какой тип кампании', 'брендовая кампания', 'приоритетные рынки', 'проверь посадочную', 'когда переходить на умные стратегии', 'как масштабировать'."
argument-hint: "[launch|economics|type|plan|build|bidding|scale] <product, market or account data>"
---

# Google campaign builder (decisions → gates → plan → paused build)

**Purpose.** Launch Google Ads only when the money works and the signal is clean: decide, prove the unit economics, prove tracking, then build exactly the approved plan, paused. Output: a launch plan the owner approves line by line, a unit-economics verdict, a type / bidding / geo / scaling recommendation, or a manual build checklist.

**Use for:** whole launch pipeline · unit-economics (ROI) gate · campaign type choice · brand campaign · precise non-brand Search architecture and launch settings · geo and location options · budgets · bid strategy and the move to Smart Bidding · experiments · scaling a working campaign and its plateau · cold audiences after Search works · launch plan and paused build checklist (optionally through Google Ads Editor).
**Not for:** conversion and CRM tracking design (`google-tracking-ga4`) · keyword lists, match types, negatives, search terms (`google-keywords`) · ad and asset copy, policy check (`google-ads-copy`) · Performance Max / AI Max build-out (`google-pmax`) · remarketing and Customer Match (`google-remarketing`) · audits, bad days, control-day checks (`google-ads-audit`) · Meta (`meta-campaign-builder`). Entry for a new user: `google-start` (routing and the step-by-step launch).

## Inputs to ask for

Read the client profile first (`~/.claude/sattva-ads/profile.md`: `## Business`, `## Owner decisions`, `## Owner rules`, `## Sites`, `## Google`, `## CRM`, `## Compliance`). Owner decisions and rules (D<n>, R<n>) override every default here. Missing field → ask; the dependent check is "not assessable" (⏸️), never estimated.

1. Product and **one** market (country/region + ad language); landing page in that language.
2. Price (or deal value), margin after all costs except ads, lead → qualified → won rates and delays, sales cycle length.
3. Budget the owner can sustain for at least 3 months; target net ROI or target cost per qualified lead.
4. Tracking gate verdict from `google-tracking-ga4` and the chosen primary conversion.
5. Account state: new or with history (campaigns, conversions in the last 30 days, auto-apply status, existing negative lists); screenshots, read-only export or read-only MCP.
6. Whether anyone searches the brand name; competitors bidding on it; CRM geography of won deals.

## Workflows

**A. Launch pipeline** (gated; a 🔴 gate stops the pipeline) — [google-launch-pipeline](references/google-launch-pipeline.md):
1. Decision interview → D-list — §2.
2. Unit-economics gate → verdict 🟢 / 🟡 / 🔴 — [google-unit-economics](references/google-unit-economics.md) §1–6.
3. Tracking gate → hand off to [google-tracking-ga4](../google-tracking-ga4/SKILL.md) workflow C; 🔴 = no spend.
4. Landing-page check before any spend — [google-landing-check](references/google-landing-check.md); 🔴 = no spend.
5. Campaign type and architecture — [google-campaign-types](references/google-campaign-types.md) §1–6 (new Search campaigns come with AI Max on: switch it off at creation).
6. Keywords and negatives → hand off to [google-keywords](../google-keywords/SKILL.md), with allowed CPC from step 2 as the bid ceiling.
7. Geo, budget, bid strategy — [google-geo-bidding-scaling](references/google-geo-bidding-scaling.md) §1–4.
8. Write the launch plan — [google-launch-plan-template](references/google-launch-plan-template.md); worked example [examples/launch-plan-example.md](examples/launch-plan-example.md).
9. Ad copy and assets → hand off to [google-ads-copy](../google-ads-copy/SKILL.md); paste its compliant copy into the plan.
10. Owner approval — pipeline §3.
11. Paused build checklist — pipeline §4.
12. Post-launch control days → [google-ads-audit](../google-ads-audit/SKILL.md); stop rule pipeline §5.

**B. Unit economics only** — [google-unit-economics](references/google-unit-economics.md); show every formula with the numbers substituted.

**C. Which campaign type** — [google-campaign-types](references/google-campaign-types.md) §1–2; PMax / AI Max details → [google-pmax](../google-pmax/SKILL.md).

**D. Bidding: stay manual or move to Smart Bidding** — [google-geo-bidding-scaling](references/google-geo-bidding-scaling.md) §4–5 (incl. the switch to Maximize conversions and the Search experiment).

**F. Landing page check only** — [google-landing-check](references/google-landing-check.md).

**E. Scale a working campaign** — same file §6; each new market or language = new pass through workflow A.

**G. Cold audiences** (custom segments, Observation tests on Search, Demand Gen prospecting, combined segments) — [google-cold-audiences](references/google-cold-audiences.md); only after Search and remarketing work.

## Output format

Render as Markdown (no code blocks around tables).
- **Pipeline status:** `Step | Skill | Artifact | Status ✅/⚠️/❌/⏸️/⏳` → next action.
- **Unit-economics verdict:** formula chain with numbers → scenario table → `Unit economics: 🟢 go | 🟡 go narrower / fix first | 🔴 no-go` → levers or alternatives.
- **Launch plan:** the template, every row `Value | Source (D#, profile, formula, tag) | Status`.
- **Build checklist:** UI steps in build order, each a checkbox with the exact value, ending with "everything stays paused".
- Plans and briefs in the owner's language; ad copy in the market language.

## Rules

- Never invent prices, margins, rates, CPCs, search volumes or IDs; use the owner's numbers, tool exports, or a labelled scenario value with ⚠️.
- Platform facts carry `[GOOGLE:…]` tags (tag → URL in `../google-ads-audit/references/google-source-map.md`, copied from the plugin's docs sheet); own heuristics carry `[RULE]`. Numeric thresholds are practitioner heuristics, not Google benchmarks. Not in the docs sheet → "(not verified in Google docs)".
- One launch = one product × one market [RULE]; several pairs run one after another.
- The account owner approves every activation and every spend change; build everything paused, or keep it an unpublished draft [RULE]. Plan approval is not activation approval.
- No spend while the unit-economics gate, the tracking gate or the landing-page check is 🔴 [RULE].
- Never delete campaigns, ads, keywords, audiences or conversions; pause instead [RULE].
- Auto-apply recommendations stay off; Optimization Score and Ad Strength are not goals [RULE] — Google's own definitions: auto-apply is optional [GOOGLE:HC-10279006]; Optimization Score estimates setup, not performance [GOOGLE:HC-9061546]; Ad Strength is not used for Ad Rank [GOOGLE:HC-9921843].
- One change at a time; budget or bid steps ≤ 20 %; let each change run a full conversion cycle before the next [RULE].
- Defaults moved in 2026: new Search campaigns have AI Max on [GOOGLE:HC-15909989]; Search partners and Display Network are channels with a priority (High by default) set at account, shared-budget or campaign level, rolling out from 15 Oct 2026 [GOOGLE:HC-18385152]. Check both in the account, not from memory [RULE].
- Never store raw CRM exports with campaign files [RULE].
- No health or condition words in campaign, ad group or asset names or URLs [RULE].

## Live data (optional)

The official Google Ads MCP server can read campaigns, settings and metrics via GAQL; it has no campaign, budget or bid mutations [GOOGLE:DEV-MCP]. So the build is always the manual checklist; the MCP only verifies it afterwards. Setup and safety: `google-ads-audit`. Record the date range of every number pulled.

**Neighbour skills:** the Google entry [google-start](../google-start/SKILL.md) (entry, routing, launch pipeline) · [google-tracking-ga4](../google-tracking-ga4/SKILL.md) (tracking gate) · [google-keywords](../google-keywords/SKILL.md) · [google-ads-copy](../google-ads-copy/SKILL.md) · [google-pmax](../google-pmax/SKILL.md) · [google-remarketing](../google-remarketing/SKILL.md) · [google-ads-audit](../google-ads-audit/SKILL.md) (control days, audits) · [meta-campaign-builder](../meta-campaign-builder/SKILL.md) (Meta side)

## Files

- `references/google-launch-pipeline.md` — gates, decision interview, approval gate, paused build checklist, control days and stop rule
- `references/google-unit-economics.md` — net-ROI definition, formula chain, market CPC and volume, forecast, traffic-light verdict, long cycle, levers
- `references/google-campaign-types.md` — type chooser for B2B leads, launch order, brand campaign, precise Search architecture, launch settings, AI Max
- `references/google-geo-bidding-scaling.md` — priority-geo selection, location and language options, budgets, bid strategies, Smart Bidding ladder and thresholds, Search experiment, scaling
- `references/google-landing-check.md` — pre-spend landing-page check: buyer walk-through, checklist, 5–7 fixes, verdict
- `references/google-launch-plan-template.md` — launch plan skeleton
- `references/google-cold-audiences.md` — cold audiences after Search works: custom segments, Observation tests, one segment per ad group, exclusion template, combined segments, Demand Gen prospecting structure and devices
- `examples/launch-plan-example.md` — illustrative filled plan for a fictional advertiser
