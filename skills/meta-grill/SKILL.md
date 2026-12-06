---
name: meta-grill
description: "Interviews the advertiser round by round before a Meta ad launch — goal, product pages, market and language, buyer and offer, lead route and lead handling, CRM qualification and target cost, budget, creatives, CRM audiences, tracking, compliance, success and stop criteria — until every area holds a decision. Facts (client profile, product pages, ad account) are looked up, never asked. Writes no file: returns a confirmed numbered list of launch decisions D1… to meta-start or the user, plus proposed lines for the profile's Owner decisions when a choice should outlive this launch. Use for 'grill me on this campaign', 'what do you need to know before launching', 'interview me', or as step 1 of meta-start."
argument-hint: "[product, market or idea — empty: the topic of the current conversation]"
---

# Meta grill — every launch decision, round by round

Keep asking until you and the advertiser see the same launch. The interview ends when each area below has a decision or an explicit "n/a (user)" — not when things merely "seem clear". **Looking up facts is your job; making decisions is theirs.** A decision nobody asked about turns into a guess in `plan.md` and into wasted spend.

**Client profile.** Read `~/.claude/sattva-ads/profile.md` if it exists (template: `profiles/example.md` in the plugin): business and approver (`## Business`), sites with language URLs, tracking status and claim risk (`## Sites`), Meta assets (`## Meta`), CRM fields and stage mapping (`## CRM`), restricted wording (`## Compliance`). Missing profile or field → it becomes a question only if the advertiser is the one who knows it.
**Defaults.** The plugin defaults DF-1…DF-16 are listed in [DECISION-RULES](../meta-campaign-builder/references/DECISION-RULES.md) §0. Decisions recorded in the client profile (`## Owner decisions`, `## Owner rules`) override these defaults.

**Status markers** in chat: ✅ decided · ⚠️ assumption / partial · ❌ conflict · ⏸️ BLOCKED · ⏳ pending; risk 🔴 high · 🟡 medium · 🟢 low.

**Next step (mandatory).** Finish with a `Next:` line that names the step in a few words, followed by the exact command alone in a fenced code block **without a language tag** (never ```bash — a `/sattva-ads:*` command is not a shell command). If nothing runs now → `Next: nothing now — waiting for <event>` with the later command in the block. Never finish on a caveat or an open question.

## Input

`$ARGUMENTS` = product, market or idea. Empty → interview on the current conversation's topic and state in one line what you took. Nothing usable → ask for product and market in one line and stop.

## 1. Collect the facts first (never ask for them)

Before the first round, look up and cite:
- the site's block in the profile `## Sites` — language URLs, lead capture, tracking status (with date), claim risk;
- the product page(s) and their language versions — fetch them with the session's web tools and date the fetch;
- earlier work folders for the same product (`<work folder>/*-<product>-*`, work folder from the profile, default `./ads/`);
- the ad account, read-only, when the official Meta Ads MCP is connected (`ads_get_ad_entities`, custom audiences): active campaigns and overlapping audiences. Ask about current ads only when the MCP is not connected.

Facts used in a recommendation carry their source. A fact you cannot reach (Events Manager, CRM counts, ad account) is never guessed: it becomes a question only when the advertiser is the one who knows it, otherwise ⏸️ with who can check it.

**Defaults stated, not asked** (unless the profile overrides them — then state the profile's version): one launch = 1 product × 1 market, further pairs as separate launches (DF-1); one approver signs off plan and activation — the approver from the profile, ask once if none (DF-2); `brief.md` / `plan.md` in the profile's brief/plan language, ad copy in the market language (DF-3); CRM data as a CSV export by product × status × country (DF-4); every video ends on a CTA end card (DF-8); no invented creatives — inventory plus briefs for what is missing (DF-9); day-7 stop rule: spend ≥ 3 × target CPQL with 0 qualified → propose a pause (DF-14). Full list and rules: [DECISION-RULES](../meta-campaign-builder/references/DECISION-RULES.md).

## 2. Decision areas (each closes with a D# or "n/a (user)")

| # | Area | To decide |
|---|---|---|
| 0 | Goal & current state | The goal in the advertiser's own words (kept fixed); which ads run now and how they perform (by CRM, not Ads Manager) — from the MCP account read when connected |
| 1 | Product & pages | Which product; which page URL per language receives the traffic |
| 2 | Market | One market (a country, or countries sharing a language) and its language for this launch; other markets → later launches. No page in that language → website route blocked (DR-2.6) |
| 3 | Buyer & offer | Type of business or customer, who decides; the offer (quote / demo / showroom / distributor terms / …); price shown or not |
| 4 | Lead route & handling | Site form / instant form / WhatsApp; who handles the leads, in which language, how fast; privacy URL per language |
| 5 | Qualification | Which CRM statuses count as qualified (profile `## CRM` → Stage mapping, if present); deal value; leads per month today. Target CPQL: written into `brief.md` by the approver (the profile default may be proposed) |
| 6 | Budget | Daily budget (currency), test length, total cap — written into `brief.md` by the approver; the interview records "in brief.md" or ⏸️ and never proposes an amount (DF-16) |
| 7 | Creatives | Folder path; who produces missing assets (briefed, including the video end card) and by when |
| 8 | Audiences | Path to the CRM CSV export; whether it has a marketing-consent field (EU: no field → no EU contacts uploaded, DR-5.8); exclusion of the product's open leads and customers (default yes, DF-6); warm retargeting yes/no |
| 9 | Tracking | Pixel/dataset for the site, CAPI, CRM stage feedback; who can open Events Manager / the tag manager |
| 10 | Compliance | Claims to avoid (from the page review and profile `## Compliance`), 18+, special ad category (financing in the offer?) |
| 11 | Done | Success criteria (e.g. qualified leads at or below target CPQL); anything beyond the default day-3/5/7 reviews and the day-7 stop rule |

## 3. Ask in rounds of up to ~8 questions

The frontier = decisions whose prerequisites are already closed (the route, for instance, needs the tracking facts and the market). Number every question and add a recommendation with a one-line reason that cites the rule or the fact. Plain Markdown, never a code block, one blank line between questions:

> **Q1 · <decision>** — <question; options a) / b) when there are several>
> ➡️ Recommended: **<answer>** — <why, with tag or source>

Recommendations follow the rules: route by tracking status [DECISION-RULES](../meta-campaign-builder/references/DECISION-RULES.md) §2 (website only when Verified); goal §3 (Conversion leads only at ≥ 200 leads/month [META:DEV-conversion-leads-integration]); formats §4; audiences §5 (lookalike only with ≥ 100 matched seed per country [META:DEV-lookalike]); structure and budget §6 (budget amounts always come from `brief.md`); languages §7. Lead details: [LEAD-GEN](../meta-lead-gen/references/LEAD-GEN.md); claims: [CREATIVE-SPECS-POLICY](../meta-creative/references/CREATIVE-SPECS-POLICY.md) §4.

Use AskUserQuestion only for a round of ≤ 4 questions with discrete options (recommended first). Never ask an answered decision again. **Never widen the scope:** a recommendation never adds a product, market, channel, audience, budget or campaign the advertiser did not name, and never drops one they did; anything bigger goes under `Out of scope — later?`. Before sending, re-read each ➡️ against the advertiser's words. An answer that contradicts a closed decision → re-ask that decision first.

## 4. Rebuild after every answer

Answers open and close decisions: recompute the frontier and ask the next round. Edge-case pass (required unless already covered): leads arriving outside working hours or in a language nobody on the team speaks; a form or page that breaks; budget overspend; a rejected ad; leads not reaching the CRM; the site failing the tracking check; opt-outs.

## 5. Stop only when the frontier is empty

**Coverage table (required):** areas 0–11 → their D# or `n/a (user)`. Never left out: who handles leads and how fast; budget and target CPQL present in `brief.md` (or ⏸️); the stop condition; review dates. Any gap → one more round.

Then the normalised result as a Markdown table (not a code block), rows in area order, short cells, key value in **bold**:

| # | Decision | Answer |
|---|---|---|
| D1 | <decision> | <answer> |

Under it: `Open:` bullets for anything deferred, and `Facts used:` with their sources. Ask for **explicit confirmation** of the list; an "OK" to individual rounds does not count. Never act on unconfirmed decisions.

**Lasting decisions → profile proposal.** When a confirmed answer changes how *every* launch for this client should run (a new approver, a different plan language, a rule about consent, creatives or stop criteria), list it under `Proposed for the profile:` as ready-to-paste lines in the profile's format — `- D<n> | <decision> | <YYYY-MM-DD>` for `## Owner decisions`, `- R<n> | <rule> | <YYYY-MM-DD>` for `## Owner rules`, numbering after the profile's last entry. The user saves them; this skill never writes the profile.

## Output contract

Returns to the caller: the confirmed D# list + Open + facts used (with sources) + any `Proposed for the profile:` lines + the rounds and questions asked. **Writes nothing to disk** — the caller saves it (`meta-start` puts the D# list into `plan.md`).

**Run on its own:** say in one line that the list is not saved until the launch runs, then finish with:

Next: launch with these decisions
```
/sattva-ads:meta-start launch <product> <market> — D1…Dn above
```

## Rules

- Never ask for a fact you can look up; never invent a number, ID, URL or claim.
- Never widen the scope; the smallest option that satisfies the advertiser's words is the recommendation.
- Never create, change, launch or spend anything, and never write the profile — this skill only asks and proposes.

**Neighbour skills:** [meta-start](../meta-start/SKILL.md) (entry) · [meta-campaign-builder](../meta-campaign-builder/SKILL.md) · [meta-ads-audit](../meta-ads-audit/SKILL.md) · [meta-lead-gen](../meta-lead-gen/SKILL.md) · [meta-audiences-crm](../meta-audiences-crm/SKILL.md) · [meta-tracking](../meta-tracking/SKILL.md) · [meta-creative](../meta-creative/SKILL.md) · [meta-creative-production](../meta-creative-production/SKILL.md)
