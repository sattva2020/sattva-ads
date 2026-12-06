---
name: google-remarketing
description: "Plans and checks Google Ads remarketing for high-ticket B2B lead generation with a long sales cycle: first a gate for Google's Health sensitive interest category (remarketing, Customer Match, Lookalike and audience expansion are not allowed for ads about health conditions, procedures or devices), EEA/UK/CH consent (incl. Customer Match uploads) and Customer Match eligibility; then the audience architecture (Google tag, GA4, YouTube and CRM Customer Match lists, durations, list-size minimums, a source label on clicks that keeps cheap Display/PMax clicks out of Search lists), a warm → hot strategy map by stage and product, Search remarketing (RLSA observation vs targeting, separate campaigns for costly and competitor terms), visual remarketing (Display, Demand Gen on Discover and Gmail with optimized targeting off and own lists only, creative rules, frequency levers because Demand Gen has no frequency cap), YouTube remarketing (one Demand Gen campaign each for In-Stream, In-Feed, Shorts; warm-viewer script; Unlisted upload), evaluation with view-through conversions and cost per customer, launch order and troubleshooting. Use when the user asks to set up or review remarketing or retargeting in Google Ads, build audience lists, upload a CRM list, run RLSA, banner, Gmail or YouTube remarketing, asks whether remarketing is allowed for a wellness or health-adjacent product, or says 'ремаркетинг Google', 'настрой аудитории', 'список клиентов в Google Ads', 'Customer Match', 'поисковый ремаркетинг', 'баннерный ремаркетинг', 'ремаркетинг в YouTube', 'Demand Gen на тёплую аудиторию', 'почему нет показов ремаркетинга', 'можно ли ремаркетинг для здоровья'."
argument-hint: "[gate|audiences|map|search|visual|youtube|review|troubleshoot] <product, market, site, account or list data>"
---

# Google remarketing (high-ticket B2B, warm → hot)

**Purpose.** Keep a long-cycle B2B buyer who already met the brand moving toward a qualified lead — without breaking Google's personalized-advertising rules or feeding campaigns with cheap, diluted lists. Output: a gate verdict, an audience set, a strategy map, a campaign build checklist, or a review / diagnosis with evidence.

**Use for:** Health-category and consent gate · Customer Match eligibility · audience sources, rules, durations, sizes · network label on clicks · strategy map by stage and product · RLSA · Display and Demand Gen (Discover, Gmail) remarketing · YouTube In-Stream / In-Feed / Shorts remarketing · evaluation · launch order · "no impressions" and other symptoms.
**Not for:** creating lists, uploading CRM files or changing campaigns (the skill writes the plan; a person applies it) · tag, GA4 link, consent mode and CRM field setup (`google-tracking-ga4`) · writing ads, banners and video scripts (`google-ads-copy`) · cold prospecting, custom segments, Lookalike, PMax (`google-campaign-builder`, `google-pmax`) · Meta custom audiences (`meta-audiences-crm`).

## Inputs to ask for

Read the client profile first (`~/.claude/sattva-ads/profile.md`: `## Business`, `## Owner decisions`, `## Owner rules`, `## Sites`, `## Google`, `## CRM`, `## Compliance`). Client-specific IDs, sites, markets and CRM fields come only from there; owner decisions and rules (D<n>, R<n>) override the defaults here. Missing field → ask, and mark the dependent check "not assessable".

1. Product × market × site for this launch; the site's "Health/claim risk"; links to the ads and landing pages that would use lists.
2. Sales cycle: time from first visit to lead, to qualification, to payment; cost per qualified lead target; average deal value.
3. Traffic: monthly users per site and market, by source (GA4, last 90 days); Search, Display, PMax, Demand Gen, video, Meta campaigns running.
4. Existing lists with sizes per network (Audience manager screenshot or read-only export); final URL suffixes at every level.
5. CRM: counts of customers, open qualified deals, lost deals, partners per market; consent field; who exports.
6. Account: history length and lifetime spend (Customer Match targeting); budgets; video assets and a YouTube channel.

## Workflows

**A. Gate — always first.** Health check H1–H6, consent, Customer Match eligibility, narrow-targeting limits: [google-remarketing-gate](references/google-remarketing-gate.md) §1–6. 🔴 = no curated audiences for those ads; 🟡 = owner decides and records D<n>; stop there until resolved.

**B. Audience architecture.** Sources [google-audiences](references/google-audiences.md) §1 → source label on clicks §2 → sizes and durations §3 → base set and per-source lists §4. Result: audience table with rule, duration, expected size, role.

**C. Strategy map.** Stages warm → hot by product, one message per stage, exclusions between stages: [google-audiences](references/google-audiences.md) §5.

**D. Search remarketing.** Strategy menu S1–S7, settings, landing options, waves: [google-search-remarketing](references/google-search-remarketing.md) §1–4. Keywords → `google-keywords`; bids and budgets → `google-campaign-builder`.

**E. Visual remarketing.** Type and order, settings checklist, creative rules, frequency levers, placements, Gmail test: [google-visual-remarketing](references/google-visual-remarketing.md) §1–6.

**F. YouTube remarketing.** One campaign per placement, order, warm script, production and Unlisted upload: [google-youtube-remarketing](references/google-youtube-remarketing.md) §1–4.

**G. Launch, review, troubleshoot.** Launch order [google-remarketing-control](references/google-remarketing-control.md) §1 → evaluation §2 → life cycle §3 → symptoms §4.

Worked example: [examples/remarketing-plan.md](examples/remarketing-plan.md).

## Output format

Render as Markdown (no code blocks around tables). Plans in the owner's language; ads, list names and parameters as specified.
- **Gate report:** `Check | Product × market × site | Status ✅/⚠️/❌/⏸️ | Evidence (what, where, date) | Consequence` → verdict `Remarketing gate: 🟢 | 🟡 | 🔴` → what may be used → owner sign-off.
- **Audience plan:** `Audience | Source | Rule | Duration | Expected size (source, date) | Role (targeting / observation / exclusion)` + "Not created, and why".
- **Strategy map:** `Stage | Lists | Channel | Message | CTA | Landing | Excludes`.
- **Launch plan:** `Wave | Campaign | Lists | Budget/day | Start | Review date` — all paused until the owner approves.
- **Review / diagnosis:** period → click and view-through conversions → CRM qualified leads, customers, cost per customer → verdict → one action each, with tag → next review date.

## Rules

- No audience plan before the gate. Health-category ads get no remarketing, Customer Match, Lookalike or audience expansion; predefined Google audiences only [GOOGLE:POL-16701855] [GOOGLE:POL-143465]. The category is broad (any physical or mental condition, intimate health, invasive or cosmetic procedures, disability) and a flag may sit on the whole domain [GOOGLE:POL-16701855] [GOOGLE:HC-7476585]. Unclear = restricted until the owner decides [RULE].
- Never invent list sizes, match rates or conversions; sizes come from Audience manager or GA4 with source and date [RULE].
- Platform facts carry `[GOOGLE:…]` tags (tag → URL in `../google-ads-audit/references/google-source-map.md`); own heuristics carry `[RULE]`. Numeric thresholds are practitioner heuristics, not Google benchmarks; amounts in USD. Not in the docs sheet → "(not verified in Google docs)" or "check in the account".
- Precedence: Google docs for mechanics; `[RULE]` for method. Where this skill departs from a Google default, Google's definition is stated next to it: lists serve from 100 active users [GOOGLE:HC-7476585] but a targeted list should hold ≥1,000 [RULE]; Google recommends Observation on Search and Targeting on Display [GOOGLE:HC-7365594]; optimized targeting is on by default and looks beyond your segments [GOOGLE:HC-10537509] [GOOGLE:HC-10538014], so it is switched off in every ad group here [RULE].
- Never use Performance Max for remarketing: audience signals are suggestions [GOOGLE:HC-14587068].
- Keep cheap-source visitors (Display, PMax, Demand Gen, social) out of Search-visitor lists [RULE].
- Demand Gen: no frequency cap, no Observation mode (except demographics), no `{network}` label [GOOGLE:HC-6034106] [GOOGLE:HC-17051545] [GOOGLE:HC-6305348]; plan other levers and a static source label per campaign [RULE].
- Google may attach your unapplied Customer Match lists to Smart Bidding and optimized targeting by itself [GOOGLE:HC-6379332]: upload no CRM list until the gate is green [RULE].
- Judge on CRM cost per qualified lead and per customer plus view-through conversions, after about a month; never on CTR [RULE].
- The account owner approves every activation and every spend change; build everything paused; never delete campaigns, ads, audiences or conversions — pause them [RULE].
- Never store raw CRM exports with campaign files; only match fields leave the CRM; consent and lawful basis are the client's legal decision [RULE].
- No health or condition words in list, campaign, conversion or parameter names, and no lists from condition pages [RULE].
- One launch = one product × one market; plans and briefs in the owner's language, ad copy in the market language [RULE].

## Live data (optional)

The official Google Ads MCP server can read campaigns, audiences and conversion columns via GAQL, read-only [GOOGLE:DEV-MCP]; setup and safety in `google-ads-audit`. It does not create lists or upload Customer Match files. Record the date range of every number pulled.

**Neighbour skills:** the Google entry [google-start](../google-start/SKILL.md) (entry, routing, launch pipeline) · [google-tracking-ga4](../google-tracking-ga4/SKILL.md) (Google tag, GA4 link and audiences, consent mode, CRM fields — the data plumbing for lists) · [google-ads-copy](../google-ads-copy/SKILL.md) (RSAs, banners, video scripts, policy check) · [google-campaign-builder](../google-campaign-builder/SKILL.md) (launch pipeline, bids, budgets, cold campaigns) · [google-keywords](../google-keywords/SKILL.md) (RLSA keywords, negatives) · [google-pmax](../google-pmax/SKILL.md) (cold prospecting, signals) · [google-ads-audit](../google-ads-audit/SKILL.md) (account audit, source map) · [meta-audiences-crm](../meta-audiences-crm/SKILL.md) (Meta side of CRM lists)

## Files

- `references/google-remarketing-gate.md` — Health sensitive category check H1–H6 and verdict, EEA/UK/CH consent and Customer Match upload consent, Customer Match eligibility and limits, narrow-targeting and finance restrictions, gate output
- `references/google-audiences.md` — data sources, source label on clicks, sizes and durations, base audience set, strategy map by stage and product, maintenance
- `references/google-search-remarketing.md` — RLSA mechanics, strategies S1–S7, campaign settings, landing options, waves
- `references/google-visual-remarketing.md` — Display → Demand Gen, channel order, settings checklist, creative rules, frequency levers, placements, Gmail test
- `references/google-youtube-remarketing.md` — Demand Gen video, one campaign per placement, warm-viewer script, production, Unlisted upload
- `references/google-remarketing-control.md` — launch order, evaluation, audience life cycle, troubleshooting
- `examples/remarketing-plan.md` — illustrative gate, audience set, strategy map, launch plan and one-month review for a fictional advertiser
