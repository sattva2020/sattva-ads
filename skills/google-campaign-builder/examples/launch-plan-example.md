# Example: Google Ads launch plan (filled)

**Illustrative.** Fictional advertiser from `profiles/example.md` (Northwind Massage Rollers: RollPro roller sold to studios, 5–10k EUR, markets de / fr / pl, plan language en, default CPQL target 60 EUR, funnel lead → qualified 38 %, qualified → won 13 %). All numbers, volumes and CPCs are invented; the tracking gate is the one from `google-tracking-ga4/examples/tracking-spec.md` after its fixes.

---

# Google Ads launch plan — RollPro · Germany (de) · 2026-03-02

Status: approved by Alex Doe on 2026-03-04 · built (paused) 2026-03-05 · activation pending
Profile read: 2026-03-02 · Account read: screenshots 2026-03-02 (new account, no campaigns, no conversions yet)

## Pipeline

| Step | Skill | Artifact | Status |
|---|---|---|---|
| 1 Decisions | google-campaign-builder | D4–D8 | ✅ |
| 2 Unit economics | google-campaign-builder | below | ✅ 🟢 (second pass) |
| 3 Tracking gate | google-tracking-ga4 | gate report 2026-02-28 | ✅ 🟢 |
| 4 Landing check | google-campaign-builder | below | ✅ 🟡 (3 fixes done 2026-03-03) |
| 5 Type + architecture | google-campaign-builder | 2 Search campaigns | ✅ |
| 6 Keywords + negatives | google-keywords | 14 keywords, 3 groups; lists "main", "competitors", "geo" | ✅ |
| 7 Geo, budget, bidding | google-campaign-builder | below | ✅ |
| 8 Copy + assets | google-ads-copy | RSAs + sitelinks, callouts, snippets; policy ✅ | ✅ |
| 9 Approval | owner | "approve plan" 2026-03-04 | ✅ |
| 10 Paused build | owner | launch-log.md | ✅ |
| 11 Control days | google-ads-audit | day 1 / 7 / 14 / 30 after activation | ⏳ |

## Decisions

| D# | Decision | Date |
|---|---|---|
| D1, D2 | from the profile (one product × one market; EU leads with consent) | 2026-01-10 |
| D3 | primary conversion `qualified_lead` (offline import) | 2026-02-20 |
| D4 | RollPro × Germany, ad language de, landing page `/de/rollpro/` | 2026-03-02 |
| D5 | average deal 7,500 EUR, margin after all costs except ads 35 %, target net ROI 100 % | 2026-03-02 |
| D6 | target cost per qualified lead for Google DE = 150 EUR (replaces the profile default 60 for this launch, after the first gate pass) | 2026-03-03 |
| D7 | budget: non-brand 900 EUR/month, brand ≤ 8 EUR/day, held 3 months | 2026-03-03 |
| D8 | no lead form or call assets; website form only | 2026-03-03 |

## Unit economics

| Line | Value | Source | Status |
|---|---|---|---|
| Profit per sale | 7,500 × 35 % = 2,625 EUR | D5 · §2.1 | ✅ |
| Allowed cost per sale | 2,625 / (1 + 100 %) = 1,312.50 | §2.2 | ✅ |
| Allowed cost per qualified lead | formula: 1,312.50 × 13 % = 170.63 · owner target D6 = 150 → **150** (stricter) | §2.3 · profile funnel | ✅ |
| Allowed cost per lead | 150 × 38 % = 57.00 | §2.4 | ✅ |
| Landing conversion | 6 % (GA4, paid traffic of the /de/ section, 90 days) | GA4 export 2026-03-01 | ⚠️ small sample |
| Allowed CPC | 57.00 × 6 % = 3.42 EUR | §2.5 | ✅ |
| Market CPC | 1.90 EUR (14 keywords, volume-weighted) | Keyword Planner export 2026-03-02 | ✅ |
| CPC ratio | 3.42 / 1.90 = 1.80 | §3 | ✅ |
| Clicks needed / available | 900 / 1.90 = 474 · phase-1 geo 20,000 searches × 5 % = 1,000 | §3 | ⚠️ click share assumed |
| Volume ratio | 1,000 / 474 = 2.11 | §3 | ✅ |
| Trend | flat over 5 years | Trends export 2026-03-02 | ✅ |

First pass with the profile default (60 EUR): allowed CPL 22.80 → allowed CPC 1.37 → ratio 0.72 → 🔴. The owner reviewed the formula ceiling (170.63) and set D6 = 150.

| Scenario (900 EUR/month) | Clicks | Leads | Qualified | Sales | Net profit | ROI | CPQL |
|---|---|---|---|---|---|---|---|
| **Base: CPC 1.90, landing 6 %** | 474 | 28.4 | 10.8 | 1.40 | 2,786 | 310 % | 83 |
| Landing 3 % | 474 | 14.2 | 5.4 | 0.70 | 943 | 105 % | 167 |
| Landing 10 % | 474 | 47.4 | 18.0 | 2.34 | 5,243 | 583 % | 50 |
| CPC 2.47 (+30 %), landing 6 % | 364 | 21.9 | 8.3 | 1.08 | 1,935 | 215 % | 108 |

**Unit economics: 🟢 go** — ratio 1.80, volume 2.11, base ROI 310 % ≥ target 100 %; sales cycle 45 days, so no horizon extension. Watch: at 3 % landing conversion CPQL (167) exceeds D6 — check landing conversion on day 30.

## Tracking

Primary `qualified_lead` (offline import, One, 30 days) · gate 🟢 2026-02-28 · W1 enhanced conversions turned on 2026-02-27, diagnostics review 2026-03-20.

## Landing check

🟡 2026-03-02 on `/de/rollpro/`: first screen and offer clear, form asks business type and quantity (kept: filters private buyers), phone view had the cookie banner covering the button, no German reply-time promise on the thank-you page, no client logos. Fixes done 2026-03-03: banner shortened, promise "reply within one working day" added, two client logos added with permission. Re-check against real landing conversion on day 30.

## Account settings

| Setting | Value | Source | Status |
|---|---|---|---|
| Auto-apply recommendations | all off; Auto-apply History tab checked (empty, new account) | [RULE] [GOOGLE:HC-10276359] | ✅ |
| Channel prioritization (account default) | Search partners and Display Network: Low, 0 % | [GOOGLE:HC-18385152] | ✅ |
| Account level automated assets | off | [RULE] [GOOGLE:HC-7175034] | ✅ |
| Primary / secondary | `qualified_lead` primary; `web_lead`, `deal_won`, GA4 `generate_lead` secondary | D3 | ✅ |
| Negative lists | main (212), competitors (9), geo (31) | google-keywords | ✅ |

## Campaign 1: Search · Brand · DE · de

| Setting | Value | Source | Status |
|---|---|---|---|
| Reason to exist | brand vs non-brand | types §4 | ✅ |
| Goal | `qualified_lead` only (campaign-specific goal) | [GOOGLE:HC-9143218] | ✅ |
| Networks | Search only; partners off; Display not added; channel priority checked | types §5 | ✅ |
| Locations | Germany · option Presence | [GOOGLE:HC-1722038] | ✅ |
| Keywords | "northwind", "northwind rollpro", [northwind massagerolle] + 2 misspellings | google-keywords | ✅ |
| Bid strategy | Target impression share, top of page, 100 %, max CPC cap 1.50 EUR | types §3 | ✅ |
| Daily budget | 8 EUR (≈ 5 clicks at cap; ~90 brand searches/month, so real spend lower) | D7 | ✅ |
| AI Max | off (unticked at creation, confirmed after save) | types §5 | ✅ |

## Campaign 2: Search · RollPro · DE · de

| Setting | Value | Source | Status |
|---|---|---|---|
| Reason to exist | product × market × language | types §4 | ✅ |
| Goal | `qualified_lead` only | [GOOGLE:HC-9143218] | ✅ |
| Networks | Search only; partners off; Display not added; channel priority checked | types §5 | ✅ |
| Locations (phase 1) | Berlin, Hamburg, Munich, Cologne, Düsseldorf, Frankfurt am Main, Stuttgart · option Presence | bidding §1 (CRM: 9 of 12 past German deals in these areas) | ✅ |
| Geo ladder | phase 2: all Germany when CPQL ≤ 150 for 4 weeks and impression share lost to budget > 20 % (valid trigger: Manual CPC) · Austria = new launch | bidding §1, §6 | ✅ |
| Ad / landing language | de / `/de/rollpro/` | [GOOGLE:HC-1722078] | ✅ |
| AI Max · broad match | off (unticked at creation, confirmed after save) · none | types §5 | ✅ |
| Bid strategy | Manual CPC, caps ≤ 3.42 | bidding §4 | ✅ |
| Daily budget | 30 EUR (900 / 30.4; ≈ 16 clicks/day at market CPC) | D7 | ✅ |
| Negatives | brand terms + lists main, competitors, geo | google-keywords | ✅ |
| Smart Bidding trigger | 30 `qualified_lead` / 30 days; forecast ≈ 11/month → stays Manual CPC; review at month 3 (merge or earlier signal per `google-tracking-ga4`) | bidding §5 | ⚠️ owner aware |

### Ad groups (from google-keywords)

| Ad group | Keywords (match) | Max CPC |
|---|---|---|
| Studio roller | "massagerolle für studio", "massagerolle gewerblich", [massagerolle gewerblich], "professionelle massagerolle" | 2.60–3.10 |
| Buy / price | "massagerolle kaufen gewerbe", [massagerolle preis gewerbe], "massagerolle studio preis", "massagerolle angebot gewerbe" | 2.80–3.40 |
| Studio equipment | "massagegerät für kosmetikstudio", "studio massagegerät", "massagerolle studiobedarf", "kosmetikstudio ausstattung massage", "wellness studio geräte", "massagegerät gewerbe" | 1.90–2.50 |

RSAs, sitelinks, callouts and snippets: pasted from `google-ads-copy` (de), policy check ✅ 2026-03-03.

## Open items

| Row | What is missing | Who answers | By |
|---|---|---|---|
| Landing conversion | 90-day sample is small | owner (GA4) | day 30 |

## Approval

"approve plan" — Alex Doe, 2026-03-04. Activation: pending — needs a separate yes with the daily amounts (brand 8 EUR, non-brand 30 EUR).
