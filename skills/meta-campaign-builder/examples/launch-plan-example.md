# Launch plan — worked example (Northwind RollPro, Poland)

A fictional launch for the example profile (`profiles/example.md`): **Northwind Massage Rollers**, site `northwind-rollers.example`, product **RollPro** (commercial massage roller sold to studios, B2B, price on request). Shown in English for readability; a real `plan.md` uses the profile's brief/plan language (DF-3) and Polish ad copy. All IDs are `000…` placeholders; every number the client owns is a `{placeholder}` that the approver fills — the skill never supplies it. Rules: [DECISION-RULES](../references/DECISION-RULES.md). Template: [LAUNCH-PLAN-TEMPLATE](../references/LAUNCH-PLAN-TEMPLATE.md). Lead-route detail: [meta-lead-gen plan-example](../../meta-lead-gen/examples/plan-example.md).

**Request:** "/sattva-ads:meta-start launch RollPro in Poland."
Work folder (profile `## Business` → Work folder): `<work folder>/2026-12-05-rollpro-pl/` → `brief.md`, `creatives.md`, `creatives.json`, `plan.md`.

```markdown
# Launch plan — RollPro massage roller · Poland (pl) · 2026-12-05

Status: draft
Decisions: D1…D12 (meta-grill, 2026-12-05) · Account read: MCP 2026-12-05, no active RollPro campaigns · Brief: brief.md · Creatives: creatives.md
Audiences: meta-audiences-crm plan 2026-12-05 · Tracking: northwind-rollers.example Unknown (profile `## Sites`, checked from outside 2026-12-05)

## Pipeline
| Step | Artifact | Status |
|---|---|---|
| 1 Grill | D1…D12 | ✅ |
| 2 Brief | brief.md (`/de/`, `/pl/` pages opened) | ✅ |
| 3 Tracking gate | site Unknown → instant form (DR-2.2); `/pl/` page exists (DR-2.6 ✅) | ✅ route chosen · website ⏸️ until Verified |
| 4 Creatives | creatives.md: 3 assets, no 9:16 video | ⚠️ gaps |
| 5 Audiences | CRM CSV: PL seed {n} → broad only if < 100; consent field {yes/no} | ⏸️ CSV |
| 6 Plan | plan.md | 🔄 |
| 7 Copy + compliance | Polish copy | ⏳ |
| 8 Approval (approver from the profile) | "approve plan" | ⏳ |
| 9 Build | — | ⏳ |
| 10 Checks | launch-log.md | ⏳ |

## Campaign — Lead – RollPro – PL
| Field | Value | Source | MCP tool · parameter | Status |
|---|---|---|---|---|
| Ad account | act_000000000000000 | profile `## Meta` | `ads_get_ad_accounts` | ⏸️ confirm id |
| Name | Lead – RollPro – PL | DR-6.5 | `ads_create_campaign` · name | ✅ |
| Objective | Leads | D3 (quote offer), DR-1.1 [META:HC-1438417719786914] | · objective | ✅ |
| Special ad category | none | DR-1.5 | · special_ad_categories | ✅ |
| Budget type | ad set budget, sharing off | DR-6.3 | — | ✅ |
| Status | PAUSED | DR-6.6 [META:DEV-ads-mcp-tools-ad-creation] | · status | ✅ |

## Ad set — Broad PL – {launch date} – massage & beauty studios
| Field | Value | Source | MCP tool · parameter | Status |
|---|---|---|---|---|
| Conversion location | Instant form (Higher intent, mobile FB/IG feed) | D4, tracking Unknown, DR-2.2 [META:HC-252352181957512] | `ads_create_ad_set` · destination_type | ✅ |
| Performance goal | Maximise number of leads | DR-3.1; qualified-leads goal ⏸️: leads/month {client} vs ≥ 200 [META:DEV-conversion-leads-integration] | · optimization_goal | ✅ |
| Page | 000000000000000 | profile `## Meta`, `ads_get_user_pages` | · promoted_object.page_id | ⏸️ confirm id |
| Daily budget | {from brief.md, EUR} | brief.md, DR-6.3, DF-16 | · daily_budget | ⏸️ approver's figure |
| Schedule | start {date}, 7-day review windows | D6, DR-6.9 | · start_time | ⏸️ |
| Locations | Poland | D2 | · targeting.geo_locations | ✅ |
| Age | 18+ (the page mentions body contouring) | DR-5.6 [META:TC-health-2026-07] | · targeting.age_min | ⚠️ confirm |
| Languages | empty (Polish is the majority language) | DR-7.1 [META:HC-1024084489118213] | · targeting.locales | ✅ |
| Audience | broad + Advantage+ audience | DR-5.1 | · targeting | ✅ |
| Exclusions | crm_leads_rollpro_open, crm_customers_rollpro (from the CRM CSV), form submitters 90 d; Poland is in the EU → only contacts with recorded marketing consent | DR-5.4, DR-5.8 [META:HC-938372127764391] | · excluded_custom_audiences | ⏸️ CSV; ⚠️ no consent field → EU contacts not uploaded |
| Placements | Advantage+; Feed assets only until a 9:16 exists | creatives.md | · targeting | ⚠️ |
| Status | PAUSED | DR-6.6 | · status | ✅ |

Lookalike ad set: only if the matched PL seed of qualified leads / customers is ≥ 100 (DR-5.2) — seed {n} = ⏸️; under 100 → none.

## Form — built in Ads Manager (the MCP has no form tool)
| Field | Value | Source | Status |
|---|---|---|---|
| Name | RollPro PL 2026-12 | DR-6.5 | ✅ |
| Type / language | Higher intent · Polish | DR-2.2, DR-7.1 [META:HC-144047185946009] | ✅ |
| Prefill | full name, work email, phone, country | LEAD-GEN §2 | ✅ |
| Questions | type of business · number of locations · purchase timeline · model of interest | D5, DR-2.5 [META:HC-219356599612120] | ⚠️ approver confirms wording |
| Privacy URL | https://northwind-rollers.example/pl/privacy/ (a page, not a PDF) | D4 [META:HC-1247534515288168] | ⚠️ open and confirm |
| tracking_parameters | product=rollpro, market=pl, lang=pl | DR-2.5 | ✅ |
| CRM delivery | {integration / webhook from profile `## CRM`}, Polish-speaking contact {who}, reply within {h} | D4 | ⏸️ |

## Ads (target ~6, DR-4.5) — from creatives.md
| Ad | Asset(s) | Format | Copy | Status |
|---|---|---|---|---|
| Image – extra revenue per treatment – v1 | rollpro_studio_4x5.jpg (1440×1800) | single image | step 7 | ✅ asset |
| Image – installation & training – v1 | rollpro_detail_1x1.jpg (1080×1080) | single image | step 7 | ✅ asset |
| Video – live demo – v1 | rollpro_demo_4x5.mp4 (1080×1350, 28 s) | video, Feed | step 7 | ❌ end card: last frame is only the logo, no pointer and no action text (DR-4.9) → brief below |
| Ads 4–6 | — | — | — | ⏸️ gap |
Each ad: 2 primary texts × 4 headlines (≤ 27 chars) + description in Polish (human translation), CTA GET_QUOTE, enhancements off (DR-4.6); `ads_create_upload_url` → `ads_create_creative` → `ads_get_ad_preview` → `ads_create_ad`, all PAUSED.

## Tracking
| Field | Value | Source | Status |
|---|---|---|---|
| northwind-rollers.example | Unknown — tag manager present, no pixel seen in the HTML (from outside, 2026-12-05); dataset 000000000000000 per profile | profile `## Sites` | ⏸️ website route |
| CRM stage feedback | not yet | D9 | ⚠️ stay on the leads goal |

## Creative gaps
| Gap | Brief | Producer | Due | Blocks |
|---|---|---|---|---|
| No 9:16 video | 9:16, ≥ 1080×1920, 15–30 s, a therapist working with RollPro in a studio, all text inside the 14/35/6% safe zone; end card: hand pointing at the button + "Zapytaj o ofertę" | {who} | {date} | Reels/Stories |
| rollpro_demo_4x5.mp4 end card | add a 2–3 s closing card: arrow to the button + Polish action text ("Zapytaj o ofertę"), inside the safe zone | {who} | {date} | this ad |
| 3 of ~6 ads | 4:5 1440×1800: installation & training; a studio case (with permission); the model range | {who} | {date} | full ad set; launching with 3 only if the approver accepts (DF-10) |

## Checks (after the approver's activation yes stating the daily amount)
day 3 hold (72 h), errors · day 5 ad off / keep · day 7 CPL, qualified rate, CPQL vs {brief.md target} → meta-ads-audit · stop rule: spend ≥ 3 × {target CPQL} with 0 qualified → propose a pause (DF-14).

## Open / ⏸️
- Confirm ad account and Page IDs; CRM delivery owner and reply time.
- Daily budget and target CPQL — the approver writes them into brief.md; the skill sets no default (DF-16).
- CRM CSV (product × status × country, consent) for the seed count and exclusions; the hashed file is deleted after upload.
- 3 more ads including a 9:16 video; Polish copy + compliance review (meta-creative).
- Nothing is created until the approver writes "approve plan"; activation is a separate yes with the amount. Every created ID goes into launch-log.md immediately.
```
