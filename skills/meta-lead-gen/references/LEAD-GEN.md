# Lead generation for B2B high-ticket products

Meta facts checked 2026-12-05; tag → URL in [`../../meta-ads-audit/references/SOURCE-MAP.md`](../../meta-ads-audit/references/SOURCE-MAP.md). Lead-ad campaign patterns (website leads, budgets, creative, CPL bands): [`../../meta-ads-audit/references/CAMPAIGN-ENGINES.md`](../../meta-ads-audit/references/CAMPAIGN-ENGINES.md) §5 — not repeated here. Sites, products, CRM facts and approver: the client profile `~/.claude/sattva-ads/profile.md` (`## Sites`, `## CRM`, `## Business`); missing → ask the user.

## 1. Choose the lead route

| Route | Use when | Watch out |
|---|---|---|
| **Website form** (form plugin → CRM) | The product page already converts visitors to quotes; the site has a language version for the market; pixel + CAPI fire a `Lead` event | Check the site's tracking status in the profile (`## Sites` → Tracking status); if it is not Verified, run [`../../meta-tracking/SKILL.md`](../../meta-tracking/SKILL.md) first. Default for high-ticket B2B: send traffic to a page that already holds the buyer's attention [RULE] |
| **Instant form** (lead ad, on Meta) | Mobile-heavy audience, no converting page in that language, or the site's claims are too risky to send ad traffic to | One language per form; no health questions; leads must reach the CRM (§5) |
| **Click-to-WhatsApp** (Leads objective + chat) | The sales team answers WhatsApp fast; buyers in markets that prefer chat | Needs `ctwa_clid` stored in the CRM to feed results back (§3) |
| **Instant form → WhatsApp follow-up** | Instant form, then the conversation moves to WhatsApp | Follow-up event "Leads with WhatsApp conversations" [META:HC-782657799338685] |

Rule of thumb for price-on-request, five-figure items: favour **Higher intent** forms or the website, never volume for its own sake. Volume without CRM qualification is not a result [RULE].

## 2. Instant forms

- **Form types** [META:HC-252352181957512]: **More volume** (default, quick on mobile) · **Higher intent** (adds a review/confirm screen and "business may follow up" context; delivered only to Facebook Feed and Instagram feed on mobile, never desktop) · **Rich creative** (colours, images, extra text; needs an intro section [META:HC-1019886738092553]). API: higher intent = `is_optimized_for_quality=true`; `block_display_for_non_targeted_viewer=true` filters organic leads; `tracking_parameters` tags the source [META:DEV-lead-ads-create].
- **Default for B2B high-ticket:** Higher intent, `tracking_parameters` = product + market + language, so the CRM can tag product interest without guessing [RULE].
- **Language:** a form shows only in the language it was created in; Meta recommends **one form per language**. Changing the form language translates only Meta's UI text, not your intro, questions, privacy or completion text [META:HC-144047185946009]. → one form and one ad set per language market.
- **Questions:** up to 15 custom questions; completion headline and CTA ≤ 60 characters; a published form can't be edited — duplicate it [META:HC-179258984144385]. Conditional answers: options depend on the previous answer, but everyone sees the same questions in the same order (UTF-8 CSV upload) [META:HC-154286325106161]. Extra types `DATE_TIME` (appointment) and `STORE_LOOKUP` exist [META:DEV-lead-ads-create].
- **Prohibited questions:** health information (current or past conditions, treatments), financial information, government IDs, race, religion and similar; don't re-ask what a prefill question already covers [META:HC-219356599612120]. Never ask about the buyer's or their clients' health.
- **Qualifying questions (B2B)** — ask about the business, not people: business type (studio / clinic / fitness club / hotel / distributor), number of locations, country/city, product line → model (conditional), timeline to buy, budget band or "financing needed", decision role. Keep 3–5; every extra question costs volume — test, don't assume [RULE].
- **Privacy policy:** Meta's pages disagree — one calls the link optional but recommended, the create-form page says to have the URL ready [META:HC-1019886738092553] [META:HC-179258984144385]. Skill applies: always add it. It can't point to a PDF, image or download [META:HC-1247534515288168].
- **CTAs** for lead-ad creative: `APPLY_NOW`, `DOWNLOAD`, `GET_QUOTE`, `LEARN_MORE`, `SIGN_UP`, `SUBSCRIBE` [META:DEV-lead-ads-create]. `GET_QUOTE` matches "price on request". Same creative and text requirements as link ads [META:HC-1019886738092553].
- **Phone/SMS verification on forms:** no official Meta page found — don't promise it.

## 3. Click-to-WhatsApp and messaging leads

- Messaging lead gen (IG Direct, Messenger, WhatsApp) = Leads objective + chat template: Start conversations, **Automated chat** (qualifying Q&A, export via CRM or CSV) or Partner app. A CRM connection for IG/Messenger works only with Automated chat [META:HC-734075733714274].
- **Feeding WhatsApp results back** (CAPI for Business Messaging) needs WhatsApp Cloud API, `whatsapp_business_management` + `whatsapp_business_manage_events`, and a dataset from `POST /{WABA_ID}/dataset`. Capture **`ctwa_clid`** from the webhook's `referral` object, store it per conversation in the CRM, and send stage events with `action_source: "business_messaging"`, `messaging_channel: "whatsapp"`, `user_data` = WABA ID + `ctwa_clid`; without `ctwa_clid` send hashed customer info [META:DEV-conversions-api-business-messaging].
- Without that integration, WhatsApp leads reach Meta only as customer-list members — [`../../meta-audiences-crm/SKILL.md`](../../meta-audiences-crm/SKILL.md).
- Before running chat ads, confirm the WhatsApp Business number, who answers, in which languages and how fast. If the sites show no WhatsApp link, ask the client rather than assuming one exists [RULE].

## 4. Performance goals

| Goal | Requirement | Fit for B2B high-ticket |
|---|---|---|
| Maximise number of leads | none | Default start; judge by CRM quality, not CPL |
| **Maximise number of qualified leads** (Conversion leads) | **Conversions API for CRM** connected [META:HC-782657799338685]; fit guidelines §5 | Best fit once volume allows |
| Maximise leads through messaging | gradual rollout [META:HC-782657799338685] | Check availability in the account |
| **Maximise value of conversions** | ≥ 5 unique values per event, 100+ conversions in the last 14 days, a 3+ week run, budget for ≥ 50 conversions a week [META:HC-782657799338685] | Usually not reachable for high-ticket B2B volume — check the numbers, don't assume |

- **Website leads conflict (flag it):** the Help Center says the qualified-leads goal works with website forms and instant forms [META:HC-782657799338685]; the developer guide says Conversion Leads is only compatible with instant forms and the CRM payload must not be used for website leads — non-matching events are accepted but not used for training [META:DEV-conversion-leads-integration] [META:DEV-crm-3-implementing]. Skill applies: **instant-forms-only until tested in Events Manager**; website leads go as normal web/CAPI `Lead` events (`../../meta-tracking/`).
- **Advantage+ leads campaigns:** for Leads, Ads Manager starts in the Advantage+ campaign setup; Advantage+ = campaign budget + Advantage+ audience (or location only) + no placement exclusions [META:HC-1292656978738967] [META:HC-906206294602874]. Narrowing any lever turns it "Advantage+ off" — expected for builds with manual ad-set budgets and hard exclusions. No dedicated Meta page on Advantage+ leads was found; don't invent its rules. Custom-audience **exclusions stay hard** even under Advantage+ audience [META:HC-938372127764391].
- **Learning:** about 50 results in a week to exit learning; otherwise "Learning limited" (budget not spent effectively) [META:HC-112167992830700] [META:HC-269269737396981]. Optimising for a rare event (qualified lead, deal) with many small ad sets will stay limited.

## 5. Conversions API for CRM (Conversion leads)

- **Fit guidelines** [META:DEV-conversion-leads-integration]: store the 15–17 digit **Meta Lead ID** in the CRM; **≥ 200 leads/month**; upload **at least daily**; the target stage happens **within 28 days** of the lead; its conversion rate is **1–40%**. Time to value ~3–4 weeks: partner/Zapier setup < 1 day (own build 3–4 weeks), Meta data check ~1–2 days, learning **2–4 weeks**.
- **Pick the target stage by the 28-day window:** equipment deals can take months, so "deal won" usually fails the window; an earlier positive stage (e.g. qualified / demo booked / quote sent) is the realistic target [RULE]. Which stage — the client's decision, from CRM dates (profile `## CRM` → Stage mapping, Timestamps).
- **Payload** [META:DEV-crm-3-implementing]: `event_name` = your CRM stage name; send **all stages, including the raw lead**; `event_time` after the lead time; `action_source=system_generated`; `user_data` ≥ one key — `lead_id` (highest priority), click ID, hashed email (highest), hashed phone (high); `custom_data.lead_event_source` = CRM name, `custom_data.event_source="crm"`. Invalid `lead_id` → rejected. Send an event for each lead status update during learning [META:HC-279369167153556].
- **Setup:** Ads Manager (Conversions → Leads → Qualified leads) or Events Manager (+ → CRM); business portfolio required [META:HC-279369167153556]. API: CRM dataset `POST /{business-id}/ads_dataset` with `is_crm=true` [META:DEV-ads-dataset]. Funnel setup: sort stages into Positive / Other (remove negative and test events), order them, pick the **earliest stage to optimise**; Meta also optimises later stages and may switch stage [META:DEV-crm-5-funnel]. Then a funnel analysis (as long as lead-to-conversion time) and **2–4 weeks learning**; **changing pixels restarts training**; share the CRM dataset with the ad accounts [META:DEV-crm-6-follow-up]. With `QUALITY_LEAD`, `pixel_id` may go in `promoted_object`, no `pixel_rule` [META:DEV-lead-ads-create].
- **Below the guideline** (< 200 leads/month or no stage within 28 days): stay on "Maximise number of leads", still send stages (they build the history), judge by CPQL (§8). Say why in the plan [RULE].
- The CRM can automate this (stage change → CAPI event, Lead ID kept) — a CRM-side feature, not something this plugin sends.

## 6. Getting leads into the CRM

- Leads can be downloaded for **90 days**, then expire [META:HC-1526849577619206]. Routes: CSV from Ads Manager / Instant forms page / **Leads Centre**, the API, or an integrated CRM [META:HC-734933888443065]; manual download is "not recommended"; whichever route, keep the Lead ID [META:DEV-crm-1-connecting].
- **API retrieval:** App Review for `leads_retrieval` and `pages_manage_ads`, then Business Verification; development-mode apps can't retrieve real leads; use Page tokens [META:DEV-lead-ads]. **Webhook** (`leadgen` on the Page) carries `leadgen_id` → fetch the lead; pings can lag "up to a few minutes"; needs `pages_manage_metadata` + long-lived Page token. **Bulk read** `/{ad_id}/leads` or `/{form_id}/leads` with time filters; rate limit 200 × 24 × leads created in the past 90 days per Page per 24 h [META:DEV-lead-ads-retrieving]. Recommended: webhook + nightly bulk reconciliation.
- Store per lead: Lead ID, ad / ad set / campaign / form IDs, `tracking_parameters`, form language, answers → CRM product tag, market, status.
- The official Meta Ads MCP lists **no lead retrieval and no CAPI tools** [META:DEV-ads-mcp-tools-ad-creation] — the CRM or its own app does this.

## 7. Structure for B2B high-ticket

- **One campaign per product line (lead asset), never mixed** [RULE] — the CRM product tag then equals the campaign.
- **One ad set per language market** (form language = creative language = landing-page language) [META:HC-144047185946009]. Leave language targeting empty unless it's a minority language inside a country [META:HC-1024084489118213]. Delivery can occasionally reach people outside the locations [META:HC-734933888443065].
- **Consolidate when volume is thin:** each extra ad set splits ~50 results/week [META:HC-112167992830700]. Few leads per market → group markets that share a language into one ad set rather than one per country.
- **B2B targeting test:** job title / employer / industry detailed targeting (verify IDs via the targeting search API at build time) as a control vs broad + CRM lookalike [META:DEV-targeting-search] [META:HC-938372127764391]. Interests are a nudge; go broad once there is data [RULE].
- **Exclusions always:** existing leads (last 90 d), customers, lead-form submitters — [`../../meta-audiences-crm/references/CRM-AUDIENCES.md`](../../meta-audiences-crm/references/CRM-AUDIENCES.md) §6 [RULE].
- **Budget:** a modest per-ad-set daily test budget (an example start is 20–30 per day in the account currency) is a low-ticket habit and may be too thin for B2B — use the client's figure [RULE]. For the Conversion-leads goal compute: needed budget ≈ 200 leads/month × your CPL. Never set a budget without the client's number.

## 8. How to judge

- **CRM is the source of truth.** Meta's default reporting is 7-day click + 1-day view (+ 1-day engage-through) [META:HC-460276478298895]; equipment deals close long after that window — never judge ROAS in Ads Manager [RULE].
- Judge in **7-day windows** (launch → day 7, day 8 → 14, …), not single days [RULE].
- Per ad set and ad: CPL, **qualified rate** and **cost per qualified lead** from CRM statuses (CPQL = spend ÷ qualified leads = CPL ÷ qualified rate); which statuses count as "qualified" is the client's definition. Bands and target CPQL rules: [`../../meta-ads-audit/references/METRICS-THRESHOLDS.md`](../../meta-ads-audit/references/METRICS-THRESHOLDS.md) §4 [ANALOG:coreyhaines].
- Cheap CPL + low qualified rate = the ad or form attracts the wrong people (a creative/targeting problem); good rate + no sales = a sales-process problem [RULE].
- Report per product × market: spend, leads (Meta), leads (CRM), qualified, CPQL, stage reached, with the window and attribution setting of every Meta number.

## 9. Live data (optional)

With the official Meta Ads MCP: read reporting and diagnostics (`ads_get_ad_entities`, `ads_get_errors`, `ads_get_dataset_quality`) [META:DEV-ads-mcp-tools-reporting] [META:DEV-ads-mcp-tools-help] [META:DEV-ads-mcp-tools-signals]; draft campaigns land **paused** [META:DEV-ads-mcp-tools-ad-creation]. Lead forms, lead retrieval and CAPI are not in its tool list. Setup and safety: [`../../meta-ads-audit/SKILL.md`](../../meta-ads-audit/SKILL.md) → "Live data (optional)".
