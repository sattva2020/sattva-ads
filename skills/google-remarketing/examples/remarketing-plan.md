# Example: remarketing gate, audience map and launch plan

**Illustrative.** Fictional advertiser from `profiles/example.md` (Northwind Massage Rollers: RollPro roller sold to studios, 5–10k EUR, markets de / fr / pl, one site with language prefixes, consent tool in place). All sizes, spends and results are invented; amounts in the profile currency (EUR).

## 1. Remarketing gate (launch: RollPro × de)

| Check | Product × market × site | Status | Evidence | Consequence |
|---|---|---|---|---|
| H1 condition claims | RollPro × de × `/de/` | ❌ | product page headline "relieves back pain"; two RSAs say "for tense muscles and pain" (seen 2026-11-30) | ads and lists touching these pages are restricted |
| H2 medical device | RollPro × de | ✅ | sold as studio equipment, no medical registration claimed | — |
| H3 indications / before-after | RollPro × de | ✅ | case pages show studio revenue, not body results | — |
| H4 lists from condition pages | proposed lists | ⚠️ | blog folder `/de/blog/back-pain/` proposed as a list | list dropped |
| H5 health data in CRM | CRM | ✅ | CRM holds studio name, contact, status; no client health data | Customer Match allowed by content |
| Consent (EEA) | de / fr / pl | ✅ | consent banner live; consent signals verified in tracking gate 2026-11-28 | lists only from consented users; expect smaller lists |
| Customer Match eligibility | account | ⚠️ | account history 14 months, lifetime spend below USD 50,000 | Observation and exclusions only |

**Remarketing gate: 🟡 owner decision.** Owner decision D3 (2026-12-01): build a business-case landing page `/de/studio-business/rollpro/` and rewrite the two RSAs without condition wording; lists and remarketing ads use only business-case pages and product pages after the claim is removed. Re-run of the gate after the change: 🟢, conditional: the page sits on the same domain, so the policy status of ads and audiences is checked after the paused build; if the flag stays, the business offer moves to its own domain.

## 2. Audience set (sizes = active users on Display, invented)

| Audience | Rule | Duration | Size | Use |
|---|---|---|---|---|
| `RM_All_Visitors_max` | all `/de/` pages | max | 4,800 | Observation |
| `RM_Search_Visitors_max` | `/de/` + `adnet=g` | max | 1,900 | base warm list |
| `RM_Search_NoLead_180` | search visitors minus lead key event (GA4) | 180 | 1,300 | visual + YouTube targeting |
| `RM_Intent_Quote_60` | quote page, no lead | 60 | 420 | Observation only (below 1,000) |
| `RM_Leads_max` | lead conversion tag | max | 310 | exclusion |
| `CM_Customers` | CRM won, de | 540 | 140 uploaded | exclusion |
| `CM_OpenDeals` | CRM qualified, not won, de | 540 | 90 uploaded | not created yet (<100 records) |

Not created: recency splits (too small), `RM_PMax_Visitors` (no PMax running).

## 3. Strategy map (de)

| Stage | List | Channel | Message | CTA |
|---|---|---|---|---|
| Warm — comparing | `RM_Search_NoLead_180` | Display channel, YouTube In-Stream | studio owner shows bookings after adding RollPro; payback in months | See the payback case |
| Warm — researching | search visitors | Search S4 (P2) | "How to choose a roller for your studio: 5 criteria" | Get the checklist |
| Hot — quote page, no lead | `RM_Intent_Quote_60` | Search Observation | quote within 24 h, on-site demo | Request a quote |
| Customers | `CM_Customers` | excluded everywhere | — | — |

## 4. Launch plan

| Wave | Campaign | Budget/day | Start | Review |
|---|---|---|---|---|
| P1 | S1: lists in Observation on `Search_RollPro_de` | — | 2026-12-08 | 2026-12-15, then monthly |
| P1 | `DG_RM_Display_de` (Demand Gen, Display channel only; campaign suffix `adnet=dg_display`) | 12 EUR | 2026-12-08 | 2027-01-08 |
| P2 | `DG_RM_InStream_de` (suffix `adnet=dg_instream`) | 15 EUR | 2027-01-05 | 2027-02-05 |
| P2 | `Search_RM_S4_Research_de_de` | 10 EUR | 2027-01-05 | 2027-01-12, then monthly |
| P3 | `DG_RM_Discover_de`, Gmail test, In-Feed | — | when P1/P2 deliver | — |

All built paused; owner approves each activation and budget. Demand Gen has no `{network}`, so each Demand Gen campaign carries its own static suffix; optimized targeting is switched off in every ad group.

## 5. One-month review (invented)

`DG_RM_Display_de`, 2026-12-08 → 2027-01-07: spend 360 EUR · 4 click conversions · 7 view-through conversions · CRM: 3 qualified leads, 0 won yet (cycle 45+ days) · cost per qualified lead 120 EUR vs target 60 · brand searches +12% vs the previous 30 days.
Verdict: keep running, no edits; judge again after the first deals close. Impressions per unique reach are high (about 6 per week) and Demand Gen cannot cap frequency → add a second creative set, shorten `RM_Search_NoLead_180` to 90 days, and exclude `RM_Leads_max`.
