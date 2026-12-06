# Example: keyword plan, negative lists and one search-terms review

**Illustrative.** Fictional advertiser from `profiles/example.md` (Northwind Massage Rollers: RollPro roller sold to massage, physio and beauty studios, 5–10k EUR, markets de / fr / pl). Launch = RollPro × Germany, German. All volumes, bids and results are invented; amounts in EUR as in the profile (≈ USD at the time of writing — convert before applying USD thresholds). Brand names below are fictional.

## Context given by the owner (invented)

- Not offered: home or consumer version, rental, used units, repairs by third parties, training courses. Free first step: yes — a free on-site demo.
- Max CPC from the ROI math: 4.00. Target cost per qualified lead: 60.
- Competitor bidding: no (owner decision D3, recorded in the profile).
- Bidding stage: new campaign, Manual CPC → phrase + exact only.

## Keyword plan (DE, de)

| Campaign | Ad group | Keyword | Match | Intent | Avg. monthly searches (DE, Keyword Planner, 2026-11) | Top-of-page bid | Note |
|---|---|---|---|---|---|---|---|
| Search_Brand_DE_de | brand | northwind rollpro | phrase | navigational | 40 | 0.30–0.90 | |
| Search_Brand_DE_de | brand | [northwind massagerolle] | exact | navigational | 20 | 0.30–0.80 | |
| Search_NB_DE_de | studio_equipment | "massagerolle für studios" | phrase | transactional | 90 | 1.20–3.10 | core |
| Search_NB_DE_de | studio_equipment | [massagerolle für studios] | exact | transactional | — | — | exact copy of core keyword |
| Search_NB_DE_de | studio_equipment | "professionelles massagerollen gerät" | phrase | transactional | 70 | 1.40–3.60 | |
| Search_NB_DE_de | studio_equipment | "massagegerät für physiotherapie praxis" | phrase | transactional | 110 | 1.60–4.20 | high bid → may show rarely |
| Search_NB_DE_de | price_quote | "massagerolle gerät preis" | phrase | transactional | 140 | 1.10–2.90 | core; ad states "from 5,000 EUR" to filter consumers |
| Search_NB_DE_de | price_quote | "massagerollen gerät kaufen" | phrase | transactional | 50 | 1.30–3.20 | core; exact copy goes in too |
| Search_NB_DE_de | price_quote | "massagerolle hersteller" | phrase | transactional | 60 | 0.90–2.40 | |

Excluded, and why: "massagerolle für zuhause" (consumer → `NEG_wrong_buyer`), "massagerolle gebraucht" (used → `NEG_wrong_offer`), "was ist eine massagerolle" (informational, AI-answer territory), "massagerolle cellulite" (health claim → not used, see research §7).

Open questions for the owner: (1) do studios search "Massagestudio Ausstattung" — add a third ad group? (2) is "leasing" offered (decides whether it is a negative)? (3) after upload, read the Status column: the smallest keyword (50 searches) is the likeliest to show "Low search volume"; if so, cover the theme by phrase in a shorter keyword.

## Negative lists (excerpt)

| List | Level | Negative | Match | Axis / reason | Tests 1-2-3 |
|---|---|---|---|---|---|
| NEG_core | shared list, all campaigns | job, jobs, stellenangebot, gehalt | broad | jobs | ✅✅✅ |
| NEG_core | shared list, all campaigns | anleitung, selber bauen, diy | broad | DIY | ✅✅✅ |
| NEG_wrong_buyer | shared list, non-brand | "für zuhause", "für den hausgebrauch" | phrase | consumer | ✅✅✅ |
| NEG_wrong_offer | shared list, non-brand | gebraucht, gebrauchte, gebrauchtes, mieten, miete | broad | used, rental | ✅✅✅ |
| NEG_geo_DE | shared list, DE campaigns | österreich, osterreich, schweiz, wien, zürich, zurich | broad | other markets | ✅✅✅ |
| NEG_brand | shared list, non-brand | northwind, rollpro | broad | brand ↔ non-brand | ✅✅✅ |
| Block B | — | kostenlos | — | free demo exists: keep for now, owner decides | ⚠️ test 1 fails |

## Search-terms review, launch day 3 (excerpt)

Period: yesterday; no filter (84 rows).

- Block A → `NEG_wrong_buyer`: "massagerolle für zuhause test" is already blocked by the phrase negative; add "für die wohnung" (phrase). → `NEG_wrong_offer`: "massagerolle reparatur" → reparatur, reparaturen (broad).
- Block B: "massagerolle ausbildung" — is training offered with the device? Owner to answer.
- Block C: "massagerolle für kosmetikstudio" — 6 clicks, 1 raw lead → add `"massagerolle für kosmetikstudio"` to `studio_equipment`, in next week's batch.
- Change log: 2026-12-03 · NEG_wrong_buyer +1 · NEG_wrong_offer +2.
