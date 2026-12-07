# Google Ads platform facts: official-docs check

## How checked

- Date: 2026-12-06. All pages in English (hl=en). Most pages show no "last updated" date; dates below come from page text only.
- Tools: self-hosted Firecrawl (`firecrawl_scrape`) for a few pages. Its `query` (LLM-summary) mode was UNRELIABLE (it claimed "Ad Strength affects auction" and "negative keyword limit not specified"; both contradicted by the raw page). So the main reading was done by downloading raw official HTML (python urllib, same support.google.com URLs) and grepping the text. WebSearch was used ONLY to discover URLs; no fact rests on a search snippet unless flagged "snippet only".
- Browser not needed. Paid cloud Firecrawl not used.
- Failed pages: /google-ads/answer/13388565 (404), /answer/6165 (404), /google-ads/announcements/9048695?hl=en (404; opened with hl=en-GB via Firecrawl).
- Status key: CONFIRMED = common practitioner claim still right; CHANGED = common claim is outdated; NOT FOUND = not stated on the official pages I opened.
- Not opened (nothing claimed): Shopping and App articles, call asset, image asset spec, GTM consent settings, Ads API lead-form docs, landing-page/destination policy.

## 1. Campaign types and AI Max

1.1 Campaign-type chooser lists Performance Max, Search, Display, Video, App, Shopping. Demand Gen is NOT in that chooser page (own articles). CHANGED (Discovery became Demand Gen). `[GOOGLE:HC-2567043]` https://support.google.com/google-ads/answer/2567043
- Search = text ads for people actively searching, good for leads ("consider leads if you have a longer sales cycle"). Display = image ads across sites/apps. Video = YouTube. PMax = all inventory from one goal-based campaign. App = installs/engagement. Shopping = product listings via Merchant Center (not for B2B lead gen).
- Note on page: objective "Awareness and consideration" renamed "YouTube reach, views, and engagements".

1.2 Video formats: skippable in-stream, non-skippable in-stream, bumper, in-feed, YouTube Shorts. CONFIRMED. `[GOOGLE:HC-6340491]` https://support.google.com/google-ads/answer/6340491
- Video action campaigns: creation of new ones removed April 2025; auto-upgrade to Demand Gen from July 2025. CHANGED. `[GOOGLE:HC-15110871]` https://support.google.com/google-ads/answer/15110871

1.3 Display is being folded into Demand Gen ("new home"): migration tool phased rollout from June 2026; "coming later" (no date): new Display campaigns only inside Demand Gen, remaining ones auto-migrate. CHANGED. `[GOOGLE:HC-17051545]` https://support.google.com/google-ads/answer/17051545

1.4 AI Max for Search: an optimization layer on existing Search campaigns, not a new campaign type. Two features: search term matching (broad match plus "keywordless technology"; on by default; can be switched off per ad group) and asset optimization (text customization + Final URL expansion; on by default; toggle off individually). Final URL expansion requires text customization. NEW. `[GOOGLE:HC-15910187]` https://support.google.com/google-ads/answer/15910187
- Controls: brand inclusions/exclusions (campaign and ad group), URL inclusions/exclusions, locations of interest (ad group), term exclusions and messaging restrictions for generated text.
- "Won't be effective if campaigns are limited by budget"; text matching/URL expansion need conversion-based Smart Bidding. `[GOOGLE:HC-15909989]` https://support.google.com/google-ads/answer/15909989
- Reporting: new "AI Max" match type value and a source column (broad expansion vs keywordless). Moving to AI Max or turning off broad match setting: broad keywords no longer count as exact for prioritization; add exact copies to keep priority.
- Check that your pages work as dynamic landing pages before turning AI Max on.

## 2. Performance Max

2.1 Goal-based campaign across all Google inventory (YouTube, Display, Search, Discover, Gmail, Maps). CONFIRMED. `[GOOGLE:HC-10724817]` https://support.google.com/google-ads/answer/10724817
- Asset group = collection of images, text, logos, video around one theme/audience; AI mixes them.
- Audience signals are suggestions, NOT hard targeting; ads may serve outside them. CONFIRMED. `[GOOGLE:HC-14587068]` https://support.google.com/google-ads/answer/14587068

2.2 Search themes: limit raised from 25 to 50 per asset group (post dated 7 Aug 2025). CHANGED. `[GOOGLE:HC-16451273]` https://support.google.com/google-ads/answer/16451273

2.3 Campaign-level negative keywords exist: launched with cap 100, raised to 10,000 (post dated 9 Apr 2025). Apply to Search and Shopping inventory only; no close variants; account-level cap 1,000. Campaign-level negative keyword LISTS shareable across PMax campaigns (Aug 2025 post). Google says brand exclusions are "often the better option" for brand traffic (catch misspellings, foreign scripts). CHANGED vs "PMax has no negatives". `[GOOGLE:HC-16127398]` https://support.google.com/google-ads/answer/16127398 ; `[GOOGLE:HC-15726455]` https://support.google.com/google-ads/answer/15726455 ; limits sentences in `[GOOGLE:HC-14587068]`.

2.4 Reporting: channel performance report (live for PMax and Demand Gen; Search and Shopping planned 2027); PMax search terms report (data from March 2023; no store visits/sales); search terms insights for PMax, Search, Shopping. Google warns channel-level ROI can mislead, judge campaign ROI. CHANGED (old: PMax is a black box). `[GOOGLE:HC-16279166]` https://support.google.com/google-ads/answer/16279166 ; `[GOOGLE:HC-16327396]` https://support.google.com/google-ads/answer/16327396

2.5 Priority vs Search: (1) an exact-match keyword identical to the query wins over any PMax; (2) phrase/broad keywords (incl. AI Max) and PMax search themes share priority when identical to the query; (3) relevance of ad groups; (4) Ad Rank. Keywords can lose to PMax if the Search campaign is limited by budget, keyword has low search volume status, or ads disapproved. CONFIRMED. `[GOOGLE:HC-7478529]` https://support.google.com/google-ads/answer/7478529 ; `[GOOGLE:HC-10724817]`

2.6 New customer acquisition goal: two modes, New Customer Value (recommended for online sales) and New Customer Only (dedicated budgets or non-purchase goals such as lead gen). Non-retail advertisers need purchase conversions in the last 30 days or an existing-customer list to enable it; allow 1-2 weeks after changes. CONFIRMED. `[GOOGLE:HC-14587068]` ; `[GOOGLE:HC-14005157]` https://support.google.com/google-ads/answer/14005157
- How well NCA works for pure B2B lead forms: NOT FOUND.

2.7 Minimum assets to publish without a Merchant Center feed: headlines min 3 (max 15, 30 chars), long headline min 1 (max 5, 90 chars), descriptions min 2 (max 5, 90 chars), landscape 1.91:1 and square 1:1 images, square logo (min sizes 600x314, 300x300, 128x128); up to 20 images, 5 logos; video optional. CONFIRMED (the per-row "required" ticks are only partly readable in the text dump). `[GOOGLE:HC-17091269]` https://support.google.com/google-ads/answer/17091269

## 3. Keywords and negative keywords

3.1 Broad = default; may show on related searches, even without the direct meaning. Phrase = searches that include the meaning of the keyword (meaning can be implied). Exact = same meaning or intent. Broader types capture all queries of narrower ones. Google: "critical" to use Smart Bidding with broad match. CHANGED vs old definitions (BMM, "close variants only"). `[GOOGLE:HC-7478529]` https://support.google.com/google-ads/answer/7478529

3.2 Negative keywords do not match close variants or other expansions (negative broad "flowers" blocks "red flowers", not "red flower"). CONFIRMED. `[GOOGLE:HC-2453972]` https://support.google.com/google-ads/answer/2453972

3.3 Account-level negatives apply to all search and shopping inventory in Search, PMax, App, Shopping, Smart, Local campaigns; cap 1,000 per account; no close variants. CHANGED vs "no account-level negatives". `[GOOGLE:HC-11396330]` https://support.google.com/google-ads/answer/11396330

3.4 Negative keyword lists: up to 5,000 keywords per list; up to 20 lists per account (manager and each child); 10,000 negatives per campaign; Display/Video consider 1,000 at account level. CONFIRMED. `[GOOGLE:HC-6372658]` https://support.google.com/google-ads/answer/6372658 ; `[GOOGLE:HC-2453983]` https://support.google.com/google-ads/answer/2453983

## 4. Responsive search ads and assets

4.1 RSA: 3-15 headlines (30 chars), 2-4 descriptions (90 chars), 2 path fields (15 chars each); double-width languages count 2 per character. Text that must show in every ad must be pinned to headline 1, headline 2 or description 1. Pinning "isn't recommended for most advertisers and can affect ad strength". CONFIRMED. `[GOOGLE:HC-7684791]` https://support.google.com/google-ads/answer/7684791

4.2 Ad Strength: feedback tool for asset diversity; "isn't used to calculate Ad Rank, Quality Score, or auction wins"; does not decide serving eligibility. Google-reported: Poor to Excellent = 15% more conversions on average; recommends 2 RSAs with Good/Excellent per ad group. CHANGED vs "Ad Strength affects auction". `[GOOGLE:HC-9921843]` https://support.google.com/google-ads/answer/9921843

4.3 Assets:
- Sitelinks: at least 2 needed to show; recommend at least 4 active (asset guide) and 6+ with descriptions for high-volume campaigns; up to 6 shown. `[GOOGLE:HC-2375416]` https://support.google.com/google-ads/answer/2375416 ; `[GOOGLE:HC-12073962]` https://support.google.com/google-ads/answer/12073962
- Callouts: up to 10 can show, 25 chars each. Minimum count to show: NOT FOUND. `[GOOGLE:HC-6079510]` https://support.google.com/google-ads/answer/6079510
- Structured snippets: enter at least 3 values; aim 4+ per header; up to 2 headers on desktop, 1 on mobile. `[GOOGLE:HC-6280012]` https://support.google.com/google-ads/answer/6280012
- Images: guide says at least 4 unique images, square and landscape. `[GOOGLE:HC-12073962]`
- Assets show only when predicted to improve performance and Ad Rank allows; adding them does not guarantee display.
- Lead form asset and call asset minimums: NOT CHECKED here.

## 5. Smart Bidding

5.1 Smart Bidding = Maximize conversions, Maximize conversion value, Target CPA, Target ROAS. Maximize clicks and Target impression share are NOT Smart Bidding. CONFIRMED. `[GOOGLE:HC-7065882]` https://support.google.com/google-ads/answer/7065882 ; `[GOOGLE:HC-6167148]` https://support.google.com/google-ads/answer/6167148
- CHANGED (June 2026): "Maximize conversions with a Target CPA" is now labelled "Target CPA"; "Maximize conversion value with a Target ROAS" is now "Target ROAS". Behaviour unchanged.

5.2 Learning: "Learning" status shows after major structural changes and "never lasts more than 7 days". Triggers: new/reactivated bid strategy; campaigns, ad groups or keywords added/removed; significant goal or conversion-action change. Budget, target, creative, location, audience changes do NOT trigger it. After a goal change allow 1-2 conversion cycles. Campaign serves normally during learning; Smart Bidding keeps learning in the background. CHANGED vs older "2 weeks, any change resets". `[GOOGLE:HC-13020501]` https://support.google.com/google-ads/answer/13020501 ; `[GOOGLE:HC-11461796]` https://support.google.com/google-ads/answer/11461796

5.3 Conversion volume: Google "recommends meeting certain baselines" (per strategy); no hard minimum to switch on. For evaluating: measure over 30 days with at least 30 conversions (50 for Target ROAS). Target CPA suggestion = 30-day average CPA adjusted for conversion delay. Demand Gen FAQ: start with Maximize conversions, move to tCPA/tROAS after at least 50 conversions. CONFIRMED. `[GOOGLE:HC-7065882]` ; `[GOOGLE:HC-6268632]` https://support.google.com/google-ads/answer/6268632 ; `[GOOGLE:HC-14509385]` https://support.google.com/google-ads/answer/14509385

5.4 Seasonality adjustments: only for expected MAJOR conversion-rate changes; ideal for 1-7 day events, may not work beyond 14 days; for Search, Shopping, Demand Gen, Display with tCPA/tROAS. Data exclusions: for tracking problems; work on clicks; exclude at least 90% of affected clicks accounting for conversion delay; avoid frequent or long use; do not backfill (reporting backfill only after 5+ days). CONFIRMED. `[GOOGLE:HC-10369906]` https://support.google.com/google-ads/answer/10369906 ; `[GOOGLE:HC-10370710]` https://support.google.com/google-ads/answer/10370710

## 6. Quality Score

6.1 1-10 at keyword level; three components: expected click-through rate, ad relevance, landing page experience, each Above average / Average / Below average vs other advertisers on the same searches over 90 days. "Not an input in the ad auction"; diagnostic tool; "not a key performance indicator and should not be optimized or aggregated". CONFIRMED. `[GOOGLE:HC-6167118]` https://support.google.com/google-ads/answer/6167118

## 7. Geographic and language targeting

7.1 Default and recommended: "Presence or interest" (people in, regularly in, or showing interest in the location). Optional "Presence" only. Hotel campaigns use only Presence. Google suggests Presence for sensitive verticals or when you only want people physically there. CONFIRMED. `[GOOGLE:HC-1722038]` https://support.google.com/google-ads/answer/1722038
7.2 Exclusions: default is "Presence" (excludes people likely located in the excluded area); positive setting can no longer be "search interest" for Search/Display/Shopping and cannot be opted out of. CHANGED. Same page.
7.3 Language: Google infers languages the user understands (query language, settings, AI signals). CHANGED: from September 2026 the campaign-level language setting is removed for Search and the Search part of PMax; ads match on the ad language. The page still words it as a change; the date has passed, treat as "per official page". `[GOOGLE:HC-1722078]` https://support.google.com/google-ads/answer/1722078

## 8. Conversions and tracking

8.1 Primary actions count in "Conversions" and can drive bidding; secondary are observation only ("All conversions"), except inside a custom goal. Account-default goals apply to all campaigns unless a campaign uses campaign-specific goals; Google prefers account defaults so campaigns learn from each other. CONFIRMED. `[GOOGLE:HC-11461796]` https://support.google.com/google-ads/answer/11461796 ; `[GOOGLE:HC-4677036]` https://support.google.com/google-ads/answer/4677036 ; `[GOOGLE:HC-9143218]` https://support.google.com/google-ads/answer/9143218

8.2 Counting: "One" = one conversion per click, Google's pick for leads; "Every" = for sales. Defaults: website, import, in-app = Every; calls from ads, Analytics goals = One. So a web lead action must be set to One manually. Offline imports with GBRAID/WBRAID need "Every". CONFIRMED. `[GOOGLE:HC-3438531]` https://support.google.com/google-ads/answer/3438531 ; `[GOOGLE:HC-15081888]` https://support.google.com/google-ads/answer/15081888

8.3 Windows: click-through default 30 days (1-90, 7+ recommended); engaged-view 3 days; view-through 1 day. CONFIRMED. `[GOOGLE:HC-3123169]` https://support.google.com/google-ads/answer/3123169

8.4 Attribution: first click, linear, time decay, position-based "no longer supported"; those actions were upgraded to data-driven; last click remains; data-driven is default for most actions. Announcements feed: removal announced 6 Apr 2023, timing update 21 Jun 2023; Ads API blog entry dated 27 Apr 2023 (titles/dates only). CHANGED. `[GOOGLE:HC-6259715]` https://support.google.com/google-ads/answer/6259715 ; `[GOOGLE:HC-ANN-9048695]` https://support.google.com/google-ads/announcements/9048695?hl=en-GB ; `[GOOGLE:DEV-BLOG-ARCHIVE]` https://developers.google.com/ads/blog/posts/archive . Exact cutoff date: NOT FOUND ("mid-July 2023" is snippet only).

8.5 Enhanced conversions for leads: since April 2026 enhanced conversions for web and for leads are one combined setting (user data from tag, Data Manager, API). Checklist: PII hashed SHA-256 (normalized email, E.164 phone); keep sending GCLID; start the new action as secondary for 2-3 weeks. CHANGED. `[GOOGLE:HC-16782203]` https://support.google.com/google-ads/answer/16782203

8.6 Offline import: up to 90 days after the click (GCLID retained 90 days); for enhanced-conversions-for-leads data (hashed user data) up to 63 days. Each upload needs timestamp plus GCLID, user-provided data, or GBRAID/WBRAID. Same identifier+name+time counts once; shows in about 3 hours. CONFIRMED (63 vs 90 is the nuance). `[GOOGLE:HC-15081888]` ; `[GOOGLE:HC-10029210]` https://support.google.com/google-ads/answer/10029210

8.7 "Global site tag" is now the "Google tag": install on every page plus event snippet; with GTM configure the Google tag in the container, linked to the right Ads account; status can take up to 48 hours. GTM conversion tracking needs a MANUAL conversion action (Conversion ID + Label), a Conversion Linker, ideally a Transaction ID. CONFIRMED. `[GOOGLE:HC-7548399]` https://support.google.com/google-ads/answer/7548399 ; `[GOOGLE:GTM-6105160]` https://support.google.com/tagmanager/answer/6105160

8.8 Consent: required in the EEA, the United Kingdom and Switzerland; send `ad_user_data` (and `ad_personalization`). Both granted = personalized ads; `ad_user_data` required for enhanced conversions and tag conversion tracking; denied limits click-ID conversion export and bidding on GA conversions. The label "consent mode v2" is not used on these pages. CONFIRMED requirement; "v2" NOT FOUND. `[GOOGLE:HC-13802165]` https://support.google.com/google-ads/answer/13802165 ; `[GOOGLE:HC-16142339]` https://support.google.com/google-ads/answer/16142339 ; `[GOOGLE:HC-14009343]` https://support.google.com/google-ads/answer/14009343

## 9. GA4 and Google Ads

9.1 Linking needs administrative access in Google Ads and Edit permission on the GA4 property (Editor role); can enable auto-tagging (gclid); linking a manager account enables it on directly linked accounts. CONFIRMED. `[GOOGLE:HC-7519537]` https://support.google.com/google-ads/answer/7519537 ; `[GOOGLE:GA4-9379420]` https://support.google.com/analytics/answer/9379420
9.2 Import: event must be marked as key event in GA4; needs link, auto-tagging, Marketer role in GA4 and admin in Ads; data available up to 24 hours after; actions created from the GA interface are secondary by default; GCLID must not be dropped by redirects. CONFIRMED. `[GOOGLE:HC-2375435]` https://support.google.com/google-ads/answer/2375435
9.3 Key events: GA4 "conversions" renamed "key events"; "conversion" now means the ads context only. Rename date: NOT FOUND on the page (do not cite March 2024 as official). Renaming a key event removes its status. CHANGED. `[GOOGLE:GA4-13965727]` https://support.google.com/analytics/answer/13965727
9.4 GA4 audiences reach Google Ads through the link (personalized advertising must be on); usable as remarketing lists or combined segments. Propagation details not read. CONFIRMED (basic). `[GOOGLE:GA4-12800258]` https://support.google.com/analytics/answer/12800258
9.5 Retention: 2 or 14 months for standard properties (user-level and other event data); 26/38/50 months only for GA4 360; also applies to key events data. CONFIRMED. `[GOOGLE:GA4-7667196]` https://support.google.com/analytics/answer/7667196

## 10. Audiences

10.1 Customer Match: all policy-compliant advertisers can use it in Observation and exclusions; Targeting and manual bid adjustments need 90 days of Google Ads history and more than USD 50,000 lifetime spend. Memberships expire after 540 days; list needs at least 100 members added/updated in that window; uploads need at least 100 records; first-party data only. CONFIRMED. `[GOOGLE:POL-6299717]` https://support.google.com/adspolicy/answer/6299717 ; `[GOOGLE:HC-7474166]` https://support.google.com/google-ads/answer/7474166 ; `[GOOGLE:HC-6379332]` https://support.google.com/google-ads/answer/6379332
10.2 Minimum to serve: Display, Search and YouTube each need 100 active users in the last 30 days (customer lists same). CHANGED: lists uploaded before 1 Feb 2024 still needed 1,000 matched users. `[GOOGLE:HC-7476585]` https://support.google.com/google-ads/answer/7476585
10.3 Similar audiences: sunset announced 1 Nov 2022 (announcements feed) and 4 Nov 2022 (Ads API blog title); successor Lookalike segments, only in Demand Gen. End date "May 2023" only seen in a snippet of a Search Ads 360 page: NOT verified. CHANGED. `[GOOGLE:HC-ANN-9048695]` ; `[GOOGLE:DEV-BLOG-ARCHIVE]` ; `[GOOGLE:HC-2497941]` https://support.google.com/google-ads/answer/2497941
10.4 Lookalike segments are moving to "suggestion mode" in Demand Gen through 2026 (from March 2026; reach slider no longer a hard constraint; opt-out exists); the old 100-user seed minimum "is no longer true" in suggestion mode. CHANGED. `[GOOGLE:HC-13541369]` https://support.google.com/google-ads/answer/13541369 ; `[GOOGLE:HC-16902001]` https://support.google.com/google-ads/answer/16902001
10.5 Observation = monitor and bid adjust without limiting reach; Targeting = show only to the segment. Defaults: Observation for Search/Shopping, Targeting for Display/Video. Search audiences (RLSA) still need keywords. CONFIRMED. `[GOOGLE:HC-7365594]` https://support.google.com/google-ads/answer/7365594
10.6 Optimized targeting (Display): AI looks beyond your segments; to turn off add targeting signals first. Defaults for other types: NOT CHECKED. `[GOOGLE:HC-13541369]` mentions its interaction with Lookalike suggestion.

## 11. Demand Gen

11.1 Serves on YouTube (Shorts, in-feed, in-stream), Discover, Gmail, Google Display Network; Maps in Beta per the Display-migration article. CHANGED (GDN added). `[GOOGLE:HC-13695777]` https://support.google.com/google-ads/answer/13695777 ; `[GOOGLE:HC-17051545]`
11.2 Budget: platform minimum USD 5/day (or local equivalent); for tCPA, daily budget at least 10x target CPA. Conversions: move to tCPA/tROAS after at least 50 conversions (FAQ). CONFIRMED. `[GOOGLE:HC-13695777]` ; `[GOOGLE:HC-14509385]`
11.3 Sensitive categories: generally YouTube only (not Gmail/GDN); only predefined Google audiences; see 12.3.

## 12. Policy relevant to wellness devices

12.1 Healthcare and medicines policy: restricted drug terms, unapproved substances (incl. non-government-approved products marketed as preventing/curing/treating a disease; products under regulatory action), speculative/experimental treatments, certification programs. A medical-device section: NOT FOUND in this Google Ads page. Nothing on cryotherapy equipment. `[GOOGLE:POL-176031]` https://support.google.com/adspolicy/answer/176031 ; `[GOOGLE:POL-15595718]` https://support.google.com/adspolicy/answer/15595718 ; `[GOOGLE:POL-16257516]` https://support.google.com/adspolicy/answer/16257516 (June 2025 update).
12.2 Unreliable claims: unproven cures for incurable ailments, "miracle cures", unrealistic weight loss in a time frame or with little effort are banned. Guarantees need a clear refund policy; testimonials with specific results need a visible "no guarantee, results vary" disclaimer; Google may defer to local regulators for health claims. CONFIRMED. `[GOOGLE:POL-15936857]` https://support.google.com/adspolicy/answer/15936857
12.3 Health is a "sensitive interest category" in personalized ads, including "products, services, or procedures to treat or manage chronic health conditions, including over-the-counter medications and medical devices". For these ads advertiser-curated audiences are NOT allowed (Customer Match, your data segments/remarketing, Lookalike, audience expansion, custom segments with sensitive assets); predefined Google audiences (in-market, affinity) are allowed. Customer Match data cannot be used to infer sensitive categories. Whether cryo/infrared/body-roller devices fall in depends on chronic-condition framing; Google gives no wellness-equipment list. CHANGED vs "remarketing for everything". `[GOOGLE:POL-16701855]` https://support.google.com/adspolicy/answer/16701855 ; `[GOOGLE:POL-143465]` https://support.google.com/adspolicy/answer/143465 ; `[GOOGLE:POL-6299717]`
12.4 Demand Gen/Discovery use advertiser-curated audiences by default and "may be restricted from serving" for sensitive categories. `[GOOGLE:POL-143465]`
12.5 Destination requirements: NOT CHECKED.

## 13. Recommendations, auto-apply, optimization score

13.1 Optimization score = estimate of how well the account is set up to perform (0-100%), calculated in real time from statistics, settings, status, impact of available recommendations and recent recommendation history. Shown for active Search, Display, Video action, App, PMax, Demand Gen, Shopping. A setup estimate, not a performance KPI. CONFIRMED. `[GOOGLE:HC-9061546]` https://support.google.com/google-ads/answer/9061546
13.2 Auto-apply: optional "Automatically apply recommendations"; will not raise budget; turn on/off any time from the Recommendations page (Auto-apply, manage subscribed items). CONFIRMED. `[GOOGLE:HC-10279006]` https://support.google.com/google-ads/answer/10279006 ; `[GOOGLE:HC-10276359]` https://support.google.com/google-ads/answer/10276359
- "From 26 Jan 2026 the add-RSA recommendation stops auto-applying": snippet only, NOT verified.

## 14. Search partners and Display expansion

14.1 Create-a-Search-campaign page has "Include Google search partners" and "Display Network" checkboxes. Whether pre-ticked for new campaigns: NOT FOUND in the page text. `[GOOGLE:HC-9510373]` https://support.google.com/google-ads/answer/9510373
14.2 Display Expansion moves to channel prioritization: from October 2026 priority tiers (High/Low) and optional daily budget cap per channel; from February 2027 Search campaigns with Display Expansion switch automatically; to keep the old setup set Display Network to Low priority with 50% allocation. Old behaviour = unspent budget, 50% allocation in the backend. CHANGED. `[GOOGLE:HC-7193800]` https://support.google.com/google-ads/answer/7193800

## 15. Brand settings

15.1 Brand inclusions (Search): restrict traffic to queries about chosen brands; campaign or ad group level; exclusions beat inclusions; brand lists work with newest broad match across languages. Limits: 10 brand lists per campaign, 5,000 brands per list, 10,000 lists per account. Brand inclusions are upgrading into AI Max (from 27 May 2025); adding a new list needs AI Max on. CHANGED. `[GOOGLE:HC-13721847]` https://support.google.com/google-ads/answer/13721847 ; `[GOOGLE:HC-14453047]` https://support.google.com/google-ads/answer/14453047 ; `[GOOGLE:HC-6372658]`
15.2 Brand exclusions: Search and PMax (PMax: Search and Shopping inventory). Announcements feed dates "New brand settings in Search and Performance Max" 29 Jun 2023. `[GOOGLE:HC-14505308]` https://support.google.com/google-ads/answer/14505308 ; `[GOOGLE:HC-ANN-9048695]`

## 16. Lead form assets

16.1 Lead forms can be added to Search and Performance Max campaigns (page text). Leads are stored 60 days; manual CSV download only last 30 days; API export up to 60 days; webhook and Zapier also available. CONFIRMED. `[GOOGLE:HC-9423234]` https://support.google.com/google-ads/answer/9423234
16.2 Webhook: generate URL and key; leads sent by HTTP POST right after submission; key validates; a lead may arrive more than once, dedupe by lead_id; test with a small-budget campaign. CONFIRMED. `[GOOGLE:HC-16729613]` https://support.google.com/google-ads/answer/16729613 ; `[GOOGLE:HC-17051188]` https://support.google.com/google-ads/answer/17051188
16.3 CRM-qualified leads back into Ads: see 8.5 and 8.6.

## Tag table

| Tag | URL | Title | Checked |
|---|---|---|---|
| HC-2567043 | https://support.google.com/google-ads/answer/2567043 | Choose the right campaign type | 2026-12-06 |
| HC-6340491 | https://support.google.com/google-ads/answer/6340491 | About Video campaigns | 2026-12-06 |
| HC-15110871 | https://support.google.com/google-ads/answer/15110871 | Video Action Campaigns are being upgraded to Demand Gen | 2026-12-06 |
| HC-17051545 | https://support.google.com/google-ads/answer/17051545 | Google Display Ads campaigns have a new home in Demand Gen | 2026-12-06 |
| HC-15910187 | https://support.google.com/google-ads/answer/15910187 | How AI Max for Search campaigns works | 2026-12-06 |
| HC-15909989 | https://support.google.com/google-ads/answer/15909989 | Set up AI Max for Search campaigns | 2026-12-06 |
| HC-10724817 | https://support.google.com/google-ads/answer/10724817 | About Performance Max campaigns | 2026-12-06 |
| HC-14587068 | https://support.google.com/google-ads/answer/14587068 | Answering Your Top Questions About Performance Max | 2026-12-06 |
| HC-15726455 | https://support.google.com/google-ads/answer/15726455 | Negative keywords in Performance Max campaigns | 2026-12-06 |
| HC-16127398 | https://support.google.com/google-ads/answer/16127398 | More goals and image controls coming to Performance Max | 2026-12-06 |
| HC-16451273 | https://support.google.com/google-ads/answer/16451273 | Unlock more visibility and control in Performance Max | 2026-12-06 |
| HC-16279166 | https://support.google.com/google-ads/answer/16279166 | Evaluate Performance Max Results | 2026-12-06 |
| HC-16327396 | https://support.google.com/google-ads/answer/16327396 | About the search terms report in Performance Max | 2026-12-06 |
| HC-14005157 | https://support.google.com/google-ads/answer/14005157 | Troubleshooting the new customer acquisition goal | 2026-12-06 |
| HC-17091269 | https://support.google.com/google-ads/answer/17091269 | Performance Max campaigns specs and format requirements | 2026-12-06 |
| HC-7478529 | https://support.google.com/google-ads/answer/7478529 | About keyword matching options | 2026-12-06 |
| HC-2453972 | https://support.google.com/google-ads/answer/2453972 | About negative keywords | 2026-12-06 |
| HC-11396330 | https://support.google.com/google-ads/answer/11396330 | About account-level negative keywords | 2026-12-06 |
| HC-2453983 | https://support.google.com/google-ads/answer/2453983 | About negative keyword lists | 2026-12-06 |
| HC-6372658 | https://support.google.com/google-ads/answer/6372658 | About your Google Ads account limits | 2026-12-06 |
| HC-7684791 | https://support.google.com/google-ads/answer/7684791 | About responsive search ads | 2026-12-06 |
| HC-9921843 | https://support.google.com/google-ads/answer/9921843 | About Ad Strength for responsive search ads | 2026-12-06 |
| HC-12073962 | https://support.google.com/google-ads/answer/12073962 | Use as many asset types as possible | 2026-12-06 |
| HC-2375416 | https://support.google.com/google-ads/answer/2375416 | About sitelink assets | 2026-12-06 |
| HC-6079510 | https://support.google.com/google-ads/answer/6079510 | About callout assets | 2026-12-06 |
| HC-6280012 | https://support.google.com/google-ads/answer/6280012 | About structured snippet assets | 2026-12-06 |
| HC-7065882 | https://support.google.com/google-ads/answer/7065882 | About Smart Bidding | 2026-12-06 |
| HC-6167148 | https://support.google.com/google-ads/answer/6167148 | Pick the right bid strategy | 2026-12-06 |
| HC-13020501 | https://support.google.com/google-ads/answer/13020501 | About Smart Bidding learning | 2026-12-06 |
| HC-6268632 | https://support.google.com/google-ads/answer/6268632 | About target CPA bidding | 2026-12-06 |
| HC-10369906 | https://support.google.com/google-ads/answer/10369906 | About seasonality adjustments | 2026-12-06 |
| HC-10370710 | https://support.google.com/google-ads/answer/10370710 | About data exclusions | 2026-12-06 |
| HC-6167118 | https://support.google.com/google-ads/answer/6167118 | About Quality Score for Search campaigns | 2026-12-06 |
| HC-1722038 | https://support.google.com/google-ads/answer/1722038 | About advanced location options | 2026-12-06 |
| HC-1722078 | https://support.google.com/google-ads/answer/1722078 | About language targeting | 2026-12-06 |
| HC-11461796 | https://support.google.com/google-ads/answer/11461796 | About primary and secondary conversion actions | 2026-12-06 |
| HC-4677036 | https://support.google.com/google-ads/answer/4677036 | About account-default conversion goals | 2026-12-06 |
| HC-9143218 | https://support.google.com/google-ads/answer/9143218 | About campaign-specific conversion goals | 2026-12-06 |
| HC-3438531 | https://support.google.com/google-ads/answer/3438531 | About conversion counting options | 2026-12-06 |
| HC-3123169 | https://support.google.com/google-ads/answer/3123169 | About conversion windows | 2026-12-06 |
| HC-6259715 | https://support.google.com/google-ads/answer/6259715 | About attribution models | 2026-12-06 |
| HC-ANN-9048695 | https://support.google.com/google-ads/announcements/9048695?hl=en-GB | New features & announcements (Google Ads) | 2026-12-06 |
| DEV-BLOG-ARCHIVE | https://developers.google.com/ads/blog/posts/archive | Archive - Ads - Google for Developers | 2026-12-06 |
| DEV-MCP | https://developers.google.com/google-ads/api/docs/developer-toolkit/mcp-server | Google Ads MCP server: Developer integration guide | 2026-12-06 |
| HC-16782203 | https://support.google.com/google-ads/answer/16782203 | Enhanced conversions for leads implementation checklist | 2026-12-06 |
| HC-15081888 | https://support.google.com/google-ads/answer/15081888 | Guidelines for importing offline conversions | 2026-12-06 |
| HC-10029210 | https://support.google.com/google-ads/answer/10029210 | Offline conversion imports FAQs | 2026-12-06 |
| HC-7548399 | https://support.google.com/google-ads/answer/7548399 | Use the Google tag for Google Ads conversion tracking | 2026-12-06 |
| GTM-6105160 | https://support.google.com/tagmanager/answer/6105160 | Google Ads conversions - Tag Manager Help | 2026-12-06 |
| HC-13802165 | https://support.google.com/google-ads/answer/13802165 | Consent mode reference | 2026-12-06 |
| HC-16142339 | https://support.google.com/google-ads/answer/16142339 | Verify your consent signals for EEA users | 2026-12-06 |
| HC-14009343 | https://support.google.com/google-ads/answer/14009343 | Obtain user consent | 2026-12-06 |
| HC-7519537 | https://support.google.com/google-ads/answer/7519537 | [GA4] Product linking: Link GA4 properties and Google Ads | 2026-12-06 |
| GA4-9379420 | https://support.google.com/analytics/answer/9379420 | Connect Google Ads to Google Analytics | 2026-12-06 |
| HC-2375435 | https://support.google.com/google-ads/answer/2375435 | Create conversions from Google Analytics events in Google Ads | 2026-12-06 |
| GA4-13965727 | https://support.google.com/analytics/answer/13965727 | Conversions vs. key events in Google Analytics | 2026-12-06 |
| GA4-12800258 | https://support.google.com/analytics/answer/12800258 | [GA4] Share audiences with your linked advertising products | 2026-12-06 |
| GA4-7667196 | https://support.google.com/analytics/answer/7667196 | Data retention - Analytics Help | 2026-12-06 |
| POL-6299717 | https://support.google.com/adspolicy/answer/6299717 | Customer Match policy | 2026-12-06 |
| HC-7474166 | https://support.google.com/google-ads/answer/7474166 | Fix Customer Match issues with list upload, small list size, or low volume | 2026-12-06 |
| HC-6379332 | https://support.google.com/google-ads/answer/6379332 | About Customer Match | 2026-12-06 |
| HC-7476585 | https://support.google.com/google-ads/answer/7476585 | About your data segment compatibility | 2026-12-06 |
| HC-2497941 | https://support.google.com/google-ads/answer/2497941 | About audience segments | 2026-12-06 |
| HC-13541369 | https://support.google.com/google-ads/answer/13541369 | Use Lookalike segments to grow your audience | 2026-12-06 |
| HC-16902001 | https://support.google.com/google-ads/answer/16902001 | Use Lookalike segments in Demand Gen as a Targeting Constraint | 2026-12-06 |
| HC-7365594 | https://support.google.com/google-ads/answer/7365594 | About "Targeting" and "Observation" settings | 2026-12-06 |
| HC-13695777 | https://support.google.com/google-ads/answer/13695777 | About Demand Gen campaigns | 2026-12-06 |
| HC-14509385 | https://support.google.com/google-ads/answer/14509385 | Demand Gen Frequently Asked Questions (FAQ) | 2026-12-06 |
| POL-176031 | https://support.google.com/adspolicy/answer/176031 | Healthcare and medicines | 2026-12-06 |
| POL-15595718 | https://support.google.com/adspolicy/answer/15595718 | Unapproved substances | 2026-12-06 |
| POL-16257516 | https://support.google.com/adspolicy/answer/16257516 | Update to Healthcare and Medicines Policy (June 2025) | 2026-12-06 |
| POL-15936857 | https://support.google.com/adspolicy/answer/15936857 | Unreliable claims | 2026-12-06 |
| POL-16701855 | https://support.google.com/adspolicy/answer/16701855 | Health in personalized advertising | 2026-12-06 |
| POL-143465 | https://support.google.com/adspolicy/answer/143465 | Restricted targeting in Personalized advertising | 2026-12-06 |
| HC-9061546 | https://support.google.com/google-ads/answer/9061546 | About optimization score | 2026-12-06 |
| HC-10279006 | https://support.google.com/google-ads/answer/10279006 | About applying recommendations automatically | 2026-12-06 |
| HC-10276359 | https://support.google.com/google-ads/answer/10276359 | Manage auto-apply recommendations | 2026-12-06 |
| HC-9510373 | https://support.google.com/google-ads/answer/9510373 | Create a Search campaign | 2026-12-06 |
| HC-7193800 | https://support.google.com/google-ads/answer/7193800 | About Display Expansion on Search campaigns | 2026-12-06 |
| HC-13721847 | https://support.google.com/google-ads/answer/13721847 | About brand settings for Search and Performance Max | 2026-12-06 |
| HC-14453047 | https://support.google.com/google-ads/answer/14453047 | Apply brand inclusions to Search campaigns | 2026-12-06 |
| HC-14505308 | https://support.google.com/google-ads/answer/14505308 | Apply brand exclusions to Performance Max or Search campaigns | 2026-12-06 |
| HC-9423234 | https://support.google.com/google-ads/answer/9423234 | About lead form assets | 2026-12-06 |
| HC-16729613 | https://support.google.com/google-ads/answer/16729613 | How to set up a webhook integration for a lead form | 2026-12-06 |
| HC-17051188 | https://support.google.com/google-ads/answer/17051188 | Best practices to integrate lead form ads with your CRM | 2026-12-06 |
| DEV-CHANGE-EVENT | https://developers.google.com/google-ads/api/docs/change-event | Change Event (Google Ads API) | 2026-12-06 |
| DEV-FIELDS-CAMPAIGN | https://developers.google.com/google-ads/api/fields/v22/campaign | campaign (Google Ads API fields v22; current API version is newer, confirm in the current version) | 2026-12-06 |
| DEV-RECOMMENDATIONS | https://developers.google.com/google-ads/api/docs/recommendations | Recommendations (Google Ads API) | 2026-12-06 |
| DEV-ADS-OFFLINE | https://developers.google.com/google-ads/api/docs/conversions/upload-offline | Manage offline conversions (Google Ads API) | 2026-12-06 |
| DEV-ADS-UPLOAD-ERRORS | https://developers.google.com/google-ads/api/reference/rpc/v22/ConversionUploadErrorEnum.ConversionUploadError | ConversionUploadError | 2026-12-06 |
| DEV-BLOG-2026-06-BIDDING | https://developers.google.com/ads/blog/posts/2026/06/updates-to-smart-bidding-strategy | Updates to Smart Bidding Strategy Naming and Organization in Google Ads | 2026-12-06 |
| DEV-CONSENT | https://developers.google.com/tag-platform/security/guides/consent | Set up consent mode on websites | 2026-12-06 |
| DEV-DATA-MANAGER | https://developers.google.com/data-manager/api | Data Manager API | 2026-12-06 |
| GA4-10085872 | https://support.google.com/analytics/answer/10085872 | Rename and generate new events | 2026-12-06 |
| GA4-10104470 | https://support.google.com/analytics/answer/10104470 | Filter out internal traffic | 2026-12-06 |
| GA4-9267572 | https://support.google.com/analytics/answer/9267572 | Create, edit, and archive audiences | 2026-12-06 |
| GTM-7549390 | https://support.google.com/tagmanager/answer/7549390 | Conversion linker - Tag Manager Help | 2026-12-06 |
| HC-10000067 | https://support.google.com/google-ads/answer/10000067 | About consent mode | 2026-12-06 |
| HC-10486938 | https://support.google.com/google-ads/answer/10486938 | About campaign total budgets | 2026-12-06 |
| HC-10537509 | https://support.google.com/google-ads/answer/10537509 | About optimized targeting | 2026-12-06 |
| HC-10538014 | https://support.google.com/google-ads/answer/10538014 | Use optimized targeting | 2026-12-06 |
| HC-10683687 | https://support.google.com/google-ads/answer/10683687 | About custom experiments | 2026-12-06 |
| HC-10989978 | https://support.google.com/google-ads/answer/10989978 | Use Tag Assistant to troubleshoot your unverified or inactive conversion actions | 2026-12-06 |
| HC-11127882 | https://support.google.com/google-ads/answer/11127882 | Improving the search terms report while maintaining user privacy | 2026-12-06 |
| HC-11259373 | https://support.google.com/google-ads/answer/11259373 | About text customization in Search campaigns | 2026-12-06 |
| HC-11459091 | https://support.google.com/google-ads/answer/11459091 | About qualified leads and converted leads | 2026-12-06 |
| HC-12764663 | https://support.google.com/google-ads/answer/12764663 | About content suitability | 2026-12-06 |
| HC-12997711 | https://support.google.com/google-ads/answer/12997711 | About Performance Max experiments | 2026-12-06 |
| HC-13695389 | https://support.google.com/google-ads/answer/13695389 | Create a Demand Gen campaign | 2026-12-06 |
| HC-13775965 | https://support.google.com/google-ads/answer/13775965 | Performance Max best practices for lead generation | 2026-12-06 |
| HC-13812240 | https://support.google.com/google-ads/answer/13812240 | About offline data diagnostics | 2026-12-06 |
| HC-13826584 | https://support.google.com/google-ads/answer/13826584 | Experiments frequently asked questions (FAQs) | 2026-12-06 |
| HC-13827420 | https://support.google.com/google-ads/answer/13827420 | Set up Uplift experiments for Performance Max | 2026-12-06 |
| HC-14009635 | https://support.google.com/google-ads/answer/14009635 | Set up consent mode | 2026-12-06 |
| HC-14310715 | https://support.google.com/google-ads/answer/14310715 | FAQs About the EU user consent policy for Customer Match upload partners | 2026-12-06 |
| HC-14337539 | https://support.google.com/google-ads/answer/14337539 | About Final URL expansion in Performance Max | 2026-12-06 |
| HC-14546648 | https://support.google.com/google-ads/answer/14546648 | How to provide consent for Customer Match | 2026-12-06 |
| HC-14767319 | https://support.google.com/google-ads/answer/14767319 | Use search themes with your Performance Max campaign | 2026-12-06 |
| HC-148778 | https://support.google.com/google-ads/answer/148778 | About the Ad preview and diagnosis tool | 2026-12-06 |
| HC-14881035 | https://support.google.com/google-ads/answer/14881035 | About auto-pause for low activity keywords | 2026-12-06 |
| HC-15249267 | https://support.google.com/google-ads/answer/15249267 | About the enhanced conversions for leads diagnostics report | 2026-12-06 |
| HC-15713840 | https://support.google.com/google-ads/answer/15713840 | About enhanced conversions for leads | 2026-12-06 |
| HC-15973205 | https://support.google.com/google-ads/answer/15973205 | Channel controls in Demand Gen campaigns | 2026-12-06 |
| HC-16041697 | https://support.google.com/google-ads/answer/16041697 | YouTube Shorts ads: Asset specs and best practices | 2026-12-06 |
| HC-16176749 | https://support.google.com/google-ads/answer/16176749 | About asset group URL options in Performance Max | 2026-12-06 |
| HC-16214371 | https://support.google.com/google-ads/answer/16214371 | Enhance your conversion measurement and ad performance with Google tag gateway for advertisers | 2026-12-06 |
| HC-16286960 | https://support.google.com/google-ads/answer/16286960 | Search Partner Network (SPN) Announcements | 2026-12-06 |
| HC-16450159 | https://support.google.com/google-ads/answer/16450159 | About AI Max experiments | 2026-12-06 |
| HC-16489313 | https://support.google.com/google-ads/answer/16489313 | Use text guidelines with Performance Max and Search campaigns (beta) | 2026-12-06 |
| HC-16738708 | https://support.google.com/google-ads/answer/16738708 | Turn text customization on or off in Search campaigns | 2026-12-06 |
| HC-16884284 | https://support.google.com/google-ads/answer/16884284 | Updates to your enhanced conversions settings | 2026-12-06 |
| HC-1704424 | https://support.google.com/google-ads/answer/1704424 | Manage your spend in Google Ads | 2026-12-06 |
| HC-1704443 | https://support.google.com/google-ads/answer/1704443 | About overdelivery and your average daily budget | 2026-12-06 |
| HC-17061251 | https://support.google.com/google-ads/answer/17061251 | Changes to target based bid strategies | 2026-12-06 |
| HC-17091672 | https://support.google.com/google-ads/answer/17091672 | Demand Gen campaigns specs and format requirements | 2026-12-06 |
| HC-17125145 | https://support.google.com/google-ads/answer/17125145 | Frequently asked questions about changes to Target-based bid strategies | 2026-12-06 |
| HC-17140115 | https://support.google.com/google-ads/answer/17140115 | Use AI content label settings and disclosures | 2026-12-06 |
| HC-17141078 | https://support.google.com/google-ads/answer/17141078 | About video assets specifications and ad format guidelines for Demand Gen campaigns | 2026-12-06 |
| HC-1722047 | https://support.google.com/google-ads/answer/1722047 | About the Google Search Network | 2026-12-06 |
| HC-18385152 | https://support.google.com/google-ads/answer/18385152 | About channel prioritization and budget allocation | 2026-12-06 |
| HC-18826097 | https://support.google.com/google-ads/answer/18826097 | About ads in AI-powered experiences in Google Search | 2026-12-06 |
| HC-19888 | https://support.google.com/google-ads/answer/19888 | About change history | 2026-12-06 |
| HC-2375423 | https://support.google.com/google-ads/answer/2375423 | About overdelivery and your average daily budget | 2026-12-06 |
| HC-2375454 | https://support.google.com/google-ads/answer/2375454 | Choose your bid and budget | 2026-12-06 |
| HC-2375464 | https://support.google.com/google-ads/answer/2375464 | About video ad formats | 2026-12-06 |
| HC-2453978 | https://support.google.com/google-ads/answer/2453978 | About keyword status | 2026-12-06 |
| HC-2454012 | https://support.google.com/google-ads/answer/2454012 | Exclude specific webpages and videos | 2026-12-06 |
| HC-2472708 | https://support.google.com/google-ads/answer/2472708 | About the search terms report | 2026-12-06 |
| HC-2472738 | https://support.google.com/google-ads/answer/2472738 | How your data segments work | 2026-12-06 |
| HC-2545661 | https://support.google.com/google-ads/answer/2545661 | Expand your reach to YouTube users | 2026-12-06 |
| HC-2616014 | https://support.google.com/google-ads/answer/2616014 | Low search volume: Definition | 2026-12-06 |
| HC-2701222 | https://support.google.com/google-ads/answer/2701222 | About your data segments for Search ads | 2026-12-06 |
| HC-2732132 | https://support.google.com/google-ads/answer/2732132 | About bid adjustments | 2026-12-06 |
| HC-3022575 | https://support.google.com/google-ads/answer/3022575 | About Keyword Planner forecasts | 2026-12-06 |
| HC-3030657 | https://support.google.com/google-ads/answer/3030657 | About cross-account conversion tracking | 2026-12-06 |
| HC-3095550 | https://support.google.com/google-ads/answer/3095550 | About auto-tagging | 2026-12-06 |
| HC-6034106 | https://support.google.com/google-ads/answer/6034106 | Use frequency capping | 2026-12-06 |
| HC-6055025 | https://support.google.com/google-ads/answer/6055025 | Skippable in-stream ads | 2026-12-06 |
| HC-6058574 | https://support.google.com/google-ads/answer/6058574 | About dynamic sitelink assets | 2026-12-06 |
| HC-6076199 | https://support.google.com/google-ads/answer/6076199 | About tracking in Google Ads | 2026-12-06 |
| HC-6095882 | https://support.google.com/google-ads/answer/6095882 | Measure calls from ads | 2026-12-06 |
| HC-6098371 | https://support.google.com/google-ads/answer/6098371 | About dynamic structured snippet assets | 2026-12-06 |
| HC-6100664 | https://support.google.com/google-ads/answer/6100664 | About phone call conversion tracking | 2026-12-06 |
| HC-6305348 | https://support.google.com/google-ads/answer/6305348 | Set up tracking with ValueTrack parameters | 2026-12-06 |
| HC-7102995 | https://support.google.com/google-ads/answer/7102995 | Add negative keywords to campaigns | 2026-12-06 |
| HC-7175034 | https://support.google.com/google-ads/answer/7175034 | About account level automated assets | 2026-12-06 |
| HC-7331110 | https://support.google.com/google-ads/answer/7331110 | Exclude placements at the account level | 2026-12-06 |
| HC-7337243 | https://support.google.com/google-ads/answer/7337243 | Use Keyword Planner | 2026-12-06 |
| HC-7381968 | https://support.google.com/google-ads/answer/7381968 | About Maximize conversions bidding | 2026-12-06 |
| HC-7686447 | https://support.google.com/google-ads/answer/7686447 | About conversion adjustments | 2026-12-06 |
| HC-9054021 | https://support.google.com/google-ads/answer/9054021 | Add a Final URL suffix | 2026-12-06 |
| HC-9121108 | https://support.google.com/google-ads/answer/9121108 | About Target impression share bidding | 2026-12-06 |
| HC-9566341 | https://support.google.com/google-ads/answer/9566341 | About image assets for Search campaigns | 2026-12-06 |
| HC-9841640 | https://support.google.com/google-ads/answer/9841640 | Google Ads account suspensions overview | 2026-12-06 |
| HC-9978556 | https://support.google.com/google-ads/answer/9978556 | About access levels in your Google Ads account | 2026-12-06 |
| POL-10249050 | https://support.google.com/adspolicy/answer/10249050 | YouTube and Discover Feed ad requirements | 2026-12-06 |
| POL-10347108 | https://support.google.com/adspolicy/answer/10347108 | Image assets format requirements | 2026-12-06 |
| POL-1054210 | https://support.google.com/adspolicy/answer/1054210 | Sitelink asset requirements | 2026-12-06 |
| POL-15938075 | https://support.google.com/adspolicy/answer/15938075 | Circumventing systems | 2026-12-06 |
| POL-17257106 | https://support.google.com/adspolicy/answer/17257106 | Updates to AI labeling requirements (July 2026) | 2026-12-06 |
| POL-6020955 | https://support.google.com/adspolicy/answer/6020955 | Misrepresentation | 2026-12-06 |
| POL-6021546 | https://support.google.com/adspolicy/answer/6021546 | Editorial | 2026-12-06 |
| POL-6118 | https://support.google.com/adspolicy/answer/6118 | Trademarks | 2026-12-06 |
| POL-6368661 | https://support.google.com/adspolicy/answer/6368661 | Destination requirements | 2026-12-06 |
| POL-9338593 | https://support.google.com/adspolicy/answer/9338593 | Fix a disapproved ad or appeal a policy decision | 2026-12-06 |
| HC-9162992 | https://support.google.com/google-ads/answer/9162992 | Use placement exclusion lists across your accounts | 2026-12-07 |
| HC-15479791 | https://support.google.com/google-ads/answer/15479791 | How to upgrade offline imports | 2026-12-07 |
| HC-7474263 | https://support.google.com/google-ads/answer/7474263 | About the customer matching process | 2026-12-07 |
| HC-9066030 | https://support.google.com/google-ads/answer/9066030 | How to use combined segments | 2026-12-07 |
| HC-9066029 | https://support.google.com/google-ads/answer/9066029 | About combined segments | 2026-12-07 |
| HC-2471185 | https://support.google.com/google-ads/answer/2471185 | About Dynamic Search Ads | 2026-12-07 |
| DEV-BLOG-2026-06-DSA | https://developers.google.com/ads/blog/posts/2026/06/dynamic-search-ads-dsa-automigration | DSA Automigration Delayed to February 2027 and Campaign Creation Restored | 2026-12-07 |
| HC-6318747 | https://support.google.com/google-ads/answer/6318747 | Monitor your experiments | 2026-12-07 |
| HC-6261395 | https://support.google.com/google-ads/answer/6261395 | Set up a custom experiment | 2026-12-07 |
| HC-10518330 | https://support.google.com/google-ads/answer/10518330 | About conversion value rules | 2026-12-07 |
| HC-14005876 | https://support.google.com/google-ads/answer/14005876 | How customer lifecycle goals detect customer segments | 2026-12-07 |
| HC-12080169 | https://support.google.com/google-ads/answer/12080169 | About customer lifecycle goals | 2026-12-07 |
| HC-1722023 | https://support.google.com/google-ads/answer/1722023 | About attribution reports | 2026-12-07 |
| HC-16049135 | https://support.google.com/google-ads/answer/16049135 | Performance Max account-level automated assets | 2026-12-07 |
| HC-12497613 | https://support.google.com/google-ads/answer/12497613 | About business information | 2026-12-07 |
| HC-16399666 | https://support.google.com/google-ads/answer/16399666 | About view-through conversion optimized bidding for Demand Gen campaigns | 2026-12-07 |
| GTM-12131703 | https://support.google.com/tagmanager/answer/12131703 | Configure your Google tag settings | 2026-12-07 |
| GA4-12195621 | https://support.google.com/analytics/answer/12195621 | [GA4] Engagement rate and bounce rate | 2026-12-07 |

## 17. Google Ads MCP server (live data, optional) — checked 2026-12-06

Source: https://developers.google.com/google-ads/api/docs/developer-toolkit/mcp-server (last updated 2026-12-02). Tag: `[GOOGLE:DEV-MCP]`.

- Official open-source server `google-ads-mcp` (repo github.com/googleads/google-ads-mcp), Python ≥3.10, stdio locally or streamable-http on Cloud Run. Current pin in the guide: `google-ads-mcp==0.0.6` via `pipx run`.
- Auth: Application Default Credentials (`gcloud auth application-default login --scopes=https://www.googleapis.com/auth/adwords,...`) or a service account. Developer tokens were sunset on 2026-09-09; API access level is set by the Google Cloud project (Test access by default; production needs Explorer/Basic/Standard). MCC access: `GOOGLE_ADS_LOGIN_CUSTOMER_ID`.
- Read tools (v0.0.6 names with namespace prefix): `customers_list_accessible_customers`, `search_search` (structured GAQL: customer_id, resource, fields, conditions, orderings, limit), `metadata_get_resource_metadata`. Resources: discovery-document, metrics, segments, release-notes.
- Mutate tools (partial): `assets_create_asset`, `assets_upload_video_asset`, `labels_manage_labels`, `labels_manage_label_associations`; two-step propose (`validate_only=True`) → confirm with checksum. No campaign/budget/bid mutations.
- Strict read-only: `tools_config.yaml` with `labels: false`, `assets: false`; path via `GOOGLE_ADS_MCP_TOOLS_CONFIG`.

## 18. Additions checked 2026-12-07

Same method as above (official pages opened and read; search used only to find URLs). Status key as in "How checked".

18.1 Placement exclusion lists: a client account can hold up to 20 lists and apply them to chosen campaigns; a manager account up to 3 lists (up to 250,000 exclusions each) applied to chosen accounts. Single account-level exclusions apply to the whole account, PMax included, and since March 2024 to search partners; up to 65,000 per account. CHANGED vs "shared lists only in a manager account". `[GOOGLE:HC-9162992]` https://support.google.com/google-ads/answer/9162992 ; `[GOOGLE:HC-7331110]`
18.2 Offline imports: every upload needs a timestamp plus GCLID, user data or GBRAID/WBRAID; GCLID is required only when the tag does not collect user data; send both when available. Recommended route: Data Manager (connectors, Google Sheets, HTTPS, SFTP), the API when no connector fits; new API integrations must use the Data Manager API. CONFIRMED. `[GOOGLE:HC-15479791]` https://support.google.com/google-ads/answer/15479791
18.3 Customer Match: each hashed email is compared with the hashed emails and phones of Google Accounts; any email linked to a Google Account can match, not only Gmail; for gmail.com / googlemail.com dots are removed before hashing. CONFIRMED (the "Gmail only" claim is wrong). `[GOOGLE:HC-7474263]` https://support.google.com/google-ads/answer/7474263
18.4 Combined segments: AND / OR / NOT logic; usable in ad groups and campaigns, Display and Search included (no list for Demand Gen or Video on these pages); a segment with 1,000 members or fewer does not serve and Google pauses such campaigns or ad groups automatically. PARTIAL. `[GOOGLE:HC-9066030]` https://support.google.com/google-ads/answer/9066030 ; `[GOOGLE:HC-9066029]` https://support.google.com/google-ads/answer/9066029
18.5 Dynamic Search Ads: auto-migration moved from September 2026 to February 2027; new DSA creation restored on 15 Jun 2026 and switched off in January 2027; from February 2027 remaining DSA move to AI Max; Google advises migrating by hand and comparing AI Max with DSA in an experiment first. CHANGED. `[GOOGLE:HC-2471185]` https://support.google.com/google-ads/answer/2471185 ; `[GOOGLE:DEV-BLOG-2026-06-DSA]` https://developers.google.com/ads/blog/posts/2026/06/dynamic-search-ads-dsa-automigration
18.6 Experiments: the report uses a 95 % confidence interval by default, adjustable; applying the trial when it wins can be chosen at setup and is on by default for some experiment types, switched off on the Report page; edits to the original campaign are not copied to the experiment (PMax has "Experiment sync", which can roll back edits in the trial arm). PARTIAL. `[GOOGLE:HC-6318747]` https://support.google.com/google-ads/answer/6318747 ; `[GOOGLE:HC-6261395]` https://support.google.com/google-ads/answer/6261395
18.7 Conversion value rules: real-time adjustment for Target ROAS and Maximize conversion value; Search, Shopping, Display, PMax; conditions by audience, location, device, with a primary and an optional secondary condition; the rule multiplies or adds to the value already sent. Interaction with dynamic tag values: NOT FOUND. `[GOOGLE:HC-10518330]` https://support.google.com/google-ads/answer/10518330
18.8 Customer lifecycle goals (new customer acquisition): Search, PMax, Shopping, Demand Gen (Demand Gen: New Customer Value and New Customer Only only); New Customer Value needs value strategies, New Customer Only also allows Target CPA / Maximize conversions, High Value New Customer is a beta on value strategies; detection by Google's auto-detection (540 days of activity and tracked purchases), Customer Match / GA4 / tag lists (under 1,000 may hamper the goal) or the `new_customer` tag parameter. CONFIRMED. `[GOOGLE:HC-12080169]` https://support.google.com/google-ads/answer/12080169 ; `[GOOGLE:HC-14005876]` https://support.google.com/google-ads/answer/14005876
18.9 Attribution reports: Goals → Attribution with Conversion paths, Path metrics, Assisted conversions, Model comparison; lookback 30, 60 or 90 days; 2 years of history; assists and last-click columns but no ready ratio; offline conversions uploaded more than 7 days later are not included. PARTIAL. `[GOOGLE:HC-1722023]` https://support.google.com/google-ads/answer/1722023
18.10 Business name and logo: Search at account level (one each) and campaign level; PMax campaign level only (1 name, up to 5 logos), at account level only automated assets; advertiser assets beat automated ones, campaign level beats account level; a disapproved campaign logo can fall back to an approved account logo. PARTIAL. `[GOOGLE:HC-12497613]` https://support.google.com/google-ads/answer/12497613 ; `[GOOGLE:HC-16049135]` https://support.google.com/google-ads/answer/16049135
18.11 Demand Gen view-through optimisation: on by default in new Demand Gen campaigns (open beta); video assets on YouTube, Display and Discover only; offline conversions not supported; Google suggests a 1-day view-through window before turning it on. CONFIRMED. `[GOOGLE:HC-16399666]` https://support.google.com/google-ads/answer/16399666
18.12 PMax video: up to 15 videos per asset group (one per orientation minimum); orientations 16:9, 1:1, 9:16; "Excellent" strength needs own videos in all three, ≥ 10 s. CHANGED vs "5 videos". `[GOOGLE:HC-17091269]`
18.13 GA4 engaged sessions: longer than 10 s, or a key event, or 2+ page views; the 10-second timer is adjustable in the Google tag settings of the web stream. The allowed range is NOT FOUND. `[GOOGLE:GA4-12195621]` https://support.google.com/analytics/answer/12195621 ; `[GOOGLE:GTM-12131703]` https://support.google.com/tagmanager/answer/12131703
18.14 Excluding all mobile apps at once: NOT FOUND; official routes are single app placements, app categories, device targeting and content suitability settings. `[GOOGLE:HC-2454012]`
