# Negative keywords protocol

Google facts checked 2026-12-06 (`[GOOGLE:…]`, tag → URL in `../../google-ads-audit/references/google-source-map.md`). `[RULE]` = this plugin's practitioner heuristic. Numeric thresholds are practitioner heuristics, not Google benchmarks; amounts in USD.

## 1. How negatives match

- Negatives do not match close variants or other expansions: a negative broad `flowers` blocks "red flowers" but not "red flower" [GOOGLE:HC-2453972]. Google accounts for casing and misspellings itself; you must list synonyms, singular and plural forms and inflected forms, per language [GOOGLE:HC-2453972] [RULE].
- Spellings with diacritics are different negatives: café ≠ cafe. In DE, FR, PL and similar languages enter both forms (illustrative: `österreich` + `osterreich`, `zürich` + `zurich`) [GOOGLE:HC-2453972] [RULE].
- The symbols `&` and `*` are allowed in negatives; `site:`, `-` and `OR` are ignored; words after the 16th in a query are not checked against negatives [GOOGLE:HC-2453972] [GOOGLE:HC-2472708].
- Negative phrase blocks searches containing the words in that order; negative exact blocks only that exact search [GOOGLE:HC-2453972].
- Blocked searches leave no trace you can review (not verified in Google docs), so over-blocking is invisible. That is why every negative passes the tests in §5 [RULE].

## 2. Levels and limits

| Level | Applies to | Limit | Use for |
|---|---|---|---|
| Account-level negatives | all search and shopping inventory in Search, PMax, App, Shopping, Smart and Local campaigns; no close variants [GOOGLE:HC-11396330] | 1,000 per account [GOOGLE:HC-11396330] | universal junk wrong for every campaign, brand included [RULE] |
| Negative keyword lists (shared) | the campaigns each list is applied to | 5,000 keywords per list; 20 lists per account [GOOGLE:HC-2453983] [GOOGLE:HC-6372658] | the main lists in §3 [RULE] |
| Campaign | one campaign | 10,000 per campaign [GOOGLE:HC-6372658] | cross-negatives between campaigns (§6) [RULE] |
| Ad group | one ad group | (not verified in Google docs; the general limit on the limits page is 20,000 targeting items per ad group [GOOGLE:HC-6372658]) | cross-negatives between ad groups (§6) [RULE] |
| PMax campaign-level | Search and Shopping inventory of that PMax; no close variants; lists shareable across PMax | 10,000 per campaign [GOOGLE:HC-15726455] [GOOGLE:HC-16127398] [GOOGLE:HC-14587068] | see `google-pmax` |

- Account-level negatives also hit the brand campaign and PMax: never put a word that appears in a brand, product or positive keyword there [RULE].

## 3. List architecture [RULE]

| List | Content | Applied to |
|---|---|---|
| `NEG_core` | jobs, careers, salary, vacancy, internship; download, pdf, manual, wiki; diy, homemade, how to make; course, training, certification (if not offered); free (only if there is no free first step — a free demo or quote can bring good buyers) | all campaigns (or account level if truly universal) |
| `NEG_wrong_buyer` | consumer wording: for home, personal, for myself, gift, cheap, best price for home — mostly as phrase, because single words like "home" can belong to business terms | non-brand |
| `NEG_wrong_offer` | what is not sold: used, second hand, refurbished, rental, hire, lease (only if not offered), repair, spare parts, other product categories, the consumer service instead of the equipment | non-brand |
| `NEG_competitors` | competitor brand and product names | all except a competitor campaign; detach to start one |
| `NEG_geo_<market>` | other countries, regions, cities, nationalities and languages that belong to other markets | each market's campaigns; edit when expanding |
| `NEG_brand` | own company, brand and product-line names | non-brand Search campaigns |
| `NEG_ngram_<market>` | single words and short fragments from the periodic n-gram pass (`google-search-terms.md` §3), broad match | that market's non-brand campaigns; reviewed as a set |

- Names in Latin script, no health words [RULE].
- Build lists for each language separately; never translate a list without a native check [RULE].
- Add accented and plain spellings for languages with diacritics (`NEG_geo_DE`: `österreich` and `osterreich`) [GOOGLE:HC-2453972] [RULE].

## 4. Match type of each negative [RULE]

- **Default: one word, broad** — when nobody who types that word is a buyer (jobs, free, diy).
- **Phrase** — when each word is fine alone but the combination is wrong (illustrative: `"for home"`, `"massage near me"`).
- **Exact** — to block one search without touching longer ones, e.g. (illustrative) a bare head term that brings mostly consumers, `[massage roller]`, while `"commercial massage roller"` keeps running.
- Never block with broad a word that also appears in any positive keyword. When adding from the search terms report, check the match type the dialog proposes and set it on purpose.

## 5. Three tests before a negative goes live [RULE]

1. **Buyer test:** could a real target buyer type this word while looking for what we sell? Yes → no broad negative; narrow to phrase or exact, or skip.
2. **Trade-meaning test:** does the word have a specific meaning in this industry (a model name, a technical term, a buyer type)? Unsure → ask the owner.
3. **Overlap test:** does the negative, or its stem, appear in a positive keyword, brand or product name? Yes → reject or narrow.

Final question for every word: "Am I fine with nobody who types this ever seeing our ad?" Not sure → Block B (owner decides). AI drafts the list; a person who knows the niche approves it; no generic lists from the internet [RULE].

## 6. Cross-negatives

- **Between ad groups (same campaign):** when the search terms report shows queries landing in the wrong group, add the other group's core keywords as **exact** negatives at ad-group level so the query reaches the most relevant ad [RULE]. Google already prefers an identical exact keyword and the more relevant ad group [GOOGLE:HC-7478529], so add cross-negatives only where the report shows wrong routing; never with broad [RULE].
- **Brand ↔ non-brand:** `NEG_brand` on non-brand campaigns [RULE].
- **Between markets / languages:** `NEG_geo_<market>` per campaign; the same keyword in two campaigns of the same market and language makes them compete — avoid, or cross-negate in exact [RULE].
- **Test vs proven campaign:** a keyword under test lives only in the test campaign; add it as an exact negative in the proven one while the test runs [RULE].
- **Search vs PMax:** exact keywords identical to the query win over PMax; phrase, broad (AI Max included) and PMax search themes share priority only when each matches the query; otherwise the matching PMax theme wins, and a keyword can also lose traffic to PMax when the campaign is budget-limited, the keyword has "Low search volume" status or its ads are disapproved [GOOGLE:HC-7478529]. Keep brand in Search with PMax brand exclusions [GOOGLE:HC-14505308] (new Search brand lists need AI Max; without it `NEG_brand` is the only guard on non-brand Search, `google-match-structure.md` §6); PMax negatives in `google-pmax` [GOOGLE:HC-15726455].

## 7. Attach plan (pre-launch) [RULE]

1. Inputs: final keyword plan, not-offered list, competitor decision, markets and languages.
2. Generate per axis (§3) and per language; add synonyms, singular/plural and diacritic variants; run §5; owner review.
3. Output the table (`List | Level | Negative | Match | Axis / reason | Tests 1-2-3`) + Block B.
4. Every campaign in the build checklist names the lists it must carry; check after creation that each list is applied — a list works only on the campaigns it is applied to; only account-level negatives apply everywhere on their own [GOOGLE:HC-7102995] [GOOGLE:HC-2453983].
5. Log date, list and count of every addition so a bad negative can be found and removed fast.
