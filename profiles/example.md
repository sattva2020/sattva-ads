# Client profile — template

Copy to `~/.claude/sattva-ads/profile.md` and fill in. The live profile is never committed or published.
Skills read it when present; any missing field → the skill asks the user and marks the check "not assessable".
Keep the section headings (`## …`) exactly — skills look sections up by heading. Write "—" for "none", "?" for "unknown".
The example values below describe a fictional shop.

## Business
- Name: Northwind Massage Rollers
- Approver (signs off plans, activations, spend): Alex Doe
- Brief/plan language: en
- Work folder: ~/Ads/  (one subfolder per launch: `<date>-<product>-<market>/`)
- Currency: EUR
- Default CPQL target (cost per qualified lead): 60
- Volumes per month: leads 80 · qualified 30 · won 4
- Funnel: lead→qualified 38% (typical delay 3 days) · qualified→won 13% (typical delay 45 days)

## Owner decisions
One line each: `D<n> | decision | date`. Skills treat these as overrides of their defaults.
- D1 | One product × one market per launch | 2026-01-10
- D2 | EU leads only with recorded marketing consent | 2026-01-10

## Owner rules
One line each: `R<n> | rule | date`. Hard requirements, e.g. creative rules.
- R1 | Every video ends with an end card: arrow/pointer + CTA in the ad language | 2026-01-10

## Sites
One `###` block per site.

### northwind-rollers.example
- Product: RollPro massage roller (B2B, studios)
- Buyer: studio owners
- Price band: 5–10k EUR
- Markets / languages: de, fr, pl — URL prefixes `/de/`, `/fr/`, `/pl/`
- Lead capture: Contact Form 7, form IDs 12
- Form success signal: thank-you page URL | JS event (e.g. `wpcf7mailsent`) | same-page message
- Hidden click-ID fields in forms (gclid / gbraid / wbraid / fbc / event_id): yes | no — list which
- Consent tool: Complianz; pixel only after marketing consent: yes
- Health/claim risk: low | medium | high (+ why)
- Meta dataset: 000000000000000
- GTM: GTM-XXXXXXX · GA4: G-XXXXXXXXXX
- Google Ads conversion: AW-000000000/abcDEF
- Tracking status: Missing | Partial | Unknown | Verified | Restricted (date)

## Meta
- Business portfolio: 0000000000000000
- App (Ads MCP client_id): 0000000000000000
- Ad accounts: `act_id | name | currency | MCP enabled yes/no | status`
- Datasets: `id | name | sites`
- Pages / Instagram: `id | name`

## Google
- Ads customer IDs: `000-000-0000 | name | currency | MCC yes/no`
- Conversion actions: `id | name | source (website/import/call) | site | primary/secondary | count one/every | window days | value`
- Enhanced conversions: web yes/no · leads yes/no
- Auto-tagging: yes/no · GA4 linked: yes/no
- Offline import: path (Data Manager / file upload / API / connector) · frequency · conversion action used
- Calls: call tracking yes/no · Google forwarding number yes/no
- Merchant Center: 000000000 or —
- GA4 properties: `id | site`

## CRM
- System: name, how leads arrive (webhook / form plugin / import)
- Lead export: how (CSV / API), who runs it
- Fields: status, qualified flag, product, country, created_at, value,
  consent (marketing / sms), click IDs (fbclid, fbc, fbp, gclid, gbraid, wbraid), event_id
- Match keys: email field · phone field (format, e.g. E.164)
- Timestamps: created_at · qualified_at · won_at — with time zone (e.g. Europe/Kyiv)
- Qualification: who qualifies, typical time after lead
- Upload markers: uploaded_google_at · uploaded_meta_at (to avoid re-sending)
- Stage mapping: `CRM status → Lead / QualifiedLead / Customer`
- Exclude from prospecting: statuses in work, customers

## Compliance
- Restricted wording (never in URLs, events, parameters, ads): list
- Consent / lawful-basis decisions (client's legal calls): `topic | decision | date`
