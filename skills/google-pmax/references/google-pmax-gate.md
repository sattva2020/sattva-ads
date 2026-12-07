# Performance Max gate, prerequisites, budget and bidding, testing

Google facts checked 2026-12-06 (`[GOOGLE:…]`, tag → URL in `../../google-ads-audit/references/google-source-map.md`). `[RULE]` = this plugin's practitioner heuristic. Numeric thresholds are practitioner heuristics, not Google benchmarks; amounts in USD.

## 1. What the products are (Google mechanics)

| Topic | Google says | Consequence for B2B leads |
|---|---|---|
| Performance Max | one goal-based campaign across all Google inventory: YouTube, Display, Search, Discover, Gmail, Maps [GOOGLE:HC-10724817] | the budget can flow to inventory where a form fill is cheap and a buyer is rare [RULE] |
| Asset group | images, text, logos and video around one theme or audience; the system mixes them [GOOGLE:HC-10724817] | one asset group = one product × market × language [RULE] |
| Audience signals | suggestions, not hard targeting; ads may serve outside them [GOOGLE:HC-14587068] | signals speed up learning, they do not restrict reach [RULE] |
| Priority vs Search | exact keyword identical to the query wins over PMax; phrase/broad (incl. AI Max) and PMax search themes share priority; a Search campaign limited by budget, with low-volume keywords or disapproved ads can lose to PMax [GOOGLE:HC-7478529] | protect key Search queries with exact keywords and enough budget before PMax goes live [RULE] |
| AI Max for Search | an optimization layer on a Search campaign, not a campaign type; new Search campaigns are created with it on, search term matching and asset optimization (text customization + Final URL expansion) included [GOOGLE:HC-15910187] [GOOGLE:HC-15909989] | untick at creation, check existing campaigns; see `google-ai-max.md` |
| Final URL expansion | on by default in new PMax campaigns, can be turned off; URL exclusions and page feeds exist [GOOGLE:HC-14337539] | untick at creation; with it on, pinned RSA text is not honoured on Search / AI Max [GOOGLE:HC-15910187] [RULE] |
| Channel priority | from 2026-10-15 (gradual): Display network and search partners can be set High / Low, 0 % budget share = no spend; YouTube, Discover, Gmail, Maps are not set separately [GOOGLE:HC-18385152] | the direct answer to cheap Display; check availability in the account [RULE] |
| Placements | PMax respects account and MCC placement exclusions; Display / video also have excluded content keywords [GOOGLE:HC-14587068] | build §6 |
| Conversion goals | primary actions drive bidding, secondary are observation only [GOOGLE:HC-11461796]; campaigns use account-default goals unless set to campaign-specific [GOOGLE:HC-4677036] [GOOGLE:HC-9143218] | whatever is primary in the account is what PMax hunts for [RULE] |
| Lead forms | lead form assets can be added to Search and PMax [GOOGLE:HC-9423234] | they bypass the website form, its spam filter and click-ID capture; off by default (build §7) [RULE] |

## 2. The gate [RULE]

Default for a high-ticket, long-cycle B2B advertiser: **🔴 not now** until every row below is ✅. Each row cites the evidence; a missing number is ⏸️, not a guess.

| # | Check | Threshold (heuristic) | Why |
|---|---|---|---|
| G1 | Primary conversion = CRM-qualified lead imported offline (click ID or enhanced conversions for leads) | yes, and no raw form submit, call click or page view is primary; imported action categorised "Qualified lead" / "Converted lead" where offered [GOOGLE:HC-13775965] | Smart Bidding chases the primary action [GOOGLE:HC-11461796]; offline import rules [GOOGLE:HC-15081888] [GOOGLE:HC-16782203] |
| G2 | Offline uploads regular | ≥ 4 weeks of uploads at least weekly, no gaps, matched rows visible in Google Ads | a broken feed teaches the bidder that nothing converts |
| G3 | Volume | ≥ 30 qualified-lead conversions in the last 30 days across the account | Google evaluates strategies over 30 days with ≥ 30 conversions (50 for Target ROAS) [GOOGLE:HC-7065882] |
| G4 | Search account trained | main non-brand Search campaign on Maximize conversions or Target CPA for ≥ 4 weeks, CPQL ≤ allowed for 2 consecutive months | PMax should add reach to a working baseline, not replace a missing one |
| G5 | Search protected | brand campaign with exact brand keywords; key non-brand queries have exact copies; Search not limited by budget | identical exact keywords win; budget-limited Search can lose to PMax [GOOGLE:HC-7478529] |
| G6 | Budget | owner can fund ≥ 30 × target cost per qualified lead per month for PMax for ≥ 2 months, without cutting Search | below this PMax cannot reach the volume Google evaluates on |
| G7 | Lead-quality plumbing | site form has spam protection; CRM records source / campaign per lead; junk share is measured weekly | junk detection is the only early warning (build §7) |
| G8 | Creative | for each asset group: landing page in the market language, ≥ 4 landscape + ≥ 4 square images, logos, a real video (or the owner accepts auto-made video) | see build §3 |
| G9 | Policy and audiences | health/claim risk assessed; if "Health" sensitive category applies, no advertiser-curated signals and no custom segments with sensitive creative or landing pages [GOOGLE:POL-16701855] | decides which signals exist |
| G10 | Owner decision | owner approves a time-boxed test with a stop rule (§5–6) | [RULE] the owner approves every activation |

Verdict: all ✅ → 🟢 test (§5). G1–G5 ✅ but G6–G9 ⚠️ → 🟡 fix first. Any of G1–G5 ❌ → 🔴 not now. Most long-cycle B2B accounts will sit at 🔴 for months; that is a valid end state, Search plus remarketing is enough [RULE].

AI Max has its own, lighter gate (`google-ai-max.md` §3).

## 3. Missing prerequisites → who fixes them

| Missing | Fix in | Typical time |
|---|---|---|
| G1–G2 qualified-lead import | `google-tracking-ga4` (conversion choice, offline import) | 2–6 weeks incl. CRM work |
| G3 volume | `google-tracking-ga4` low-volume ladder; pool campaigns (`google-campaign-builder`) | months; may never be met — then no PMax |
| G4–G5 trained, protected Search | `google-campaign-builder` ladder; `google-keywords` exact copies | 1–3 months |
| G7 spam protection, source in CRM | site contractor + CRM owner (`google-tracking-ga4` field spec) | 1–2 weeks |
| G8 creative | `google-ads-copy` | 1–2 weeks |
| G9 policy | `google-ads-copy` policy check; `google-remarketing` sensitive-category notes | 1 week |

Write the list as the owner's to-do with a re-check date; re-run the gate on that date, not earlier [RULE].

## 4. Budget and bidding

- **Bid strategy names (June 2026):** "Maximize conversions with a Target CPA" is now labelled **Target CPA**; "Maximize conversion value with a Target ROAS" is now **Target ROAS**; behaviour unchanged [GOOGLE:HC-7065882].
- **Start:** Maximize conversions (no target) for the first 2–4 weeks, then Target CPA at the observed cost per qualified lead, not above it [RULE]; a +20 % cushion raises the price of a lead, and Google changed Target CPA behaviour under "limited by budget" in 2026, so check in the account. Google's Target CPA suggestion is the 30-day average CPA adjusted for conversion delay [GOOGLE:HC-6268632] — with a multi-day qualification delay, read it only after uploads have caught up [RULE].
- **Lead-gen guide (Google):** one funnel stage per Target CPA; 1–2 weeks (up to 6 at low volume) without big edits; ≥ 15 conversions in 30 days for value strategies; reCAPTCHA and server-side form checks [GOOGLE:HC-13775965].
- **Target ROAS / Maximize conversion value** only with imported deal values that differ a lot between leads and ≥ 50 conversions in 30 days [GOOGLE:HC-7065882] [RULE]; most B2B lead accounts stay on Target CPA [RULE].
- **A tight Target CPA is not a quality filter.** It reduces spend, but it does not stop cheap-inventory junk if the conversion is junk-prone; fix the conversion, not the target [RULE].
- **Budget:** fund it per G6; never take it from a working Search campaign — a Search campaign limited by budget loses queries to PMax [GOOGLE:HC-7478529] [RULE]. During the test PMax ≤ 30 % of Google spend [RULE].
- **Learning:** shows after a new or changed bid strategy, added/removed campaigns, or a significant goal change, never more than 7 days; budget, target, creative and audience changes do not trigger it; after a goal change allow 1–2 conversion cycles [GOOGLE:HC-13020501]. Still: one change at a time, ≤ 20 % per step, wait one qualification delay plus a week [RULE].
- **Tracking outage:** use data exclusions for the affected clicks, not a bid change [GOOGLE:HC-10370710].
- **New customer acquisition goal:** "New Customer Only" is the mode for non-purchase goals such as lead gen; non-retail advertisers need purchase conversions in the last 30 days or an existing-customer list; allow 1–2 weeks after changes [GOOGLE:HC-14587068] [GOOGLE:HC-14005157]. How well it works for B2B lead forms is not documented — off in the first test [RULE].
  - Modes and campaign types: customer lifecycle goals run in Search, PMax, Shopping and Demand Gen (Demand Gen only New Customer Value and New Customer Only). **New Customer Value** bids more for new customers and needs a value-based strategy; **New Customer Only** also works with Target CPA / Maximize conversions; High Value New Customer is a beta on value strategies [GOOGLE:HC-12080169] [GOOGLE:HC-14005876].
  - Who counts as "new": by default Google's own detection (about 540 days of activity and tracked purchases); better, your lists — Customer Match, GA4 or tag-based audiences of existing customers (a list under ~1,000 people may hamper the goal) — or a `new_customer` parameter on the conversion tag [GOOGLE:HC-14005876]. Without a customer list a B2B lead account has nothing reliable to compare against [RULE].
  - When to consider it after the first test: one-time purchases (equipment bought once per site), a `CM_Customers` list kept fresh (`google-remarketing`), and the owner's yes; repeat-purchase businesses (consumables, service) leave it off [RULE]. For Health-category ads a customer list is advertiser-curated data (`google-remarketing` gate) [GOOGLE:POL-16701855].

## 5. Testing PMax against Search [RULE]

Question to answer: does PMax add qualified leads at an acceptable cost, or does it relabel leads Search would have brought anyway?

1. **Baseline:** 8 weeks before launch — account qualified leads, CPQL, brand and non-brand Search qualified leads, lead → qualified rate. Write it into the plan.
2. **Design:** a Google Uplift experiment for PMax is the default: it measures the lift PMax adds on top of Search / Display / Video, is available for Lead Gen, splits traffic 50/50 against comparable campaigns Google picks, runs 4–6 weeks (longer for long cycles), and drops the first 7 days [GOOGLE:HC-12997711] [GOOGLE:HC-13827420] [GOOGLE:HC-13826584]. If comparable campaigns have a much bigger budget than PMax, noise can bury the lift; with PMax ≤ 30 % of spend it may not reach significance. Fallback: PMax as an added layer, one product × one market, brand excluded, Search untouched, before/after against the baseline. Turn off auto-apply of the result; the owner approves any apply [RULE].
3. **Duration:** ≥ 6 weeks after learning + one click → qualified delay, before any verdict.
4. **Success (all must hold):** account-level qualified leads up; account-level CPQL ≤ allowed; Search qualified leads not down by more than ~10 % (more = cannibalisation, reports §5); PMax lead → qualified rate ≥ ½ of non-brand Search.
5. **Read:** CRM qualified leads by source, not PMax-reported conversions; channel-level ROI can mislead, judge at campaign level [GOOGLE:HC-16279166].
6. **Outcome:** keep (scale ≤ 20 % steps per `google-campaign-builder`), fix one thing and re-test, or pause. Never delete.

## 6. Stop rules [RULE]

Pause PMax (owner's yes, same day) when any holds:
- junk/spam share of PMax leads > 30 % for 2 consecutive weeks;
- spend ≥ 3 × target CPQL with zero qualified leads after the qualification delay;
- Search brand or non-brand qualified leads fall > 20 % since PMax start;
- a policy disapproval or a health-claim asset appears;
- offline uploads stop (fix tracking first; data exclusions if needed [GOOGLE:HC-10370710]).

A trained PMax that meets §5 is left alone; adding a new, separate campaign beside it is safer than reworking it [RULE].
