# Google tag, GTM, enhanced conversions, consent, calls

Google facts checked 2026-12-06 (`[GOOGLE:…]`, tag → URL in `../../google-ads-audit/references/google-source-map.md`). `[RULE]` = practitioner heuristic. Numeric thresholds are practitioner heuristics, not Google benchmarks; amounts in USD. The skill writes the spec; a contractor applies it. IDs come from the client profile `## Sites` / `## Google`, never from memory.

## 1. What must be on every site

- The **Google tag** (formerly "global site tag") on every page, plus a conversion event per action; with GTM, configure the Google tag inside the container, linked to the right Google Ads account; tag status can take up to 48 hours to update [GOOGLE:HC-7548399].
- GTM conversion tracking needs a conversion action created **manually** in Google Ads (Conversion ID + Conversion Label) and ideally a transaction ID for deduplication [GOOGLE:GTM-6105160].
- **Conversion Linker** tag: not needed when the Google tag loads on every page of the container; add it only without a Google tag, or for linking across domains / decorating forms [GOOGLE:GTM-7549390].
- Install everything through GTM rather than theme code or one-off plugins: one place to read, change and audit [RULE].
- One site = one GTM container; do not split containers by country or product — put country, language and product into event parameters instead [RULE].
- The GA4 configuration uses the same Google tag (GA4 tag ID) in that container (GA4 details: [google-ga4.md](google-ga4.md)).

## 2. Triggers for the web-lead tag (`web_lead`, secondary)

Fire on a **successful** submission only [RULE]:

| Form behaviour | Trigger | Notes |
|---|---|---|
| Redirects to a thank-you URL that can't be reached otherwise | Page view, URL contains a stable path fragment | must match every language version (§3) |
| Same-page success message | Element visibility of the success message (CSS selector) or a form-plugin success event pushed to the dataLayer | preferred for AJAX forms |
| Nothing visible happens | ask the developer to add a success message or dataLayer event | a click on "Send" is not a lead — never use a button click as the lead trigger |

- The tag must not fire again on reload or revisit of the thank-you page [RULE] (use the transaction ID / lead ID from §1 where available [GOOGLE:GTM-6105160]).
- Each conversion tag maps to exactly one conversion action [RULE].
- Phone-number and email clicks may be tracked as separate **secondary** actions for analysis, never as leads [RULE].

## 3. Multi-language sites

- Language prefixes (`/de/`, `/fr/`) and translated slugs break URL-based triggers silently: list the thank-you or form URL per language and test one submission per language before launch [RULE].
- Prefer a language-independent trigger (dataLayer event or success-message selector) over URL rules; send `language`, `country`, `product` as parameters [RULE].
- If languages live on separate domains or subdomains, all of them need the same container and the GA4 domain configuration ([google-ga4.md](google-ga4.md) §2) [RULE].
- Translated slugs must stay free of health or condition words if they are used as triggers or audience rules [RULE].

## 4. Clean-up of old tags

- Inventory every tag on the site (hard-coded snippets, CMS plugins, old containers, previous contractors' Google Ads or GA tags) before adding new ones; duplicates double-count conversions [RULE].
- Remove old tags at the source (theme, plugin, builder settings); pausing them in a report is not enough [RULE]. Never delete conversion **actions** in Google Ads — demote or mark them secondary [RULE].

## 5. Enhanced conversions (web + leads)

- Enhanced conversions for web and for leads are being merged into one setting: from April 2026 Google accepts user data from the tag, Data Manager and the API at the same time, and a single on/off switch follows (June 2026 per Google's update page) — check which one the account shows [GOOGLE:HC-16884284]. Next to it sits a "conversion-based customer lists" option; for Health-category ads such lists count as advertiser-curated, so leave it off [GOOGLE:HC-16884284] [GOOGLE:POL-16701855].
- Checklist from Google: hash user data with SHA-256 after normalising (email lower-case and trimmed, `gmail.com` / `googlemail.com` without dots before the `@`; phone in E.164); **keep sending GCLID**; start a new action as **secondary for 2–3 weeks** [GOOGLE:HC-16782203]. For leads: customer data terms accepted, action source "Import from clicks", **all** conversions of the event uploaded, none with zero value ([google-offline-import.md](google-offline-import.md) §5) [GOOGLE:HC-16782203] [GOOGLE:HC-15713840].
- Consent signal `ad_user_data` is required for enhanced conversions and tag-based conversion tracking [GOOGLE:HC-13802165].
- Setup default: turn it on with the Google tag reading the form's email/phone; after 2–3 weeks of traffic read its diagnostics in Google Ads; if Google flags problems, switch to explicit GTM variables (email/phone from the form) and re-test [RULE]. Diagnostics statuses: Excellent / Good / Needs attention / Urgent; the action shows "Check enhanced conversions" when something is wrong [GOOGLE:HC-15249267].
- For long-cycle leads the same user data (hashed) is what makes CRM uploads match when a click ID is missing ([google-offline-import.md](google-offline-import.md) §1).

## 6. Consent mode (EEA, UK, Switzerland)

- Required for visitors in the EEA, the UK and Switzerland: send `ad_user_data` and `ad_personalization`; both granted = personalised ads; `ad_user_data` denied limits click-ID conversion export and bidding on GA4 conversions [GOOGLE:HC-13802165] [GOOGLE:HC-16142339] [GOOGLE:HC-14009343]. Wording: the Ads Help pages just say "consent mode"; Google's developer page names the November 2023 update "consent mode v2" (adds `ad_user_data` and `ad_personalization`) [GOOGLE:DEV-CONSENT].
- Use a consent-management platform from Google's CMP partner list (consent mode integration; in GTM, the featured CMP templates) rather than a hand-made banner [GOOGLE:HC-14009343] [GOOGLE:HC-14009635] [RULE].
- Pick and record the mode: **basic** (tags blocked until consent) or **advanced** (tags load and send cookieless pings; Google models the missing conversions) — it decides how much the model can recover [GOOGLE:HC-10000067].
- Spec for the contractor [RULE]: default state **denied** for `ad_storage`, `analytics_storage`, `ad_user_data`, `ad_personalization` until the visitor accepts, scoped to the regions that get the banner (EEA/UK/CH, or as the client's lawyer decides) — Google's best practice is regional defaults [GOOGLE:DEV-CONSENT]; banner with Accept / Reject / Settings; consent updates the Google tag before conversion tags fire; consent logs kept as the client's legal counsel decides.
- Acceptance without technical tools: open the site in a private window from the target country (or VPN) → banner appears → reject → no ad cookies; accept → normal. Then verify signals in Google Ads [GOOGLE:HC-16142339].
- How much may be sent without consent, retention of consent records, and whether the banner is needed outside the EEA/UK/CH (e.g. Canadian or US state privacy laws) are the client's legal decisions — record them in the profile `## Compliance` [RULE].
- Store each lead's consent state in the CRM so offline uploads respect it ([google-offline-import.md](google-offline-import.md) §3) [RULE].

## 7. Call tracking

- Decide by data: if calls are < 10% of qualified leads, skip call tracking and ask callers to use the form or log the call in the CRM with its source [RULE].
- If calls matter: a call-tracking provider with local numbers per market and dynamic number insertion (one number per visitor session, pool ≈ peak concurrent visitors) that passes the click ID to Google Ads and the CRM; some countries restrict number substitution — check before buying [RULE].
- A call counts only above a minimum duration the owner sets (e.g. 60 s) and, for B2B, preferably only after sales marks it qualified in the CRM → then it flows through the same `qualified_lead` import [RULE].
- Calls from ads need call reporting, a call asset, a minimum call duration and Google forwarding numbers; they default to counting "One" [GOOGLE:HC-6095882] [GOOGLE:HC-6100664] [GOOGLE:HC-3438531].
- **Trap:** once call reporting is on, "Calls from ads" is added to the Conversions column on its own, i.e. becomes primary. Adding a call asset can silently break "one primary = `qualified_lead`" — open the goals, move it to secondary or put it in the plan [GOOGLE:HC-6095882] [RULE].
- Google can also score recorded calls with AI ("AI-qualified call leads") as an alternative to third-party call tracking; not in every country — check in the account [GOOGLE:HC-6095882] [GOOGLE:HC-6100664].
- Symptom "conversion rate 0 although the phone rings" = calls are not tracked or not in the campaign's goals [RULE].

## 8. Server-side tagging

- **Cheaper first step:** Google tag gateway for advertisers (free via a CDN or load balancer, since May 2025); Google cites about +11% signals for it (its own April 2025 data) [GOOGLE:HC-16214371].
- A server container (on a first-party subdomain) reduces losses from blockers and browser limits, but adds hosting cost and maintenance [RULE]. Google gives no recovery figure for it (not verified in Google docs).
- Consider a server container only when monthly spend is above ~$10,000 and the basic setup (§1–7, offline import) already passes the gate [RULE].
