# Lead plan — worked example

Illustrative. The shop, product and site are fictional (Northwind Massage Rollers, `northwind-rollers.example`); every client number is a placeholder `{…}` the approver must fill — the skill never supplies them. Method: [LEAD-GEN](../references/LEAD-GEN.md).

**Request:** "Plan Meta leads for the RollPro massage roller in Poland and Germany. Leads go to our CRM."

```
Lead plan — RollPro massage roller (northwind-rollers.example) · PL (pl), DE (de) · 2026-12-05

Route: instant form (Higher intent) first, website second.
  Why: the site has /pl/ and /de/ versions and a Contact Form 7 form, but profile `## Sites`
  shows Tracking status "Unknown" (no pixel seen from outside) and the homepage uses
  claim-heavy wording — fix both via meta-tracking / meta-creative before sending paid
  traffic there. [LEAD-GEN §1]

Form: 2 forms — "RollPro PL" (Polish), "RollPro DE" (German); one form per language
  [META:HC-144047185946009]. Higher intent (mobile FB/IG feed only) [META:HC-252352181957512].
  Prefill: full name, work email, phone, country.
  Questions (business, never health [META:HC-219356599612120]):
    1. Business type: studio / clinic / fitness club / distributor
    2. Number of locations: 1 / 2–5 / 6+
    3. When do you plan to buy: < 3 months / 3–6 months / just researching
    4. Interested in: RollPro Standard / RollPro Studio set / not sure   (conditional set later)
  Privacy URL: site privacy page per language (not a PDF) [META:HC-1247534515288168]
  tracking_parameters: product=rollpro, market=pl|de, lang=pl|de [META:DEV-lead-ads-create]
  CTA: GET_QUOTE.

Goal: Maximise number of leads (start).
  Qualified-leads goal eligible? Needs ≥ 200 leads/month, a target stage within 28 days,
  1–40% rate [META:DEV-conversion-leads-integration].
  Evidence: RollPro leads/month = {client}; lead → "qualified" median days = {client};
  qualified rate = {client}. → not assessable until the approver sends these (profile `## CRM`).
  Fallback: stay on leads; send CRM stages anyway so history builds.

CRM loop: Page webhook (leadgen) + nightly bulk read [META:DEV-lead-ads-retrieving]
  — or the CRM's Meta integration if it has one; leads expire after 90 days
  [META:HC-1526849577619206].
  Store: Lead ID, ad/ad set/form IDs, tracking_parameters, answers → CRM product tag
  "rollpro", market, status.
  Stage events: lead → qualified → quote sent → won, action_source=system_generated,
  lead_id + hashed email/phone [META:DEV-crm-3-implementing] — CRM-side feature; status: {client}.

Structure:
  Campaign "Lead – RollPro – instant form" (one product only) [RULE]
    Ad set "PL – pl – {launch date}"  · form RollPro PL · location Poland
    Ad set "DE – de – {launch date}"  · form RollPro DE · location Germany
  Exclusions (hard): crm_leads_rollpro_90d, crm_customers_all, form submitters 90 d
    [META:HC-938372127764391] → meta-audiences-crm
  Creative: per language, from meta-creative (business-outcome angles).
  Budget: the client's figure {client}. Qualified-leads goal later needs
    ≈ 200 × CPL per month across both ad sets.

Judge: CRM is truth. 7-day windows from launch [RULE]. Per ad set: CPL, qualified rate,
  CPQL = spend ÷ qualified leads; target CPQL = {profile → Default CPQL target} (else "not assessable").
  Bands [ANALOG:coreyhaines] via meta-ads-audit METRICS-THRESHOLDS §4.
  Meta numbers labelled "7-day click + 1-day view" [META:HC-460276478298895].

Open questions for the approver:
  - Which CRM statuses = "qualified"? Who calls PL/DE leads, in which language, how fast?
  - Is the Meta Lead ID stored today? Leads/month and days to qualified for RollPro?
  - Ad account ID, Facebook Page / IG to run from, dataset ID (profile `## Meta`)?
  - Nothing is created or launched until you confirm.
```
