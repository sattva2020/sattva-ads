# CRM → Meta audiences

Meta facts checked 2026-12-05; tag → URL in [`../../meta-ads-audit/references/SOURCE-MAP.md`](../../meta-ads-audit/references/SOURCE-MAP.md). Rules on warm audiences, sizes and exclusions at campaign level: [`../../meta-ads-audit/references/AUDIENCES-CREATIVE.md`](../../meta-ads-audit/references/AUDIENCES-CREATIVE.md) §3–5 — not repeated here. CRM field names, status mapping, match keys and timestamps: client profile `~/.claude/sattva-ads/profile.md` → `## CRM`.

## 1. Segment map: product interest × stage × market

The CRM already segments leads by product interest and status. Turn that into a small set of customer-list audiences:

| Axis | Values (example) | Note |
|---|---|---|
| Product interest | product A · product B · all | = the CRM "product" field; merge small products into `all` |
| Stage | lead · qualified · customer (· disqualified) | from the CRM status; the client defines "qualified" (profile → Stage mapping) |
| Market | country ISO-2, or `all` | only split when the market has its own ad set |

- **Name = product + stage (+ market) + period, nothing else**, e.g. `crm_qualified_productA_all_2026Q4`, `crm_customers_all`. Never condition, symptom, body or treatment words. Names and criteria must not contain, imply or be based on health information [META:LEGAL-customaudience]; audiences suggesting health conditions are flagged and can't be used in new campaigns (API `operation_status` **471**, from 2 Sep 2025) [META:DEV-custom-audiences] [META:HC-1055828013359808].
- API labels for the same idea: `audience_labels` `QUALIFIED_LEADS`, `DISQUALIFIED_LEADS`, `ENGAGED_USERS`, `HIGH_VALUE_CUSTOMERS`, `GENERAL_CUSTOMERS` [META:DEV-custom-audiences].
- **Size reality:** B2B equipment segments are small. Merge before splitting: product × stage × market cells under the useful sizes in §5–§8 are combined (all markets, then all products) — never padded with unrelated contacts [RULE].
- **B2B caveat — seed by status, not all leads.** "All leads" mixes business owners with consumers who asked about a home device or a treatment; a lookalike of that mix finds consumers. Seed from `qualified` and `customer` (business buyers) only; use raw leads for exclusions, not seeds [RULE].

## 2. Preparing the file (normalise → SHA-256)

- **Hashing:** SHA-256 only, lowercase hex, after normalising [META:DEV-custom-audiences]. Hash on the client side (CRM or script), never send raw PII to any tool that doesn't hash.
- **EMAIL:** trim, lowercase. **PHONE:** digits only — strip `+`, spaces, symbols, letters and leading zeros — and **always prefix the country code** (E.164 digits: `+48 600 000 000` → `48600000000`), even when all numbers are from one country [META:DEV-custom-audiences] [META:HC-2082575038703844]. Map the CRM "country" field to ISO-2 and also send **COUNTRY** (lowercase). **FN/LN:** lowercase, no punctuation, UTF-8 letters allowed. **ZIP:** lowercase, no spaces. Up to 3 email and 3 phone columns in the Ads Manager upload [META:HC-2082575038703844].
- **EXTERN_ID** (CRM id): not hashed; kept 90 days; valid **only within one ad account**; lower match precedence than PII. Useful to remove people (opt-outs) without re-uploading PII; useless across ad accounts [META:DEV-custom-audiences].
- **Limited Data Use** (California): per record `data_processing_options: ["LDU"]` [META:DEV-custom-audiences].
- More match keys → better match rate. Expect heavy under-matching: roughly half of a customer list matching is common, and worse in the EU [RULE].

## 3. Uploading

**Ads Manager:** CSV/TXT; optional numeric `value` column (no currency) enables value-based lookalikes [META:HC-2082575038703844]. New ad accounts may wait a few weeks before they can create customer lists; business verification can help [META:HC-170456843145568].

**Minimum size — two Meta statements:** the Help Center upload page says lists **should include at least 1,000 customers** [META:HC-2082575038703844]; the API docs state no minimum, and the earlier check found no stated minimum (only ≥ 100 for lookalike seeds) [META:DEV-custom-audiences] [META:DEV-lookalike]. Skill applies: ≥ 1,000 is a recommendation, not a block — upload smaller lists for exclusions, merge segments for seeds.

**API** [META:DEV-custom-audiences]:
- Create: `POST act_<ID>/customaudiences`, `subtype=CUSTOM`, `customer_file_source` (`USER_PROVIDED_ONLY` for own CRM data).
- Add / remove: `POST` / `DELETE /{audience_id}/users`, `session` (`session_id`, `batch_seq` from 1, `last_batch_flag`, `estimated_num_total`) + `payload` (`schema` + `data`); **≤ 10,000 records per request**, no total limit; changes usually apply within **24 h**. Add/remove on an audience in active ad sets **resets learning**.
- **Replace:** `POST /{audience_id}/usersreplace` swaps the whole list **without resetting learning**. Limits: audience < 100 M, `subtype=CUSTOM`, no switch value-based ↔ non-value-based, 90-minute session, one replace at a time, same schema in all batches; statuses `replace_in_progress`, `replace_error`, `471` (integrity flag).
- Error `200/1870090` = Custom Audience Terms not accepted for that business/ad account.
- Via the official Meta Ads MCP: `ads_create_custom_audience`, `ads_update_custom_audience_users` (hashed add/remove) [META:DEV-ads-mcp-tools-ad-creation] — still hash first.

**CRM-side automation:** the CRM can sync these segments itself through the Marketing API (create once, then scheduled `/usersreplace`, opt-out deletes by EXTERN_ID). That is a CRM feature to build or buy; this skill only specifies it. Track what was already sent with the profile's upload marker field (`## CRM` → Upload markers) so rows are not re-sent.

## 4. Freshness and quality

- Status shows **Outdated after 30 days** without an update; this may affect delivery [META:HC-2082575038703844] [META:HC-170456843145568]. Refresh at least every 30 days — weekly is better — with `/usersreplace`.
- **Match score** out of 10 in 0.5 steps = matched ÷ uploaded rows of the last upload [META:HC-2082575038703844]. Report it per audience; a low score → add phone with country code, second email, country.
- Wait for **Availability = Ready** before use [META:HC-292880337536354]. Customer-file audiences unused for 2+ years are flagged for deletion [META:DEV-custom-audiences].

## 5. Lookalikes

- **Default stance:** broad targeting often matches or beats cold lookalikes once the pixel/CRM signal is good, and interests work as a nudge [RULE]. Meta still offers lookalikes and lets them follow ad set geography. Skill applies: a CRM-seeded lookalike is one **test** ad set against broad, not the default.
- **Seed:** ≥ 100 people [META:DEV-lookalike]; ideally **1,000–5,000** [META:HC-465262276878947]. Ratio 1–20% in 1% steps; `allow_international_seeds` for a country with < 100 seeds [META:DEV-lookalike]. Leads Centre (from > 20 leads) can build custom or lookalike audiences straight from leads, size 1–10% [META:HC-640692283205096].
- **Seed members are excluded** from the lookalike; up to 500 lookalikes per source; several in one ad set are OR'ed; population takes up to 3 days, ads can run meanwhile [META:HC-465262276878947].
- **Location:** you no longer choose a lookalike country — the **ad set's locations** decide; from API **v27.0** `lookalike_spec.country` / `location_spec` are rejected [META:HC-465262276878947] [META:DEV-lookalike]. Multi-country = ad set geography.
- **Value-based lookalike:** create the audience with `is_value_based`, upload with schema key **`LOOKALIKE_VALUE`** (non-negative number, e.g. deal value), wait for ≥ 100 people, then a `custom_ratio` lookalike; the **value-based terms are separate and accepted per ad account** [META:DEV-value-based-lookalike] [META:HC-458132024732845]. Use the CRM deal value only — never invent values.
- **Advantage+ lookalike** is **on by default** for new, duplicated and draft ad sets using lookalikes from customer lists, website or app audiences; delivery may go beyond the chosen % [META:HC-1212225059146059]. Treat the lookalike as a suggestion unless switched off.
- **Special ad categories** (financial, employment, housing): no lookalikes [META:DEV-special-ad-category] [META:HC-164749007013531]. Not expected for most B2B equipment — re-check if an offer adds financing.

## 6. Exclusions (always)

- Custom-audience **exclusions are always hard controls**, even under Advantage+ audience [META:HC-938372127764391] — reliable for keeping prospecting off existing contacts.
- Prospecting excludes: `crm_customers_all`, recent leads of the same product (e.g. 90 d), lead-form submitters (≤ 90 d, §7), disqualified leads. Always exclude people who already became leads, clients or were disqualified [RULE].
- Exception: a customer of one product may be a prospect for another (a studio that bought product A buying product B) — exclude per product, not "all customers", when cross-selling is the goal. Client decides.

## 7. Lead-form engagement audiences

- Source `lead` (FB) or `ig_lead_generation` (IG), per form ID; events **`lead_generation_opened`**, **`lead_generation_submitted`**, **`lead_generation_dropoff`** (opened, not submitted); retention **≤ 90 days**; max 500 engagement audiences per ad account [META:DEV-engagement-ca].
- Use: exclude `submitted` from prospecting; retarget `dropoff` with an objection-handling ad (only these people) when the audience is big enough (§8).

## 8. Warm retargeting of interested, not-yet-bought leads

- Audience: `crm_qualified_<product>` minus `crm_customers_<product>` (stage "qualified/quoted, not won"), plus form `dropoff`. Retargeting card: [`../../meta-ads-audit/references/CAMPAIGN-ENGINES.md`](../../meta-ads-audit/references/CAMPAIGN-ENGINES.md) §7 — "only these people", a small daily budget (roughly 1 per 1,000 people in the audience), frequency as the control metric [RULE].
- Worth building at roughly 500–1,000 people [RULE]. Smaller B2B lists → merge products/markets, or keep them for exclusion only.
- Creative: pick up the conversation — case studies from operators, ROI, installation/training, financing — via [`../../meta-creative/SKILL.md`](../../meta-creative/SKILL.md).

## 9. Lawful basis, GDPR, opt-outs

- Customer List Custom Audiences Terms (effective 3 Dec 2025): the advertiser warrants **all necessary rights, permissions and a lawful basis**; **honour opt-outs** and remove people who opt out later; Meta deletes list data after matching and doesn't reveal members; audiences can't be sold or transferred [META:LEGAL-customaudience].
- **EU/GDPR:** the advertiser is **Controller**, **Meta Platforms Ireland** is **Processor** under the Data Processing Terms (UK: Meta Platforms Inc.) [META:LEGAL-customaudience]. Before any upload, record: lawful basis per market (consent or legitimate interest — the client's legal call, not the skill's), privacy notice mentions Meta, opt-out sync.
- Use the CRM consent flag and consent timestamp (profile `## CRM` → Fields) as an upload filter where they exist: only rows with recorded marketing consent when the profile's `## Compliance` says so. No consent field → ask before uploading [RULE].
- Ad data may only be used aggregated and anonymised to measure Meta campaigns, not to build or enrich profiles [META:TC-ad-standards].
- Opt-out → `DELETE /users` (by EXTERN_ID within the same ad account, else hashed PII) in the next sync.

## 10. Live data (optional)

Official Meta Ads MCP: create/update/delete custom audiences (`ads_create_custom_audience`, `ads_update_custom_audience_users`, `ads_delete_custom_audience`) [META:DEV-ads-mcp-tools-ad-creation]. Read-only by default; any create, upload or delete needs the user's explicit confirmation. Setup: [`../../meta-ads-audit/SKILL.md`](../../meta-ads-audit/SKILL.md) → "Live data (optional)".
