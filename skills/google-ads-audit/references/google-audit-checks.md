# Audit checks, severity and score

Google facts checked 2026-12-06 (`[GOOGLE:…]`, tag → URL in [google-source-map.md](google-source-map.md)). `[RULE]` = this plugin's practitioner heuristic. Numeric thresholds are practitioner heuristics, not Google benchmarks; amounts in USD (convert the account currency and say so in the evidence).

## 1. Scope and data first [RULE]

1. Scope: account, or named campaigns. One report per account; campaigns of different products or markets are judged against their own allowed cost per qualified lead.
2. Windows: last 30 days and the 30 days before; for bad days, 7-day windows (see `google-diagnosis.md` §1). Daily numbers only to show noise.
3. Sanity: campaign rows sum to the account total (> 2% off → stop and ask for a clean export); the conversions column used is named (Conversions vs All conversions) [GOOGLE:HC-11461796].
4. Truth source: CRM leads, qualified leads and deals for the same windows, attributed to Google by click ID or UTM. Google Ads conversions are a training signal, not the result.
5. Allowed cost per lead and per qualified lead from the ROI math (`google-campaign-builder`); missing → economics checks are "not assessable".

## 2. Checks

Each ✗ becomes a finding with evidence. Missing data is "not assessable", never ✗. Default severity in brackets; raise one level when the issue touches > 50% of spend [RULE].

**A. Account hygiene** — details in [google-account-hygiene.md](google-account-hygiene.md)

| # | Check | Pass when | Sev. | Ref |
|---|---|---|---|---|
| A1 | Auto-apply recommendations | every type off; if one is on, name it and check who enabled it and when (History tab, Change history); types that widen reach (search partners, Display expansion, broad match, targeting expansion, Maximize clicks) are cross-checked with C1 and C4 | High | §2 [GOOGLE:HC-10276359] [GOOGLE:HC-10279006] |
| A2 | No bulk-applied recommendations | change history of the last 90 days shows no bulk recommendation applies, or each was reviewed; read in the UI (Change history keeps 2 years), because `change_event` over MCP covers only 30 days | High | §2 [GOOGLE:HC-19888] [GOOGLE:DEV-CHANGE-EVENT] [RULE] |
| A3 | Scores not used as targets | no change made "to raise Optimization score / Ad Strength"; reports to the owner do not show them as results | Low | §2 [GOOGLE:HC-9061546] [GOOGLE:HC-9921843] |
| A4 | Access and billing | owner is admin and at least 2 admins exist; contractors have Standard, auditors Read-only; no former contractors; payer = advertiser entity | Medium | §5 [GOOGLE:HC-9978556] [RULE] |
| A5 | Change discipline | ≤ 1–2 unrelated changes per campaign per week; steps ≤ 20% | Medium | [google-post-launch.md](google-post-launch.md) §3 [RULE] |

**B. Tracking link** — run the gate of `google-tracking-ga4`; do not repeat it here

| # | Check | Pass when | Sev. | Ref |
|---|---|---|---|---|
| B1 | Tracking gate | 🟢 (🟡 = Medium finding per warning) | Critical if 🔴 with spend | `google-tracking-ga4` gate |
| B2 | Primary conversion | one primary action in the goal each campaign uses; it is a lead or qualified lead, not a page view or click | Critical | [GOOGLE:HC-11461796] [GOOGLE:HC-4677036] |
| B3 | Ads vs CRM | Google Ads primary conversions within 80–120% of CRM leads from paid Google clicks for the same window | High | [RULE] |
| B4 | Offline import | qualified-lead uploads ran in the last 7 days with match counts [RULE]; each upload is inside the click-ID window (90 days for GCLID imports, 63 days for enhanced conversions for leads); lead-qualification delays longer than the window are flagged | High | [GOOGLE:HC-15081888] [RULE] |

**C. Campaign settings** (per campaign) — hygiene §3

| # | Check | Pass when | Sev. | Ref |
|---|---|---|---|---|
| C1 | Networks | search partners off (they are on by default; or a measured test); Display not added / Low priority; channel priority checked at account level and in each campaign | High | [GOOGLE:HC-1722047] [GOOGLE:HC-9510373] [GOOGLE:HC-7193800] |
| C2 | Location option | Presence; exclusions in place | Medium | [GOOGLE:HC-1722038] |
| C3 | Language | ads and landing page in one market language | Medium | [GOOGLE:HC-1722078] |
| C4 | AI Max, broad match, text customization, account-level automated assets | AI Max status read for every Search campaign (campaigns with former automatically created assets were moved to AI Max from September 2026); all off, or an owner-approved test with a review date; account-level automated assets (Assets → Account level automated assets → Advanced settings) off | High | [GOOGLE:HC-15910187] [GOOGLE:HC-16738708] [GOOGLE:HC-7175034] [GOOGLE:HC-7478529] |
| C5 | Bid strategy fits the ladder | Manual CPC until ≥ 30 primary conversions in 30 days; Smart Bidding trained on the agreed primary; no Maximize clicks on lead campaigns | High | `google-campaign-builder` [GOOGLE:HC-7065882] [GOOGLE:HC-6167148] |
| C6 | Budget vs data | a campaign that should learn is not starved; a campaign on AI Max is not limited by budget | Medium | [GOOGLE:HC-15909989] |
| C7 | Brand vs non-brand | separate campaigns; brand terms do not inflate non-brand results | Medium | `google-keywords` [RULE] |

**D. Keywords and search terms** — method in `google-keywords`

| # | Check | Pass when | Sev. | Ref |
|---|---|---|---|---|
| D1 | Search terms reviewed | review at the phase cadence; change log exists | Medium | [RULE] |
| D2 | Junk share | irrelevant search terms < 10% of spend in the window (10–25% Medium, > 25% High) | Medium/High | [RULE] |
| D3 | Negatives | shared lists attached where planned; no negative blocks a converting term | Medium | [GOOGLE:HC-2453972] [GOOGLE:HC-2453983] |
| D4 | Ad group intent | one intent per ad group; top-spend keywords have no "Below average" QS component left unexplained | Low | [GOOGLE:HC-6167118] |

**E. Ads, assets, policy** — copy work in `google-ads-copy`

| # | Check | Pass when | Sev. | Ref |
|---|---|---|---|---|
| E1 | Policy status | no disapproved ads, assets or landing pages; every "Eligible (limited)" status is explained (limited means it serves with restrictions by location, device, age or certification; a Healthcare label can be correct, a wrong one is appealed in Policy manager) | Critical if serving is blocked | [GOOGLE:POL-9338593] [GOOGLE:POL-176031] [GOOGLE:POL-15936857] |
| E2 | Health claims | no cure, treatment or guaranteed-result wording; testimonials with results carry a "results vary" disclaimer | High | [GOOGLE:POL-15936857] |
| E3 | RSA coverage | ≥ 1 RSA per ad group with ≥ 8 distinct headlines; pins only where text must always show | Low | [GOOGLE:HC-7684791] [RULE] |
| E4 | Assets | ≥ 4 sitelinks, callouts, structured snippets live | Low | [GOOGLE:HC-2375416] [GOOGLE:HC-12073962] |
| E5 | Message match | search term, headline and landing page speak to the same buyer and offer; price signal present for high-ticket; the landing first screen says what, for whom and the benefit, with one main action, a short form and trust proof (reviews, client logos, certificates, real photos); full list: [google-landing-check.md](../../google-campaign-builder/references/google-landing-check.md) | Medium | [RULE] |

**F. PMax and AI Max** (only if present) — `google-pmax`

| # | Check | Pass when | Sev. | Ref |
|---|---|---|---|---|
| F1 | Brand and negatives | brand exclusions or campaign negatives set; account-level negatives applied | Medium | [GOOGLE:HC-14505308] [GOOGLE:HC-15726455] [GOOGLE:HC-11396330] |
| F2 | No cannibalisation | key Search terms exist as exact match; Search not limited by budget | Medium | [GOOGLE:HC-7478529] |
| F3 | Reports read | channel performance and PMax search terms reviewed; judged at campaign level | Low | [GOOGLE:HC-16279166] [GOOGLE:HC-16327396] |

**G. Visual campaigns** (Display, Demand Gen, Gmail, Video) — `google-diagnosis.md` §4

| # | Check | Pass when | Sev. | Ref |
|---|---|---|---|---|
| G1 | Suitability | inventory type, sensitive-content and content-type exclusions and excluded placements applied at account level (also reach search partners) | Medium | hygiene §4 [GOOGLE:HC-12764663] [GOOGLE:HC-7331110] |
| G2 | Audiences allowed | no advertiser-curated audiences on Health-category ads | Critical | [GOOGLE:POL-16701855] [GOOGLE:POL-143465] |
| G3 | Targeting scope | remarketing campaigns use only own lists; optimized targeting off where it widens beyond them | Medium | [GOOGLE:HC-13541369] [RULE] |
| G4 | Judged correctly | view-through conversions read next to click conversions; CRM leads checked | Low | [GOOGLE:HC-3123169] [RULE] |

**H. Economics** — per campaign, against the ROI math

| # | Check | Pass when | Sev. | Ref |
|---|---|---|---|---|
| H1 | Cost per qualified lead | ≤ allowed over 30 days (only leads older than the usual qualification delay count) | High | [RULE] |
| H2 | Stop rule | no campaign past spend ≥ 3 × allowed CPQL with 0 qualified leads, or ≥ 2 × allowed CPL with 0 leads | Critical | `google-campaign-builder` pipeline §5 [RULE] |
| H3 | Lead quality by campaign | lead → qualified rate of each campaign within ½ of the account average or better | Medium | [RULE] |
| H4 | Impression share lost | lost to budget on a profitable campaign, or lost to rank on top keywords, is explained | Low | [RULE] |

## 3. Severity [RULE]

- **Critical** — spend without working tracking; primary conversion is not a lead; policy or account risk (Health audiences, disapprovals blocking serving); a campaign past the stop rule.
- **High** — settings that leak spend (networks, auto-apply, AI Max / broad without the gate); Ads vs CRM far apart; cost per qualified lead above allowed on a large share of spend.
- **Medium** — fixable in structure, keywords or copy without stopping spend.
- **Low** — hygiene, reporting, naming, columns.

## 4. Score and evidence coverage [RULE]

- **Evidence coverage** = assessed checks ÷ applicable checks × 100%. Applicable = every check in §2 that applies to this account (sections F and G only if those campaigns exist). Assessed = ✓ or ✗. "Not assessable" counts against coverage, never as a fail.
- **Score (0–100)** = 100 − 25 × Critical − 10 × High − 4 × Medium − 1 × Low, over failed checks (floor 0).
- **Gate:** coverage ≥ 80% → "graded"; 60–79% → "provisional"; < 60% → "not scored": report findings and the data to send.
- Show the counts: "Score 58/100 (provisional) · coverage 72% (21 of 29 applicable checks)". No letter grades.

## 5. Finding format

```
[SEVERITY] <check #> Title
Evidence: metric = value · level (account/campaign/ad group/keyword) · window (dates) · source (UI / export / MCP query / CRM) · access (with access | from outside — verify)
Rule: what should be true [tag]
Fix: one action, who does it, owner's yes needed (yes/no)
Re-check: date
```

One finding per broken check; group identical issues across campaigns into one finding with a count. Order: Critical → Low, then by spend affected.
