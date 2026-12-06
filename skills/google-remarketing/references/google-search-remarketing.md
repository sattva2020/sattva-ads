# Search remarketing (RLSA)

Google facts checked 2026-12-06 (`[GOOGLE:…]`, tag → URL in `../../google-ads-audit/references/google-source-map.md`). `[RULE]` = this plugin's practitioner heuristic. Numeric thresholds are practitioner heuristics, not Google benchmarks; amounts in USD. Gate (`google-remarketing-gate.md`) must be 🟢 for the ads involved.

## 1. How it works

- Audience lists on Search sit on top of keywords: Search audiences still need keywords [GOOGLE:HC-2701222]. An ad shows when a person on the list searches one of the keywords.
- **Observation** = monitor and adjust bids without limiting reach; **Targeting** = show only to the list. Google recommends Observation on Search [GOOGLE:HC-7365594].
- Smart Bidding sets bids itself and uses audience membership as one of its signals; manual audience bid adjustments are not supported with it and matter on manual CPC [GOOGLE:HC-7065882] [GOOGLE:HC-2732132] [GOOGLE:HC-7365594].
- Customer Match on Search: Observation and exclusions for every compliant advertiser; Targeting only when eligible [GOOGLE:POL-6299717].
- Adding or changing audiences does not trigger the Smart Bidding "Learning" status [GOOGLE:HC-13020501].
- Minimum list size is 100 active users [GOOGLE:HC-7476585]; the RLSA article still quotes 1,000 cookies [GOOGLE:HC-2701222].

## 2. Strategy menu

| # | Strategy | Mode | Keywords | Ads | Landing | Use when [RULE] |
|---|---|---|---|---|---|---|
| S1 | Observe warm lists on existing Search campaigns | Observation | unchanged | unchanged | unchanged | always, first; gives data for S2–S7 |
| S2 | Costly or generic terms for warm visitors only | Targeting, own campaign | high-CPC generic or category terms too expensive cold | confident, proof-led: installations, payback | longer expert page | high-ticket; list ≥1,000 |
| S3 | Competitor brand terms for warm visitors only | Targeting, own campaign | competitor names | "Still comparing? Here is what you get with us" — never name or criticise a competitor in ad text (trademark rules not verified in Google docs) | comparison table without brand names, or cases | owner decision on competitor bidding |
| S4 | Research queries for warm visitors only | Targeting, own campaign | how to choose, X vs Y, cost, price range, reviews, alternatives | expert, no hard sell | guide, FAQ or case with a short form at the end | long research phase |
| S5 | Broad match for warm visitors only | Targeting, own campaign | core product terms in broad | as S2 | as S2 | conversion-based Smart Bidding already trained on qualified leads; Google recommends Smart Bidding with broad match [GOOGLE:HC-7478529] and evaluates bidding over 30 days with ≥30 conversions [GOOGLE:HC-7065882]; broad-match gate in `google-keywords` |
| S6 | Recency split | Targeting, one campaign per duration | same keywords | different by recency: recent = next step; ~1 month = cases; older = what changed | as S1 or new | each list ≥1,000; shorter lists excluded from longer ones |
| S7 | Hot segment | Targeting, own campaign | core high-intent terms | direct next step | short page: offer + form | `RM_Intent_*` or `CM_OpenDeals` ≥1,000; non-monetary offer |

Typical order for high-ticket B2B lead generation: S1 → S2 → S4 → S3; S5 once Smart Bidding is trained; S6 and S7 rarely reach size [RULE].

## 3. Settings for S2–S7

- Built like the normal Search campaign: structure and bids from `google-campaign-builder`, keywords and negatives from `google-keywords`. The difference is the audience in **Targeting** at campaign level [RULE].
- Search Network only: no search partners, no Display Network or Display Expansion [GOOGLE:HC-9510373] [GOOGLE:HC-7193800].
- AI Max off at launch. Google: AI Max is an optional layer on Search whose search term matching and asset optimization are on by default once enabled and can be switched off [GOOGLE:HC-15910187]. Reason: the list already narrows reach; keep keyword control until qualified-lead data accumulates [RULE].
- Bidding: same family as the cold campaign; on manual CPC, max CPC for S2 clearly above the cold campaign's [RULE]. Smart Bidding definitions [GOOGLE:HC-7065882].
- Budget: enough for at least 5 clicks a day at the expected CPC [RULE].
- One campaign per language and market [RULE]. Name pattern: `Search_RM_S2_Generic_<market>_<lang>` [RULE].
- Exclusion from the cold campaign: needed when keywords overlap (always for S6, and S2–S5 when they share keywords with the cold campaign); not needed for S1 [RULE]. Otherwise the two campaigns compete for the same warm person.
- Ads: adapt the current RSAs to the temperature, don't write from zero. A returning visitor is recognised, not re-introduced; close one objection; nothing negative about competitors. Lengths, pinning, assets and policy → `google-ads-copy` [RULE].
- Landing page options [RULE]:
  - A — a separate page for returning visitors (recognition block, form with ≤3 fields above the fold, proof next to the form) — only when monthly remarketing traffic pays for the developer time;
  - B — a copy of the main page on its own URL, adjusted for warm visitors; the main page stays untouched;
  - C — the existing page, unchanged.

## 4. Launch in waves

- P1 now (S1 plus one targeting strategy at most); P2 after 2–4 weeks; P3 when lists or conversion volume grow [RULE].
- Built paused; the owner approves activation and budget [RULE].
- New lists take 48–72 h to fill [GOOGLE:HC-7476585]; list-based Search campaigns can take days more to start serving (not verified in Google docs). No edits for 7 days except approval checks; first review after 7 days, then monthly [RULE].
