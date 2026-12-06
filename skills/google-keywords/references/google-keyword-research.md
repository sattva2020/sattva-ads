# Keyword research: seed → semantic core

Google facts checked 2026-12-06 (`[GOOGLE:…]`, tag → URL in `../../google-ads-audit/references/google-source-map.md`). `[RULE]` = this plugin's practitioner heuristic. Numeric thresholds are practitioner heuristics, not Google benchmarks; amounts in USD.

## 1. Goal and context

- The aim is not a long list. It is the smallest set of searches that covers how a ready business buyer asks for this product. For one product in one market that is usually one to three dozen keywords; more comes later from the search terms report, not from guessing [RULE].
- Before any seed: confirm the buyer types (e.g. studio owner, clinic manager, hotel spa director, distributor), the price band, the landing page per language, the free first step if any, and the **not-offered list** [RULE].
- AI speeds up seed generation and clustering; it does not know local market vocabulary and it invents numbers. Argue with its output, ask it to redo weak parts, and let the owner make the calls [RULE].

### A golden keyword passes four tests [RULE]

| Test | Pass |
|---|---|
| Intent | the person wants to buy, price, source or compare this kind of equipment for a business — not use a service, learn, or get a job |
| Buyer fit | wording points to a business buyer or is neutral; consumer wording fails |
| Demand | Keyword Planner shows searches in this market + language (not zero, not only "low search volume") |
| Answerable | one ad and one landing page in that language can answer it in one step |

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

- Per target **location + language** pair, paste the seeds, export CSV with average monthly searches, competition and the top-of-page bid range. Record date, location, language and network settings next to the file [RULE].
- Stop and wait for the CSV. Never fill volumes from AI or memory [RULE].
- Planner request limits and UI steps: (not verified in Google docs) — follow what the UI shows.

## 4. Filter, cluster, choose [RULE]

1. Drop: zero volume in the target market; wrong language; off-topic; consumer-only, jobs, training, DIY, free, used or rental terms when those are on the not-offered list. Put each dropped theme into the negatives input (`google-negatives.md` §3).
2. Keep high-competition and high-bid terms; flag them, do not drop them.
3. Cluster the rest by intent: transactional (buy, price, quote, supplier) · commercial investigation (best, compare, types) · informational (what is, how does) · navigational (brand names) · wrong buyer · wrong offer.
4. Ask the owner up to five closed questions of the form "people search for <theme>. Can you serve it? yes / no". No → negative; yes → keep.
5. Golden set = transactional + buyer-type terms that pass §1. Commercial-investigation terms go to a separate, smaller ad group or wait for search terms evidence. Informational terms stay out of lead-gen Search (§5).
6. Hand the clusters to `google-match-structure.md` §4 for ad groups.

## 5. AI Overviews and zero-click [RULE]

The docs sheet holds no Google statement on AI Overviews and ads; everything here is a practitioner heuristic (not verified in Google docs).

- Informational searches lose the most clicks to AI answers; transactional and brand searches the least; comparisons sit in between. Do not build lead-gen Search on informational keywords.
- Fewer clicks on the remaining commercial terms can mean better-qualified clicks: compare weeks and months on qualified leads and cost per qualified lead, not clicks, impressions or CTR. Falling clicks with steady qualified leads is not a fault; do not "repair" a trained campaign for it.
- When cost per qualified lead holds but volume stops growing with budget, Search has hit its ceiling → other channels (`google-remarketing`, `google-campaign-builder`), not more broad keywords.
- Being cited inside AI answers is an organic discipline outside this skill.

## 6. Multi-language and multi-market

- Language targeting: Google infers the languages a user understands; from September 2026 the campaign language setting is removed for Search and the Search part of PMax, and ads match on the ad's language [GOOGLE:HC-1722078]. So keyword language, ad language and landing-page language must be the same; keep one campaign (or at least one ad group) per language for budget, landing page and reporting — not because of a language setting [RULE].
- Research each market natively: run Keyword Planner with that location and language, translate the buyer's intent rather than the words, and have a native speaker check the final list [RULE].
- Trade vocabulary differs by country; a literal translation of the home-market list misses the terms local buyers use [RULE].
- English keywords in a non-English market: separate ad group with English ads and an English landing page; judge on qualified leads like any other group [RULE].
- Positive phrase and exact keywords match by meaning [GOOGLE:HC-7478529], but negatives do not match close variants [GOOGLE:HC-2453972]: in inflected languages list every form of each negative (`google-negatives.md` §1).
- A new market or language is new research and a new ROI check, never a copied campaign with swapped geo [RULE].
- Place names of other markets go to a per-campaign geo negative list so markets stay apart (`google-negatives.md` §3) [RULE].

## 7. Health and claim words

- Keywords naming conditions, diseases or treatment results attract patients and consumers instead of business buyers and pull ads and pages toward claims covered by the healthcare and unreliable-claims policies [GOOGLE:POL-176031] [GOOGLE:POL-15936857] [RULE].
- Ads framed around chronic health conditions fall into the Health sensitive interest category, where remarketing and Customer Match audiences are not allowed [GOOGLE:POL-16701855]; keep keywords on equipment and business terms [RULE].
- A condition word stays only after an owner decision and a policy check in `google-ads-copy`; restricted wording from the profile `## Compliance` is never a keyword [RULE].
