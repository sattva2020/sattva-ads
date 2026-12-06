# Example: conversion plan, CRM export spec and gate report

**Illustrative.** Fictional advertiser from `profiles/example.md` (Northwind Massage Rollers: RollPro roller sold to studios, 5–10k EUR, markets de / fr / pl, one site with language prefixes, Contact Form 7 with a same-page success message, consent tool in place). All numbers are invented; all IDs are placeholders.

## Sales facts given by the owner (invented)

- ~70 web form submits/month across markets; sales marks ~35 as qualified within 24 h; ~4 deals/month; first contact → payment 45–90 days.
- Calls: ~5% of qualified leads → no call tracking (decision recorded).
- Deal value ≈ 7,500 EUR; qualified → won ≈ 11% → fixed lead value ≈ 825 EUR.

Verdict: paid deals < 30/month and delay > 30 days → long-cycle rule; qualified leads ≈ 35/month → `qualified_lead` can be primary (see `references/google-conversion-choice.md` §3).

## Conversion plan

| Action | Goal category | Role | Source | Counting | Window | Value | Why |
|---|---|---|---|---|---|---|---|
| `qualified_lead` | Qualified lead | primary | offline import (GCLID + hashed email/phone) | One | 30 days | 825 EUR fixed | closest to money with enough volume and ≤ 24 h delay |
| `web_lead` | Submit lead form | secondary | GTM, success message visible | One | 30 days | — | early warning if forms break; not a training signal |
| `deal_won` | Converted lead | secondary | offline import | One | 90 days | deal value | revenue reporting, future value bidding |
| `generate_lead` (GA4) | Submit lead form | secondary | GA4 import | One | 30 days | — | behaviour analysis only |

Not primary: raw form submit (~half are not prospects), deals (4/month, 45–90 days late), phone-number clicks, chat opens.

## CRM export spec (sent to the CRM owner)

Daily Data Manager API job at 06:00 market time; rows where `qualified_at` or `won_at` is in the last 48 h and not yet uploaded; consent not denied. Email: lower-case, trimmed, dots before `@` removed for gmail.com / googlemail.com, then SHA-256; every identifier the lead has is sent (GCLID always); `consent.ad_user_data` set per row.

| Conversion name | Conversion time | GCLID | Hashed email | Hashed phone | Value | Currency | Order ID |
|---|---|---|---|---|---|---|---|
| qualified_lead | 2026-03-04 10:12:00+01:00 | (from lead) | (SHA-256) | (SHA-256, E.164 first) | 825 | EUR | L-10482 |
| deal_won | 2026-04-19 16:40:00+02:00 | (from lead) | (SHA-256) | (SHA-256) | 7400 | EUR | L-10377 |

Raw names, emails and phones never leave the CRM; the job reports counts only: 38 rows, 35 matched, 3 rejected (2 × click older than 90 days, 1 × missing identifier).

## Gate report (illustrative)

| Check | Site/account | Status | Evidence | Fix |
|---|---|---|---|---|
| B1 primary chosen | account | ✅ | owner decision D3, 2026-02-20 | — |
| B2 Google tag on all pages | site | ✅ | Tag Assistant on `/de/`, `/fr/`, `/pl/` home + form pages, 2026-02-21, with access | — |
| B3 web-lead fires once | site | ❌ | `/pl/` form: no fire; Polish success message uses a different CSS class | use the form plugin's success event instead of the selector |
| B4 counting / roles | account | ❌ | `web_lead` counting Every | set One |
| B5 click IDs in CRM | site + CRM | ✅ | test lead with `gclid=TEST123` stored, 2026-02-21 | — |
| B6 import path | CRM | ✅ | daily Data Manager API job specified, consent column included, owner: CRM admin | first upload by launch + 7 days |
| B7 consent | site | ✅ | private window: banner, default denied | — |
| W1 enhanced conversions | account | ⚠️ | setting off | turn on; read diagnostics after 2–3 weeks |
| W2 GA4 | property | ✅ | linked, retention 14 months, key event `generate_lead` | — |

**Tracking gate: 🔴 fail** — blockers B3 (Polish form) and B4 (counting). Fix list: 1) trigger on the form plugin's success event for all languages; 2) set `web_lead` counting to One; 3) turn on enhanced conversions. Not assessable: none.
