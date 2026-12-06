---
name: meta-tracking
description: "Audits Meta pixel and Conversions API tracking on the client's multi-language product sites before and during lead campaigns. Use when the user asks whether a site is ready for Meta ads, whether the pixel fires (directly, via GTM or after cookie consent), which dataset a site sends to, why Meta lead counts differ from the CRM, how to check Events Manager (data source category, blocked parameters, EMQ, deduplication, Test Events), or which CAPI route to use for website, CRM or WhatsApp leads."
argument-hint: "[outside|inside|site <domain>|capi] <site or Events Manager data>"
---

# Meta tracking audit (product sites → CRM)

**Purpose.** Give every product site a tracking status (Verified / Partial / Unknown / Missing / Restricted) with the evidence and one fix per gap, so no ad budget goes to a site whose leads Meta can't see.

**Use for:** per-site pixel check (from outside or with access) · consent gating · Events Manager checks · CAPI route choice (website, CRM, WhatsApp) · multi-language URL problems · Meta vs CRM lead-count gaps.
**Not for:** installing code or changing GTM/Events Manager (the skill writes the fix list; a person applies it), campaign planning (`meta-lead-gen`), account audits (`meta-ads-audit`).

**Client profile.** Per-site facts (tracking status, consent tool, loader, forms, dataset) come from `~/.claude/sattva-ads/profile.md` → `## Sites`; CRM fields from `## CRM`; consent and restricted wording from `## Compliance`. Decisions recorded in the profile (`## Owner decisions`, `## Owner rules`) override the defaults below. Missing → ask the user.

## Inputs to ask for

1. Which site(s); the starting row per site from the profile, or built with the outside check ([TRACKING-AUDIT](references/TRACKING-AUDIT.md) §1–2).
2. For the inside check: Events Manager access or screenshots (datasets, Settings → data source category, Diagnostics, Test Events, EMQ), GTM container export or access.
3. CRM web-lead counts per 7-day window, for the Meta/CRM ratio.
4. Consent tool settings and the client's legal position on consent (not decided by the skill).

Missing → ask; mark checks "not assessable". Never claim a pixel works without a test event.

## Workflow

1. **Start row** per site from the profile — §1.
2. **Outside check**: source, pixel helper before/after consent, form behaviour, language URL pattern — §2.
3. **Inside check**: datasets, data source category, blocked parameters, events and triggers, Test Events, dedup, EMQ, AEM (no action) — §3; framework in [SETUP-TRACKING](../meta-ads-audit/references/SETUP-TRACKING.md) §3–7.
4. **CAPI route** for website leads, CRM stages, instant forms, WhatsApp — §4.
5. **Multi-language WordPress**: prefixes, translated slugs, health words in URLs, one vs several datasets — §5.
6. **Report** in the format below; blockers first.

## Output format

Per-site status table + blockers + numbered fix list + not assessable — template in [TRACKING-AUDIT](references/TRACKING-AUDIT.md) §6. Each row states whether it was checked **from outside** or **with access**, and the date.

## Rules

- Never invent IDs, counts or EMQ values; facts seen from outside are labelled "from outside — verify".
- Meta facts carry `[META:…]` tags; tag → URL only in [SOURCE-MAP](../meta-ads-audit/references/SOURCE-MAP.md). Own heuristics are tagged `[RULE]`.
- Ask for missing access instead of guessing; "no pixel seen" ≠ "no pixel".
- Never change event rules, datasets, GTM or consent settings, and never launch or spend, without the user's explicit confirmation in chat.
- No health or condition words in URLs, event names, parameters or custom conversions.
- Consent and lawful basis are the client's legal decision — record, don't decide.

## Live data (optional)

Official Meta Ads MCP reads datasets and their quality (EMQ, match keys, freshness); it does not send CAPI events. Setup and safety: [meta-ads-audit SKILL](../meta-ads-audit/SKILL.md) → "Live data (optional)".

**Neighbour skills:** [meta-start](../meta-start/SKILL.md) (entry) · [meta-campaign-builder](../meta-campaign-builder/SKILL.md) · [meta-ads-audit](../meta-ads-audit/SKILL.md) · [meta-lead-gen](../meta-lead-gen/SKILL.md) · [meta-audiences-crm](../meta-audiences-crm/SKILL.md) · [meta-creative](../meta-creative/SKILL.md) · [meta-creative-production](../meta-creative-production/SKILL.md)

## Files

- `references/TRACKING-AUDIT.md` — per-site start table, outside and inside checks, CAPI routes, WordPress multi-language issues, report template
