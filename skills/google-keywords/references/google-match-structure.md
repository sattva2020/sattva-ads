# Match types, ad groups, brand vs non-brand

Google facts checked 2026-12-06 (`[GOOGLE:…]`, tag → URL in `../../google-ads-audit/references/google-source-map.md`). `[RULE]` = this plugin's practitioner heuristic. Numeric thresholds are practitioner heuristics, not Google benchmarks; amounts in USD.

## 1. Match types: Google's definitions

- **Broad** is the default; ads may show on searches related to the keyword, even ones that do not contain its direct meaning [GOOGLE:HC-7478529].
- **Phrase**: searches that include the meaning of the keyword; the meaning can be implied [GOOGLE:HC-7478529].
- **Exact**: searches with the same meaning or the same intent — not only the literal string [GOOGLE:HC-7478529].
- A broader type also captures every search a narrower type would [GOOGLE:HC-7478529].
- Google calls Smart Bidding "critical" when using broad match [GOOGLE:HC-7478529].
- Notation: broad = `keyword`, phrase = `"keyword"` in quotes, exact = `[keyword]` in square brackets [GOOGLE:HC-7478529].
- Near-identical broad keywords ("red car" / "car red") count as duplicates: one bid enters the auction, so do not list word-order variants [GOOGLE:HC-7478529].

## 2. Which match type when [RULE]

| Bidding stage of the campaign | Exact | Phrase | Broad |
|---|---|---|---|
| Manual CPC, Maximize clicks, or no conversion history | exact copies of core keywords | **default** | never |
| Conversion-based Smart Bidding, still learning or below the gate | yes | yes | no |
| Gate met (below) | yes | yes | yes, in its own ad group |
| Brand campaign | yes | yes | no |

- **Default:** every keyword in phrase; for the 1–3 best keywords of each ad group add an exact copy in the same group (alongside, not instead) [RULE]. Reason: an exact keyword identical to the search wins over any Performance Max campaign and over phrase or broad keywords. Phrase and broad keywords (AI Max included) and PMax search themes share priority only when each matches the query; otherwise the matching PMax theme wins. Keywords can also lose traffic to PMax when the campaign is limited by budget, the keyword has "Low search volume" status, or the ads are disapproved [GOOGLE:HC-7478529].
- **Exact only** is too narrow at launch for low-volume B2B markets; **broad at launch** spends on loosely related searches before the bidder has any qualified-lead signal [RULE].
- Where this departs from Google: Google makes broad the default and pairs it with Smart Bidding [GOOGLE:HC-7478529]. This skill delays broad because B2B lead volume is low and the primary conversion (qualified lead) arrives days after the click [RULE].

### Broad-match gate — all must hold [RULE]

1. The campaign runs conversion-based Smart Bidding (Maximize conversions or Target CPA) [GOOGLE:HC-7065882] on the qualified-lead primary conversion from `google-tracking-ga4`, not on raw form submits.
2. At least 30 primary conversions in the last 30 days in this campaign and at least 4 weeks on that strategy with stable cost per qualified lead [RULE]. Google's own advice is only to evaluate a strategy over a period with at least 30 conversions, such as a month or longer [GOOGLE:HC-7065882]; using 30 in 30 days as the broad-match threshold is our rule.
3. Search-terms review has reached the weekly or monthly cadence (`google-search-terms.md` §1): the negative lists are mature.
4. The owner has approved the change and the budget step (`google-campaign-builder`).

How: create a separate ad group (e.g. `broad_<topic>`), copy the working keywords into it as broad, copy the ad; do not convert the working groups [RULE]. Adding keywords starts a "Learning" status (up to 7 days; serving continues) [GOOGLE:HC-13020501]. Go back to daily search-terms review for 1–2 weeks [RULE]. Not met → stay on phrase + exact; for very small B2B markets that can be permanent [RULE].

Google changed how Target CPA and Target ROAS behave in budget-limited campaigns in 2026, so expect swings there and check the page before judging a drop [GOOGLE:HC-6268632].

## 3. AI Max for Search (keyword side)

- AI Max is an optimization layer on a Search campaign, not a campaign type. Its search term matching (broad match plus keywordless matching) is on by default once AI Max is on and can be switched off per ad group; to stop it, switch the feature off for that group, not AI Max as a whole [GOOGLE:HC-15910187].
- Search term matching, final URL expansion and text customization need conversion-based Smart Bidding "to function effectively", and AI Max "won't be effective" when the campaign is limited by budget [GOOGLE:HC-15909989].
- With final URL expansion, RSA asset pins are not honoured; Dynamic Search Ads are moving to AI Max (check the status in the account) [GOOGLE:HC-15909989] [GOOGLE:HC-15910187].
- With AI Max (or with the broad match setting turned off), broad keywords no longer count as exact for prioritisation; add exact copies to keep priority [GOOGLE:HC-15910187].
- Reporting adds an "AI Max" match type value, a source column (broad expansion vs keywordless) and a report of search term + headline + URL — include them in the search-terms review [GOOGLE:HC-15910187].
- Unwanted AI Max queries are blocked with negatives (account, campaign or ad group level) [GOOGLE:HC-15910187].
- Treat search term matching like broad: same gate as §2, its own review period, owner's yes [RULE]. The on/off decision for the campaign lives in `google-campaign-builder`.

## 4. Ad groups [RULE]

- One ad group = one intent that one ad and one landing page can fully answer. Test: can one headline fit every keyword in the group? No → split.
- Group by topic or buyer need, not by "how hot" a keyword is (heat is handled by bids and exact copies).
- No single-keyword ad groups; no catch-all group with dozens of mixed intents.
- Low B2B volume → few groups: usually 2–5 per campaign at launch, each with at least 3 keywords (a 1–2 keyword group only for a top transactional term with its own ad).
- Merge a group into its nearest neighbour when, after 60 days, it brings under one qualified lead a month; Smart Bidding learns per campaign, so splitting thin data only slows it.
- Names in Latin script, no health words: campaign `Search_<Brand|NB>_<market>_<lang>`, ad group `<topic>` (illustrative: `studio_equipment`, `price_quote`).

## 5. When keywords need a separate campaign [RULE]

Split only for: brand vs non-brand · a language or market with its own landing pages · a different bid strategy · a test vs a proven campaign · competitor-brand bidding (if the owner decides). Otherwise keep keywords together so conversions pool (low-volume ladder in `google-tracking-ga4`).

## 6. Brand vs non-brand

- **Brand campaign:** own company, brand and product-line names plus common misspellings, in exact and phrase; its own budget and bid strategy (`google-campaign-builder`) [RULE].
- **Non-brand campaigns:** own brand terms as negatives (list `NEG_brand`, phrase or exact) so brand searches do not flatter non-brand results [RULE].
- **Priority:** an exact brand keyword identical to the search wins over PMax [GOOGLE:HC-7478529].
- **Brand exclusions:** in PMax they cover Search, Shopping and YouTube search inventory [GOOGLE:HC-14505308]; Google's PMax FAQ calls brand exclusions "often the better option" than negatives for brand traffic [GOOGLE:HC-14587068]. Brands come from Google's brand library (brands with a logo, trademark or domain); a missing brand can be requested, so check whether a small B2B brand is in the library before relying on it [GOOGLE:HC-14505308] [GOOGLE:HC-13721847]. Details in `google-pmax`.
- **Without AI Max:** since 27 May 2025 new brand lists in Search campaigns (exclusions and inclusions) need AI Max on; without it, protection between brand and non-brand Search rests on `NEG_brand` alone [GOOGLE:HC-14505308] [GOOGLE:HC-13721847]. With AI Max, brand exclusions are set at campaign level (check in the account).
- **Brand inclusions** restrict a Search campaign or ad group to queries about chosen brands; new brand lists need AI Max on [GOOGLE:HC-13721847] [GOOGLE:HC-14453047].
- **Competitor brands:** owner decision first; own campaign or ad group; everywhere else they sit in `NEG_competitors` so the decision can be reversed by detaching one list [RULE]. Google does not restrict using a trademark as a keyword; limits apply to ad text (use by a direct competitor or misleading use), on a complaint from the trademark owner, and local trademark law is observed [GOOGLE:POL-6118]. Check the ad text in `google-ads-copy`; the keyword decision stays with the owner [RULE].

## 7. Quality Score

- 1–10 per keyword from expected CTR, ad relevance and landing page experience; "not an input in the ad auction"; a diagnostic, "not a key performance indicator and should not be optimized or aggregated" [GOOGLE:HC-6167118].
- Use the components as hints only: ad relevance below average → the ad group mixes intents, split it; landing page below average → page fix (owner) [RULE].
- Qualifying ads that filter consumers on purpose can lower CTR; keep them if cost per qualified lead improves [RULE].

## 8. Keyword status after upload

- Add the Status column to the keyword report and read it after every upload and every month [RULE].
- **Low search volume:** set from the keyword's worldwide search volume over 12 months (checked weekly); the keyword is inactive and does not enter auctions, so its traffic may go to PMax [GOOGLE:HC-2616014]. Long, narrow B2B keywords are the likeliest candidates [RULE]. Options: merge it into a shorter phrase keyword of the same intent, or accept it and cover the theme by phrase [RULE].
- **Below first page bid estimate:** the keyword may show rarely at its current bid; link it to the "may show rarely" check against max CPC in `google-campaign-builder` [GOOGLE:HC-2453978].
- **Auto-pause:** keywords with no impressions for 13 months are paused by Google, and a resumed keyword can be paused again after 3 months without activity; check the conditions in the account before relying on this [GOOGLE:HC-14881035]. Our own rule stays: we pause, we never delete [RULE].
