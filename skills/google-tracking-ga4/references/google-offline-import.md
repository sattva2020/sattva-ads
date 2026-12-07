# Offline conversion import from a CRM

Google facts checked 2026-12-06 (`[GOOGLE:…]`, tag → URL in `../../google-ads-audit/references/google-source-map.md`). `[RULE]` = practitioner heuristic; numeric thresholds are practitioner heuristics, not Google benchmarks. The skill writes the spec; the CRM owner implements it. The skill never writes into the CRM, its code or its database.

## 1. Identifiers and limits

| Identifier | Comes from | Import limit | Notes |
|---|---|---|---|
| GCLID | auto-tagging on the landing URL | up to **90 days** after the click (GCLID retained 90 days; older → "This click is too old") | primary key for web leads [GOOGLE:HC-10029210] |
| GBRAID / WBRAID | auto-tagging on some iOS traffic (app / web) | not stated separately — check in the account | the action must count **Every**: the API rejects them on a One action [GOOGLE:DEV-ADS-UPLOAD-ERRORS] |
| Hashed user data (email, phone) | form fields, CRM | **63 days** after the last click for enhanced-conversions-for-leads actions | SHA-256 after normalisation [GOOGLE:HC-15081888] [GOOGLE:HC-16782203] |

- Every uploaded row needs a conversion **timestamp** plus GCLID, user-provided data, or GBRAID/WBRAID [GOOGLE:HC-15081888] [GOOGLE:DEV-ADS-OFFLINE].
- Same identifier + conversion name + time counts once; uploads show in about 3 hours [GOOGLE:HC-10029210].
- Send GCLID **and** hashed email/phone together where both exist — Google's checklist says keep sending GCLID [GOOGLE:HC-16782203].
- A click older than the action's own conversion window is rejected (EXPIRED_EVENT) — set the window to cover the delay [GOOGLE:DEV-ADS-UPLOAD-ERRORS].
- Consequence for long cycles: `qualified_lead` (≤ 24 h) is always inside the limits; `deal_won` later than the limit of its action type stays CRM-only reporting [RULE]. Plan for 63 days on any enhanced-conversions-for-leads action and 90 days on a classic GCLID import; which limit Google applies to a GCLID row inside an EC-for-leads action is not stated (not verified in Google docs) — check in the account.

## 2. Capture on the site (spec for the contractor)

1. Auto-tagging on in Google Ads (linking GA4 can enable it) [GOOGLE:HC-7519537]; redirects must not drop the `gclid` parameter [GOOGLE:HC-2375435].
2. Read `gclid`, `gbraid`, `wbraid` (and `utm_*`) from the landing URL and keep them for the visit, so a form on another page still gets them. The Google tag stores click data itself in first-party cookies `_gcl_*` and local storage `_gcl_ls` [GOOGLE:GTM-7549390]; own storage (cookie / session storage, 90-day life as a [RULE]) is the fallback — in EEA/UK/CH it follows the consent decision [RULE]. Cookie lifetime: check in the browser, not in Google docs.
3. Hidden fields on **every** lead form (all languages): `gclid`, `gbraid`, `wbraid`, `landing_url`, `utm_source`, `utm_medium`, `utm_campaign`, `language`, `consent_ad_user_data` [RULE].
4. The form → CRM connector maps those fields to CRM fields (§3). Test: a lead submitted from a URL with a test `gclid` shows that value in the CRM record [RULE].

## 3. CRM field spec (hand to the CRM owner)

| Field | Type | Filled by | Why |
|---|---|---|---|
| `lead_id` | unique ID | CRM | dedupe, order ID for uploads |
| `created_at` | datetime **with timezone** | CRM | audit, delay analysis |
| `gclid`, `gbraid`, `wbraid` | text | form hidden fields | click match [GOOGLE:HC-15081888] |
| `email`, `phone` | text (raw, stays in CRM) | form | hashed only at export [GOOGLE:HC-16782203] |
| `consent_ad_user_data` | granted / denied / n/a | consent tool → form | `consent.ad_user_data` on the upload row [GOOGLE:DEV-ADS-OFFLINE] [GOOGLE:HC-13802165] |
| `landing_url`, `utm_*`, `language`, `country`, `product` | text | form | reporting by site/market/product |
| `status` | enum (client's pipeline) | sales | stage mapping |
| `qualified_at` | datetime with timezone | sales/CRM automation | conversion time of `qualified_lead` |
| `qualified_by`, `disqualify_reason` | text / enum | sales | quality control |
| `won_at`, `deal_value`, `currency` | datetime, number, ISO code | sales | `deal_won` import |
| `uploaded_google_at` (profile `## CRM`), kept per uploaded stage (qualified, won) | datetime | export job | never upload a stage twice [RULE] |

Qualification SLA: sales sets `qualified` or a disqualify reason within 24 h of `created_at` [RULE]. The client's real field names and statuses go into the profile `## CRM`.

## 4. Export spec (one row per lead per stage)

| Column | Value |
|---|---|
| Conversion name | exactly the Google Ads action name (`qualified_lead`, `deal_won`) |
| Conversion time | `qualified_at` / `won_at` with timezone offset |
| GCLID / GBRAID / WBRAID | **every** identifier the lead has: GCLID always when present; braid additionally. Google's priority is gclid → wbraid → gbraid; without a gclid, a braid row ignores user identifiers [GOOGLE:DEV-ADS-OFFLINE] |
| Hashed email, hashed phone | SHA-256 of normalised values — email lower-case and trimmed; for `gmail.com` / `googlemail.com` also remove dots before the `@` (the API also drops a `+…` suffix); phone E.164 [GOOGLE:HC-16782203] [GOOGLE:DEV-ADS-OFFLINE]. Skipping the Gmail rule silently lowers the match rate [RULE] |
| Consent | `consent.ad_user_data` GRANTED / DENIED per row; unset → the conversion may not be attributable [GOOGLE:DEV-ADS-OFFLINE]. Make it mandatory for EEA/UK/CH leads [RULE] |
| Value, currency | fixed lead value or `deal_value` (see [google-conversion-choice.md](google-conversion-choice.md) §7) |
| Order / lead ID | `lead_id` (dedupe) |

Row filters [RULE]: status reached in the last 24–48 h; not already uploaded; at least one identifier; consent not denied where consent applies; no test or internal leads. Data Manager SFTP has no fixed template; the manual UI template (5 columns) is for classic offline import without user data only [GOOGLE:HC-10029210]. Customer Match uploads need their own consent (both signals) — see `google-remarketing` [GOOGLE:HC-14009343].

## 5. Upload routes and cadence

New offline-conversion and enhanced-conversions-for-leads integrations built since 2026-06-15 go through the **Data Manager API**; the Google Ads API refuses them unless the project was already uploading before that date (error CUSTOMER_NOT_ALLOWLISTED_FOR_THIS_FEATURE) [GOOGLE:DEV-ADS-OFFLINE] [GOOGLE:HC-16884284]. Enhanced conversions for leads accepts Data Manager files only; an old file format has to be converted [GOOGLE:HC-15081888].

| Route | When | Notes |
|---|---|---|
| CRM native integration or Google's Data Manager | CRM supports it | preferred: Google's recommended route is Data Manager (CRM connectors, Google Sheets, HTTPS, SFTP); the API only when no connector fits [GOOGLE:HC-15479791] [GOOGLE:HC-16782203] [GOOGLE:DEV-DATA-MANAGER]. An automatic route beats any manual file: conversions arrive every day and bidding does not wait for a person [RULE] |
| Data Manager API (scheduled job) | custom CRM with a developer | runs daily; the route for any new integration |
| Data Manager SFTP / file upload | small volume, no integration | owner or ops runs it |
| Classic manual CSV in the UI | stop-gap, OCI without user data only | a person runs it at least weekly |
| Google Ads API | only an integration that already existed before 2026-06-15 | do not specify for a new build |

- Cadence: **daily** ("daily is strongly recommended"); weekly at the latest — every day of delay is a day the bidder learns without the signal [GOOGLE:HC-16782203] [RULE].
- Each new import action: create it in Google Ads first (role secondary while testing), run daily uploads for 1–2 conversion cycles, check the upload diagnostics and the action status, then promote per [google-conversion-choice.md](google-conversion-choice.md) §8 [GOOGLE:HC-10029210] [RULE].
- Lead forms inside Google Ads (lead form assets) store leads 60 days, CSV download 30 days, API up to 60 days; webhook delivery may send a lead more than once → dedupe by `lead_id` [GOOGLE:HC-9423234] [GOOGLE:HC-16729613]. Route them into the same CRM so qualification and import work identically [RULE] [GOOGLE:HC-17051188].

### Enhanced conversions for leads checklist [GOOGLE:HC-16782203]

- Accept the customer data terms; action source "Import from clicks".
- Upload **all** conversions of the event, including those not tied to a Google ads click — Google marks this as required; do not upload zero-value conversions. A partial upload worsens matching and bidding.
- Session attributes and IP address keys are "strongly recommended" and exist only in the Data Manager API.
- New action = secondary for 2–3 weeks before promotion.

### Check, repair, adjust

- Verify an import with the "All conv. (by conv. time)" column and the offline diagnostics (Excellent ≥ 90%, Good 70–90%, Needs attention, No recent data after 28 days) [GOOGLE:HC-10029210] [GOOGLE:HC-13812240].
- Typical rejections: click too old, conversion precedes the click, re-upload in 12 hours, a conversion action that lives in a child account while uploading at manager level — do not mix levels [GOOGLE:HC-10029210] [GOOGLE:HC-3030657].
- A lead later disqualified can be retracted or restated by order ID; for automated bidding only within 7 days [GOOGLE:HC-7686447].
- After an upload gap under Smart Bidding: data exclusion first (owner's yes), back-fill only for reporting [GOOGLE:HC-10370710] [RULE].

## 6. Data handling

- Raw CRM exports (names, emails, phones) never go into campaign folders, chats, tickets or this plugin's work files; only hashed identifiers and aggregates leave the CRM [RULE].
- If an export file must exist, it lives in the CRM owner's controlled storage and is deleted after upload [RULE].
- Report to the owner only counts: leads, qualified, uploaded, matched, rejected with reason [RULE].
- Never upload health conditions, symptoms or treatment interests as conversion names, values or custom fields [RULE].
