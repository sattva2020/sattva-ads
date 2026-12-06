# Live data: Google Ads MCP server (read-only) or manual export

Facts from the official integration guide, checked 2026-12-06 (page last updated 2026-12-02) [GOOGLE:DEV-MCP]. Tag → URL in [google-source-map.md](google-source-map.md). `[RULE]` = this plugin's operating rule. The server is optional: every audit also works from exports (§4).

## 1. What the official server is

- Open-source server `google-ads-mcp` from Google (Python ≥ 3.10), run locally over stdio or on Cloud Run over streamable HTTP; the guide pins `google-ads-mcp==0.0.6` run via `pipx run` [GOOGLE:DEV-MCP].
- Auth: Application Default Credentials with the `adwords` scope, or a service account. Developer tokens were sunset on 2026-09-09; API access level is set by the Google Cloud project (Test access by default; production data needs Explorer, Basic or Standard). Manager account access uses `GOOGLE_ADS_LOGIN_CUSTOMER_ID` [GOOGLE:DEV-MCP].
- Read tools (v0.0.6): `customers_list_accessible_customers`, `search_search` (structured GAQL: customer_id, resource, fields, conditions, orderings, limit), `metadata_get_resource_metadata`; resources: discovery document, metrics, segments, release notes [GOOGLE:DEV-MCP].
- Mutate tools exist only for assets and labels (`assets_create_asset`, `assets_upload_video_asset`, `labels_manage_labels`, `labels_manage_label_associations`), with a propose → confirm step. There are no campaign, budget or bid mutations [GOOGLE:DEV-MCP].

## 2. Safety rules [RULE]

- **Read-only only.** The skill never calls a mutate tool, even with a confirm step and even if asked; changes are made by a person in the Google Ads UI after the owner's yes.
- **Strict read-only config:** a tools config file with `labels: false` and `assets: false`, its path in `GOOGLE_ADS_MCP_TOOLS_CONFIG` [GOOGLE:DEV-MCP]. Before the first query, list the available tools; if any mutate tool is exposed, stop and ask the owner to fix the config.
- **The account owner sets it up**: Google Cloud project, consent screen, `gcloud` login or service account, and the MCP client config. The skill never enters, asks for, stores or prints passwords, keys, tokens or OAuth codes; it gives the owner the guide URL and checks the result by listing accessible customers.
- Query only the customer IDs listed in the client profile `## Google`; another account appears → stop and ask.
- Record for every number: query (resource, fields, conditions), customer ID placeholder, date range, time of pull. Pulled data is evidence for the report, not stored with campaign files beyond the report.

## 3. Queries for an audit

GAQL field names below are not verified in Google docs; confirm each with `metadata_get_resource_metadata` before the first `search_search`, and keep the date range explicit in conditions [RULE].

| Audit area | Resource | What to read |
|---|---|---|
| Account and campaigns | `customer`, `campaign`, `campaign_budget` | currency, time zone, auto-tagging; campaign status, channel type, bidding strategy type, network settings (search partners, content network), location option, budget amount; metrics: impressions, clicks, cost, conversions, all conversions, search impression share and lost to budget / rank |
| Ad groups, keywords | `ad_group`, `keyword_view` | status, match type, quality info (QS and components), metrics |
| Search terms | `search_term_view` | term, status, metrics for the window |
| Ads and policy | `ad_group_ad`, `asset` | ad type, status, approval / policy summary, Ad Strength (read as a hint only) |
| Conversions | `conversion_action` | name, category, primary / secondary, counting, windows, status |
| Changes | `change_event` | who changed what and when, for the window before a break |
| Recommendations | `recommendation` | type and count only; auto-apply status is checked in the UI |

Money fields in the API are usually in micros (÷ 1,000,000) (not verified in Google docs); state the conversion in the evidence.

## 4. Manual export checklist (no MCP)

Ask the user for these, each with the date range in the file name or a note [RULE]:

1. Campaigns report, last 30 days and the 30 days before: status, type, bid strategy, budget, impressions, clicks, CTR, avg. CPC, cost, conversions, cost per conversion, all conversions, view-through conversions (visual campaigns), search impression share, lost to budget, lost to rank.
2. Same columns by week for the last 8–12 weeks (bad days).
3. Campaign settings screenshots: networks, locations and location option, AI Max, automatically created assets, goals used.
4. Keywords report with match type and Quality Score columns (QS, expected CTR, ad relevance, landing page experience).
5. Search terms report for the window (CSV).
6. Ads and assets with status and policy details; Policy manager view if anything is limited (tool name not verified in Google docs).
7. Conversions: list of conversion actions with primary / secondary, source, counting, window, status; offline upload history.
8. Recommendations page: auto-apply settings screenshot.
9. Change history for the window (and 3 days before any break).
10. Account access list (roles only) and billing entity name.
11. Visual campaigns: placement report, audience list sizes, content suitability settings.
12. CRM: leads, qualified leads and deals by source / campaign / week for the same windows; counts only, never a raw export with names, emails or phones.
