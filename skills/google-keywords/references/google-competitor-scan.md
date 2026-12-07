# Competitor scan before launch (optional)

Own method, no Google statements except where tagged (`[GOOGLE:…]`, tag → URL in `../../google-ads-audit/references/google-source-map.md`). `[RULE]` = this plugin's practitioner heuristic. How Google's ad-library tools work and which filters they offer: check in the tool itself; nothing below depends on a specific filter.

## 1. When and what for [RULE]

- Once per launch, before seeds and ad copy, for one product × one market × one language. About an hour, not a project.
- Goal: calibrate to the niche (what offers, claims and prices competitors show, and what none of them says), not copy them. The output feeds seeds (`google-keyword-research.md` §2), the competitor-bidding decision, and the angles in `google-ads-copy`.
- No client data (prices, customers, margins, names) goes into any external research prompt or tool [RULE].

## 2. Steps [RULE]

1. **Own searches.** In the target market and language, run the core transactional queries a buyer would type; use a fresh or private browser session and the target location. Note which advertisers appear, how often, and the ad wording. Do not click ads.
2. **Ad library.** Look up each advertiser in Google's Ads Transparency Center (a public tool; check in the tool which filters it offers, e.g. region, format, dates). Record what is running now and what has run for a long time.
3. **Landing pages.** Open each landing page once and note the promise, price signals, form length, proof elements and what is missing.
4. **Fill the table** below; stop after 5–8 advertisers.

| Advertiser | Positioning | Offer / first step | Price signals | Creative formats seen | Landing page notes | Weak spot |
|---|---|---|---|---|---|---|

## 3. Reading it [RULE]

- Many active ads, or ads that have run for a long time, suggest an offer that works for them: an inference, not a fact.
- Banner or video ads from an advertiser you only met in Search suggest they run remarketing or Display: an inference; confirm only if the tool shows it.
- A claim all competitors repeat is table stakes; a gap none covers is a candidate angle, to test with a qualifying ad (`google-ads-copy`), not to assume.
- Rival brand names found here go to the owner as a decision; until then they sit in `NEG_competitors` (`google-negatives.md` §3). Putting a competitor's trademark in ad text can be restricted on the owner's complaint [GOOGLE:POL-6118].
- Output: the filled table, 3–5 bullets "what to copy in structure, what to avoid, what to test", and the new seeds. Dates of the scan go in the file.

## 4. After launch: auction insights [RULE]

The scan above is a one-off; once the campaign runs, the auction insights report shows who actually competes in your auctions (report and column names: check in the account).
- Read it weekly for the first month, then monthly, segmented by week, on the core non-brand campaign and on the brand campaign.
- New domain appearing → open its ads and landing page (steps 2–3 above) and note what changed.
- High overlap rate together with a high "position above" rate → that competitor bids or budgets more on your core queries; check whether it coincides with your rising CPC or falling impression share before touching bids.
- A competitor's impression share dropping to zero for days often means its budget ran out or it paused; do not raise bids to "take the gap" without the owner's yes.
- Competitors on your brand campaign → brand policy in `google-campaign-builder` (types §3).
