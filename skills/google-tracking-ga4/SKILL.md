---
name: google-tracking-ga4
description: "Designs and checks Google Ads conversion tracking for high-ticket B2B lead generation with a CRM and a long sales cycle: picks the primary conversion (a CRM-qualified lead, not a raw form submit), specifies the Google tag + Google Tag Manager setup, enhanced conversions, offline conversion import (Data Manager API, GCLID / GBRAID / WBRAID, 90 and 63 day limits), conversion goals, counting, windows and attribution, consent mode for EEA/UK/CH visitors, call tracking, and the GA4 link, key events, audiences and UTM tagging; runs a pre-launch tracking gate and diagnoses conversion counts that look wrong. Use when the user asks which conversion Google Ads should optimise for, how to send CRM-qualified leads or deals back to Google Ads, whether a site is ready for Google Ads, why Google Ads conversions differ from the CRM or GA4, how to set up GTM / enhanced conversions / consent mode, or says 'настрой конверсии', 'офлайн-конверсии', 'GCLID в CRM', 'какую конверсию выбрать', 'проверь трекинг Google', 'конверсии не сходятся', 'связать GA4 и Google Ads'."
argument-hint: "[choose|setup|offline|gate|diagnose|ga4] <site, CRM or account data>"
---

# Google tracking and GA4 (B2B leads → CRM → Google Ads)

**Purpose.** Make Google Ads learn from leads that sales would actually call good, and prove every tracking link works before a dollar is spent. Output: a conversion plan, a setup spec a contractor and the CRM owner can execute, a gate verdict, or a diagnosis with evidence.

**Use for:** choosing the primary conversion · conversion goals, counting, windows, attribution, values · Google tag and GTM setup spec · enhanced conversions · offline import from a CRM · consent mode (EEA/UK/CH) · call tracking decision · GA4 link, key events, audiences, UTM · pre-launch tracking gate · "conversions look wrong" diagnosis.
**Not for:** installing tags, editing GTM, changing conversion actions or writing into the CRM (the skill writes the spec; a person applies it) · bidding and campaign build (`google-campaign-builder`) · remarketing strategy and Customer Match (`google-remarketing`) · Meta pixel / CAPI (`meta-tracking`) · e-commerce purchase tracking, shopping carts, app analytics.

## Inputs to ask for

Read the client profile first (`~/.claude/sattva-ads/profile.md`: `## Business`, `## Owner decisions`, `## Owner rules`, `## Sites`, `## Google`, `## CRM`, `## Compliance`). Client-specific IDs, sites and CRM fields come only from there. Missing field → ask, and mark the dependent check "not assessable".

1. Sales facts: average deal value and margin, lead → qualified → won rates, time from first contact to qualification and to payment, qualified leads and won deals per month.
2. Contact channels and their share of sales: web form, phone, chat/messenger, email, distributor.
3. Per site: CMS and form plugin, form success behaviour (thank-you URL, same-page message, AJAX), language URL pattern, consent tool, GTM container present.
4. Google side: conversion actions with role (primary/secondary), counting, window, source; enhanced conversions status; auto-tagging; GA4 link status. Screenshots or a read-only export.
5. CRM side: who owns it, available fields (see [google-offline-import](references/google-offline-import.md) §3), how statuses change, who qualifies leads and how fast.
6. Target markets (EEA/UK/CH need consent mode) and the monthly ad budget.

## Workflows

**A. Choose the primary conversion** — decision table and long-cycle rule [§1–3](references/google-conversion-choice.md); goals, counting, windows, attribution, values §4–7. Result: a conversion plan table; record the choice as an owner decision.

**B. Setup spec** (contractor + CRM owner)
1. Google tag and GTM per site, triggers, multi-language sites — [google-tag-setup](references/google-tag-setup.md) §1–4.
2. Enhanced conversions — same file §5. Consent mode if EEA/UK/CH — §6. Call tracking only if calls are a material channel (and check "Calls from ads" is not silently primary) — §7. Google tag gateway first, server-side tagging only above the budget line — §8.
3. Offline import path and CRM field/export spec — [google-offline-import](references/google-offline-import.md) §1–6.
4. GA4 link, property settings, key events, base audiences, UTM — [google-ga4](references/google-ga4.md) §1–6.
5. Write the brief and acceptance checklist — [google-tracking-gate](references/google-tracking-gate.md) §4; worked example [examples/tracking-spec.md](examples/tracking-spec.md).

**C. Tracking gate** (before any launch) — run [google-tracking-gate](references/google-tracking-gate.md) §1–2 per site and for the account; verdict 🟢 / 🟡 / 🔴. 🔴 = no spend.

**D. Diagnose "conversions look wrong"** — symptom table [google-tracking-gate](references/google-tracking-gate.md) §3; check change history and dates first; never "fix" by switching the primary conversion mid-flight without the owner's yes.

**E. GA4 only** (link, key events, audiences, UTM, reports) — [google-ga4](references/google-ga4.md).

## Output format

Render as Markdown (no code blocks around tables).
- **Conversion plan:** `Action | Role (primary/secondary) | Source (tag/import/GA4/calls) | Counting | Window | Value | Why` + "Not primary, and why" list.
- **Gate report:** `Check | Site/account | Status ✅/⚠️/❌/⏸️ | Evidence (what, where, date) | Fix` → verdict line `Tracking gate: 🟢 pass | 🟡 warn | 🔴 fail` → blockers → numbered fix list (one action each, with tag) → not assessable.
- **Diagnosis:** symptom → evidence → most likely cause → one check or fix → re-check date.
- **Setup spec:** brief in the owner's language, IDs left as placeholders to be filled from the profile.

## Rules

- Never invent IDs, counts, match rates or statuses. Facts seen from outside a site are labelled "from outside — verify"; "no tag seen" ≠ "no tag".
- The CRM is the source of truth for leads and deals; Google Ads conversions are a training signal, GA4 a behaviour view [RULE].
- Platform facts carry `[GOOGLE:…]` tags (tag → URL in `../google-ads-audit/references/google-source-map.md`, copied from the plugin's docs sheet); own heuristics carry `[RULE]`. Numeric thresholds are practitioner heuristics, not Google benchmarks. Not in the docs sheet → "(not verified in Google docs)".
- The account owner approves every activation and every spend change; build everything paused [RULE]. Changing which action is primary is a significant goal change that restarts learning [GOOGLE:HC-13020501] — owner's yes required.
- Never delete conversion actions, audiences or tags; demote to secondary or pause instead [RULE].
- New offline-conversion and enhanced-conversions-for-leads integrations: specify the **Data Manager API**, not the Google Ads API (closed to new integrations since 2026-06-15) [GOOGLE:DEV-ADS-OFFLINE] [GOOGLE:HC-16884284].
- Never store raw CRM exports with campaign files; only hashed identifiers leave the CRM for upload [RULE] [GOOGLE:HC-16782203].
- Never write into the CRM or its code: hand the field/export spec to the CRM owner [RULE].
- Consent and lawful basis are the client's legal decision — record it, don't decide it [RULE].
- No health or condition words in conversion names, event names, URLs used as triggers, or audience names [RULE].
- Plans and briefs in the owner's language; IDs, event names and parameters in Latin script [RULE].

## Live data (optional)

The official Google Ads MCP server can read conversion actions and conversion columns via GAQL, read-only [GOOGLE:DEV-MCP]; setup and safety in `google-ads-audit`. It does not upload offline conversions or change goals; uploads go through Data Manager. Record the date range of every number pulled.

**Neighbour skills:** the Google entry [google-start](../google-start/SKILL.md) (entry, routing, launch pipeline) · [google-ads-audit](../google-ads-audit/SKILL.md) · [google-campaign-builder](../google-campaign-builder/SKILL.md) (uses the gate) · [google-pmax](../google-pmax/SKILL.md) · [google-remarketing](../google-remarketing/SKILL.md) · [google-keywords](../google-keywords/SKILL.md) · [google-ads-copy](../google-ads-copy/SKILL.md) · [meta-tracking](../meta-tracking/SKILL.md) (Meta side of the same sites)

## Files

- `references/google-conversion-choice.md` — value / delay / volume test, long-cycle rule, CRM stage → conversion action map, primary vs secondary, goals, counting, windows, attribution, values, low-volume ladder
- `references/google-tag-setup.md` — Google tag, GTM container, triggers, multi-language sites, old tags, enhanced conversions, consent mode, call tracking, server-side tagging
- `references/google-offline-import.md` — click IDs, capture, CRM field spec, export spec, upload routes and cadence, limits, data handling
- `references/google-ga4.md` — link, property settings, key events, import into Ads, audiences, UTM, reports
- `references/google-tracking-gate.md` — gate checks, verdict, diagnosis table, brief and acceptance checklist template
- `examples/tracking-spec.md` — illustrative conversion plan, CRM export spec and gate report for a fictional advertiser
