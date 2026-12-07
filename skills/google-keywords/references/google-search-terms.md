# Search-terms review routine

Google facts checked 2026-12-06 (`[GOOGLE:…]`, tag → URL in `../../google-ads-audit/references/google-source-map.md`). `[RULE]` = this plugin's practitioner heuristic. Numeric thresholds are practitioner heuristics, not Google benchmarks; amounts in USD.

## 1. Cadence [RULE]

| Phase | How often | Period reviewed |
|---|---|---|
| Launch week (days 1–7) | daily | yesterday |
| Weeks 2–4; or 1–2 weeks after broad match, AI Max search term matching, a new ad group or a new market | weekly, same weekday | last full week Mon–Sun |
| Stable: two weekly reviews in a row add nothing material | monthly, first working days | previous month |
| Qualified leads drop suddenly | at once | before vs after; check recent negatives and keyword changes first |

- Scope: few campaigns on one topic → one account-wide report; different topics or markets → per campaign [RULE].
- At least once a quarter the owner reads the terms personally: they spot demand for products or services worth adding, which an outside reviewer would only block [RULE].

## 2. Export

- Columns: search term, match type, campaign, ad group, keyword, impressions, clicks, CTR, cost, avg. CPC, conversions (primary = qualified lead), cost / conversion, all conversions (to see raw leads, which are secondary) [GOOGLE:HC-11461796]. Export CTR ready-made; do not ask the model to compute it [RULE].
- The Keyword column is hidden by default: add it. Queries from search partners look different; segment by network before judging them [GOOGLE:HC-2472708].
- With AI Max: keep the "AI Max" match type value and the source column (broad expansion vs keywordless); the search term + headline + URL report shows which ad and page served each query [GOOGLE:HC-15910187].
- **Hidden queries:** the report omits queries with too little volume to keep within Google's privacy standards; search terms insights group them into topics or "other queries" (topic labels use about 56 days of data) [GOOGLE:HC-2472708] [GOOGLE:HC-11127882]. In a niche B2B account a noticeable share of spend can sit there. Sum the report's cost and compare it with the campaign total; state the gap in the review and read the insights topics too. N-gram results cover only the visible part [RULE].
- PMax has its own search terms report (data from March 2023; no store visits or sales) and search terms insights [GOOGLE:HC-16327396]; review it with the same steps, act through PMax negatives or brand exclusions (`google-pmax`).
- Size: if the export is too large to read whole, filter clicks ≥ 1, then ≥ 2; say which filter was used [RULE].
- Conversion lag: qualified leads are imported days after the click. Judge terms on conversions only for days older than the usual click → qualified delay from the profile `## Business`; newer days are judged on intent alone [RULE].

## 3. Analysis steps (AI drafts, a human approves) [RULE]

1. Read context: positive keywords, not-offered list, free first step yes/no, target cost per qualified lead, max CPC, markets and languages.
2. Check the file: columns present, period, row count, filter used, report total vs campaign total (hidden queries, §2).
3. Ask one closed question: list the themes found and ask "which of these do you not offer?".
4. N-gram waste: split terms into 1-, 2- and 3-word fragments; sum cost, clicks and conversions per fragment. Anchor on the client's own target cost per qualified lead, not on invented thresholds: a fragment that spent ≥ 1× target with no qualified lead, or ≥ 0.5× with clearly wrong intent, is a negative candidate. Run the full n-gram pass every 1–2 months on 1–3 months of data (weekly reviews are too small for it). Negatives found this way are single words or short fragments in broad match, kept in their own list (e.g. `NEG_ngram_<market>`) so they can be reviewed and rolled back as a set. The reverse signal matters too: a fragment with a high conversion rate on little volume is an expansion candidate (§5).
5. Classify each term: **negative** (wrong buyer, wrong offer, jobs, informational, other market or language) · **keep** · **expand** (relevant demand not covered, §5) · **watch** (too little data).
6. For each negative: word vs phrase vs exact (`google-negatives.md` §4), all word forms, the three tests (§5 there), target list.
7. Output: Block A paste-ready negatives per list · Block B borderline for the owner · Block C expansion signals · change-log line.
8. A person adds the negatives and logs date, list and count. AI output never goes in unchecked.

## 4. Reading the signals [RULE]

| What the terms show | Likely cause | Action |
|---|---|---|
| Consumer wording (home, personal, near me) | non-brand keywords too short or broad | `NEG_wrong_buyer`; tighten head terms to exact |
| Other countries, cities or languages | geo or language leakage | `NEG_geo_<market>`; check location settings in `google-campaign-builder` |
| Own brand in non-brand | `NEG_brand` missing or not applied | apply it |
| Query served by the wrong ad group | overlapping groups | ad-group cross-negatives (`google-negatives.md` §6) |
| Queries in another language than the ad group | multilingual users can see ads not in their query language [GOOGLE:HC-1722078] | judge by intent; add the query-language negative only if the landing page cannot serve it |
| Variants of an exact keyword | expected: exact means "same meaning or intent" [GOOGLE:HC-7478529] | judge by intent, not by spelling |
| Many terms from the "AI Max" source with no qualified leads | search term matching before the gate | switch it off for that ad group (owner's yes) |
| Jobs, training, downloads | `NEG_core` gaps | add, with all forms |

## 5. Expansion signals [RULE]

- Relevant terms with clicks or conversions that no keyword covers → add as phrase (+ exact copy if strong) to the matching ad group, or propose a new ad group when the intent needs its own ad and page.
- Batch additions into one weekly change [RULE]; adding keywords starts a "Learning" status on Smart Bidding (up to 7 days, ads keep serving) [GOOGLE:HC-13020501].
- Repeated demand for something not offered → report it to the owner as a business signal before blocking it.
- After a drop in qualified leads, undo the most recent negatives and keyword changes first, then re-check over the next full week.
