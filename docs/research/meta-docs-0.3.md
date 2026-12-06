# Meta official docs research v0.3: B2B wellness-equipment lead gen plugin

Context: Claude Code plugin that runs Meta ads for B2B high-ticket wellness equipment (cryo chambers, lymphatic rollers, red light / PEMF, vacuum/infrared bikes) sold to spas, clinics and fitness clubs. Leads go to the company's own CRM. The sites are multi-language WordPress.

- **All facts checked 2026-12-05.** Help Center pages were read in the en-GB locale (`en-gb.facebook.com/business/help/<id>`); the same IDs work on www.facebook.com.
- **Developer docs** were read from their `.md` variants (`developers.facebook.com/documentation/...<page>.md`), which return clean markdown in a logged-in browser.
- **Not repeated here:** facts already covered by the earlier v0.2 check, which is not part of this repository (attribution, learning phase, CAPI dedup, EMQ, AEM, data source categories, H&W policy of 22 Jul 2026, special ad categories, Advantage+ structure). They are referenced as **[check #N]**, where N is the row number in that file's §1.
- **Tag scheme:**
  - `META:HC-<id>` for Help Center pages.
  - `META:DEV-<slug>` for developer docs.
  - `META:TC-<slug>` for Transparency Center pages.
  - `META:BIZ-<slug>` for the Meta for Business news page.
  - `META:LEGAL-<slug>` for facebook.com/legal pages.
- Quotes are kept under 15 words. Everything else is a paraphrase.

---

## A. Lead generation and the CRM feedback loop

### Facts

| Tag | Fact (paraphrase) | Official URL |
|---|---|---|
| META:HC-252352181957512 | **Instant form types:** **More volume** (default), quick to submit on mobile. **Higher intent** adds inline "business may follow up" context and a **review/confirm screen**. **Rich creative** lets you set colours, images and extra text. | https://www.facebook.com/business/help/252352181957512 |
| META:HC-252352181957512 | Higher-intent forms are **delivered only to Facebook Feed and Instagram feed on mobile**. They never show on desktop. | same |
| META:DEV-lead-ads-create | API: higher intent = `is_optimized_for_quality=true` on `/{PAGE_ID}/leadgen_forms`. `block_display_for_non_targeted_viewer=true` filters out organic leads. `tracking_parameters` tags lead sources. Extra question types: `DATE_TIME` (appointment) and `STORE_LOOKUP`. Lead-ad creative CTAs: `APPLY_NOW`, `DOWNLOAD`, `GET_QUOTE`, `LEARN_MORE`, `SIGN_UP`, `SUBSCRIBE`. Ad set `optimization_goal` is `LEAD_GENERATION` or `QUALITY_LEAD`, with `destination_type=ON_AD`. | https://developers.facebook.com/documentation/ads-commerce/marketing-api/guides/lead-ads/create |
| META:DEV-lead-ads-create | With a CRM data source and `QUALITY_LEAD`, you may add `pixel_id` to `promoted_object`. No `pixel_rule` is needed. | same |
| META:HC-179258984144385 | Up to **15 custom questions**. A prefill section needs a description of how the data will be used. Completion headline and CTA are max **60 characters**. A **published form can't be edited**: duplicate it instead. | https://www.facebook.com/business/help/179258984144385 |
| META:HC-154286325106161 | **Conditional answers:** the answer options depend on the previous answer, but **everyone sees the same questions in the same order**. Uploaded as a UTF-8 CSV with the questions as column headers. | https://www.facebook.com/business/help/154286325106161 |
| META:HC-1019886738092553 vs META:HC-179258984144385 | **Privacy policy (Meta's pages conflict):** the requirements page calls the link "optional" but recommended. The create-form page says to have the privacy policy URL ready to include. | https://www.facebook.com/business/help/1019886738092553 ; https://www.facebook.com/business/help/179258984144385 |
| META:HC-1247534515288168 | The privacy policy link **can't point to a PDF, image or direct download**. An existing site policy is fine. | https://www.facebook.com/business/help/1247534515288168 |
| META:HC-219356599612120 | **Prohibited questions** include health info (current or past physical or mental conditions, treatments, medical conditions), financial info, government IDs, race, religion and similar. You must also not re-ask what a prefill question already covers. | https://www.facebook.com/business/help/219356599612120 |
| META:HC-144047185946009 | **Form language:** each instant form shows only in the language it was created in. Meta recommends **one form per language**. Changing the form language translates only Meta's own UI text, not your intro, questions, privacy text or completion text. Sharing options: Restricted (default) or Open. | https://www.facebook.com/business/help/144047185946009 |
| META:HC-1526849577619206 | Leads can be **downloaded for 90 days** after submission, then they expire. Meta recommends frequent download or a CRM. | https://www.facebook.com/business/help/1526849577619206 |
| META:HC-734933888443065 | Ways to get leads: CSV from Ads Manager, the Instant forms page or **Leads Centre** (Business Suite), the API, or an integrated CRM. | https://www.facebook.com/business/help/734933888443065 |
| META:DEV-lead-ads | To retrieve leads, an app needs **App Review** for `leads_retrieval` and `pages_manage_ads`, then Business Verification. **Development-mode apps can't retrieve leads**, except test leads from app-role users. Use **Page tokens**: user tokens are rate-limited by app users, which is usually one. | https://developers.facebook.com/documentation/ads-commerce/marketing-api/guides/lead-ads |
| META:DEV-lead-ads-retrieving | **Webhooks:** subscribe the app to the Page (`leadgen`). The ping carries `leadgen_id`; fetch the lead with it. Pings can be delayed "up to a few minutes". Needs a long-lived Page token and `pages_manage_metadata`. **Bulk read:** `/{ad_id}/leads` or `/{form_id}/leads` with time filters. Rate limit = **200 × 24 × leads created in the past 90 days** per Page per 24 h. Optional disclaimer checkboxes come back in `custom_disclaimer_responses`. | https://developers.facebook.com/documentation/ads-commerce/marketing-api/guides/lead-ads/retrieving |
| META:HC-782657799338685 | **Lead performance goals:** maximise number of leads; **maximise number of qualified leads**, which needs **Conversions API for CRM** and works with **website forms and instant forms**; maximise leads through messaging (gradual rollout); **maximise value of conversions**, which needs ≥5 unique values per event, 100+ conversions in the last 14 days, a 3+ week run and a budget for ≥50 conversions a week. | https://www.facebook.com/business/help/782657799338685 |
| META:HC-782657799338685 | For instant forms with a Meta source, you can pick **"Leads with WhatsApp conversations"** as the follow-up event. It connects WhatsApp after the form is submitted and optimises on WhatsApp conversation signals. | same |
| META:DEV-conversion-leads-integration | **Conversions API for CRM:** a separate integration from web CAPI. The DEV guide says Conversion Leads is **currently only compatible with Lead Ads (Instant Forms)**. This conflicts with HC 782657799338685, which says it also works with website forms. | https://developers.facebook.com/documentation/ads-commerce/conversions-api/conversion-leads-integration |
| META:DEV-conversion-leads-integration | **Fit guidelines:** store the 15–17 digit **Meta Lead ID** in the CRM; **≥200 leads/month**; upload **at least daily**; the target stage happens **within 28 days** of the lead; the target stage's conversion rate is **1–40%**. Time to value ~3–4 weeks: partner or Zapier setup <1 day (a developer build takes 3–4 weeks), Meta data check ~1–2 days, learning 2–4 weeks. | same |
| META:DEV-crm-3-implementing | **CRM payload:** `event_name` is free-form (your CRM stage name). Send **all stages, including the raw lead**. `event_time` must be **after the lead time**, or the event may be discarded. `action_source=system_generated`. `user_data` needs at least one key: `lead_id` (highest priority), click ID, hashed email (highest), hashed phone (high). Also `custom_data.lead_event_source` (CRM name) and `custom_data.event_source="crm"`. An invalid `lead_id` gets the event rejected. | https://developers.facebook.com/documentation/ads-commerce/conversions-api/conversion-leads-integration/crm-integration/3-implementing-the-crm-integration |
| META:DEV-crm-3-implementing | **Use this payload only for Meta lead-ad leads, not website leads.** Events that don't match a Meta lead ad are accepted but **not used for training**. | same |
| META:DEV-ads-dataset | The API creates a CRM dataset with `POST /{business-id}/ads_dataset` and `is_crm=true`. The Datasets API covers CAPI for Web, Offline, CRM and App, but not Business Messaging. | https://developers.facebook.com/documentation/ads-commerce/marketing-api/reference/business/ads_dataset |
| META:DEV-crm-5-funnel | **Sales funnel setup** in Events Manager: sort stages into **Positive** and **Other** (remove negative or test events), put them in funnel order, then pick the **earliest stage to optimise**. The system also optimises for later stages. Meta may switch to another stage if it performs better. | https://developers.facebook.com/documentation/ads-commerce/conversions-api/conversion-leads-integration/crm-integration/5-configure-your-sales-funnel |
| META:DEV-crm-6-follow-up | After funnel setup Meta runs a **funnel analysis**, which lasts as long as your lead-to-conversion time, then a **2–4 week learning period**. **Changing pixels restarts training.** The CRM dataset must be **shared with the ad accounts**. | https://developers.facebook.com/documentation/ads-commerce/conversions-api/conversion-leads-integration/crm-integration/6-follow-up-steps |
| META:HC-279369167153556 | Start from Ads Manager (Conversions → Leads → **Qualified leads**) or from Events Manager (+ → CRM). A business portfolio is required. During learning, send an event **for each lead status update**. | https://www.facebook.com/business/help/279369167153556 |
| META:DEV-crm-1-connecting | Ways to get leads into the CRM: partner integration, Webhooks, Graph API bulk read, or manual download (**not recommended**). Whichever you use, keep the Lead ID. | https://developers.facebook.com/documentation/ads-commerce/conversions-api/conversion-leads-integration/crm-integration/1-connecting-your-crm-with-lead-ads |
| META:HC-734075733714274 | **Messaging lead gen** (IG Direct, Messenger, WhatsApp) uses the Leads objective plus a chat template: Start conversations, **Automated chat** (qualifying Q&A, export via CRM or CSV) or Partner app. A CRM connection for IG and Messenger works only with Automated chat. | https://www.facebook.com/business/help/734075733714274 |
| (see [check #45]) | Advantage+ leads campaigns: the three levers, and Ads Manager starts in the Advantage+ setup. Not re-checked. | HC 1292656978738967 |

### Implications for the plugin
- Create forms with the API (`leadgen_forms`): **one form per language** and **Higher intent** by default for high-ticket B2B. Put the business-qualifying questions first (business type: spa, clinic or fitness club; number of locations; budget band; timeline; country). Use conditional answers for the product-line → model choice.
- **Never ask health questions** in forms. Ask about the business's equipment needs, not people's conditions.
- The lead ingest path should be Page webhook (`leadgen`) → fetch by `leadgen_id` with a Page token → CRM, storing `lead_id`, `ad_id`, `form_id` and the tracking params. Add a nightly bulk-read reconciliation, because webhooks can lag and leads expire after 90 days.
- CRM → Meta: a `system_generated` CAPI-for-CRM event on **every stage change**, including the raw lead, with `lead_id` + hashed em/ph, `lead_event_source=<CRM>` and `event_source=crm`, sent at least daily. Check eligibility (≥200 leads/month, target stage within 28 days, 1–40% conversion rate) before offering the **Qualified leads** goal. Otherwise stay on "Maximise number of leads" and say why.
- Website (WordPress) leads must **not** use the Conversion Leads payload. Send them as regular web or CAPI `Lead` events, with later CRM stages as CAPI events carrying `external_id` + hashed email/phone. Flag in the plugin that Meta's DEV and HC pages disagree on whether website-form leads qualify for the Qualified leads goal.
- Don't change the CRM dataset after funnel setup, because training restarts.
- App Review (`leads_retrieval`, `pages_manage_ads`) plus Business Verification is a prerequisite if the plugin's own app retrieves leads.

---

## B. Meta Ads MCP server and Ads CLI

### Facts

| Tag | Fact (paraphrase) | Official URL |
|---|---|---|
| META:DEV-ads-mcp-overview | Meta-hosted MCP server for managing Meta ads from an AI agent, part of the **"Meta ads AI connectors"**. **Endpoint `https://mcp.facebook.com/ads`**. Works with any MCP-compatible agent. Page updated 14 Jul 2026. | https://developers.facebook.com/documentation/ads-commerce/ads-ai-connectors/ads-mcp-server/ads-mcp-server-overview |
| META:BIZ-meta-ads-ai-connectors | Announced in **open beta on 29 Apr 2026**. The update of **16 Jul 2026** added connecting any AI app with **your own developer app** and **ads MCP server rules** for portfolio admins. | https://www.facebook.com/business/news/meta-ads-ai-connectors |
| META:DEV-ads-mcp-get-started | You don't need to own a Meta app (no-app setup goes through HC 1456422242197840). With your own app: add the use case **"Create & manage ads with ads MCP server"**. | https://developers.facebook.com/documentation/ads-commerce/ads-ai-connectors/ads-mcp-server/ads-mcp-server-get-started |
| META:DEV-ads-mcp-get-started | **Auth options:** (1) **OAuth** through Facebook Login for Business (FB account or Meta Managed Account); set the app's redirect URL for your MCP client. (2) **User access token** as `Authorization: Bearer`. (3) **System user token**, Employee role only; **Admin-role system-user tokens can't access the server**. | same |
| META:DEV-ads-mcp-get-started | **Permissions:** minimum `ads_mcp_management` plus `ads_read` or `ads_management`. Optional ones unlock more tools: `ads_management`, `catalog_management`, `business_management`, `pages_show_list`, `instagram_basic`. | same |
| META:DEV-ads-mcp-get-started | **Claude Code:** `claude mcp add --transport http --client-id <META_APP_ID> meta-ads https://mcp.facebook.com/ads`. Transport is **HTTP**, and the JSON-RPC `tools/list` call goes by POST to the same URL. | same |
| META:HC-1456422242197840 | Capabilities: reporting; creating and managing ads (image, video, carousel creatives; asset upload; previews; **draft mode** saves work for review); **custom audiences create/update/delete**; partnership ads; catalogues; signal diagnostics; HC search; A/B and lift tests; activity logs. Agent actions need your authorisation in the AI agent. | https://www.facebook.com/business/help/1456422242197840 |
| META:HC-1456422242197840 | **Rules UI:** Business Suite → Settings → Integrations → **Ads MCP server**, per ad account or catalogue. You can block actions or cap budgets, for example block budgets above USD 1,000. Partners can set rules that apply to their own staff. Meta says using the MCP server alone **won't trigger a ban**. | same |
| META:DEV-ads-mcp-tools-ad-creation | Write tools **create entities PAUSED**, and the client asks for confirmation before activating. Key tools: `ads_get_ad_accounts`, `ads_get_user_pages`, `ads_create_campaign`, `ads_create_ad_set`, `ads_create_ad`, `ads_update_entity`, `ads_activate_entity` (starts spend), `ads_create_creative`, `ads_get_ad_preview`, `ads_library_search`, `ads_boost_ig_post`, `ads_create_custom_audience` (customer file, website, lookalike, engagement, offline), `ads_update_custom_audience_users` (hashed PII add/remove), `ads_delete_custom_audience`. | https://developers.facebook.com/documentation/ads-commerce/ads-ai-connectors/ads-mcp-server/ads-mcp-server-tools-ad-creation-and-management |
| META:DEV-ads-mcp-tools-reporting | Reporting tools: `ads_get_ad_entities` (metrics, breakdowns, date ranges), `ads_get_opportunity_score` (0–100), `ads_insights_advertiser_context`, `ads_insights_anomaly_signal`, `ads_insights_auction_ranking_benchmarks`, `ads_insights_industry_benchmark`, `ads_insights_performance_trend`. | https://developers.facebook.com/documentation/ads-commerce/ads-ai-connectors/ads-mcp-server/ads-mcp-server-tools-comprehensive-reporting |
| META:DEV-ads-mcp-tools-signals | Signals: `ads_get_datasets`, `ads_get_dataset_details`, `ads_get_dataset_stats` (≤28 d), `ads_get_dataset_quality` (**EMQ**, match-key coverage, freshness), pixel event-rule and parameter CRUD (new rules start inactive), and `ads_get_customconversions`. | https://developers.facebook.com/documentation/ads-commerce/ads-ai-connectors/ads-mcp-server/ads-mcp-server-tools-signals-and-datasets |
| META:DEV-ads-mcp-tools-help | `ads_get_errors` (delivery-blocking errors) and `ads_get_help_article`. | https://developers.facebook.com/documentation/ads-commerce/ads-ai-connectors/ads-mcp-server/ads-mcp-server-tools-help-and-troubleshooting |
| META:DEV-ads-mcp-tools-abtests | `ads_experiment_list_tests`, `ads_experiment_check_eligibility`, A/B create/get/update, and lift create/get. | https://developers.facebook.com/documentation/ads-commerce/ads-ai-connectors/ads-mcp-server/ads-mcp-server-tools-abtests-and-conversion-lift-studies |
| META:DEV-ads-mcp-tools-activity-logs | `ads_account_get_activity_logs`, which mirrors the campaign history page. | https://developers.facebook.com/documentation/ads-commerce/ads-ai-connectors/ads-mcp-server/ads-mcp-server-tools-activity-logs |
| META:DEV-ads-mcp-tools-catalog | Catalogue and feed tools; `ads_create_upload_url` accepts images ≤30 MiB and videos ≤500 MiB. Not needed for lead gen. | https://developers.facebook.com/documentation/ads-commerce/ads-ai-connectors/ads-mcp-server/ads-mcp-server-tools-catalog-creation-and-management |
| META:DEV-ads-mcp-rules | **Rules API** (limited availability): `https://ads-api.facebook.com/v25.0/marketing-api/businesses/<BIZ>/accounts/act_<ID>/ads_mcp_rules`. Actions: `create_campaign`, `create_ad_set`, `create_ad`, `edit_budget` (triggers `percentage_change`, `absolute_change`, `absolute_max`, each with optional `budget_dimension`), `edit_targeting`, `edit_creative`, `edit_status`, `all`. Writes are idempotent on (action, trigger_type). There is no DELETE: set `status=paused`. There is no batch endpoint. Error 10 means the business isn't enrolled. | https://developers.facebook.com/documentation/ads-commerce/ads-ai-connectors/ads-mcp-server/ads-mcp-server-rules-best-practices |
| META:DEV-ads-cli | **Ads CLI** (`meta` command): install with `brew install facebook/fb/meta-ads` or `pip install meta-ads` (Python ≥3.12). Runs on macOS and Linux only. Needs a **system user token** (Admin or Employee) with `business_management`, `ads_management`, `pages_show_list`, `pages_read_engagement`, `pages_manage_ads` and `read_insights`. CRUD for campaigns, ad sets, ads, creatives, insights, catalogues and datasets. Flags `--no-input` and `--force`; output formats table, json or plain. | https://developers.facebook.com/documentation/ads-commerce/ads-ai-connectors/ads-cli/ads-cli-overview ; …/ads-cli/setup/get-started |

### Implications for the plugin
- Use the official MCP for read, reporting and diagnostics (`ads_get_ad_entities`, `ads_get_errors`, `ads_get_dataset_quality`, activity logs) and for drafts. Writes already land **PAUSED**, so keep `ads_activate_entity` behind an explicit human confirmation step in the skill.
- Recommend the owner set **ads MCP server rules**: block `edit_status` or `all` on production accounts as needed, and add an `edit_budget` `percentage_change` cap. Make the plugin read and respect them.
- The MCP covers **customer-list audience upload** (`ads_update_custom_audience_users`, hashed). That makes section F doable without our own app, but the hashing must happen client-side in the plugin.
- MCP gaps for this use case: **no lead-form creation or lead retrieval tools are listed**, and no CAPI event sending. Those still need the Graph/Marketing API with our own app (App Review), or a CRM partner.
- Ads CLI isn't usable on Windows (macOS/Linux only), so don't depend on it.
- Setup text for the plugin: `claude mcp add --transport http --client-id <META_APP_ID> meta-ads https://mcp.facebook.com/ads`. Without an app, follow HC 1456422242197840.

---

## C. Creative specs, enhancements, multi-language, review

### Facts

| Tag | Fact (paraphrase) | Official URL |
|---|---|---|
| META:HC-682655495435254 | **Aspect ratios:** Facebook Feed supports 1.91:1, 16:9, 1:1 and **4:5 (recommended)**; desktop Feed video shows at 1:1. Instagram Feed supports all six ratios (4:5 recommended for images). **Reels: 9:16 recommended.** Stories: the table marks 9:16 as recommended, but the page's own summary text says 2:3, so the page is internally inconsistent. On screens taller than 9:16, Meta may zoom (cropping outside the safe zone) or letterbox. | https://www.facebook.com/business/help/682655495435254 |
| META:HC-469767027114079 | **Minimum image pixels:** Facebook Feed 1080×1080 (1:1) or 1440×1800 (4:5); Instagram Feed, Stories and Reels and Facebook Stories and Reels 1080×1080; right column and Marketplace 1200×1200; WhatsApp status 500×320. | https://www.facebook.com/business/help/469767027114079 |
| META:DEV/BIZ ads-guide image-facebook-feed | **FB Feed image:** JPG/PNG, 4:5, 1440×1800. **Primary text 50–150 characters, headline 27 characters.** Max 30 MB, min width 600 px, aspect ratio tolerance 3%. | https://www.facebook.com/business/ads-guide/update/image/facebook-feed |
| META:BIZ ads-guide video-facebook-feed | **FB Feed video:** MP4/MOV/GIF, 4:5, 1440×1800, H.264 with AAC ≥128 kbps. **Length 1 s to 241 min, max 4 GB.** Text 50–150 / 27 characters. Under awareness and reach goals, the headline, description and CTA strip is hidden on mobile Feed. | https://www.facebook.com/business/ads-guide/update/video/facebook-feed |
| META:BIZ ads-guide video-instagram-reels | **IG Reels:** 9:16, 1440×2560. **Length 0 s to 15 min, max 4 GB.** **Primary text 44 characters.** Safe zone: keep the top **14%**, bottom **35%** and **6%** on each side clear. No licensed music. | https://www.facebook.com/business/ads-guide/update/video/instagram-reels |
| META:BIZ ads-guide video-instagram-story | **IG Stories:** 9:16, 1440×2560. **Length 1 s to 60 min**, 4 GB. **Primary text 125 characters.** Videos ≥16 s may be split into up to 3 cards. Same 14% / 35% / 6% safe zone. | https://www.facebook.com/business/ads-guide/update/video/instagram-story |
| META:HC-1019886738092553 | Lead ads have the **same creative and text requirements as link ads**. Rich-creative forms must include an intro section. | https://www.facebook.com/business/help/1019886738092553 |
| META:HC-297506218282224 | **Advantage+ creative:** 30 enhancements (see [check #44]); some are on by default and **can be turned off at any time**. **Pharma/health and financial verticals and special ad categories may not get all generative-AI features.** Related pages: Bulk-edit enhancements (HC 691986150075749) and Opt in/out of testing new creative features (HC 2084198785720343). | https://www.facebook.com/business/help/297506218282224 |
| META:HC-1852644738394400 | With no languages chosen, Meta shows ads to people it predicts **understand the creative's language**. Multi-language options: generative-AI translations, **dynamic language optimisation**, multi-language boosted posts, and catalogue language feeds. | https://www.facebook.com/business/help/1852644738394400 |
| META:HC-594069204359830 | **Dynamic language optimisation:** one ad with a default language plus **up to 48 more**. Per language you can set headline, primary text, image and (for traffic, engagement, leads or sales) a **language-specific URL**. Single image or video only; no dynamic creative; not for Instant Experience or messaging destinations. It's moving to a new **"Translations"** step. Reporting can be broken down by language. Don't combine it with AI text translations. | https://www.facebook.com/business/help/594069204359830 |
| META:HC-1498029841494157 | **AI text translations** cover primary text and headline for single image/video and carousel, from **English to ES/PT/ZH/FR/DE/HI/TL/VI/BN/AR/ID/IT**, plus DE→EN and ES→EN. Translated text **can't be edited**. AI voiceover and overlay translations are limited to some placements. | https://www.facebook.com/business/help/1498029841494157 |
| META:HC-1210227555661027 | **Rejected ad:** edit it (an automatic re-review follows) or **Request review** in Business Support Home; Meta aims to decide **within 48 h**. A reversal doesn't count as a violation. A second rejection means **no further review request for that ad**. Deleting a rejected ad may lose the right to appeal. Editing or deleting **doesn't remove the violation**. | https://www.facebook.com/business/help/1210227555661027 |
| (see [check #40], [check #43]) | Review usually takes ≤24 h; flexible format allows ≤10 assets. Not re-checked. | HC 204798856225114 ; HC 2720085414702598 |

### Implications for the plugin
- Default deliverables per concept: **4:5 1440×1800** (Feed) and **9:16 1440×2560** (Stories/Reels) with a 14% / 35% / 6% safe zone. Text targets: primary text 50–150 characters, but put the hook in the **first ~44 characters** (the Reels limit); headline ≤27 characters.
- Multi-language WordPress: for **instant forms**, build one form per language and one ad set per language/market (forms are single-language). For **website** campaigns, use dynamic language optimisation with **language-specific URLs** that map to the WP language versions (WPML/Polylang). The plugin should validate that each language URL exists.
- Expect fewer gen-AI enhancements, because the account may be classed as health. Default to **turning enhancements off** and logging their state through the API.
- Appeal flow: request one review, wait ~48 h, and don't delete the rejected ad before the decision.

---

## D. Health & wellness specifics (only what's new vs meta-docs-check)

### Facts

| Tag | Fact (paraphrase) | Official URL |
|---|---|---|
| META:TC-health-wellness | **18+ targeting is NOT required** for general wellness goods and services such as **fitness services and equipment and health clubs**, general foods, non-permanent cosmetics, and dental products. | https://transparency.meta.com/policies/ad-standards/restricted-goods-services/health-wellness/ |
| META:TC-health-wellness | Cosmetic procedures that **must target 18+** explicitly include **non-ablative laser rejuvenation, photo or laser treatments**, skin rejuvenation and microneedling. Red-light or laser-style devices sold as **cosmetic/skin** treatments are likely to fall here. *(Interpretation, not a Meta statement.)* | same |
| META:TC-health-wellness | Weight-loss bans still apply: **no pinching-fat close-ups**, no claims that results come **solely from wearable devices**, no negative self-perception statements. No cure claims for the listed incurable diseases; symptom-management claims are allowed. No clickbait or timeframe promises without qualifiers. | same |
| META:TC-ad-standards (index) | Restricted goods & services pages include Health & Wellness and **Drugs & Pharmaceuticals**. There is **no separate "medical devices" policy page** in the index. Prescription weight-loss drugs need written permission. | https://transparency.meta.com/policies/ad-standards/ |
| META:TC-ad-standards (data use) | Meta ad data may only be used aggregated and anonymised to measure your Meta campaigns. Don't use it to build or augment profiles. | same |
| META:HC-219356599612120 | Instant forms must not ask about **health conditions or treatments** (see A). | https://www.facebook.com/business/help/219356599612120 |
| META:LEGAL-customaudience §2 | Audience **names and criteria** must not contain, imply or be based on **health information**, financial information or other sensitive categories. | https://www.facebook.com/legal/terms/customaudience |
| (see [check #32], [check #33]) | Data source categories and blocked events/params; H&W policy of 22 Jul 2026 (before/after allowed at 18+). Not repeated. | — |

### Implications for the plugin
- B2B equipment ads aimed at business owners are, per Meta's text, **"fitness equipment / health clubs"-type wellness**, so no 18+ requirement. **If the creative makes cosmetic or skin-procedure claims** (laser or photo rejuvenation, body contouring), target **18+**. Default the plugin to 18+ anyway, because it is cheap insurance.
- Copy linter: block cure claims for the listed diseases, "lose X kg in Y days"-style promises without qualifiers, results attributed solely to a wearable or device, and negative body statements. Also flag "detox" and medical-treatment wording for human review. *Meta doesn't name "detox" explicitly; this is a caution, not a rule.*
- Frame copy around the **business outcome** for the spa or clinic (revenue per treatment, client retention), not around patient health outcomes. This also keeps website events and URLs clear of health-condition terms (see [check #32]).
- CRM segment names that go to Meta must be neutral (e.g. `lead_product_cryo_2026Q4`, never condition words).

---

## E. B2B targeting

### Facts

| Tag | Fact (paraphrase) | Official URL |
|---|---|---|
| META:DEV-targeting-search | The Marketing API still exposes autocomplete for **job title** (`type=adworkposition`) and **employer** (`adworkemployer`), and category browse for `industries` (via `adTargetingCategory` with `class=industries`) plus `behaviors` and `demographics`. | https://developers.facebook.com/documentation/ads-commerce/marketing-api/audiences/reference/targeting-search |
| META:HC-1024084489118213 | **Language targeting is optional.** Meta predicts languages from location, groups, posts, device settings and other signals. Set a language only for minority languages in a location (Audience → Show more controls → Languages). Accuracy isn't guaranteed. | https://www.facebook.com/business/help/1024084489118213 |
| META:HC-734933888443065 | Delivery can occasionally reach people **outside the location settings**. | https://www.facebook.com/business/help/734933888443065 |
| META:HC-465262276878947 + META:DEV-lookalike-audiences | **Lookalike location:** you no longer pick a lookalike country. The **ad set's locations** are used, and from **API v27.0** `lookalike_spec.country` and `location_spec` are rejected. This makes **multi-country lookalikes** just a matter of the ad set geography. | https://www.facebook.com/business/help/465262276878947 ; https://developers.facebook.com/documentation/ads-commerce/marketing-api/audiences/guides/lookalike-audiences |
| (see [check #13], [check #14], [check #35]) | Detailed targeting can be set as a control; custom-audience exclusions and languages are always controls; special ad categories ban lookalikes. Not repeated. | HC 938372127764391 |

### Implications for the plugin
- For spas, clinics and fitness clubs, test **job title / employer / industry** detailed targeting (owner, manager, "spa", "medical spa") as an audience **control** against broad + CRM lookalike. Verify each ID with `adworkposition` / `industries` search at build time; don't hardcode.
- Run multi-country campaigns as **one ad set per language market** (form language plus creative language). Leave language targeting empty unless the market is a minority language inside a country (e.g. RU speakers in DE).
- Lookalikes follow the ad set geography, so the plugin must not send `lookalike_spec.country` on v27+.

---

## F. Building Meta audiences from CRM leads (by product interest and source)

### Facts

| Tag | Fact (paraphrase) | Official URL |
|---|---|---|
| META:DEV-custom-audiences | **Create:** `POST act_<ID>/customaudiences` with `subtype=CUSTOM` and `customer_file_source` (`USER_PROVIDED_ONLY` / `PARTNER_PROVIDED_ONLY` / `BOTH_USER_AND_PARTNER_PROVIDED`). Optional `audience_labels` include **`QUALIFIED_LEADS`, `DISQUALIFIED_LEADS`, `ENGAGED_USERS`, `HIGH_VALUE_CUSTOMERS`, `GENERAL_CUSTOMERS`** and others. | https://developers.facebook.com/documentation/ads-commerce/marketing-api/audiences/guides/custom-audiences |
| META:DEV-custom-audiences | **Add/remove:** `POST` or `DELETE /{audience_id}/users` with `session` (`session_id`, `batch_seq` starting at 1, `last_batch_flag`, `estimated_num_total`) and `payload` (`schema` + `data`). **≤10,000 records per request**; no total limit. Changes usually take **up to 24 h**. | same |
| META:DEV-custom-audiences | **Replace:** `POST /{audience_id}/usersreplace` swaps the whole list and **doesn't reset learning** for active ad sets, unlike `/users` add or remove. Constraints: audience <100 M, `subtype=CUSTOM`, no switching between value-based and non-value-based, a **90-minute session window**, one replace at a time, and the same schema across batches. Statuses: `replace_in_progress` and `replace_error`; **`471` = flagged for integrity**. | same |
| META:DEV-custom-audiences | **Match keys:** EMAIL, PHONE, GEN, DOBY, DOBM, DOBD, LN, FN, FI, CT, ST, ZIP, COUNTRY, MADID, EXTERN_ID (also PAGEUID / app UID). Multi-key matching improves the match rate. | same |
| META:DEV-custom-audiences | **Hashing:** **SHA-256 only**, as lowercase hex, after normalising. EMAIL: trim and lowercase. **PHONE: digits only, strip symbols, letters and leading zeros; prefix the country code** (no "+" in the hashed form, e.g. `15559876543`). COUNTRY: ISO-3166 alpha-2, lowercase. FN/LN: lowercase, no punctuation, UTF-8 special characters allowed. ZIP: lowercase, no spaces. **Don't hash** MADID or EXTERN_ID. | same |
| META:DEV-custom-audiences | **EXTERN_ID:** your own ID, kept for **90 days**, valid **only within one ad account**, and lower match precedence than PII. Useful for removals without re-uploading PII. | same |
| META:DEV-custom-audiences | **Limited Data Use** (California) is set per record with `data_processing_options: ["LDU"]`, separately for each audience. Customer-file audiences unused for **2+ years** get flagged for deletion. | same |
| META:DEV-custom-audiences | Error `200/1870090` means the **Custom Audience Terms haven't been accepted** for that business or ad account. | same |
| META:HC-2082575038703844 | **Ads Manager upload:** CSV/TXT; HC says lists **should include at least 1,000 customers**. This differs from [check #20], which found no stated minimum. Phone must **include the country code** even if every number is from one country, and up to 3 email and 3 phone columns are allowed. **Match score** is out of 10 in steps of 0.5 (matched ÷ uploaded rows from the last upload). Status shows **Outdated after 30 days** without an update. An optional **`value` column** (numeric, no currency) enables value-based lookalikes. | https://www.facebook.com/business/help/2082575038703844 |
| META:LEGAL-customaudience | **Customer List Custom Audiences Terms** (effective 3 Dec 2025). The advertiser warrants that it has **all necessary rights, permissions and a lawful basis**. **No sensitive categories** (health, financial, under-13) in audience names or criteria. **Honour opt-outs** and remove people who opt out later. Meta deletes the list data after matching, doesn't share it, and doesn't reveal members. **GDPR/EU:** the advertiser is **Controller** and **Meta Platforms Ireland** is **Processor** under the Data Processing Terms (UK: Meta Platforms Inc.). Audiences can't be sold or transferred. | https://www.facebook.com/legal/terms/customaudience |
| META:DEV-lookalike-audiences | **Seed of at least 100 people**; `ratio` **0.01–0.20** in 1% steps (`starting_ratio` for ranges); `allow_international_seeds` covers a country with <100 seeds. Lookalikes take 1–6 h to populate and refresh every 3 days while in use. **v27.0 removed `country`/`location_spec`.** | https://developers.facebook.com/documentation/ads-commerce/marketing-api/audiences/guides/lookalike-audiences |
| META:HC-465262276878947 | HC: the source needs ≥100 people, **ideally 1,000–5,000**. Up to **500 lookalikes per source**. **Source members are excluded from the lookalike.** Several lookalikes in one ad set are OR'ed. Population can take **up to 3 days** and ads can run meanwhile. | https://www.facebook.com/business/help/465262276878947 |
| META:HC-640692283205096 | **Leads Centre** (from **>20 leads**): build custom or lookalike audiences straight from leads. Lookalike size **1–10%** of the ad set locations' population. | https://www.facebook.com/business/help/640692283205096 |
| META:DEV-value-based-lookalike + META:HC-458132024732845 | **Value-based lookalike:** create the CA with `is_value_based`, upload with schema key **`LOOKALIKE_VALUE`** (a non-negative number), wait for **≥100 people**, then create a `custom_ratio` lookalike. You must accept the **value-based ToS per ad account**. | https://developers.facebook.com/documentation/ads-commerce/marketing-api/audiences/guides/value-based-lookalike-audiences ; https://www.facebook.com/business/help/458132024732845 |
| META:HC-1212225059146059 | **Advantage+ lookalike** (the lookalike used as a suggestion) is **on automatically** for new, duplicated and draft ad sets that use lookalikes built from website, app or **customer list** audiences. Delivery may go beyond the chosen percentage. | https://www.facebook.com/business/help/1212225059146059 |
| META:HC-164749007013531 | Lookalikes are **limited or unavailable** for financial, employment and housing ads. Options are limited for audiences that include under-18s. | https://www.facebook.com/business/help/164749007013531 |
| META:DEV-engagement-custom-audiences | **Lead-form engagement audiences:** event source `lead` or `ig_lead_generation` (form ID); events **`lead_generation_opened`**, **`lead_generation_submitted`**, **`lead_generation_dropoff`** (opened but not submitted). **Max retention 90 days.** Max **500** engagement audiences per ad account. `page_messaged` and `ig_user_messaged_business` may be unavailable in Europe. Custom Audience Terms must be accepted. | https://developers.facebook.com/documentation/ads-commerce/marketing-api/audiences/guides/engagement-custom-audiences |
| META:DEV-custom-audiences + META:DEV-lookalike-audiences | **Flagged audiences** (from **2 Sep 2025**): custom or lookalike audiences that **suggest health conditions** (examples given: "arthritis", "diabetes") or financial status are flagged and **can't be used** in new campaigns; the API returns `operation_status` **471**. | same URLs ; HC 1055828013359808 |
| META:DEV-conversions-api-business-messaging | **Click-to-WhatsApp → CAPI for Business Messaging:** needs WhatsApp Cloud API, `whatsapp_business_management` + `whatsapp_business_manage_events`, and a dataset from `POST /{WABA_ID}/dataset`. Capture **`ctwa_clid`** from the webhook's `referral` object and send events to `/{DATASET_ID}/events` with **`action_source: "business_messaging"`**, **`messaging_channel: "whatsapp"`**, and `user_data` = `whatsapp_business_account_id` + `ctwa_clid`. Without a `ctwa_clid`, send hashed customer info instead. Messenger uses `page_events` and PSID. | https://developers.facebook.com/documentation/ads-commerce/conversions-api/business-messaging |
| META:DEV-customconversions | `action_source_type` for custom conversions includes `business_messaging`, `system_generated`, `website`, `phone_call` and `chat`, among others. | https://developers.facebook.com/documentation/ads-commerce/marketing-api/reference/ad-account/customconversions |
| (see [check #13]) | **Custom-audience exclusions are always hard controls**, even under Advantage+ audience, so excluding existing leads and customers from prospecting is reliable. | HC 938372127764391 |

### Implications for the plugin
- **Segment → audience map:** one customer-file CA per CRM segment, for example `crm_leads_cryo`, `crm_leads_redlight`, `crm_qualified_all`, `crm_customers_all`, and by source (`src_fbig`, `src_whatsapp`, `src_web`). Names must be **product and stage only, never health terms**; this follows Terms §2 and the 471 flagging.
- **Upload pipeline:** normalise in the plugin, then SHA-256 hex. Phone: digits only with the country code (map the CRM country to ISO-2, also send `COUNTRY`). Send EMAIL, PHONE, FN, LN, COUNTRY plus EXTERN_ID = CRM id. Set `customer_file_source=USER_PROVIDED_ONLY` and audience labels (`QUALIFIED_LEADS`, `DISQUALIFIED_LEADS`, `GENERAL_CUSTOMERS`, `HIGH_VALUE_CUSTOMERS`). Batch ≤10k.
- **Refresh** at least every 30 days (better weekly) with **`/usersreplace`**, which keeps learning intact. Show the match score and the outdated status in plugin reports. Note the HC "≥1,000 customers" guidance for small segments: merge tiny product segments for seeds.
- **Lookalikes:** seed from `crm_qualified_all` or `crm_customers_all` (aim for 1k–5k). Use a **value-based** seed (deal value or equipment price as `LOOKALIKE_VALUE`) once ≥100 customers exist. Accept the value-based ToS per account. Let the ad set geography define the countries. Expect Advantage+ lookalike to be **on by default** (treated as a suggestion).
- **Exclusions:** exclude `crm_customers_all` + `crm_leads_last_90d` + lead-form `submitted` (90 d) from prospecting. Retarget `lead_generation_dropoff` (opened, not submitted) separately.
- **WhatsApp source:** if the client runs click-to-WhatsApp, store `ctwa_clid` per conversation in the CRM and send qualified/deal stages via CAPI for Business Messaging (`business_messaging` + `whatsapp`). Otherwise WhatsApp leads can only feed Meta as customer-list members.
- **Consent gate:** before any upload, the plugin must confirm a lawful basis and opt-out handling. For the EU it should record that the advertiser is controller and Meta Ireland is processor, and propagate CRM opt-outs as deletions (`DELETE /users` by EXTERN_ID).
- **Special ad categories:** n/a for wellness equipment, but if one ever applies, lookalikes are off.

---

## Unverified / could not confirm

- **Instant form phone (SMS/OTP) or email verification:** only third-party sources describe an SMS-verification option. No official HC or DEV page was found.
- **Advantage+ leads campaigns:** no dedicated HC page was found in this pass; the facts rely on [check #45].
- **The "Business/Page admins" behaviour targeting** and whether **detailed-targeting exclusions** are still available for normal (non-SAC) ads: only third-party sources found.
- **Meta Ads MCP: whether lead-form creation or lead retrieval tools exist.** They aren't in the published tool lists; HC says "ask your agent what tools are available", so the list may be incomplete.
- **Conversion Leads with website forms:** HC 782657799338685 says qualified leads works with website forms, but DEV says instant forms only and forbids the CRM payload for website leads. Unresolved; treat it as instant-forms-only until it is tested in Events Manager.
- **Stories recommended ratio:** HC 682655495435254 table says 9:16 but its summary says 2:3.
- **Customer list minimum:** HC 2082575038703844 says "at least 1,000 customers" (guideline), while DEV gives no minimum for API uploads and only ≥100 for lookalike seeds.
- **"Detox" wording:** not named in Meta's H&W policy. Flagging it is our own caution.
- **Exact Ads Guide description-text limits** (link description) for Feed: not captured.
- **Customer List Terms** were read on a Ukrainian-locale copy of the same URL (effective date 3 Dec 2025). The English text was not separately checked.
