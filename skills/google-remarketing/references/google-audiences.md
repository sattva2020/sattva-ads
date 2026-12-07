# Audience architecture and strategy map

Google facts checked 2026-12-06 (`[GOOGLE:…]`, tag → URL in `../../google-ads-audit/references/google-source-map.md`). `[RULE]` = this plugin's practitioner heuristic. Numeric thresholds are practitioner heuristics, not Google benchmarks; amounts in USD. Menu names change often: describe the setting, then find it in the current UI. Data plumbing (Google tag, GA4 link, consent mode, CRM fields) is specified in `google-tracking-ga4`; this file decides which lists to build from it.

## 1. Data sources

| Source | What it gives | Needs | Notes |
|---|---|---|---|
| Google tag (Google Ads data segments) | website visitors by URL rules; visitors who triggered a given conversion tag | Google tag on every page [GOOGLE:HC-7548399]; consent in EEA/UK/CH | simple rules live best here [RULE] |
| GA4 audiences | include/exclude sequences, event-based lists, country × event combinations | GA4 linked to Google Ads, personalized advertising on [GOOGLE:GA4-12800258]; Google signals on (check in the account) [GOOGLE:HC-7476585] | complex logic lives here [RULE] |
| YouTube | viewers of the business's channel videos or video ads, subscribers | channel linked to Google Ads [GOOGLE:HC-2545661]; viewers of bumper and non-skippable in-stream ads cannot be added; the video must run at least 11 s to count [GOOGLE:HC-2545661] | only after video runs [RULE] |
| Customer Match | CRM contacts: customers, open deals, lost deals, partners | gate §3–4 [GOOGLE:POL-6299717] [GOOGLE:HC-6379332] | uploads by a person; Google may attach unapplied lists to Smart Bidding and optimized targeting by itself [GOOGLE:HC-6379332]; any email address can match, not only Gmail: hashed emails are compared with the emails and phones of Google Accounts (dots are removed only for gmail.com / googlemail.com) [GOOGLE:HC-7474263] |

Not remarketing (cold targeting, handled in `google-campaign-builder` — `google-cold-audiences.md` — and `google-pmax`): custom segments built on other people's searches, sites or apps; Lookalike segments, which exist only in Demand Gen [GOOGLE:HC-2497941] [GOOGLE:HC-13541369] and now act as a suggestion rather than a hard limit [GOOGLE:HC-16902001].
Never use Performance Max for remarketing: its audience signals are suggestions and ads may serve outside them [GOOGLE:HC-14587068].
Audience manager counts "active users" per network, which is not the GA4 user count: compare with the GA4 "Advertising" segment; new lists fill over 48–72 h [GOOGLE:HC-7476585].

## 2. Label every click with its source

**Why.** One "all visitors" list mixes a few expensive, intent-rich Search clicks with many cheap Display, Performance Max, Demand Gen and social clicks. Once cheap traffic dominates, every campaign and bid that uses the list learns from the wrong people [RULE]. Label clicks so lists can be split by source.

1. Account settings → tracking → **final URL suffix**: add `adnet={network}`; if a suffix already exists, append `&adnet={network}` at the end [RULE]. `{network}` is a ValueTrack parameter that inserts the network of the click [GOOGLE:HC-6305348]. It is **not supported in Demand Gen** [GOOGLE:HC-6305348], and once Display moves into Demand Gen its clicks lose the label too [GOOGLE:HC-17051545].
2. Whether a suffix set at campaign, ad group or ad level replaces the account suffix: check with a test click; the Help pages checked state the "most specific wins" rule only for tracking templates [GOOGLE:HC-6076199] [GOOGLE:HC-9054021]. Where one exists, append the same parameter; where none exists, leave that level empty [RULE].
3. Read the real values before writing list rules: from the page-location URLs in GA4 or a test click. Documented values: `g` Search, `s` search partners, `d` Display, `ytv` YouTube, `x` Performance Max; also `vp`, `gtv`, `e` (meanings on the Help page) [GOOGLE:HC-6305348].
3a. **Demand Gen**: no `{network}`. Put a static label in the campaign-level final URL suffix, one per campaign or channel (`adnet=dg_display`, `adnet=dg_instream`, `adnet=dg_discover`) [RULE]. Whether other ValueTrack parameters (e.g. `{campaignid}`) work in Demand Gen: check with a test click (not verified in Google docs).
4. Check that the site keeps query parameters through redirects, language switches and page caching, and that forms still capture the click ID for offline import (`google-tracking-ga4`) [RULE].
5. Auto-tagging adds a click ID (GCLID) [GOOGLE:HC-3095550]; GBRAID and WBRAID are not covered by the pages checked (not verified in Google docs). A "URL contains" rule on them catches visitors from any Google ad, Demand Gen clicks included (rule behaviour not verified in Google docs). Meta's `fbclid` does the same for Meta ads — keep those visitors in their own list or exclude them [RULE].
6. Parameter names: neutral, lower case, Latin script, no health words [RULE].

## 3. Sizes and durations

- **Google minimum to serve:** 100 active users in the last 30 days on Search, Display and YouTube; lists uploaded before 1 Feb 2024 needed 1,000 matched users [GOOGLE:HC-7476585]. (One older Search help article still says 1,000; the segment pages say 100.)
- **Heuristic:** a list a campaign depends on (Targeting mode) should hold ≥1,000 active users on that network; 100–1,000 → Observation or exclusion only, or merge with a sibling list [RULE]. Plan for the size at the end of the duration, since people drop out every day [RULE].
- **Estimate before creating:** GA4 users from that source over a period equal to the planned duration. A list that cannot reach the threshold is not created, except exclusion lists (converters, customers), which are kept at any size [RULE]. Whether a list below the serving minimum excludes reliably: not verified in Google docs.
- **Durations follow the decision cycle:** weeks → 30 / 60 / 90 days; months-long B2B → 90 / 180 / 365 days and the maximum [RULE]. Customer Match memberships last 540 days [GOOGLE:HC-6379332]. Website and other segments: 30 days by default, 540 at most [GOOGLE:HC-2472738]; a segment unused for 540 days becomes Closed, and a campaign that targets or excludes a Closed or deleted segment stops serving; a new duration applies to all current members [GOOGLE:HC-2472738].
- The same rule may exist in several durations (30, 180, maximum) so recent and older visitors get different messages — only if each reaches size [RULE].
- Low traffic → longer duration or a simpler rule (all pages instead of one page) [RULE].

## 4. Base audience set

Naming: `RM_<Source>_<Logic>_<days>` for website/YouTube lists, `CM_<Logic>` for CRM lists; Latin script; never health or condition words [RULE].

| Audience (illustrative names) | Rule | Duration | Role |
|---|---|---|---|
| `RM_All_Visitors_max` | all pages | max | reservoir; Observation; never the only list a campaign targets |
| `RM_GoogleAds_All_max` | URL contains GCLID or GBRAID or WBRAID | max | analysis; exclusion where a cold campaign must reach new people only |
| `RM_Search_Visitors_max` / `_180` | URL contains `adnet=g` | max / 180 | best warm list; base of Search and visual remarketing |
| `RM_Leads_max` | visitors who fired the lead conversion tag (or GA4 lead key event) | max | exclusion from "get a lead" campaigns |
| `RM_Search_NoLead_<cycle>` | search visitors minus leads (GA4) | decision cycle | main nurture list |
| `RM_Intent_<page>_<days>` | price, quote or product-detail visitors without a lead | 30–90 | hottest website list |
| `RM_<Product>_Visitors_<days>` | product URL path | decision cycle | per product, when traffic allows |
| `RM_YouTube_Viewers_<days>` | watched any channel video or video ad | 365 | after video ads run |
| `CM_Customers` | CRM won | 540 | exclusion; separate upsell only for consumables, service, new models |
| `CM_OpenDeals` | CRM qualified, not won; refresh monthly | 540 | Observation / exclusion; Targeting if eligible |
| `CM_Lost_<months>` | lost more than N months ago | 540 | re-engage when product, price or terms changed |
| `CM_Partners` | distributors, resellers, staff | 540 | exclusion |

Create only when that channel runs, and keep apart — never merged into Search lists: `RM_PMax_Visitors` (`adnet=x`), `RM_Display_Visitors` (`adnet=d`, while standalone Display runs), `RM_DemandGen_Visitors` (its static campaign label, e.g. `adnet=dg_display`), `RM_Social_Visitors` (`fbclid`). Use them for exclusion or a low-bid test of their own [RULE].
Markets run separately → split lists by country; in GA4 combine countries with OR, never AND [RULE].
Create lists weeks before the first list-based campaign: they fill only from the day they exist [RULE].

## 5. Strategy map: warm → hot, by stage and product

| Stage | Lists | Their question | Channels | Message | One CTA | Landing |
|---|---|---|---|---|---|---|
| Warm — visited, comparing | `RM_Search_NoLead_180`, `RM_<Product>_Visitors` | "Is this a supplier I could trust?" | visual, YouTube In-Stream, Search Observation | recognition + one proof: installations, service, payback | see a case | case / payback page |
| Warm — researching | search visitors who now type research queries | "How do I choose, what does it cost?" | Search Targeting on research queries | expert guide, criteria, price ranges | get the buyer's checklist or a consultation | guide or FAQ with a short form |
| Hot — high intent, no lead | `RM_Intent_<page>_30` | "What will it cost me?" | Search on costly generic terms, visual | concrete next step: quote within 24 h, demo, financing estimate (US/Canada: gate §5) | request a quote | short quote page |
| Hot — lead not closed | `CM_OpenDeals` (if eligible) | "Can I justify this to my partners?" | Search Observation, YouTube | the objection sales hears most: service, warranty, installation, financing | book a call | sales follows up; ads only support |
| Lost deals | `CM_Lost_12` | "Has anything changed?" | visual, YouTube | what is new: model, terms, service | see what's new | update page |
| Customers | `CM_Customers` | — | excluded everywhere above | — | — | — |

- One message per stage; each stage excludes the hotter stages' lists so a person sees one message at a time [RULE].
- Tone: a familiar supplier staying in view, not pressure. Never "Hello again, we are X, founded in…" [RULE].
- High-ticket offers are non-monetary (demo, payback calculation, site survey, priority installation slot), not countdown discounts [RULE].
- Per product: separate lists and campaigns when each reaches size; otherwise product-neutral brand messages on shared lists [RULE].
- Remarketing complements cold Search; it never replaces it — the lists feed on cold traffic [RULE].

## 6. Maintenance (monthly to quarterly)

- Size per network ≥ threshold; widen the duration or merge if not [RULE].
- Lists match the running campaigns; a new channel gets its own source list before it launches [RULE].
- Signs of dilution and aging → `google-remarketing-control.md` §3.
- Segment status Closed, or a campaign that still targets or excludes a closed or deleted segment: fix before anything else, it stops serving [GOOGLE:HC-2472738].
- Never delete a list; stop using it or rename it with a prefix such as `OLD_` [RULE].
