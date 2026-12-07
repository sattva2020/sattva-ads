# Geo, budgets, bid strategies, Smart Bidding ladder, scaling

Google facts checked 2026-12-06 (`[GOOGLE:…]`, tag → URL in `../../google-ads-audit/references/google-source-map.md`). `[RULE]` = practitioner heuristic; numeric thresholds are practitioner heuristics, not Google benchmarks.

## 1. Geo selection (priority markets)

- Never target "all countries and territories"; pick countries by hand [RULE].
- In a large, expensive market do not start with the whole country: start where buyers concentrate and the budget can be visible every day [RULE].
- Priority area = overlap of three things: where the buyer types are dense (business districts, industry clusters, regions of past won deals in the CRM), where your price level fits, and where your ad and landing language is spoken [RULE].
- CRM geography of won deals beats any research; use research only when the CRM has too few deals [RULE].
- Starting size from the budget: expected qualified leads per month = budget / allowed cost per qualified lead. Under ~10 → smallest sensible area (a few metro areas or one region); more → a larger region or the country [RULE].
- Write a **geo ladder** of 2–4 phases, each with a measurable trigger to move on, e.g. "cost per qualified lead ≤ allowed for 4 weeks and impression share lost to budget > 20 %" [RULE]. The budget-loss trigger fits Manual CPC and Target CPA only: Maximize conversions is built to spend the whole budget and Google does not recommend the Lost IS (budget) column for it, so there use the budget simulator and recommendations [GOOGLE:HC-7381968].
- Prefer one campaign per market over location bid adjustments; split by geo only for a different language, landing page, budget or cost per lead [RULE].
- Use exclusions for regions you cannot serve or that send junk [RULE].

## 2. Location options and language

- Location option: Google's default and recommendation is "Presence or interest"; "Presence" shows ads to people in or regularly in the area; Google suggests Presence when you only want people physically there [GOOGLE:HC-1722038]. For B2B equipment sold where the buyer's business is: **Presence** [RULE].
- Exclusions use Presence (people likely located in the excluded area); the positive setting can no longer be "search interest" for Search, Display and Shopping [GOOGLE:HC-1722038].
- Language: Google infers which languages a user understands; per the official page, from September 2026 the campaign-level language setting is removed for Search and the Search part of PMax and ads match on the ad language [GOOGLE:HC-1722078]. So the language of a Search campaign is decided by its ads and landing pages: one ad language per campaign, landing page in the same language [RULE].
- Multi-language markets (e.g. a country with two or three official languages) → one campaign per language, each with its own ads and landing pages [RULE].

## 3. Budgets

- The monthly budget is the amount the owner will hold for ≥ 3 months; daily budget = monthly / 30.4 [RULE].
- Non-brand Search needs enough budget for roughly 10+ clicks a day at the market CPC; less → narrow geo or keywords instead of spreading thin [RULE].
- Brand campaign: ~5–10 clicks a day at its max CPC cap (types §3) [RULE].
- A product or market that needs its own spending limit gets its own campaign [RULE].
- Demand Gen: platform minimum USD 5/day; with Target CPA, daily budget ≥ 10 × target [GOOGLE:HC-13695777].
- Overdelivery: on a given day Google can spend up to 2 × the daily budget, but a month never bills more than 30.4 × the daily budget [GOOGLE:HC-1704443] [GOOGLE:HC-2375454]. Show this at approval: the owner approves a daily amount, the day-to-day spend swings around it; in the first days judge spend over the week [RULE].
- Campaign total budget (a sum for a date range) suits launches with an end date; channel-priority settings do not apply to it, except in Demand Gen [GOOGLE:HC-10486938] [GOOGLE:HC-18385152].
- AI Max is not effective when budget-limited [GOOGLE:HC-15910187]; a Search campaign limited by budget can also lose identical queries to PMax [GOOGLE:HC-7478529].

## 4. Bid strategies

| Strategy | Smart Bidding? | Use |
|---|---|---|
| Manual CPC | no | launch of non-brand Search on an account with no reliable primary conversions; per-keyword caps ≤ allowed CPC [RULE] |
| Target impression share | no [GOOGLE:HC-7065882] | brand campaign, with a max CPC cap [RULE] |
| Maximize clicks | no [GOOGLE:HC-7065882] | avoid for lead gen: it buys the cheapest clicks, not buyers [RULE] |
| Maximize conversions | yes [GOOGLE:HC-7065882] | step 2 of the ladder; it aims to spend the whole budget, and moving from Manual CPC with an under-spent budget can raise spend significantly [GOOGLE:HC-7381968], so set the daily budget to the approved amount before switching [RULE] |
| Target CPA (formerly "Maximize conversions with a Target CPA", renamed June 2026) | yes [GOOGLE:HC-7065882] [GOOGLE:DEV-BLOG-2026-06-BIDDING] | step 3 |
| Target ROAS / Maximize conversion value | yes [GOOGLE:HC-7065882] | only with real, differing values per conversion imported from the CRM and enough volume (§5) [RULE] |

Manual CPC bids per keyword: start between the low and high top-of-page bid columns of Keyword Planner (about the 20th and 80th percentile of the past 30 days' bids for the chosen location and network; they are bids, not what clicks cost, and real CPC is usually lower) [GOOGLE:HC-3022575], hotter intent higher, research-type lower, never above allowed CPC [RULE]. No impressions → raise the cap ≤ 20 % per day toward the first-page level, wait 1–2 days; expensive or junk clicks → fix keywords and negatives, not the bid [RULE].

## 5. Ladder to Smart Bidding

Google sets no hard minimum to switch; it recommends baselines per strategy and evaluates over 30 days with at least 30 conversions (50 for Target ROAS) [GOOGLE:HC-7065882]; the Target CPA suggestion is the 30-day average CPA adjusted for conversion delay [GOOGLE:HC-6268632]. Demand Gen: start with Maximize conversions, move to tCPA/tROAS after ≥ 50 conversions [GOOGLE:HC-14509385].

| Step | Move when (per campaign) | How |
|---|---|---|
| 1 Manual CPC | launch | phrase + exact, caps ≤ allowed CPC [RULE] |
| 2 Maximize conversions | ≥ 30 primary conversions in the last 30 days (50+ is comfortable), campaign stable for 2+ weeks, tracking gate 🟢 [RULE] | switch, then hold 2–4 weeks with no other change [RULE] |
| 3 Target CPA | step 2 stable 2–4 weeks | start at the actual CPA of step 2, or Google's suggestion (30-day average CPA adjusted for conversion delay) [GOOGLE:HC-6268632]; no +20 % cushion: since 17 Aug 2026 a Target CPA / ROAS campaign limited by budget is steered to the set target instead of over-performing it [GOOGLE:HC-17061251] [GOOGLE:HC-17125145] (check in the account), so a looser target just raises cost per lead; lower ≤ 10 % per step every 1–2 weeks; volume drops → return to the last working value [RULE] |
| 4 Target ROAS | only with imported deal values that differ a lot and ≥ 50 conversions in 30 days [RULE] [GOOGLE:HC-7065882] | most B2B lead accounts stay on Target CPA [RULE] |

- **Hard CPC ceiling on Smart Bidding:** a max CPC limit on Target CPA exists only in a portfolio strategy (Google does not recommend it) [GOOGLE:HC-6268632]; Target impression share has one in a standard strategy [GOOGLE:HC-9121108]. If the owner needs a strict ceiling, that is the route; otherwise stay on Manual CPC [RULE].
- **Test the switch with a Search custom experiment, not a copy campaign:** it splits traffic or budget at random (50/50 recommended, the split cannot change after start), runs 4–6 weeks or more, drops the first 7 days from results, and Google allows one experiment at a time [GOOGLE:HC-10683687] [GOOGLE:HC-13826584] (check limits in the account). At B2B volumes significance is rarely reached: read it as a direction, and a separate test campaign has no random split at all [RULE].
- **Reading and applying an experiment:** the report uses a 95 % confidence interval by default and the threshold can be changed [GOOGLE:HC-6318747]; keep 95 % unless the owner decides otherwise [RULE]. Applying the trial automatically when it wins can be chosen at setup and is on by default for some experiment types; switch it off on the experiment's Report page so the owner decides [GOOGLE:HC-6318747] [GOOGLE:HC-6261395] [RULE]. Edits made to the original campaign during the test are not copied into the trial (PMax has its own "Experiment sync", which can roll back edits in the trial arm) [GOOGLE:HC-6318747]: freeze the base campaign for the test or repeat each edit in both arms [RULE]. A "win" on clicks or another secondary metric while the primary conversion or CRM qualified leads are worse is not a win [RULE].
- **Long-cycle B2B rarely reaches 30 qualified leads a month per campaign.** Options in order: stay on Manual CPC (a valid end state); merge campaigns that serve the same product and language; train on an earlier CRM-validated signal per the low-volume ladder in `google-tracking-ga4` (`google-conversion-choice.md`) [RULE].
- Several small campaigns that cannot each reach volume can share one portfolio bid strategy (and, if their budgets are meant to move between them, a shared budget) instead of being merged; Google documents portfolio strategies for Target CPA [GOOGLE:HC-6268632]; how far the data of the campaigns is pooled is not stated on the pages checked (not verified in Google docs). Budgets do not flow between campaigns unless they share a budget [RULE].
- Smart Bidding a month later clearly worse than Manual CPC on cost per qualified lead → go back to Manual CPC; this happens and is not a failure [RULE]. A Maximize clicks or Manual CPC campaign that beats Maximize conversions on the same traffic is a sign the conversion signal is too thin or too noisy: fix volume or tracking before retrying [RULE].
- Do not jump between strategies; each switch is a new learning period [RULE] [GOOGLE:HC-13020501].
- Learning: shows after a new or changed bid strategy, adding/removing campaigns, ad groups or keywords, or a significant goal change; it never lasts more than 7 days; budget, target, creative, location and audience changes do not trigger it; after a goal change allow 1–2 conversion cycles [GOOGLE:HC-13020501]. Our rule still caps budget and target steps at 20 % and one change at a time, because large jumps change the traffic mix and make results unreadable [RULE].

## 6. Scaling

**Scaling gate:** cost per qualified lead ≤ allowed for 2 consecutive months, qualified leads predictable month to month, search-term cleaning at a monthly rhythm, owner's yes [RULE]. One or two good weeks are not a pattern [RULE].

- **One change at a time**, each ≤ 20 % (budget, tCPA), then wait 1–2 weeks or one conversion cycle, whichever is longer [RULE].
- Expect each extra lead to cost more than the last; scale while marginal cost per qualified lead stays ≤ allowed [RULE].
- **Plateau (diminishing returns) [RULE].** Signs: budget up, conversions flat or up much less while cost per lead rises; search impression share already ~90 % on the core keywords, so more budget only buys the same auctions at a higher CPC; the bid / budget simulator curve flattens. At the plateau stop raising budget and targets in that campaign; growth comes from new reach in this order: new keyword clusters → new geo phase → new audiences or campaign types (remarketing, then cold audiences per [google-cold-audiences.md](google-cold-audiences.md)) → new market as a new campaign.
- **New market, new language or new product = new campaign**, through the whole pipeline again: new unit economics (prices, CPC and buyers differ), new keywords, new ads in that language. Never clone a campaign and swap the geo [RULE].
- Next geo phase from the geo ladder (§1) = a change in the same campaign only when language, landing page and economics are the same; otherwise a new campaign [RULE].
- **Broad match** only after the campaign is stable on Maximize conversions / Target CPA: a separate ad group with copies of the existing keywords in broad, the original groups untouched, daily search-term review again, budget +≤ 20 % [RULE]; Google ties broad match to Smart Bidding [GOOGLE:HC-7478529].
- Add layers in this order: remarketing (`google-remarketing`) → Demand Gen / Video → PMax or AI Max (`google-pmax`) [RULE].
- Changes in a working campaign go through the approval gate (pipeline §3) [RULE].
