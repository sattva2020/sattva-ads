---
name: meta-lead-gen
description: "Plans and reviews Meta (Facebook/Instagram/WhatsApp) lead generation for high-ticket B2B products whose leads go into a CRM. Use when the user asks to plan or fix lead campaigns for a product site, choose website form vs instant form vs click-to-WhatsApp, design instant-form questions, set up Conversion leads / Conversions API for CRM, pick a lead performance goal, get leads into the CRM, structure campaigns per product and market, or judge cost per qualified lead from CRM statuses."
argument-hint: "[plan|form|crm-loop|judge] <product/site, market, CRM data>"
---

# Meta lead generation (B2B product → CRM)

**Purpose.** Turn a product + market into a lead plan the approver can sign off: route (website / instant form / WhatsApp), form, goal, CRM feedback loop, structure, and how results are judged from the CRM. Products are the high-ticket items on the client's sites, sold to businesses (studios, clinics, clubs, distributors). The CRM is the destination for leads, not the thing being advertised.

**Use for:** new lead campaign plan · instant-form design · Conversion leads / CAPI for CRM readiness · WhatsApp lead route · campaign structure per product × market · judging lead quality.
**Not for:** account audits and kill/scale calls (`meta-ads-audit`), audience lists (`meta-audiences-crm`), pixel/CAPI on the sites (`meta-tracking`), ad copy and specs (`meta-creative`).

**Client profile.** Sites, products, markets, CRM facts and approver come from `~/.claude/sattva-ads/profile.md` (`## Business`, `## Sites`, `## CRM`, `## Compliance`). Decisions recorded in the profile (`## Owner decisions`, `## Owner rules`) override the defaults below. Missing profile data → ask the user.

## Inputs to ask for

1. Product and site (profile `## Sites`), markets and languages, buyer types.
2. CRM facts (profile `## CRM`): lead statuses and which count as "qualified"; leads/month by product and source; typical days lead → qualified → deal; whether the Meta Lead ID is stored; how leads arrive today.
3. Target cost per qualified lead (profile `## Business` → Default CPQL target) or the numbers to derive it (close rate × deal margin). The budget the client accepts.
4. Tracking state of the landing site (from `meta-tracking`) and WhatsApp Business setup.

Missing → ask; mark the dependent step "not assessable". Never fill in a number yourself.

## Workflow

1. **Route** — website form vs instant form vs click-to-WhatsApp — [LEAD-GEN](references/LEAD-GEN.md) §1.
2. **Form** (if instant): type (default Higher intent), one form per language, 3–5 business qualifying questions, no health questions, privacy link, `tracking_parameters` — §2.
3. **WhatsApp** (if chat): template, `ctwa_clid` capture, CAPI for Business Messaging — §3.
4. **Goal**: maximise leads vs qualified leads vs value; check the fit guidelines (≥ 200 leads/month, target stage within 28 days, 1–40% rate); flag the website-leads conflict — §4–5.
5. **CRM loop**: lead retrieval route, fields to store, stage events — §5–6.
6. **Structure**: campaign per product, ad set per language market, exclusions, budget formula — §7; audiences via [meta-audiences-crm](../meta-audiences-crm/SKILL.md).
7. **Judging plan**: CRM as truth, 7-day windows, CPQL per ad set — §8. Launch checklist: [CHECKLISTS](../meta-ads-audit/references/CHECKLISTS.md) §1.

## Output format

```
Lead plan — <product> · <markets> · <date>
Route: website | instant form (type) | WhatsApp — why (1–2 lines)
Form: language(s), questions (with conditional logic), privacy URL, tracking_parameters
Goal: <goal> — eligible? (evidence: leads/month, stage, rate) — fallback
CRM loop: retrieval route · fields stored · stage events sent (or "not yet")
Structure: campaign → ad sets (market/language) → exclusions → budget (client figure or formula)
Judge: metrics, windows, CPQL target (client's) or "not assessable"
Open questions for the approver: …
```
Worked example: [plan-example](examples/plan-example.md).

## Rules

- Never invent numbers (CPL, budgets, rates). Client data or "not assessable".
- Every Meta fact carries its `[META:…]` tag; tag → URL only in [SOURCE-MAP](../meta-ads-audit/references/SOURCE-MAP.md). Own heuristics are tagged `[RULE]`; analogs `[ANALOG:…]` as in `meta-ads-audit`.
- Ask for missing data instead of assuming.
- Never launch, activate, change budgets or spend without the user's explicit confirmation in chat. Plans are drafts.
- No health questions in forms; no health words in form names, `tracking_parameters` or CRM segment names sent to Meta.
- Where Meta pages disagree (website leads in Conversion leads; privacy link), state both and say which the skill applies.

## Live data (optional)

Official Meta Ads MCP can read results and draft paused objects; it has no lead-form, lead-retrieval or CAPI tools. Setup and safety: [meta-ads-audit SKILL](../meta-ads-audit/SKILL.md) → "Live data (optional)".

**Neighbour skills:** [meta-start](../meta-start/SKILL.md) (entry) · [meta-campaign-builder](../meta-campaign-builder/SKILL.md) · [meta-ads-audit](../meta-ads-audit/SKILL.md) · [meta-audiences-crm](../meta-audiences-crm/SKILL.md) · [meta-tracking](../meta-tracking/SKILL.md) · [meta-creative](../meta-creative/SKILL.md) · [meta-creative-production](../meta-creative-production/SKILL.md)

## Files

- `references/LEAD-GEN.md` — routes, instant forms, WhatsApp, goals, CAPI for CRM, lead retrieval, structure, judging
- `examples/plan-example.md` — worked lead plan (fictional massage-roller shop, two markets)
