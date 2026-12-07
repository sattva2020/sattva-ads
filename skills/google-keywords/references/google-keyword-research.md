# Keyword research: seed → semantic core

Google facts checked 2026-12-06 (`[GOOGLE:…]`, tag → URL in `../../google-ads-audit/references/google-source-map.md`). `[RULE]` = this plugin's practitioner heuristic. Numeric thresholds are practitioner heuristics, not Google benchmarks; amounts in USD.

## 1. Goal and context

- The aim is not a long list. It is the smallest set of searches that covers how a ready business buyer asks for this product. For one product in one market that is usually one to three dozen keywords; more comes later from the search terms report, not from guessing [RULE].
- Before any seed: confirm the buyer types (e.g. studio owner, clinic manager, hotel spa director, distributor), the price band, the landing page per language, the free first step if any, and the **not-offered list** [RULE].
- Optional: a short competitor scan before seeds ([google-competitor-scan](google-competitor-scan.md)); it feeds vocabulary and offers, never replaces the owner's decision on bidding on competitors [RULE].
- AI speeds up seed generation and clustering; it does not know local market vocabulary and it invents numbers. Argue with its output, ask it to redo weak parts, and let the owner make the calls [RULE].

### A core high-intent keyword passes four tests [RULE]

| Test | Pass |
|---|---|
| Intent | the person wants to buy, price, source or compare this kind of equipment for a business — not use a service, learn, or get a job |
| Buyer fit | wording points to a business buyer or is neutral; consumer wording fails |
| Demand | Keyword Planner shows searches in this market (not zero). "No data" is not "no demand": Planner returns nothing for very rare queries and for sensitive topics such as health [GOOGLE:HC-7337243]; then judge by sales vocabulary and, later, search terms |
| Answerable | one ad and one landing page in that language can answer it in one step |

"Low search volume" is a status a keyword gets in the account (global volume over 12 months; the keyword then does not serve), not a value Planner shows; check it after upload (`google-match-structure.md` §8) [GOOGLE:HC-2616014].

Cost is not a pass/fail test at this stage: a high top-of-page bid stays in the list and is resolved against the max CPC in `google-campaign-builder` ("may show rarely") [RULE].

## 2. Seeds on intent axes (B2B, high ticket) [RULE]

Ask the AI for seeds per axis and per product, then cut. Examples are illustrative for the fictional advertiser in `profiles/example.md` (a massage roller sold to studios), shown in English for readability.

| Axis | Illustrative seeds | Default |
|---|---|---|
| Category + commercial modifier | commercial massage roller, professional massage roller machine | keep |
| Buyer type | massage roller for physiotherapy studio, equipment for beauty studio | keep |
| Transaction | massage roller price, buy massage roller machine, massage roller supplier, manufacturer, wholesale, distributor | keep (strongest) |
| Model / spec / technology | product category and technical terms buyers use in quotes | keep |
| Business outcome (not health) | add-on treatment equipment for studios, new revenue service for spa | test |
| Comparison | best commercial massage roller, X vs Y | test with a qualifying ad (§5) |
| Competitor brands | names of rival products | only after an owner decision; own campaign or ad group |
| Consumer / pain wording | massage roller for home, roller for cellulite | out (wrong buyer; health-claim risk §7) |

- Mix: mostly 3+ word commercial phrases; only a few 1–2 word head terms, and those in phrase or exact match only [RULE].
- Mine the buyer's own words: sales calls, quote requests and emails often use different terms from the owner's catalogue. Add those words as seeds [RULE].
- No years, no own brand in non-brand seeds (brand goes to its own campaign), no city names unless buyers search that way [RULE].

## 3. Keyword Planner step (the user runs it)

- Per target **location**, paste the seeds, export CSV with average monthly searches, competition and the top-of-page bid range. Record date, location, language and network settings next to the file [RULE].
- What the numbers are: average monthly searches are for the keyword and its close variants, in the chosen location and network, over 12 months, rounded, "regardless of language" [GOOGLE:HC-3022575]. Choosing a language does not split the volume: in bilingual markets (e.g. Canada EN/FR, Switzerland, Belgium) both languages show the same figure, so do not read it as per-language demand. The same figure applies whether you later add the keyword as broad, phrase or exact [GOOGLE:HC-3022575].
- Top-of-page bid low / high are bids (20th and 80th percentile of what advertisers paid for top-of-page over the last 30 days), not click prices; do not average them into a CPC [GOOGLE:HC-3022575].
- Limits: a keyword is up to 80 characters and 10 words; keyword ideas are not available in an account without payment details; forecasts refresh daily on the previous 7–10 days of data [GOOGLE:HC-7337243] [GOOGLE:HC-3022575]. A new account's forecast is built on averages of other advertisers, so treat it as a rough guide [GOOGLE:HC-3022575].
- Gaps: very rare keywords "aren't discoverable or forecastable", and sensitive categories such as health often return no ideas or forecast [GOOGLE:HC-7337243]. If the CSV is empty for those terms, record "no data (tool limit)", do not fill numbers, and carry on with sales vocabulary; check real demand in the search terms report after launch [RULE].
- How to run it [RULE]: set location and language on every run (the tool starts from the account's country, and the forecast tab can reset them); enter 10–20 short seed phrases per run, without nesting one inside another; no site URL and no competitor brands in the seeds (they skew ideas toward that site or brand); for a narrow product line use "only this page" on its own landing page instead of the whole site.
- Check the export before use [RULE]: identical volumes on several variants (the volume covers the keyword and its close variants [GOOGLE:HC-3022575], so the same number repeats — count it once); number format (thousand separators and decimals parsed as numbers, not text); monthly columns for seasonality; drop seeds under ~20 searches a month for the forecast (keep them as keywords if the intent is strong).
- Stop and wait for the CSV. Never fill volumes from AI or memory [RULE].

## 3a. Keyword data from an SEO tool [RULE]

If the site already has an SEO tool or a keyword-data API, reuse it before asking the user to run Planner by hand.

- **Counts as Planner data** when the export names Google Ads / Keyword Planner as the source, plus location, language and fetch date. Same reading as §3: volume is not split by language, rare and health-adjacent terms come back empty. Volumes the tool estimates from its own model (clickstream, SERP data) are "third-party estimate": show them, but do not use them for the demand test in §1.
- **Cost columns:** name each column as the tool names it. Prefer top-of-page bid low / high when the export has them; a single "CPC" column is the tool's own figure, not a click price you can bid on.
- **Freshness:** data older than 3 months, or from another location or language, is pulled again before the plan.
- **Seeds:** the landing page's core / target queries and the Search Console queries it already gets are real searcher wording. They still pass the four tests in §1; informational SEO queries stay out of lead-gen Search (§5).
- **Negatives:** the SEO tool's irrelevant-word list is a source of candidates, never a list to paste. Each word goes through the three tests in `google-negatives.md` §5: a word irrelevant for organic pages can be a buying word in ads, and the other way round.
- **Organic rank is not a reason to drop a keyword.** Whether to pay for a query the site already ranks for is the owner's call, after search terms data.

## 4. Filter, cluster, choose [RULE]

1. Drop: zero volume in the target market (but not "no data" for rare or health-adjacent terms, §3); wrong language; off-topic; consumer-only, jobs, training, DIY, free, used or rental terms when those are on the not-offered list. Put each dropped theme into the negatives input (`google-negatives.md` §3). Before launch, split the whole Planner export into 1- and 2-word fragments and sum volume per fragment: fragments with wrong intent are negative candidates long before the search terms report exists; for an export in a language the owner does not read, add a translation column (a spreadsheet translate function is enough) and let the owner mark the fragments. Every candidate still passes the three tests (`google-negatives.md` §5).
2. Keep high-competition and high-bid terms; flag them, do not drop them.
3. Cluster the rest by intent: transactional (buy, price, quote, supplier) · commercial investigation (best, compare, types) · informational (what is, how does) · navigational (brand names) · wrong buyer · wrong offer.
4. Ask the owner up to five closed questions of the form "people search for <theme>. Can you serve it? yes / no". No → negative; yes → keep.
5. Core set = transactional + buyer-type terms that pass §1. Commercial-investigation terms go to a separate, smaller ad group or wait for search terms evidence. Informational terms stay out of lead-gen Search (§5).
6. Hand the clusters to `google-match-structure.md` §4 for ad groups.

## 5. Ads in AI Overviews and zero-click

What Google says about ads in AI answers [GOOGLE:HC-18826097]:
- Search, Shopping and PMax campaigns take part automatically; there is no opt-out.
- Exact and phrase keywords show only for searches with direct commercial intent and are not eligible for contextual matching; broad match, AI Max and PMax can show in both ways.
- Negative keywords keep working. Statistics are included in the normal reports in aggregate; there is no separate AI Overviews segment.
- Ads inside AI Overviews and AI Mode run only in English and only in listed countries (US, CA, AU, IN, NZ and others; check the page for the current list; do not assume EEA markets). Ads above and below AI Overviews show in all countries.

Consequences [RULE]:
- A phrase + exact campaign knowingly stays out of contextual matching in AI answers. That is a trade-off, not a fault; the broad-match gate (`google-match-structure.md` §2) decides, not the wish to appear in AI answers.
- You cannot isolate AI Overviews results in reports; judge by qualified leads and cost per qualified lead at campaign level.

Practitioner heuristics (not Google statements) [RULE]:
- Informational searches lose the most clicks to AI answers; transactional and brand searches the least; comparisons sit in between. Do not build lead-gen Search on informational keywords.
- Fewer clicks on the remaining commercial terms can mean better-qualified clicks: compare weeks and months on qualified leads and cost per qualified lead, not clicks, impressions or CTR. Falling clicks with steady qualified leads is not a fault; do not "repair" a trained campaign for it.
- When cost per qualified lead holds but volume stops growing with budget, Search has hit its ceiling → other channels (`google-remarketing`, `google-campaign-builder`), not more broad keywords.
- Being cited inside AI answers is an organic discipline outside this skill.

## 6. Multi-language and multi-market

- Language targeting: Google infers the languages a user understands; from September 2026 the campaign language setting is removed for Search and the Search part of PMax, and ads match on the ad's language, with ads in the query's language preferred [GOOGLE:HC-1722078]. So keyword language, ad language and landing-page language must be the same; keep one campaign (or at least one ad group) per language for budget, landing page and reporting — not because of a language setting [RULE].
- A user who understands several languages can see an ad that is not in the language of the query. An English ad group in a German market will therefore receive German queries from people who also read English: read its search terms with that in mind, and keep the landing page in the ad's language [GOOGLE:HC-1722078] [RULE].
- Research each market natively: run Keyword Planner with that location (and language, knowing it does not split volume, §3), translate the buyer's intent rather than the words, and have a native speaker check the final list [RULE].
- Trade vocabulary differs by country; a literal translation of the home-market list misses the terms local buyers use [RULE].
- English keywords in a non-English market: separate ad group with English ads and an English landing page; judge on qualified leads like any other group [RULE].
- Positive phrase and exact keywords match by meaning [GOOGLE:HC-7478529], but negatives do not match close variants [GOOGLE:HC-2453972]: for negatives list synonyms and singular/plural forms, and in languages with diacritics (DE, FR, PL) both the accented and the plain spelling (`google-negatives.md` §1). Casing and misspellings need no extra entries.
- A new market or language is new research and a new ROI check, never a copied campaign with swapped geo [RULE].
- Place names of other markets go to a per-campaign geo negative list so markets stay apart (`google-negatives.md` §3) [RULE].

## 7. Health and claim words

- Keywords naming conditions, diseases or treatment results attract patients and consumers instead of business buyers and pull ads and pages toward claims covered by the healthcare and unreliable-claims policies [GOOGLE:POL-176031] [GOOGLE:POL-15936857] [RULE].
- Ads framed around chronic health conditions fall into the Health sensitive interest category, where remarketing and Customer Match audiences are not allowed [GOOGLE:POL-16701855]; keep keywords on equipment and business terms [RULE].
- Keyword Planner often returns nothing for health-related terms (§3): an empty row there is a tool limit, not proof that nobody searches [GOOGLE:HC-7337243].
- A condition word stays only after an owner decision and a policy check in `google-ads-copy`; restricted wording from the profile `## Compliance` is never a keyword [RULE].
