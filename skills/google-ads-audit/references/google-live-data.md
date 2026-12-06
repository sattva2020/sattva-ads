# Live data: Google Ads MCP server (read-only) or manual export

Facts from the official integration guide, checked 2026-12-06 (page last updated 2026-12-02) [GOOGLE:DEV-MCP]. Tag → URL in [google-source-map.md](google-source-map.md). `[RULE]` = this plugin's operating rule. The server is optional: every audit also works from exports (§4).

## 1. What the official server is

- Open-source server `google-ads-mcp` from Google (Python ≥ 3.10), run locally over stdio or on Cloud Run over streamable HTTP; the guide pins `google-ads-mcp==0.0.6` run via `pipx run` [GOOGLE:DEV-MCP].
- Auth: Application Default Credentials with the `adwords` scope, or a service account. Developer tokens were sunset on 2026-09-09; API access level is set by the Google Cloud project (Test access by default; production data needs Explorer, Basic or Standard). Manager account access uses `GOOGLE_ADS_LOGIN_CUSTOMER_ID` [GOOGLE:DEV-MCP].
- Read tools (v0.0.6): `customers_list_accessible_customers`, `search_search` (structured GAQL: customer_id, resource, fields, conditions, orderings, limit), `metadata_get_resource_metadata`; resources: discovery document, metrics, segments, release notes [GOOGLE:DEV-MCP].
- Mutate tools exist only for assets and labels (`assets_create_asset`, `assets_upload_video_asset`, `labels_manage_labels`, `labels_manage_label_associations`), with a propose → confirm step. There are no campaign, budget or bid mutations [GOOGLE:DEV-MCP].

## 2. Safety rules [RULE]

- **Read-only only.** The skill never calls a mutate tool, even with a confirm step and even if asked; changes are made by a person in the Google Ads UI after the owner's yes.
- **Strict read-only config:** a tools config file, its path in `GOOGLE_ADS_MCP_TOOLS_CONFIG`. Once `namespaces` is non-empty, every namespace not listed is disabled, so a file with only `labels: false` and `assets: false` also switches the read tools off. The minimum that keeps reading and blocks writes [GOOGLE:DEV-MCP]:

  ```yaml
  namespaces:
    customers: true
    search: true
    metadata: true
    labels: false
    assets: false
  ```

  A path that points to a missing file, or an invalid file, makes the server fail at startup instead of falling back to the default (all five namespaces on) [GOOGLE:DEV-MCP]. Before the first query, list the available tools; if any mutate tool is exposed, or the read tools are missing, stop and ask the owner to fix the config.
- **The account owner sets it up**: Google Cloud project, consent screen, `gcloud` login or service account, and the MCP client config. The skill never enters, asks for, stores or prints passwords, keys, tokens or OAuth codes; it gives the owner the guide URL and checks the result by listing accessible customers.
- Query only the customer IDs listed in the client profile `## Google`; another account appears → stop and ask.
- Record for every number: query (resource, fields, conditions), customer ID placeholder, date range, time of pull. Pulled data is evidence for the report, not stored with campaign files beyond the report.

## 3. Queries for an audit

Field names below were checked against the Google Ads API field reference (v22 at the time of the check; the current API version is newer) [GOOGLE:DEV-FIELDS-CAMPAIGN]. Confirm each with `metadata_get_resource_metadata` before the first `search_search`, and keep the date range explicit in conditions [RULE].

| Audit area | Resource | What to read |
|---|---|---|
| Account and campaigns | `customer`, `campaign`, `campaign_budget` | `customer.auto_tagging_enabled`, currency, time zone; campaign status, channel type, bidding strategy type; `campaign.network_settings.target_google_search`, `.target_search_network` (this is **search partners**), `.target_content_network`; `campaign.geo_target_type_setting.positive_geo_target_type`; budget amount; metrics: impressions, clicks, `metrics.cost_micros`, conversions, all conversions, `metrics.search_budget_lost_impression_share`, `metrics.search_rank_lost_impression_share` |
| Ad groups, keywords | `ad_group`, `keyword_view`, `ad_group_criterion` | status, match type; `ad_group_criterion.quality_info.quality_score`, `.creative_quality_score`, `.post_click_quality_score`, `.search_predicted_ctr`; metrics |
| Search terms | `search_term_view` | term, status, metrics for the window |
| Ads and policy | `ad_group_ad`, `asset` | ad type, status, `ad_group_ad.policy_summary.approval_status`, `ad_group_ad.ad_strength` (read as a hint only) |
| Conversions | `conversion_action` | name, category, `conversion_action.primary_for_goal`, counting, windows, status |
| Changes | `change_event` | who changed what and when; **only the last 30 days**: the query must filter dates inside that window and carry a `LIMIT` of at most 10,000 [GOOGLE:DEV-CHANGE-EVENT] |
| Recommendations | `recommendation`, `recommendation_subscription` | recommendation type and count; `recommendation_subscription` holds the auto-apply subscriptions (type, status, create / modify time) so A1 can be read from the API [GOOGLE:DEV-RECOMMENDATIONS] |

Traps [GOOGLE:DEV-FIELDS-CAMPAIGN]:
- Search partners are `target_search_network`. `target_partner_search_network` means something else (a network limited to selected partners); do not read it as the checkbox.
- Money fields are in micros (÷ 1,000,000); state the conversion in the evidence.
- The change window through MCP is 30 days. The 90-day change check of audit A2 is done in the UI (Change history, column "User") or from an export; the UI keeps 2 years [GOOGLE:HC-19888].

## 4. Manual export checklist (no MCP)

Ask the user for these, each with the date range in the file name or a note [RULE]:

1. Campaigns report, last 30 days and the 30 days before: status, type, bid strategy, budget, impressions, clicks, CTR, avg. CPC, cost, conversions, cost per conversion, all conversions, view-through conversions (visual campaigns), search impression share, lost to budget, lost to rank.
2. Same columns by week for the last 8–12 weeks (bad days).
3. Campaign settings screenshots: networks, locations and location option, AI Max, automatically created assets, goals used.
4. Keywords report with match type and Quality Score columns (QS, expected CTR, ad relevance, landing page experience).
5. Search terms report for the window (CSV).
6. Ads and assets with status and policy details; Policy manager view (Tools → Troubleshooting) if anything is limited [GOOGLE:POL-9338593].
7. Conversions: list of conversion actions with primary / secondary, source, counting, window, status; offline upload history.
8. Recommendations page: auto-apply settings screenshot and the auto-apply History tab (which types ran) [GOOGLE:HC-10279006] [GOOGLE:HC-10276359].
9. Change history for the window (and 3 days before any break), with the "User" column: it shows the person, "Google Ads system" or "Google Ads API"; some account-setting changes and Google staff edits are not listed [GOOGLE:HC-19888].
10. Account access list (roles only: Email-only, Billing, Read-only, Standard, Admin) and billing entity name [GOOGLE:HC-9978556].
11. Visual campaigns: placement report, audience list sizes, content suitability settings.
12. Billed cost report if spend looks above budget (served vs billed cost by campaign) [GOOGLE:HC-2375423].
13. CRM: leads, qualified leads and deals by source / campaign / week for the same windows; counts only, never a raw export with names, emails or phones.
