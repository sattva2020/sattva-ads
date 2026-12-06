---
name: meta-audiences-crm
description: "Plans Meta custom audiences, lookalikes and exclusions from a company CRM (leads segmented by product interest, stage and market) for B2B ads, and checks their privacy and policy safety. Use when the user asks to build or refresh customer-list audiences from CRM segments, prepare and hash a contact file, upload or replace a list via API, create lookalikes or value-based lookalikes, exclude existing leads and customers, retarget interested-not-bought leads or lead-form openers, or check GDPR, opt-outs and sensitive-naming rules for audiences."
argument-hint: "[plan|file|lookalike|exclusions|check] <CRM segments, sizes, markets>"
---

# Meta audiences from the CRM

**Purpose.** Turn CRM segments (product interest × stage × market) into a short, safe audience plan: which lists to upload, how to prepare them, which seeds to use for lookalikes, what to exclude where, and what must be confirmed legally before any upload.

**Use for:** segment → audience map · file normalisation and hashing spec · API upload / replace plan · lookalike seeds · exclusions · warm retargeting of open leads · lead-form engagement audiences · GDPR / opt-out / naming check.
**Not for:** website (pixel) audience setup (`meta-tracking`), campaign routes and forms (`meta-lead-gen`), audits (`meta-ads-audit`). It does not upload anything by itself.

**Client profile.** CRM field names, status mapping, match keys, timestamps and upload markers come from `~/.claude/sattva-ads/profile.md` → `## CRM`; consent and restricted wording from `## Compliance`. Decisions recorded in the profile (`## Owner decisions`, `## Owner rules`) override the defaults below. Missing → ask the user.

## Inputs to ask for

1. CRM segment list with counts: product × stage (lead / qualified / customer / disqualified) × market; which CRM status = "qualified".
2. Contact fields available (email, phone with country, name, country, CRM id, consent flag and consent timestamp) and their fill rate.
3. Deal values per customer (only for value-based lookalikes).
4. Markets and ad sets planned (from `meta-lead-gen`), ad account ID, whether Custom Audience Terms are accepted.
5. Lawful basis per market and the opt-out process — the client's legal decision.

Missing → ask; mark the step "not assessable". Never estimate counts or match rates.

## Workflow

1. **Map segments** to named audiences (product + stage + market, no health words); merge small cells; seed by status, not all leads — [CRM-AUDIENCES](references/CRM-AUDIENCES.md) §1.
2. **Consent gate**: lawful basis, controller/processor, opt-out sync recorded before anything is uploaded — §9.
3. **File spec**: normalisation, SHA-256, phone digits with country code, COUNTRY, EXTERN_ID caveats — §2.
4. **Upload plan**: Ads Manager or API (≤ 10k per request, `/usersreplace` for refresh without learning reset), refresh cadence, match score and Outdated status — §3–4.
5. **Lookalikes**: seed choice and size, value-based option, geography from the ad set, Advantage+ lookalike default — §5.
6. **Exclusions and retargeting**: hard exclusions for prospecting; open-lead and form-dropoff retargeting — §6–8.

## Output format

```
Audience plan — <account> · <date>
Consent gate: lawful basis <per market> · opt-out sync <how> · Terms accepted <yes/no/unknown>
Audiences: name | CRM source (product, stage, market) | count (client) | purpose (seed / exclude / retarget) | refresh
File spec: keys, normalisation, hashing, EXTERN_ID
Lookalikes: seed → ratio → ad sets (geography) · value-based yes/no (why)
Exclusions per campaign: …
Risks / not assessable: …
```
Worked example: [audience-plan](examples/audience-plan.md).

## Rules

- Never invent counts, match rates or values; use the CRM's numbers or "not assessable".
- Meta facts carry `[META:…]` tags; tag → URL only in [SOURCE-MAP](../meta-ads-audit/references/SOURCE-MAP.md). Own heuristics are tagged `[RULE]`.
- Ask for missing data; no upload plan without the consent gate answered.
- Never create, upload, replace or delete an audience, and never launch or spend, without the user's explicit confirmation in chat.
- Names and criteria: product, stage, market, period only — never health, condition or financial terms (blocked audiences, status 471).
- Raw PII never leaves the CRM unhashed; EXTERN_ID is the only unhashed key.

## Live data (optional)

Official Meta Ads MCP can create and update custom audiences with hashed data; read-only use by default, writes only after confirmation. Setup: [meta-ads-audit SKILL](../meta-ads-audit/SKILL.md) → "Live data (optional)".

**Neighbour skills:** [meta-start](../meta-start/SKILL.md) (entry) · [meta-campaign-builder](../meta-campaign-builder/SKILL.md) · [meta-ads-audit](../meta-ads-audit/SKILL.md) · [meta-lead-gen](../meta-lead-gen/SKILL.md) · [meta-tracking](../meta-tracking/SKILL.md) · [meta-creative](../meta-creative/SKILL.md) · [meta-creative-production](../meta-creative-production/SKILL.md)

## Files

- `references/CRM-AUDIENCES.md` — segment map, hashing, upload/replace, freshness, lookalikes, exclusions, form engagement, retargeting, GDPR
- `examples/audience-plan.md` — worked audience plan (one product line, several markets)
