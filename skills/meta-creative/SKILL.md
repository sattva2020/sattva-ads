---
name: meta-creative
description: "Drafts and reviews Meta ad copy and creative briefs for B2B equipment and wellness-adjacent products sold to business operators (studios, clinics, clubs, hotels, distributors), including multi-language ads and health-claim compliance. Use when the user asks to write or check ad copy, headlines or a creative brief, check placement sizes, safe zones or text lengths, set up ads in several languages linked to the site's language versions, review health or wellness claims (weight loss, detox, disease, before/after, 18+), or handle a rejected ad. Does not generate images."
argument-hint: "[brief|write|review|specs|rejected] <product, market/language, draft copy or ad>"
---

# Meta creative and copy (B2B equipment)

**Purpose.** Produce compliant, on-spec copy and creative briefs that sell equipment to operators — business outcomes, support, proof — and catch health claims before Meta does. Text and briefs only; approved copy and briefs are rendered into videos and stills by `meta-creative-production` (or made by people).

**Use for:** creative brief per ad set · primary texts and headlines · copy review against health and personal-attribute rules · specs and safe zones · multi-language setup ↔ site language versions · rejected-ad handling.
**Not for:** rendering videos and stills (`meta-creative-production` turns approved copy into creatives), image/video generation, campaign structure and forms (`meta-lead-gen`), performance audits and fatigue calls (`meta-ads-audit`), editing the sites.

## Inputs to ask for

1. Product and landing page (site list and claim risk: client profile → `## Sites`; missing → ask the user), campaign type (leads / retargeting), placements.
2. Market and language(s); which language URLs exist on the site.
3. Buyer type for the ad set (e.g. studio, clinic, gym, hotel, distributor).
4. Facts the client can document: prices or price-from, ROI inputs, installs, countries, support, certifications, testimonials with permission.
5. For review: the exact draft text, visual description and landing URL; for rejections: policy cited.

Missing → ask. Never invent results, numbers, testimonials or certifications.

## Workflow

1. **Brief**: one category (buyer type / situation) per ad set; ~6 diverse ads, 2 primary texts × 4 headlines + description — method in [AUDIENCES-CREATIVE](../meta-ads-audit/references/AUDIENCES-CREATIVE.md) §6; B2B angles — [CREATIVE-SPECS-POLICY](references/CREATIVE-SPECS-POLICY.md) §3.
2. **Write** to spec: hook in the first ~44 characters, headline ≤ 27, sizes 4:5 + 9:16 with safe zone, enhancements off; **every video ends with a CTA end card** (pointer + action text in the ad language) [RULE] — §1. Per-ad checklist — §6.
3. **Languages**: per-language ad or dynamic language optimisation with a per-language URL that exists; human translation for health-adjacent copy — §2.
4. **Review**: block / flag / page / spec / lang items, then a rewrite in business-outcome framing; 18+ decision; before/after rule — §4. Example: [copy-review](examples/copy-review.md).
5. **Rejected ad**: edit or request one review, wait ~48 h, don't delete — §5.

Decisions recorded in the client profile (`## Owner decisions`, `## Owner rules`) override the defaults below.

## Output format

```
Brief or Review — <product> · <language> · <placement> · <date>
[BLOCK]/[FLAG]/[PAGE]/[SPEC]/[LANG] item — quote — rule [tag] — fix
Rewrite: primary texts (char count), headlines (≤ 27), description, CTA, visual brief per ratio
18+: yes/no — why · Landing URL(s) checked: …
Needs from client: …
```

## Rules

- Never invent numbers, results, testimonials or claims; client facts only, else a `{placeholder}`.
- Meta facts carry `[META:…]` tags; tag → URL only in [SOURCE-MAP](../meta-ads-audit/references/SOURCE-MAP.md). Own practice is labelled `[RULE]`.
- Ask for missing facts instead of assuming.
- Never publish, launch, activate or spend; drafts go to the approver named in the profile (`## Business` → Approver; none → ask) for explicit approval.
- Speak to the operator's business, not the end-user's body or health; no cure, disease, weight-loss-timeframe or personal-attribute wording.
- Check the landing page (all language versions used) — the destination is reviewed too.

## Live data (optional)

Official Meta Ads MCP can create creatives and previews (paused/draft) and search the Ad Library; use previews only after the approver signs off on the copy. Setup and safety: [meta-ads-audit SKILL](../meta-ads-audit/SKILL.md) → "Live data (optional)".

**Neighbour skills:** [meta-start](../meta-start/SKILL.md) (entry) · [meta-campaign-builder](../meta-campaign-builder/SKILL.md) · [meta-ads-audit](../meta-ads-audit/SKILL.md) · [meta-lead-gen](../meta-lead-gen/SKILL.md) · [meta-audiences-crm](../meta-audiences-crm/SKILL.md) · [meta-tracking](../meta-tracking/SKILL.md) · [meta-creative-production](../meta-creative-production/SKILL.md)

## Files

- `references/CREATIVE-SPECS-POLICY.md` — specs and safe zones, multi-language, B2B angles, health-copy review, 18+, before/after, rejections, per-ad checklist (§6) incl. the default video end card [RULE]
- `examples/copy-review.md` — worked review and rewrite (RollPro, gyms)
