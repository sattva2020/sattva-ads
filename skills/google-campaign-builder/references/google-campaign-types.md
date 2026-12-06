# Campaign types, launch order, brand campaign, precise Search architecture

Google facts checked 2026-12-06 (`[GOOGLE:…]`, tag → URL in `../../google-ads-audit/references/google-source-map.md`). `[RULE]` = practitioner heuristic; numeric thresholds are practitioner heuristics, not Google benchmarks.

## 1. Type chooser for high-ticket B2B leads

| Type | What Google says it is | For B2B leads at launch | Owner skill |
|---|---|---|---|
| Search | text ads for people actively searching; suits leads and longer sales cycles [GOOGLE:HC-2567043] | **start here**: brand + one tight non-brand campaign | this skill, `google-keywords` |
| Performance Max | one goal-based campaign across all Google inventory; audience signals are suggestions, not targeting [GOOGLE:HC-10724817] [GOOGLE:HC-14587068] | later, only with offline qualified-lead conversions and steady volume | `google-pmax` |
| AI Max for Search | an optimization layer on a Search campaign, not a campaign type; broad + keywordless matching and asset optimization [GOOGLE:HC-15910187] | off at launch (§6) | `google-pmax` |
| Demand Gen | YouTube, Discover, Gmail and Display Network [GOOGLE:HC-13695777]; min USD 5/day, for Target CPA daily budget ≥ 10 × target [GOOGLE:HC-13695777] | remarketing / awareness after Search works; sensitive categories may be restricted [GOOGLE:POL-143465] | `google-remarketing` |
| Display | being folded into Demand Gen; new Display campaigns later only inside Demand Gen [GOOGLE:HC-17051545] | not a standalone launch type | `google-remarketing` |
| Video | YouTube formats (skippable, non-skippable, bumper, in-feed, Shorts) [GOOGLE:HC-6340491]; Video action campaigns upgraded to Demand Gen [GOOGLE:HC-15110871] | remarketing or awareness, never the first campaign | `google-remarketing`, `google-ads-copy` |
| Shopping, App | product feed / app installs [GOOGLE:HC-2567043] | not for B2B lead gen | — |

Health-related products: advertiser-curated audiences (remarketing, Customer Match, lookalikes) are not allowed for ads in the "Health" sensitive category [GOOGLE:POL-16701855] — decide this before planning any audience-based type [RULE].

## 2. Launch order

1. **Brand Search** (if anyone searches the name) — cheapest qualified traffic and first conversions for the account [RULE].
2. **Non-brand Search, precise** — one product × one market, phrase + exact keywords, Manual CPC [RULE].
3. **Search remarketing / audiences in Observation** once lists fill [GOOGLE:HC-7365594] → `google-remarketing`.
4. **Demand Gen / Video remarketing** when Search brings qualified leads at or below the allowed cost [RULE].
5. **Performance Max or AI Max** only when: offline qualified-lead conversions flow for ≥ 4 weeks, the Search campaign is on Smart Bidding (bidding §5), and the owner accepts less control → `google-pmax` [RULE].

Never start with PMax, Display or "Maximize clicks" on a new account: they spend before there is a signal to learn from [RULE].

## 3. Brand campaign

| Setting | Value | Source |
|---|---|---|
| Name | `Search · Brand · <market> · <lang>` | [RULE] |
| Keywords | brand and product names, common misspellings; phrase + exact | [RULE] |
| Negatives in non-brand campaigns | the brand terms (or brand exclusions) so brand clicks stay in the brand campaign | [RULE] [GOOGLE:HC-14505308] |
| Bid strategy | Target impression share, top of page, ~100 %, **with a max CPC cap**; or Manual CPC if competitors bid far above you or the name is a common word | [RULE]; Target impression share is not a Smart Bidding strategy [GOOGLE:HC-6167148] |
| Max CPC cap | ≤ allowed CPC from the unit-economics gate | [RULE] |
| Daily budget | enough for ~5–10 clicks at the cap | [RULE] |
| Ads | headline 1 = company / product name, headline 2 = "official site" type trust line, headline 3 = core offer; pinning only for text that must always show | [RULE] [GOOGLE:HC-7684791] |
| Competitors on your name | bidding on another's trademark as a keyword vs using it in ad text: trademark policy is not in the docs sheet (not verified in Google docs) | — |

No brand searches yet → the brand campaign is a cheap rehearsal of the build; keep the budget minimal [RULE].

## 4. Precise non-brand Search architecture

- **One campaign per** product × market × ad language. A new campaign needs one of these reasons: different budget owner/amount, different geography, different language, test vs working campaign, different bid strategy, brand vs non-brand [RULE].
- Do not split so far that a campaign starves: a campaign that will not reach a few primary conversions a month gets merged, not split [RULE].
- **Ad groups** = meaning clusters of the keyword map from `google-keywords`: usually 1–6 per campaign, ≥ 3 keywords each, one ad must fit every keyword in the group; no one-keyword ad groups, no 50-keyword buckets [RULE].
- **Keywords at launch:** a short list of high-intent terms (usually 3–30), phrase match, plus exact copies of the 1–3 hottest per group; no broad match [RULE]. Google: broad is the default and Smart Bidding is "critical" with broad [GOOGLE:HC-7478529] — that is why broad waits for Smart Bidding (bidding §6).
- **Tests** (new product, new offer, new setting) run in a separate test campaign, never inside the working one [RULE].
- Naming: `Search · <Brand|Product> · <market> · <lang>`; ad groups 2–5 words naming the cluster [RULE].

## 5. Launch settings

| Setting | At launch | Google's position | Source |
|---|---|---|---|
| Search partners | off | the checkbox exists on campaign creation; default state not stated | [RULE] [GOOGLE:HC-9510373] |
| Display Network / Display Expansion | off / not added | from October 2026 replaced by channel priority tiers; from February 2027 Search campaigns with Display Expansion switch automatically — confirm Display is not added | [RULE] [GOOGLE:HC-7193800] |
| AI Max | off | optimization layer; its features are on by default once enabled | [RULE] [GOOGLE:HC-15910187] |
| Broad-match keywords | none | broad is the default match type | [RULE] [GOOGLE:HC-7478529] |
| Location option | Presence | default and recommended is "Presence or interest"; Presence suggested when you only want people physically there | [RULE] [GOOGLE:HC-1722038] |
| Conversion goal | primary action only | account defaults apply to all campaigns unless campaign-specific goals are set | [GOOGLE:HC-4677036] [GOOGLE:HC-9143218] |
| Audience segments | none, or Observation only | Observation does not limit reach | [GOOGLE:HC-7365594] |
| Lead form, call and message assets | not at launch (the website form feeds the CRM and offline import) | lead forms can be added to Search and PMax | [RULE] [GOOGLE:HC-9423234] |
| Automatically created assets | off (location of the toggle not verified in Google docs) | — | [RULE] |
| Auto-apply recommendations | off | optional feature; does not raise budget | [RULE] [GOOGLE:HC-10279006] |
| Seasonality adjustments, data exclusions | none at launch | only for major expected changes / tracking outages | [GOOGLE:HC-10369906] [GOOGLE:HC-10370710] |

## 6. AI Max: when to reconsider

AI Max adds broad and keywordless matching plus text customization and Final URL expansion [GOOGLE:HC-15910187]. Google says it "won't be effective" if the campaign is limited by budget, and text matching / URL expansion need conversion-based Smart Bidding [GOOGLE:HC-15909989]. Brand inclusions are moving into AI Max [GOOGLE:HC-13721847]. Reconsider only when all hold [RULE]:
- the campaign runs on Maximize conversions / Target CPA trained on qualified leads;
- it is not limited by budget;
- landing pages work as dynamic landing pages [GOOGLE:HC-15910187];
- exact copies of key keywords exist to keep their priority [GOOGLE:HC-15910187];
- the owner approves it as a separate, reversible test with a review date.
Design and review → `google-pmax`.
