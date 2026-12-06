# Setup and tracking

`[META:…]` / `[ANALOG:…]` → `SOURCE-MAP.md`; `[RULE]` = plugin default. Per-site tracking status, dataset per site and data-restriction risk: client profile → `## Sites` and `## Meta`; missing → ask the user.

## 1. Business Portfolio (ex-Business Manager)

- Two names, one thing: the container that owns Pages, payment methods, datasets and ad accounts. Ads run from an ad account inside it. [RULE]
- Default [RULE]: never advertise from a personal ad account — a restriction on the person can block every business asset they touch, while a business ad account can be replaced. Check the selected portfolio and ad account in the dropdown before every launch.
- Add a backup person to every asset (Page, IG, ad account, dataset) — basic access unless they actually work in Ads Manager. [RULE]
- Facebook Page and IG professional account connected to the portfolio. Any Page connected to that portfolio can be chosen at ad level, so changing Page keeps the account history. Never delete the portfolio that owns the ad account — everything inside goes with it. [RULE]
- Ad account time zone and currency are fixed; changing them means a new ad account and losing history. [RULE]
- Ad account limit: starts at 1 until a payment is confirmed, then follows spend history (no fixed number); one person can manage up to 25 ad accounts and an ad account can have up to 25 people. [META:HC-1026272311098874]
- Business verification: unlocks or speeds up features (e.g. customer-list audiences on new accounts); status is shown in Security Center. [META:HC-170456843145568] [META:HC-216940652189296] Political / social-issue ads and some countries' advertiser-disclosure rules need it as well. [RULE]

## 2. Account safety and billing

- **2FA:** required for business portfolios 90+ days old and recommended for all; people without it can be blocked from advertising through the portfolio. [META:HC-216940652189296] Default [RULE]: 2FA for everyone; ads you didn't create spending on the card are the classic sign of a takeover.
- Keep a backup payment method; failed payments lower account trust. [RULE]
- **Daily spending limit** on new / low-trust accounts makes ad sets spend below budget. Keep budgets at the intended level; the limit rises with on-time payments and steady delivery. Meta publishes no figure; the payment threshold and the daily spending limit are separate and both grow with payment history. [META:HC-1342874532544030]
- Trust only Business settings → notifications for messages "from Meta"; emails, DMs and tags claiming to be Meta are almost always phishing. Use a dedicated email address for the Meta login. [RULE]
- "Unusual activity" restriction on a new portfolio is common → Request review + ID verification. A "someone may have tried to access your account" prompt → authenticate; running ads continue, edits are blocked until done. [RULE]
- Read the warnings bar in Ads Manager (expired card, platform changes). [RULE]

## 3. Pixel (dataset)

- One dataset per business, created under Business settings → Data sources → Datasets (the old "Pixels" section). [META:HC-511197658391698]
- Default [RULE]: one dataset across products while the business and the buyer profile stay roughly the same; a separate one for a clearly different buyer — and, per client tracking decisions, separate datasets for sites whose content is sensitive (see §7 and client profile → `## Sites`).
- Install on every page that receives ad traffic: website, a separate checkout, email-tool landing pages. Not needed on third-party booking tools. [RULE]
- Install order [RULE]: partner integration → the platform's own guide (paste the dataset ID) → manual code by a developer, with events and parameters (purchase value and currency included).
- Some hosted funnel builders inject events automatically; others need the pixel and every event added page by page — check per platform in Test Events (§5). [RULE]
- Standard events: Meta has 17 — AddPaymentInfo, AddToCart, AddToWishlist, CompleteRegistration, Contact, CustomizeProduct, Donate, FindLocation, InitiateCheckout, Lead, Purchase, Schedule, Search, StartTrial, SubmitApplication, Subscribe, ViewContent. PageView is fired by the base code on every page and isn't in that list. [META:DEV-pixel-reference] Plugin minimum [RULE]: PageView, InitiateCheckout / AddToCart, Purchase, Lead. Mapping by campaign type: sign-up → Lead; webinar → Lead or CompleteRegistration; booked call → Schedule; SaaS trial → StartTrial / Subscribe; sale → Purchase (with value + currency); B2B enquiry form (e.g. a RollPro distributor request on `northwind-rollers.example`) → Lead.
- **Never run ads on broken tracking** — switch ads off, fix, then duplicate the campaign (don't delete it). Symptom: clicks but LPV = 0. [RULE]
- A platform that can't take a pixel at all → consider moving the page to one that can. [RULE]
- The pixel can go in before any ads run; it starts collecting immediately. [RULE]

## 4. Conversions API (CAPI)

- Server-side events that still arrive when the browser blocks the pixel (privacy settings, blockers, iOS). Meta recommends running pixel and CAPI together as a redundant set-up. [META:DEV-capi-dedup]
- Set-up: Events Manager → Settings → Conversions API → choose a partner (e.g. WordPress, WooCommerce, Wix, Shopify) or generate an access token and give token + dataset ID to the platform. CAPI Gateway / Signals Gateway exist too (§8). [RULE]
- Platform without CAPI → pixel alone is acceptable; re-check every few months and ask the vendor. [RULE]
- Events Manager colours: browser vs server; server above browser = CAPI recovering blocked events (expected). Some browser/server mismatch is normal. [RULE]
- **Timing.** Send server events in real time or near-real-time batches; `event_time` may be up to 7 days old, and one older event fails the whole request. [META:DEV-capi-best-practices] [META:DEV-capi-server-event] 48 h is the dedup and EMQ window, not a reporting lag. Default [RULE]: late server events are a set-up fault to fix, not normal delay; Meta vs backend gaps are judged with §6.
- **Offline / CRM conversions:** `action_source` values include `website`, `system_generated`, `physical_store`, `phone_call`, `chat` — the route for sending CRM-qualified leads or offline sales back to Meta. [META:DEV-capi-server-event]
- **Event match quality (EMQ):** scored 0–10, only for website events sent via CAPI (`action_source=website`), over the last 48 h. Parameter weight: email and click ID (`fbc`) high; FB login ID, date of birth, country, phone, `external_id`, browser ID (`fbp`) medium; name, city, postcode low. Meta publishes no target. [META:HC-765081237991954] Default [RULE]: record EMQ for each key event; act on "improve event quality" alerts by sending more customer parameters where privacy law allows; low EMQ is a Medium finding only when email / `fbc` are missing and the platform could send them; on hosted platforms that don't expose these settings, judge tracking by whether attributed values match the backend. No numeric pass mark.

## 5. Verifying events (Test Events)

1. Events Manager → Test Events → enter the URL → open it with Meta's button.
2. Do the action: scroll (PageView / ViewContent), click checkout, submit a form with your own test details; for purchases use a 100%-off coupon or the shop's test mode.
3. Confirm the events arrived; expand an event → Parameters to find `content_ids` / `content_name` for refined audiences. [RULE]
- During partner set-up a "no events on this page" message can be ignored → finish set-up, then verify. [RULE]
- A pixel-helper browser extension shows whether a page is sending events. [RULE]
- **Double counting** (e.g. Meta 10 registrations vs 5 real) → events fire twice → fix deduplication; only the result count is affected. [RULE] Dedup: pixel `eventID` = CAPI `event_id` **and** the same event name, within 48 h of the first event; the `fbp` / `external_id` fallback works only when the browser event arrives first. [META:DEV-capi-dedup]

## 6. Source of truth vs Meta attribution

- **Attribution.** Default: **7-day click + 1-day view**, plus **1-day engage-through** on the new standard model; click-through counts **link clicks only** (other clicks and 5-s video plays go to engage-through); the setting (1-day / 7-day click, 1-day view, 1-day engage-through) and the model (standard / incremental / custom) are chosen per ad set, ad sets with different models can't be compared in one table, and some accounts may still run older versions. [META:HC-460276478298895] Always write the attribution setting next to every Meta number. Lead / webinar funnels that sell on day 8+ still show ~0 ROAS in Ads Manager — never kill on that. [RULE]
- **API facts** (CRM dashboards pulling insights): `action_attribution_windows=default` = `["7d_click","1d_view"]`; still valid: `1d_click`, `7d_click`, `28d_click`, `1d_view`, `1d_ev`. `7d_view` and `28d_view` silently return no data since **12 Jan 2026**; unique-count and hourly breakdowns are kept 13 months, `frequency_value` 6 months, totals 37 months [META:DEV-insights-2025-10]. Since 10 Jun 2025 the API ignores `use_unified_attribution_setting` and `action_report_time`, so it matches Ads Manager [META:DEV-occ-2025]. Pass the windows explicitly and store them with the data [META:DEV-insights].
- **Source of truth = backend** (shop, CRM, email tool). Tag ad-sourced leads (e.g. "signup – ads") and report purchases from that tag against spend. Count shop revenue as mostly ad-driven unless there was a large organic push at the same time. Lead-gen: also pull CRM lead statuses (qualified / unqualified / won) — `METRICS-THRESHOLDS.md` §4. CRM name and status mapping: client profile → `## CRM`. [RULE]
- **Opening sanity check** (before any metric): echo back totals — spend, results, row counts per level; ad rows must add up to ad set and campaign totals, and the export dates / currency must match the request. Mismatch > 2% → stop and ask for a clean export. [ANALOG:ryze-audit]
- **Meta/backend ratio** = Meta-reported conversions ÷ backend conversions, same event, same dates, per 7-day window (state the attribution setting).
  - Analog: > 110% → likely double counting; < 60% → lost signal. [ANALOG:ryze-audit]
  - Default [RULE]: 60–110% normal — Meta somewhat below the backend is expected from privacy opt-outs (EU/UK especially) and the window. < 60% → check tracking (High when under 30–50%); > 110% → check dedup (`event_id` + event name), duplicate pixels / events on the same page, and view-through or engage-through credit (Critical if decisions or budgets rely on these counts).
- **Conversations started in DMs** (engagement / messaging campaigns): add purchase ROAS (total) columns for in-window sales; for later sales give each ad its own keyword or UTM link and read it in the analytics tool by campaign. [RULE]
- ROAS shown is front-end and inside the attribution window; track LTV separately. [RULE]
- **Breakdowns.** Breakdown totals (country etc.) may not add up to the totals because of privacy masking. [RULE] The **breakdown effect**: the system optimises marginal cost, so average CPA per placement / ad / ad set in a breakdown misleads; judge at campaign level with campaign budget, at ad set level with several ads or Advantage+ placements [META:HC-770303663944673]. Default [RULE]: exclusions read from breakdowns are hypotheses to test in a duplicate, never proof.

## 7. Sensitive data (health, finance, other)

Meta framework [META:HC-361948878201809] [META:HC-511197658391698] [META:HC-124742407297678] [META:HC-1055828013359808]:
- **Prohibited information:** health, financial status and other sensitive data must not be sent in URLs, parameters, custom event names, custom conversions or custom audience names.
- **Data source categories:** advertisers have 60 days to self-categorise a dataset. Restricted categories get **core setup** (custom parameters and everything after the domain stripped), a **restriction on mid- and lower-funnel standard events**, or **full restriction**. Categories Meta assigned can't be edited, only appealed.
- Under a restriction **custom events are blocked automatically until reviewed** (or unavailable). Flagged custom audiences and lookalikes can't be used; custom conversions naming conditions or financial status are blocked (rollout from 2 Sep 2025). Under core setup, URL-rule website audiences may stop filling (retargeting windows in `AUDIENCES-CREATIVE.md` §3 break). Full restriction → only Awareness, Engagement or Traffic objectives.
- Fixes, default [RULE]: neutral URLs and names (`/back-pain-relief` → `/relief`, `/rollpro-for-sciatica` → `/rollpro`), neutral custom events carrying value only, the "not sending sensitive data" confirmation where offered, tracking through custom columns, Diagnostics → review blocked parameters, appeal false positives. Neutral naming is always right; the neutral-custom-event workaround **may fail** once a restriction applies (custom events blocked until reviewed) — check the dataset's category first.
- Default [RULE]: keep sites with health-related copy on their own dataset so a restriction there does not hit the clean sites; which sites fall in which group: client profile → `## Sites`.
- Audit path: Events Manager → dataset → Settings → data source category; Diagnostics → blocked parameters. Ad-copy compliance is separate: `AUDIENCES-CREATIVE.md` §7.

## 8. Outside this skill's scope (no rules — do not invent)

Mark these "outside skill scope" in reports; cite official Meta documentation where a `[META:…]` fact exists:
- Aggregated Event Measurement: no action needed — Meta removed the 8-event prioritisation and the AEM tab for web events; domain verification isn't required for event configuration and no conversion domain is needed at campaign creation; AEM still processes iOS 14.5+ data, CAPI events included [META:HC-721422165168355]. Do not flag missing AEM set-up or domain verification for events.
- CAPI Gateway / Signals Gateway set-up; incremental attribution; value rules.
- Instant forms / Advantage+ leads campaigns in depth (the plugin's lead campaigns default to website conversion; instant forms are covered by `meta-lead-gen`); Meta call conversions.
- Catalog ads; Advantage+ sales / app / leads campaigns beyond the structure facts in §9 (catalog ads suit warm retargeting at most; the plugin builds manual campaigns).
- App-install objectives.
- Partner / agency permissions beyond a backup person.
- Retargeting objective and performance goal: no fixed rule — use the destination's campaign type and say it is an assumption.
- Accounts spending over ~USD 100k a year — structures may differ.
- Google Ads — separate `google-*` skills.

## 9. Advantage+ campaign structure (Meta docs)

- For **Sales, App and Leads** objectives Ads Manager now **starts in the Advantage+ campaign set-up**. Narrowing budget, audience or placements flips that section to "Advantage+ off". [META:HC-1292656978738967]
- A campaign is Advantage+ only if all three levers qualify: Advantage+ campaign budget (ex-CBO); Advantage+ audience or location-only targeting; no placement exclusions (account-level exclusions such as minimum age or excluded locations are fine). [META:HC-906206294602874]
- Names: Advantage+ shopping campaigns (ASC) → **Advantage+ sales campaigns**; Advantage+ app campaigns (AAC) → **Advantage+ app campaigns**; plus **Advantage+ leads campaigns**. API: legacy ASC/AAC creation blocked from **v25.0**, edits from **v26.0**; read `advantage_state_info` to see which levers are on; from v23.0 `advantage_audience` defaults on for new ad sets. [META:DEV-advantage-campaigns] [META:DEV-advantage-audience]
- The plugin's own builds (ad set budget testing, hard-targeted retargeting, IG-only placements) are deliberately "Advantage+ off" — expected, not a finding. Audit check: the on/off state of each lever matches the campaign type in `CAMPAIGN-ENGINES.md`; an unintended "on" (e.g. retargeting with Advantage+ audience) is a finding. [RULE]
- Existing-customer controls in Advantage+ sales (`existing_customer_budget_percentage`) are being phased out by v26 [META:DEV-advantage-campaigns]; auditing Advantage+ sales performance in depth stays outside skill scope (§8).
