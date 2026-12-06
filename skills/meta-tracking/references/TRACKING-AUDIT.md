# Tracking audit per site

Meta facts checked 2026-12-05; tag → URL in [`../../meta-ads-audit/references/SOURCE-MAP.md`](../../meta-ads-audit/references/SOURCE-MAP.md). Pixel, CAPI, EMQ, dedup, Test Events, attribution and sensitive-data framework: [`../../meta-ads-audit/references/SETUP-TRACKING.md`](../../meta-ads-audit/references/SETUP-TRACKING.md) §3–7 — linked, not repeated.

## 1. Starting status

Starting status per site comes from the client profile `## Sites` (Tracking status, consent tool, loader, forms); if absent, build it with the outside check §2.

Fictional example of a filled start table (raw homepage HTML only — "none seen" = not in raw HTML; it may still load from GTM or after consent):

| Site | Meta pixel in HTML | Loader | Consent tool | Languages / switcher | Lead form | Start status |
|---|---|---|---|---|---|---|
| northwind-rollers.example | `000000000000000`, noscript only, no `fbq` | GTM-XXXXXXX | Complianz | 3, WPML | Contact Form 7 | **Partial** — pixel ID known; script path and consent gating unverified |
| northwind-studio.example | none | no GTM; GA4 only | none seen | 1 | none on homepage | **Missing** — no tag manager; pixel must be added |

Rule: **no paid traffic to a site until its row is "Verified"** (pixel fires PageView + Lead on a real test submission, seen in Test Events) [RULE].

## 2. Outside check (no access needed)

1. View source of the homepage **and the quote/contact page**: `fbq(`, `fbevents.js`, `facebook.com/tr?id=` (noscript), `GTM-…`, `G-…`, `GT-…`. Record the pixel ID per site.
2. **Look inside GTM containers for existing tags:** open `https://www.googletagmanager.com/gtm.js?id=<GTM-ID>` and search the script for `fbq`, `facebook`, `connect.facebook.net`, the pixel ID, `gtag`, `AW-` — this shows what the container would load, without access to the account [RULE].
3. Open the site in a clean browser with a pixel-helper extension: does PageView fire **before** accepting the cookie banner, after, or never? Green = sending [RULE].
4. Submit nothing real. Note the form plugin, its success behaviour (same-page message vs thank-you URL vs a plugin JS event) — this decides how `Lead` can be triggered (§3 step 4).
5. Note the language URL pattern (`/de/`, `?lang=de`, subdomain) and whether slugs are translated (§5).
6. Write the row: pixel ID · loader · consent behaviour · Lead event seen? · status.

## 3. Inside check (Events Manager / GTM access needed)

1. **Datasets:** which dataset(s) exist, which site sends to which; default is one pixel per business and buyer [RULE]; datasets live in Business settings → Data sources → Datasets [META:HC-511197658391698]. Confirm the owner portfolio of each pixel ID against the profile (`## Meta`).
2. **Data source category and restrictions:** Events Manager → dataset → Settings. Restricted categories get core setup (URL parameters/paths stripped), mid- and lower-funnel event restriction, or full restriction; custom events are blocked until reviewed; Meta-assigned categories can only be appealed [META:HC-511197658391698] [META:HC-124742407297678]. Record the category in the profile's site block.
3. **Diagnostics → blocked parameters / sensitive data:** health or condition words in URLs, parameters, event or content names are prohibited [META:HC-361948878201809] (§5).
4. **Events:** `Lead` fires on a successful form submit, **not on page load**; phone/WhatsApp click → `Contact`, booking → `Schedule` (standard events list [META:DEV-pixel-reference]). Add a neutral product parameter (`content_name=<product>`), never a condition.
   - **Trigger on the form plugin's success event, not on the submit click.** For Contact Form 7 that is `wpcf7mailsent`; `wpcf7submit` fires on every attempt, including validation failures and spam blocks, and inflates Lead counts [RULE].
   - **Pixel gate:** when the profile says the pixel loads only after marketing consent, the Lead tag must wait for the same consent signal; verify both the "declined" and the "accepted" path in the pixel helper [RULE].
5. **Test Events:** enter the URL, submit a test with your own details, confirm the event and its parameters [RULE].
6. **CAPI + dedup:** pixel `eventID` = CAPI `event_id` + same event name within 48 h [META:DEV-capi-dedup]. Server above browser is normal (blocked browser events recovered) [RULE].
   - **Generate `event_id` once, in the browser:** a hidden form field filled by script (UUID) at submit. Pass that same value to the pixel call (`fbq('track','Lead',{…},{eventID: id})`) and, as a form field, to the CRM so the CRM's later CAPI event reuses it [RULE].
   - **Pass match data from the form plugin to the CRM:** `fbp` (cookie `_fbp`), `fbc` (cookie `_fbc`, or built from the `fbclid` URL parameter as `fb.1.<timestamp_ms>.<fbclid>` when the cookie is missing), the client IP, user agent and `event_source_url` (the page the form was sent from). Store them with the lead — they are the highest-value match keys after email and phone, and the CRM cannot recover them later [RULE].
7. **EMQ** for `Lead` (website events via CAPI only, last 48 h; email and `fbc` highest) [META:HC-765081237991954]; no Meta target score — rule in SETUP-TRACKING §4.
8. **AEM / domain verification:** no action needed for web events [META:HC-721422165168355] — don't report it as missing.
9. **Meta vs CRM:** Meta `Lead` count ÷ CRM web leads per 7-day window, rule in SETUP-TRACKING §6.

## 4. CAPI options for these sites

| Need | Route | Notes |
|---|---|---|
| Website `Lead` and page events | Partner integration (WordPress) or token-based CAPI; CAPI Gateway / Signals Gateway exist (not covered) | Events Manager → Settings → Conversions API; run with the pixel, deduplicated [META:DEV-capi-dedup] |
| Later CRM stages of **website** leads | CRM sends CAPI events with `action_source=system_generated`, `external_id` + hashed email/phone | Not the Conversion Leads payload — that is for instant-form leads only per the DEV guide [META:DEV-crm-3-implementing] [META:DEV-capi-server-event] |
| CRM stages of **instant-form** leads | Conversions API for CRM (Conversion leads) | [`../../meta-lead-gen/references/LEAD-GEN.md`](../../meta-lead-gen/references/LEAD-GEN.md) §5 |
| **WhatsApp** conversations | CAPI for Business Messaging (`ctwa_clid`, `action_source=business_messaging`) | LEAD-GEN §3 [META:DEV-conversions-api-business-messaging] |

- Website `Lead` via CAPI needs the same `event_id` as the pixel event (§3 step 6) and the stored `fbp`, `fbc`, IP, user agent and `event_source_url`; without them the server event matches poorly and may double-count [RULE].
- `action_source` values available for custom conversions include `website`, `system_generated`, `business_messaging`, `phone_call`, `chat` [META:DEV-customconversions].

## 5. WordPress multi-language issues

- **Language prefixes:** WPML / TranslatePress / Polylang serve `/de/…`, `/fr/…` etc. URL-rule audiences and custom conversions must match every language version (e.g. "contains" the product slug in all languages), or one language is silently missing.
- **Translated slugs:** the same page has different slugs per language; list them per product. Prefer event parameters (`content_name`) over URL rules.
- **Health words in URLs:** translated slugs or titles containing condition, weight-loss, slimming or disease terms are sensitive-data risks in URLs and can drive the dataset category [META:HC-361948878201809] [META:HC-511197658391698]. Under core setup everything after the domain is stripped and URL-rule audiences may stop filling [META:HC-124742407297678]. **Fix: rename such slugs to neutral product words and add 301 redirects from the old URLs** (old paths otherwise keep leaking into pixel URLs and shared links) [RULE].
- **One dataset or several?** One dataset keeps learning together [RULE]; but the category applies to the dataset, so a site with health-related copy could restrict the shared dataset (interpretation of the category mechanics, not a Meta statement). **When some sites carry health-related copy and others are clean, use separate datasets** so the restrictive category does not limit the clean sites; list which sites share which dataset in the profile. The approver decides; record it [RULE].
- **Dynamic language ads** need a working URL per language version — check each before the ad is built (`meta-creative`).
- **Consent:** where a consent tool gates the pixel, EU signal loss is expected; how much CAPI may send without consent is the client's legal call — record it, don't decide it.

## 6. Output — per-site status

```
Tracking audit — <date> — from outside | with Events Manager access
Site | Dataset (ID) | Loader | Consent | PageView | Lead (trigger) | CAPI | Dedup | EMQ Lead | Category | Status
...
Blockers before ads: <site: what is missing>
Fix list (owner/developer): numbered, one action each, with the tag
Not assessable: <what access is needed>
```
Statuses: **Verified** · **Partial** · **Unknown** · **Missing** · **Restricted** (category limits events).

## 7. Live data (optional)

Official Meta Ads MCP signal tools: `ads_get_datasets`, `ads_get_dataset_details`, `ads_get_dataset_stats` (≤ 28 d), `ads_get_dataset_quality` (EMQ, match-key coverage, freshness) [META:DEV-ads-mcp-tools-signals]. Event-rule and parameter writes exist (new rules start inactive) — only after explicit confirmation. No CAPI sending. Setup: [`../../meta-ads-audit/SKILL.md`](../../meta-ads-audit/SKILL.md) → "Live data (optional)".
