# Remarketing gate: Health category, consent, Customer Match eligibility

Google facts checked 2026-12-06 (`[GOOGLE:…]`, tag → URL in `../../google-ads-audit/references/google-source-map.md`). `[RULE]` = this plugin's practitioner heuristic. Numeric thresholds are practitioner heuristics, not Google benchmarks; amounts in USD. Owner decisions and rules in the client profile (D<n>, R<n>) override the defaults below.

Run this gate **before any audience list is planned or built**. It is cheap and it decides whether the rest of the skill applies at all.

## 1. Why a gate

- Remarketing lists, Customer Match, Lookalike segments and audience expansion are **advertiser-curated audiences**. For ads in the Health sensitive interest category Google does not allow them; predefined Google audiences (in-market, affinity) stay allowed. Custom segments used with sensitive assets or landing pages serve only on Display, to a non-sensitive audience or contextually [GOOGLE:POL-16701855] [GOOGLE:POL-143465].
- Health is broad: physical and mental health conditions of any kind (including diseases, chronic or not), health of intimate organs and functions, invasive procedures (cosmetic surgery and injections included) and disability, plus products or services to treat or manage them, over-the-counter medicines and medical devices included [GOOGLE:POL-16701855]. It is judged on the product, ads and landing page, not on ad text alone [RULE]. Users under 18 get no personalized ads [GOOGLE:HC-7476585] [GOOGLE:POL-16701855].
- Google publishes no list of wellness equipment. Whether a device falls in depends on how ads and landing pages frame it (chronic-condition claims or not) [GOOGLE:POL-16701855].
- Demand Gen uses advertiser-curated audiences by default and may be restricted from serving in sensitive categories; there, sensitive-category ads are generally limited to YouTube and Discover with predefined Google audiences; Gmail and the Display Network are not available [GOOGLE:POL-143465] [GOOGLE:HC-13695777].
- Customer Match data must not be used to infer sensitive categories [GOOGLE:POL-6299717].
- Run the gate per **product × market × site**: one site can be clean while another carries claims [RULE].

## 2. Health check

Answer for the ads, assets, video voice-overs and landing pages that would use the lists, and for the pages the lists would be built from.

| # | Question | Look at | "Yes" means |
|---|---|---|---|
| H1 | Does any ad, asset, video or landing page say or imply that the product treats, relieves or manages a health condition, chronic or not, physical or mental (pain, arthritis, inflammation, obesity, diabetes, depression, anxiety, insomnia, injury recovery…), an intimate-health function, a disability, or promotes an invasive or cosmetic procedure? | ad text, voice-over, landing page, product page | restricted |
| H2 | Is the product registered, sold or described as a medical device ("medical-grade", indications, clinical use on patients)? | product page, spec sheet, certificates page | restricted |
| H3 | Do landing pages list diseases or indications, show body before/after, or patient testimonials with health results? | landing pages, case studies | restricted |
| H4 | Would a list be built from pages about conditions, symptoms or treatments? | proposed list rules | never build that list [RULE] |
| H5 | Does the CRM list hold or imply health data (patients, conditions, treatments)? | CRM fields, list source | never upload [GOOGLE:POL-6299717] |
| H6 | Is the buyer a business and is the message the business case (revenue per session, footprint, service, financing), not the end user's health? | ads, landing pages | lowers risk; not a guarantee |

**Verdict**

- 🔴 **Restricted** — H1, H2 or H3 is "yes" for the ads that would use lists. No remarketing lists, Customer Match, Lookalike, optimized targeting / audience expansion or sensitive custom segments for those ads [GOOGLE:POL-16701855] [GOOGLE:POL-143465]. Options for the owner:
  1. a separate business-case ad set: ads and landing pages without condition wording, lists built only from those pages — then re-run the gate [RULE]. The flag can sit on the whole domain, so a page on the same domain may not lift it: after the paused build check the policy status of ads and audiences; if still restricted, use a separate domain for the business offer (Google suggests a different domain) or appeal [GOOGLE:HC-7476585] [GOOGLE:POL-16701855];
  2. Search keywords and predefined Google audiences only, no lists [GOOGLE:POL-16701855];
  3. no remarketing for this product.
- 🟡 **Unclear** — no explicit claim, but the product category is close to health. Treat as 🔴 until the owner decides after a policy review; record the decision as D<n> with date. After the paused build, check the policy status of every ad and audience before any spend [RULE].
- 🟢 **Clear** — business-case product, no condition framing anywhere the lists touch. Proceed. Re-run whenever ads, landing pages or the site's product pages change [RULE].

Healthcare and unreliable-claims rules apply to every creative regardless of this verdict [GOOGLE:POL-176031] [GOOGLE:POL-15936857] — checked in `google-ads-copy`.
Never put condition or treatment words into list, campaign, ad group, conversion or URL-parameter names [RULE].

## 3. Consent (EEA, UK, Switzerland)

- Consent is required for users in the EEA, the United Kingdom and Switzerland; tags send `ad_user_data` and `ad_personalization`. Both granted = personalized ads, which remarketing is [GOOGLE:HC-13802165]. Verify that the signals arrive [GOOGLE:HC-16142339]; obtaining consent is the advertiser's job [GOOGLE:HC-14009343].
- GA4 audiences reach Google Ads only with personalized advertising on [GOOGLE:GA4-12800258].
- Customer Match upload for EEA/UK/CH users: in the UI, confirm consent in Audience Manager [GOOGLE:HC-14546648]. Through an API both `ad_user_data` and `ad_personalization` must be GRANTED or the rows are not processed; upload users with different consent statuses in separate jobs; IP and time matching is not supported there [GOOGLE:HC-14546648] [GOOGLE:HC-14310715] [GOOGLE:HC-6379332] [GOOGLE:POL-6299717].
- New Customer Match integrations through the Google Ads API have been closed since 1 April 2026 without an allowlist; Google recommends Data Manager / Data Manager API [GOOGLE:HC-6379332] (check the current state in the account).
- Effect: lists in these markets fill only with users who allowed personalization, so they are smaller. Plan longer durations or merged lists there [RULE].
- Check: consent banner live on every EEA/UK/CH site; consent signals verified (`google-tracking-ga4`, tag setup §6); decisions recorded in profile `## Compliance`. Missing → status ⏸️ "not assessable" [RULE].
- Customer Match: first-party data only [GOOGLE:POL-6299717] [GOOGLE:HC-6379332]. Upload only contacts whose recorded consent or lawful basis allows ad use. That is the client's legal decision, recorded in the profile, not decided by this skill [RULE]. Same for privacy laws outside Europe [RULE].

## 4. Customer Match eligibility

- Customer Match needs a good policy-compliance and payment history; then every such advertiser may use it for **Observation and exclusions** [GOOGLE:POL-6299717].
- **Targeting and manual bid adjustments** need 90 days of Google Ads history and more than USD 50,000 lifetime spend [GOOGLE:POL-6299717].
- Uploads need at least 100 records; a list needs at least 100 members added or updated within 540 days; memberships expire after 540 days [GOOGLE:HC-6379332] [GOOGLE:HC-7474166].
- To serve, a list needs 100 active users in the last 30 days on each network (Search, Display, YouTube) [GOOGLE:HC-7476585].
- Google may attach unapplied Customer Match lists to Smart Bidding and optimized targeting on its own (YouTube already; others announced) [GOOGLE:HC-6379332]. While the Health gate is not 🟢, upload no CRM list for those ads [RULE].
- Not eligible for targeting → use CRM lists for exclusion (customers, distributors, open deals) and observation only [RULE].
- Lists come from the CRM, where leads from all sources meet — not exported from ad platforms one by one [RULE].
- Only the match fields leave the CRM. Raw exports are never stored with campaign files and are deleted after upload [RULE].

## 5. Narrow targeting and finance restrictions

- Do not build overly narrow segments from your own data (a tiny list on top of a narrow geo). This touches splits by country, product, recency and `CM_OpenDeals`; the privacy policy must disclose remarketing [GOOGLE:POL-143465].
- US and Canada, ads that offer financing or credit: no targeting by gender, age, parental or marital status, or ZIP code [GOOGLE:POL-143465]. Check any "financing estimate" offer before using it there [RULE].

## 6. Gate output

`Check | Product × market × site | Status ✅/⚠️/❌/⏸️ | Evidence (what, where, date) | Consequence` → verdict line `Remarketing gate: 🟢 pass | 🟡 owner decision | 🔴 no curated audiences` → what may be used (lists / Customer Match observation / Customer Match targeting / predefined audiences only) → owner sign-off line.
