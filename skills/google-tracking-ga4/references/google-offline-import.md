# Offline conversion import from a CRM

Google facts checked 2026-12-06 (`[GOOGLE:…]`, tag → URL in `../../google-ads-audit/references/google-source-map.md`). `[RULE]` = practitioner heuristic; numeric thresholds are practitioner heuristics, not Google benchmarks. The skill writes the spec; the CRM owner implements it. The skill never writes into the CRM, its code or its database.

## 1. Identifiers and limits

| Identifier | Comes from | Import limit | Notes |
|---|---|---|---|
| GCLID | auto-tagging on the landing URL | up to **90 days** after the click (GCLID retained 90 days) | primary key for web leads [GOOGLE:HC-15081888] [GOOGLE:HC-10029210] |
| GBRAID / WBRAID | auto-tagging on some iOS traffic (app / web) | as for click IDs | action must count **Every** [GOOGLE:HC-15081888] |
| Hashed user data (email, phone) | form fields, CRM | up to **63 days** after the click | enhanced conversions for leads; SHA-256 after normalisation [GOOGLE:HC-15081888] [GOOGLE:HC-16782203] |

- Every uploaded row needs a conversion **timestamp** plus GCLID, user-provided data, or GBRAID/WBRAID [GOOGLE:HC-15081888].
- Same identifier + conversion name + time counts once; uploads show in about 3 hours [GOOGLE:HC-10029210].
- Send GCLID **and** hashed email/phone together where both exist — Google's checklist says keep sending GCLID [GOOGLE:HC-16782203].
- Consequence for long cycles: `qualified_lead` (≤ 24 h) is always inside the limits; `deal_won` after 63 days can match only by click ID, after 90 days not at all — those deals stay CRM-only reporting [RULE].

## 2. Capture on the site (spec for the contractor)

1. Auto-tagging on in Google Ads (linking GA4 can enable it) [GOOGLE:HC-7519537]; redirects must not drop the `gclid` parameter [GOOGLE:HC-2375435].
2. Read `gclid`, `gbraid`, `wbraid` (and `utm_*`) from the landing URL and keep them for the visit, so a form on another page still gets them — e.g. a first-party cookie or session storage with a 90-day life; in EEA/UK/CH this storage follows the consent decision [RULE]. Exact mechanics: (not verified in Google docs).
3. Hidden fields on **every** lead form (all languages): `gclid`, `gbraid`, `wbraid`, `landing_url`, `utm_source`, `utm_medium`, `utm_campaign`, `language`, `consent_ad_user_data` [RULE].
4. The form → CRM connector maps those fields to CRM fields (§3). Test: a lead submitted from a URL with a test `gclid` shows that value in the CRM record [RULE].

## 3. CRM field spec (hand to the CRM owner)

| Field | Type | Filled by | Why |
|---|---|---|---|
| `lead_id` | unique ID | CRM | dedupe, order ID for uploads |
| `created_at` | datetime **with timezone** | CRM | audit, delay analysis |
| `gclid`, `gbraid`, `wbraid` | text | form hidden fields | click match [GOOGLE:HC-15081888] |
| `email`, `phone` | text (raw, stays in CRM) | form | hashed only at export [GOOGLE:HC-16782203] |
| `consent_ad_user_data` | granted / denied / n/a | consent tool → form | upload eligibility (EEA/UK/CH) [GOOGLE:HC-13802165] |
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
| GCLID / GBRAID / WBRAID | from the lead (one of them) |
| Hashed email, hashed phone | SHA-256 of normalised values (lower-case trimmed email; E.164 phone) [GOOGLE:HC-16782203] |
| Value, currency | fixed lead value or `deal_value` (see [google-conversion-choice.md](google-conversion-choice.md) §7) |
| Order / lead ID | `lead_id` (dedupe) |

Row filters [RULE]: status reached in the last 24–48 h; not already uploaded; at least one identifier; consent not denied where consent applies; no test or internal leads. The exact upload template and consent column: take them from the Google Ads UI at build time (not verified in Google docs).

## 5. Upload routes and cadence

| Route | When | Notes |
|---|---|---|
| CRM native integration or Google's Data Manager | CRM supports it | preferred; user data can flow via Data Manager [GOOGLE:HC-16782203] |
| Google Ads API (scheduled job) | custom CRM with a developer | runs daily |
| Scheduled file upload | small volume, no integration | owner or ops runs it |
| Manual CSV in the UI | only as a stop-gap | a person runs it at least weekly |

- Cadence: **daily**; weekly at the latest — every day of delay is a day the bidder learns without the signal [RULE].
- Each new import action: create it in Google Ads first (role secondary while testing), run the first upload, check the upload diagnostics and the action status, then promote per [google-conversion-choice.md](google-conversion-choice.md) §8 [RULE].
- Lead forms inside Google Ads (lead form assets) store leads 60 days, CSV download 30 days, API up to 60 days; webhook delivery may send a lead more than once → dedupe by `lead_id` [GOOGLE:HC-9423234] [GOOGLE:HC-16729613]. Route them into the same CRM so qualification and import work identically [RULE] [GOOGLE:HC-17051188].

## 6. Data handling

- Raw CRM exports (names, emails, phones) never go into campaign folders, chats, tickets or this plugin's work files; only hashed identifiers and aggregates leave the CRM [RULE].
- If an export file must exist, it lives in the CRM owner's controlled storage and is deleted after upload [RULE].
- Report to the owner only counts: leads, qualified, uploaded, matched, rejected with reason [RULE].
- Never upload health conditions, symptoms or treatment interests as conversion names, values or custom fields [RULE].
