# Audience plan — worked example

Illustrative. The shop is fictional (Northwind Massage Rollers, `northwind-rollers.example`). Segment names follow [CRM-AUDIENCES](../references/CRM-AUDIENCES.md); all counts are placeholders `{…}` from the client's CRM — the skill never supplies them.

**Request:** "Build Meta audiences from our CRM for the RollPro roller campaigns (northwind-rollers.example) in Germany, France and Poland."

```
Audience plan — {ad account ID} · 2026-12-05

Consent gate:
  Lawful basis DE/FR/PL: {client's legal decision}; privacy notice mentions Meta: {yes/no}
  Controller = company, processor = Meta Platforms Ireland [META:LEGAL-customaudience]
  Opt-out sync: CRM opt-out → DELETE /users by EXTERN_ID in the next weekly run
  Custom Audience Terms accepted: {unknown → check; error 1870090 if not} [META:DEV-custom-audiences]
  → No upload until all four lines are answered.

Audiences:
  crm_customers_all            | all products, customer, all markets | {n} | exclude + seed      | weekly replace
  crm_qualified_rollpro_all    | RollPro, qualified (not won), all   | {n} | seed + retarget     | weekly replace
  crm_leads_rollpro_90d        | RollPro, any status, last 90 d      | {n} | exclude             | weekly replace
  crm_disqualified_all         | all, disqualified                   | {n} | exclude             | monthly replace
  form_rollpro_submitted_90d   | lead form submitted (engagement)    | auto | exclude            | —
  form_rollpro_dropoff_90d     | lead form opened, not submitted     | auto | retarget if ≥ 500  | —
  (No per-country customer lists: cells are too small; markets come from ad set locations.)

File spec: EMAIL (trim, lowercase), PHONE (digits + country code, e.g. +49 30 1234 5678 → 493012345678),
  FN, LN, COUNTRY (de/fr/pl), all SHA-256 hex; EXTERN_ID = CRM id, unhashed, this ad account only.
  Rows filtered on the CRM consent flag + consent timestamp (profile `## CRM`).
  Upload via API in batches ≤ 10,000; refresh with /usersreplace (no learning reset).
  Report match score (/10) after each upload; Outdated after 30 days [META:HC-2082575038703844].

Lookalikes:
  Seed = crm_customers_all + crm_qualified_rollpro_all (business buyers only — not all leads:
  consumer enquiries about a "home roller" would skew the seed).
  Seed size {n}: ≥ 100 required, 1,000–5,000 ideal [META:HC-465262276878947].
  1% lookalike, one test ad set per language market vs broad [RULE];
  countries = ad set locations (no lookalike country on API v27+).
  Advantage+ lookalike is on by default → treat as a suggestion [META:HC-1212225059146059].
  Value-based: only if ≥ 100 customers have a CRM deal value; accept value-based terms per
  ad account first [META:HC-458132024732845]. Now: {not assessable — values not sent}.

Exclusions per campaign:
  Prospecting (RollPro, DE/FR/PL): exclude crm_customers_all*, crm_leads_rollpro_90d,
    crm_disqualified_all, form_rollpro_submitted_90d — hard controls [META:HC-938372127764391]
    *cross-sell exception: client may keep customers of other products in.
  Retargeting "open RollPro leads": include crm_qualified_rollpro_all + form_rollpro_dropoff_90d,
    exclude crm_customers_all; "only these people"; worth it at ≥ 500–1,000 [RULE].

Risks / not assessable:
  - Names contain no health terms ✓. Any condition-style wording on the site is a site
    risk, not an audience-name risk — keep it out of every segment name.
  - Counts, match rates and deal values: not sent yet.
  - Nothing is created or uploaded until you confirm.
```
