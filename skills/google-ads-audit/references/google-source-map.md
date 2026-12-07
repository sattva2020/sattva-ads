# Source map for the google-* skills

Shared by every `google-*` skill of this plugin. Google facts were checked against official pages on 2026-12-06, additions on 2026-12-07 (the plugin's docs sheet `docs/research/google-docs-check.md`). Google changes its UI and policies often: re-open the URL before quoting a fact to a client.

## 1. Tag kinds

| Tag | Meaning | How to use |
|---|---|---|
| `[GOOGLE:HC-<id>]` | Google Ads Help Center article | platform mechanics, limits, defaults |
| `[GOOGLE:HC-ANN-<id>]` | Google Ads announcements feed | dates of announced changes |
| `[GOOGLE:POL-<id>]` | Google Ads policy article | what is allowed in ads, targeting and audiences |
| `[GOOGLE:GA4-<id>]` | Google Analytics Help article | GA4 linking, key events, audiences, retention |
| `[GOOGLE:GTM-<id>]` | Tag Manager Help article | GTM conversion tags |
| `[GOOGLE:DEV-<name>]` | Google for Developers page | Ads API blog, Google Ads MCP server |
| `[RULE]` | this plugin's own practitioner heuristic or operating rule | method, thresholds, order of work; not a Google statement |

Rules for every skill:
- Only tags from the table in §2 are valid. Never invent a tag or URL. A platform claim not covered by §2 is written with "(not verified in Google docs)".
- Precedence: Google docs decide how the platform works; `[RULE]` decides what we do with it. Where a `[RULE]` departs from a Google default or recommendation (for example auto-apply off, Optimization score and Ad Strength not used as targets, broad match held back), the file states Google's own definition next to the rule.
- Numeric thresholds tagged `[RULE]` are practitioner heuristics, not Google benchmarks. Amounts in USD unless the client profile says otherwise.
- Client-specific IDs, sites, markets, CRM fields, owner decisions (D<n>) and owner rules (R<n>) come only from the client profile `~/.claude/sattva-ads/profile.md`; owner decisions and rules override skill defaults.

## 2. Google tag → URL

| Tag | Title | URL |
|---|---|---|
| `[GOOGLE:HC-2567043]` | Choose the right campaign type | https://support.google.com/google-ads/answer/2567043 |
| `[GOOGLE:HC-6340491]` | About Video campaigns | https://support.google.com/google-ads/answer/6340491 |
| `[GOOGLE:HC-15110871]` | Video Action Campaigns are being upgraded to Demand Gen | https://support.google.com/google-ads/answer/15110871 |
| `[GOOGLE:HC-17051545]` | Google Display Ads campaigns have a new home in Demand Gen | https://support.google.com/google-ads/answer/17051545 |
| `[GOOGLE:HC-15910187]` | How AI Max for Search campaigns works | https://support.google.com/google-ads/answer/15910187 |
| `[GOOGLE:HC-15909989]` | Set up AI Max for Search campaigns | https://support.google.com/google-ads/answer/15909989 |
| `[GOOGLE:HC-10724817]` | About Performance Max campaigns | https://support.google.com/google-ads/answer/10724817 |
| `[GOOGLE:HC-14587068]` | Answering Your Top Questions About Performance Max | https://support.google.com/google-ads/answer/14587068 |
| `[GOOGLE:HC-15726455]` | Negative keywords in Performance Max campaigns | https://support.google.com/google-ads/answer/15726455 |
| `[GOOGLE:HC-16127398]` | More goals and image controls coming to Performance Max | https://support.google.com/google-ads/answer/16127398 |
| `[GOOGLE:HC-16451273]` | Unlock more visibility and control in Performance Max | https://support.google.com/google-ads/answer/16451273 |
| `[GOOGLE:HC-16279166]` | Evaluate Performance Max Results | https://support.google.com/google-ads/answer/16279166 |
| `[GOOGLE:HC-16327396]` | About the search terms report in Performance Max | https://support.google.com/google-ads/answer/16327396 |
| `[GOOGLE:HC-14005157]` | Troubleshooting the new customer acquisition goal | https://support.google.com/google-ads/answer/14005157 |
| `[GOOGLE:HC-17091269]` | Performance Max campaigns specs and format requirements | https://support.google.com/google-ads/answer/17091269 |
| `[GOOGLE:HC-7478529]` | About keyword matching options | https://support.google.com/google-ads/answer/7478529 |
| `[GOOGLE:HC-2453972]` | About negative keywords | https://support.google.com/google-ads/answer/2453972 |
| `[GOOGLE:HC-11396330]` | About account-level negative keywords | https://support.google.com/google-ads/answer/11396330 |
| `[GOOGLE:HC-2453983]` | About negative keyword lists | https://support.google.com/google-ads/answer/2453983 |
| `[GOOGLE:HC-6372658]` | About your Google Ads account limits | https://support.google.com/google-ads/answer/6372658 |
| `[GOOGLE:HC-7684791]` | About responsive search ads | https://support.google.com/google-ads/answer/7684791 |
| `[GOOGLE:HC-9921843]` | About Ad Strength for responsive search ads | https://support.google.com/google-ads/answer/9921843 |
| `[GOOGLE:HC-12073962]` | Use as many asset types as possible | https://support.google.com/google-ads/answer/12073962 |
| `[GOOGLE:HC-2375416]` | About sitelink assets | https://support.google.com/google-ads/answer/2375416 |
| `[GOOGLE:HC-6079510]` | About callout assets | https://support.google.com/google-ads/answer/6079510 |
| `[GOOGLE:HC-6280012]` | About structured snippet assets | https://support.google.com/google-ads/answer/6280012 |
| `[GOOGLE:HC-7065882]` | About Smart Bidding | https://support.google.com/google-ads/answer/7065882 |
| `[GOOGLE:HC-6167148]` | Pick the right bid strategy | https://support.google.com/google-ads/answer/6167148 |
| `[GOOGLE:HC-13020501]` | About Smart Bidding learning | https://support.google.com/google-ads/answer/13020501 |
| `[GOOGLE:HC-6268632]` | About target CPA bidding | https://support.google.com/google-ads/answer/6268632 |
| `[GOOGLE:HC-10369906]` | About seasonality adjustments | https://support.google.com/google-ads/answer/10369906 |
| `[GOOGLE:HC-10370710]` | About data exclusions | https://support.google.com/google-ads/answer/10370710 |
| `[GOOGLE:HC-6167118]` | About Quality Score for Search campaigns | https://support.google.com/google-ads/answer/6167118 |
| `[GOOGLE:HC-1722038]` | About advanced location options | https://support.google.com/google-ads/answer/1722038 |
| `[GOOGLE:HC-1722078]` | About language targeting | https://support.google.com/google-ads/answer/1722078 |
| `[GOOGLE:HC-11461796]` | About primary and secondary conversion actions | https://support.google.com/google-ads/answer/11461796 |
| `[GOOGLE:HC-4677036]` | About account-default conversion goals | https://support.google.com/google-ads/answer/4677036 |
| `[GOOGLE:HC-9143218]` | About campaign-specific conversion goals | https://support.google.com/google-ads/answer/9143218 |
| `[GOOGLE:HC-3438531]` | About conversion counting options | https://support.google.com/google-ads/answer/3438531 |
| `[GOOGLE:HC-3123169]` | About conversion windows | https://support.google.com/google-ads/answer/3123169 |
| `[GOOGLE:HC-6259715]` | About attribution models | https://support.google.com/google-ads/answer/6259715 |
| `[GOOGLE:HC-ANN-9048695]` | New features & announcements (Google Ads) | https://support.google.com/google-ads/announcements/9048695?hl=en-GB |
| `[GOOGLE:DEV-BLOG-ARCHIVE]` | Archive - Ads - Google for Developers | https://developers.google.com/ads/blog/posts/archive |
| `[GOOGLE:DEV-MCP]` | Google Ads MCP server: Developer integration guide | https://developers.google.com/google-ads/api/docs/developer-toolkit/mcp-server |
| `[GOOGLE:HC-16782203]` | Enhanced conversions for leads implementation checklist | https://support.google.com/google-ads/answer/16782203 |
| `[GOOGLE:HC-15081888]` | Guidelines for importing offline conversions | https://support.google.com/google-ads/answer/15081888 |
| `[GOOGLE:HC-10029210]` | Offline conversion imports FAQs | https://support.google.com/google-ads/answer/10029210 |
| `[GOOGLE:HC-7548399]` | Use the Google tag for Google Ads conversion tracking | https://support.google.com/google-ads/answer/7548399 |
| `[GOOGLE:GTM-6105160]` | Google Ads conversions - Tag Manager Help | https://support.google.com/tagmanager/answer/6105160 |
| `[GOOGLE:HC-13802165]` | Consent mode reference | https://support.google.com/google-ads/answer/13802165 |
| `[GOOGLE:HC-16142339]` | Verify your consent signals for EEA users | https://support.google.com/google-ads/answer/16142339 |
| `[GOOGLE:HC-14009343]` | Obtain user consent | https://support.google.com/google-ads/answer/14009343 |
| `[GOOGLE:HC-7519537]` | [GA4] Product linking: Link GA4 properties and Google Ads | https://support.google.com/google-ads/answer/7519537 |
| `[GOOGLE:GA4-9379420]` | Connect Google Ads to Google Analytics | https://support.google.com/analytics/answer/9379420 |
| `[GOOGLE:HC-2375435]` | Create conversions from Google Analytics events in Google Ads | https://support.google.com/google-ads/answer/2375435 |
| `[GOOGLE:GA4-13965727]` | Conversions vs. key events in Google Analytics | https://support.google.com/analytics/answer/13965727 |
| `[GOOGLE:GA4-12800258]` | [GA4] Share audiences with your linked advertising products | https://support.google.com/analytics/answer/12800258 |
| `[GOOGLE:GA4-7667196]` | Data retention - Analytics Help | https://support.google.com/analytics/answer/7667196 |
| `[GOOGLE:POL-6299717]` | Customer Match policy | https://support.google.com/adspolicy/answer/6299717 |
| `[GOOGLE:HC-7474166]` | Fix Customer Match issues with list upload, small list size, or low volume | https://support.google.com/google-ads/answer/7474166 |
| `[GOOGLE:HC-6379332]` | About Customer Match | https://support.google.com/google-ads/answer/6379332 |
| `[GOOGLE:HC-7476585]` | About your data segment compatibility | https://support.google.com/google-ads/answer/7476585 |
| `[GOOGLE:HC-2497941]` | About audience segments | https://support.google.com/google-ads/answer/2497941 |
| `[GOOGLE:HC-13541369]` | Use Lookalike segments to grow your audience | https://support.google.com/google-ads/answer/13541369 |
| `[GOOGLE:HC-16902001]` | Use Lookalike segments in Demand Gen as a Targeting Constraint | https://support.google.com/google-ads/answer/16902001 |
| `[GOOGLE:HC-7365594]` | About "Targeting" and "Observation" settings | https://support.google.com/google-ads/answer/7365594 |
| `[GOOGLE:HC-13695777]` | About Demand Gen campaigns | https://support.google.com/google-ads/answer/13695777 |
| `[GOOGLE:HC-14509385]` | Demand Gen Frequently Asked Questions (FAQ) | https://support.google.com/google-ads/answer/14509385 |
| `[GOOGLE:POL-176031]` | Healthcare and medicines | https://support.google.com/adspolicy/answer/176031 |
| `[GOOGLE:POL-15595718]` | Unapproved substances | https://support.google.com/adspolicy/answer/15595718 |
| `[GOOGLE:POL-16257516]` | Update to Healthcare and Medicines Policy (June 2025) | https://support.google.com/adspolicy/answer/16257516 |
| `[GOOGLE:POL-15936857]` | Unreliable claims | https://support.google.com/adspolicy/answer/15936857 |
| `[GOOGLE:POL-16701855]` | Health in personalized advertising | https://support.google.com/adspolicy/answer/16701855 |
| `[GOOGLE:POL-143465]` | Restricted targeting in Personalized advertising | https://support.google.com/adspolicy/answer/143465 |
| `[GOOGLE:HC-9061546]` | About optimization score | https://support.google.com/google-ads/answer/9061546 |
| `[GOOGLE:HC-10279006]` | About applying recommendations automatically | https://support.google.com/google-ads/answer/10279006 |
| `[GOOGLE:HC-10276359]` | Manage auto-apply recommendations | https://support.google.com/google-ads/answer/10276359 |
| `[GOOGLE:HC-9510373]` | Create a Search campaign | https://support.google.com/google-ads/answer/9510373 |
| `[GOOGLE:HC-7193800]` | About Display Expansion on Search campaigns | https://support.google.com/google-ads/answer/7193800 |
| `[GOOGLE:HC-13721847]` | About brand settings for Search and Performance Max | https://support.google.com/google-ads/answer/13721847 |
| `[GOOGLE:HC-14453047]` | Apply brand inclusions to Search campaigns | https://support.google.com/google-ads/answer/14453047 |
| `[GOOGLE:HC-14505308]` | Apply brand exclusions to Performance Max or Search campaigns | https://support.google.com/google-ads/answer/14505308 |
| `[GOOGLE:HC-9423234]` | About lead form assets | https://support.google.com/google-ads/answer/9423234 |
| `[GOOGLE:HC-16729613]` | How to set up a webhook integration for a lead form | https://support.google.com/google-ads/answer/16729613 |
| `[GOOGLE:HC-17051188]` | Best practices to integrate lead form ads with your CRM | https://support.google.com/google-ads/answer/17051188 |
| `[GOOGLE:DEV-CHANGE-EVENT]` | Change Event (Google Ads API) | https://developers.google.com/google-ads/api/docs/change-event |
| `[GOOGLE:DEV-FIELDS-CAMPAIGN]` | campaign (Google Ads API fields v22; current API version is newer, confirm in the current version) | https://developers.google.com/google-ads/api/fields/v22/campaign |
| `[GOOGLE:DEV-RECOMMENDATIONS]` | Recommendations (Google Ads API) | https://developers.google.com/google-ads/api/docs/recommendations |
| `[GOOGLE:DEV-ADS-OFFLINE]` | Manage offline conversions (Google Ads API) | https://developers.google.com/google-ads/api/docs/conversions/upload-offline |
| `[GOOGLE:DEV-ADS-UPLOAD-ERRORS]` | ConversionUploadError | https://developers.google.com/google-ads/api/reference/rpc/v22/ConversionUploadErrorEnum.ConversionUploadError |
| `[GOOGLE:DEV-BLOG-2026-06-BIDDING]` | Updates to Smart Bidding Strategy Naming and Organization in Google Ads | https://developers.google.com/ads/blog/posts/2026/06/updates-to-smart-bidding-strategy |
| `[GOOGLE:DEV-CONSENT]` | Set up consent mode on websites | https://developers.google.com/tag-platform/security/guides/consent |
| `[GOOGLE:DEV-DATA-MANAGER]` | Data Manager API | https://developers.google.com/data-manager/api |
| `[GOOGLE:GA4-10085872]` | Rename and generate new events | https://support.google.com/analytics/answer/10085872 |
| `[GOOGLE:GA4-10104470]` | Filter out internal traffic | https://support.google.com/analytics/answer/10104470 |
| `[GOOGLE:GA4-9267572]` | Create, edit, and archive audiences | https://support.google.com/analytics/answer/9267572 |
| `[GOOGLE:GTM-7549390]` | Conversion linker - Tag Manager Help | https://support.google.com/tagmanager/answer/7549390 |
| `[GOOGLE:HC-10000067]` | About consent mode | https://support.google.com/google-ads/answer/10000067 |
| `[GOOGLE:HC-10486938]` | About campaign total budgets | https://support.google.com/google-ads/answer/10486938 |
| `[GOOGLE:HC-10537509]` | About optimized targeting | https://support.google.com/google-ads/answer/10537509 |
| `[GOOGLE:HC-10538014]` | Use optimized targeting | https://support.google.com/google-ads/answer/10538014 |
| `[GOOGLE:HC-10683687]` | About custom experiments | https://support.google.com/google-ads/answer/10683687 |
| `[GOOGLE:HC-10989978]` | Use Tag Assistant to troubleshoot your unverified or inactive conversion actions | https://support.google.com/google-ads/answer/10989978 |
| `[GOOGLE:HC-11127882]` | Improving the search terms report while maintaining user privacy | https://support.google.com/google-ads/answer/11127882 |
| `[GOOGLE:HC-11259373]` | About text customization in Search campaigns | https://support.google.com/google-ads/answer/11259373 |
| `[GOOGLE:HC-11459091]` | About qualified leads and converted leads | https://support.google.com/google-ads/answer/11459091 |
| `[GOOGLE:HC-12764663]` | About content suitability | https://support.google.com/google-ads/answer/12764663 |
| `[GOOGLE:HC-12997711]` | About Performance Max experiments | https://support.google.com/google-ads/answer/12997711 |
| `[GOOGLE:HC-13695389]` | Create a Demand Gen campaign | https://support.google.com/google-ads/answer/13695389 |
| `[GOOGLE:HC-13775965]` | Performance Max best practices for lead generation | https://support.google.com/google-ads/answer/13775965 |
| `[GOOGLE:HC-13812240]` | About offline data diagnostics | https://support.google.com/google-ads/answer/13812240 |
| `[GOOGLE:HC-13826584]` | Experiments frequently asked questions (FAQs) | https://support.google.com/google-ads/answer/13826584 |
| `[GOOGLE:HC-13827420]` | Set up Uplift experiments for Performance Max | https://support.google.com/google-ads/answer/13827420 |
| `[GOOGLE:HC-14009635]` | Set up consent mode | https://support.google.com/google-ads/answer/14009635 |
| `[GOOGLE:HC-14310715]` | FAQs About the EU user consent policy for Customer Match upload partners | https://support.google.com/google-ads/answer/14310715 |
| `[GOOGLE:HC-14337539]` | About Final URL expansion in Performance Max | https://support.google.com/google-ads/answer/14337539 |
| `[GOOGLE:HC-14546648]` | How to provide consent for Customer Match | https://support.google.com/google-ads/answer/14546648 |
| `[GOOGLE:HC-14767319]` | Use search themes with your Performance Max campaign | https://support.google.com/google-ads/answer/14767319 |
| `[GOOGLE:HC-148778]` | About the Ad preview and diagnosis tool | https://support.google.com/google-ads/answer/148778 |
| `[GOOGLE:HC-14881035]` | About auto-pause for low activity keywords | https://support.google.com/google-ads/answer/14881035 |
| `[GOOGLE:HC-15249267]` | About the enhanced conversions for leads diagnostics report | https://support.google.com/google-ads/answer/15249267 |
| `[GOOGLE:HC-15713840]` | About enhanced conversions for leads | https://support.google.com/google-ads/answer/15713840 |
| `[GOOGLE:HC-15973205]` | Channel controls in Demand Gen campaigns | https://support.google.com/google-ads/answer/15973205 |
| `[GOOGLE:HC-16041697]` | YouTube Shorts ads: Asset specs and best practices | https://support.google.com/google-ads/answer/16041697 |
| `[GOOGLE:HC-16176749]` | About asset group URL options in Performance Max | https://support.google.com/google-ads/answer/16176749 |
| `[GOOGLE:HC-16214371]` | Enhance your conversion measurement and ad performance with Google tag gateway for advertisers | https://support.google.com/google-ads/answer/16214371 |
| `[GOOGLE:HC-16286960]` | Search Partner Network (SPN) Announcements | https://support.google.com/google-ads/answer/16286960 |
| `[GOOGLE:HC-16450159]` | About AI Max experiments | https://support.google.com/google-ads/answer/16450159 |
| `[GOOGLE:HC-16489313]` | Use text guidelines with Performance Max and Search campaigns (beta) | https://support.google.com/google-ads/answer/16489313 |
| `[GOOGLE:HC-16738708]` | Turn text customization on or off in Search campaigns | https://support.google.com/google-ads/answer/16738708 |
| `[GOOGLE:HC-16884284]` | Updates to your enhanced conversions settings | https://support.google.com/google-ads/answer/16884284 |
| `[GOOGLE:HC-1704424]` | Manage your spend in Google Ads | https://support.google.com/google-ads/answer/1704424 |
| `[GOOGLE:HC-1704443]` | About overdelivery and your average daily budget | https://support.google.com/google-ads/answer/1704443 |
| `[GOOGLE:HC-17061251]` | Changes to target based bid strategies | https://support.google.com/google-ads/answer/17061251 |
| `[GOOGLE:HC-17091672]` | Demand Gen campaigns specs and format requirements | https://support.google.com/google-ads/answer/17091672 |
| `[GOOGLE:HC-17125145]` | Frequently asked questions about changes to Target-based bid strategies | https://support.google.com/google-ads/answer/17125145 |
| `[GOOGLE:HC-17140115]` | Use AI content label settings and disclosures | https://support.google.com/google-ads/answer/17140115 |
| `[GOOGLE:HC-17141078]` | About video assets specifications and ad format guidelines for Demand Gen campaigns | https://support.google.com/google-ads/answer/17141078 |
| `[GOOGLE:HC-1722047]` | About the Google Search Network | https://support.google.com/google-ads/answer/1722047 |
| `[GOOGLE:HC-18385152]` | About channel prioritization and budget allocation | https://support.google.com/google-ads/answer/18385152 |
| `[GOOGLE:HC-18826097]` | About ads in AI-powered experiences in Google Search | https://support.google.com/google-ads/answer/18826097 |
| `[GOOGLE:HC-19888]` | About change history | https://support.google.com/google-ads/answer/19888 |
| `[GOOGLE:HC-2375423]` | About overdelivery and your average daily budget | https://support.google.com/google-ads/answer/2375423 |
| `[GOOGLE:HC-2375454]` | Choose your bid and budget | https://support.google.com/google-ads/answer/2375454 |
| `[GOOGLE:HC-2375464]` | About video ad formats | https://support.google.com/google-ads/answer/2375464 |
| `[GOOGLE:HC-2453978]` | About keyword status | https://support.google.com/google-ads/answer/2453978 |
| `[GOOGLE:HC-2454012]` | Exclude specific webpages and videos | https://support.google.com/google-ads/answer/2454012 |
| `[GOOGLE:HC-2472708]` | About the search terms report | https://support.google.com/google-ads/answer/2472708 |
| `[GOOGLE:HC-2472738]` | How your data segments work | https://support.google.com/google-ads/answer/2472738 |
| `[GOOGLE:HC-2545661]` | Expand your reach to YouTube users | https://support.google.com/google-ads/answer/2545661 |
| `[GOOGLE:HC-2616014]` | Low search volume: Definition | https://support.google.com/google-ads/answer/2616014 |
| `[GOOGLE:HC-2701222]` | About your data segments for Search ads | https://support.google.com/google-ads/answer/2701222 |
| `[GOOGLE:HC-2732132]` | About bid adjustments | https://support.google.com/google-ads/answer/2732132 |
| `[GOOGLE:HC-3022575]` | About Keyword Planner forecasts | https://support.google.com/google-ads/answer/3022575 |
| `[GOOGLE:HC-3030657]` | About cross-account conversion tracking | https://support.google.com/google-ads/answer/3030657 |
| `[GOOGLE:HC-3095550]` | About auto-tagging | https://support.google.com/google-ads/answer/3095550 |
| `[GOOGLE:HC-6034106]` | Use frequency capping | https://support.google.com/google-ads/answer/6034106 |
| `[GOOGLE:HC-6055025]` | Skippable in-stream ads | https://support.google.com/google-ads/answer/6055025 |
| `[GOOGLE:HC-6058574]` | About dynamic sitelink assets | https://support.google.com/google-ads/answer/6058574 |
| `[GOOGLE:HC-6076199]` | About tracking in Google Ads | https://support.google.com/google-ads/answer/6076199 |
| `[GOOGLE:HC-6095882]` | Measure calls from ads | https://support.google.com/google-ads/answer/6095882 |
| `[GOOGLE:HC-6098371]` | About dynamic structured snippet assets | https://support.google.com/google-ads/answer/6098371 |
| `[GOOGLE:HC-6100664]` | About phone call conversion tracking | https://support.google.com/google-ads/answer/6100664 |
| `[GOOGLE:HC-6305348]` | Set up tracking with ValueTrack parameters | https://support.google.com/google-ads/answer/6305348 |
| `[GOOGLE:HC-7102995]` | Add negative keywords to campaigns | https://support.google.com/google-ads/answer/7102995 |
| `[GOOGLE:HC-7175034]` | About account level automated assets | https://support.google.com/google-ads/answer/7175034 |
| `[GOOGLE:HC-7331110]` | Exclude placements at the account level | https://support.google.com/google-ads/answer/7331110 |
| `[GOOGLE:HC-7337243]` | Use Keyword Planner | https://support.google.com/google-ads/answer/7337243 |
| `[GOOGLE:HC-7381968]` | About Maximize conversions bidding | https://support.google.com/google-ads/answer/7381968 |
| `[GOOGLE:HC-7686447]` | About conversion adjustments | https://support.google.com/google-ads/answer/7686447 |
| `[GOOGLE:HC-9054021]` | Add a Final URL suffix | https://support.google.com/google-ads/answer/9054021 |
| `[GOOGLE:HC-9121108]` | About Target impression share bidding | https://support.google.com/google-ads/answer/9121108 |
| `[GOOGLE:HC-9566341]` | About image assets for Search campaigns | https://support.google.com/google-ads/answer/9566341 |
| `[GOOGLE:HC-9841640]` | Google Ads account suspensions overview | https://support.google.com/google-ads/answer/9841640 |
| `[GOOGLE:HC-9978556]` | About access levels in your Google Ads account | https://support.google.com/google-ads/answer/9978556 |
| `[GOOGLE:POL-10249050]` | YouTube and Discover Feed ad requirements | https://support.google.com/adspolicy/answer/10249050 |
| `[GOOGLE:POL-10347108]` | Image assets format requirements | https://support.google.com/adspolicy/answer/10347108 |
| `[GOOGLE:POL-1054210]` | Sitelink asset requirements | https://support.google.com/adspolicy/answer/1054210 |
| `[GOOGLE:POL-15938075]` | Circumventing systems | https://support.google.com/adspolicy/answer/15938075 |
| `[GOOGLE:POL-17257106]` | Updates to AI labeling requirements (July 2026) | https://support.google.com/adspolicy/answer/17257106 |
| `[GOOGLE:POL-6020955]` | Misrepresentation | https://support.google.com/adspolicy/answer/6020955 |
| `[GOOGLE:POL-6021546]` | Editorial | https://support.google.com/adspolicy/answer/6021546 |
| `[GOOGLE:POL-6118]` | Trademarks | https://support.google.com/adspolicy/answer/6118 |
| `[GOOGLE:POL-6368661]` | Destination requirements | https://support.google.com/adspolicy/answer/6368661 |
| `[GOOGLE:POL-9338593]` | Fix a disapproved ad or appeal a policy decision | https://support.google.com/adspolicy/answer/9338593 |
| `[GOOGLE:HC-9162992]` | Use placement exclusion lists across your accounts | https://support.google.com/google-ads/answer/9162992 |
| `[GOOGLE:HC-15479791]` | How to upgrade offline imports | https://support.google.com/google-ads/answer/15479791 |
| `[GOOGLE:HC-7474263]` | About the customer matching process | https://support.google.com/google-ads/answer/7474263 |
| `[GOOGLE:HC-9066030]` | How to use combined segments | https://support.google.com/google-ads/answer/9066030 |
| `[GOOGLE:HC-9066029]` | About combined segments | https://support.google.com/google-ads/answer/9066029 |
| `[GOOGLE:HC-2471185]` | About Dynamic Search Ads | https://support.google.com/google-ads/answer/2471185 |
| `[GOOGLE:DEV-BLOG-2026-06-DSA]` | DSA Automigration Delayed to February 2027 and Campaign Creation Restored | https://developers.google.com/ads/blog/posts/2026/06/dynamic-search-ads-dsa-automigration |
| `[GOOGLE:HC-6318747]` | Monitor your experiments | https://support.google.com/google-ads/answer/6318747 |
| `[GOOGLE:HC-6261395]` | Set up a custom experiment | https://support.google.com/google-ads/answer/6261395 |
| `[GOOGLE:HC-10518330]` | About conversion value rules | https://support.google.com/google-ads/answer/10518330 |
| `[GOOGLE:HC-14005876]` | How customer lifecycle goals detect customer segments | https://support.google.com/google-ads/answer/14005876 |
| `[GOOGLE:HC-12080169]` | About customer lifecycle goals | https://support.google.com/google-ads/answer/12080169 |
| `[GOOGLE:HC-1722023]` | About attribution reports | https://support.google.com/google-ads/answer/1722023 |
| `[GOOGLE:HC-16049135]` | Performance Max account-level automated assets | https://support.google.com/google-ads/answer/16049135 |
| `[GOOGLE:HC-12497613]` | About business information | https://support.google.com/google-ads/answer/12497613 |
| `[GOOGLE:HC-16399666]` | About view-through conversion optimized bidding for Demand Gen campaigns | https://support.google.com/google-ads/answer/16399666 |
| `[GOOGLE:GTM-12131703]` | Configure your Google tag settings | https://support.google.com/tagmanager/answer/12131703 |
| `[GOOGLE:GA4-12195621]` | [GA4] Engagement rate and bounce rate | https://support.google.com/analytics/answer/12195621 |

## 3. Which skill covers which topic

| Topic | Skill | Main tags |
|---|---|---|
| Account and campaign audit, score, account hygiene (auto-apply, recommendations, Optimization score, Ad Strength as non-goals, content suitability, networks, location option, auto-created assets) | `google-ads-audit` | HC-9061546, HC-10279006, HC-10276359, HC-9921843, HC-6167118, HC-9510373, HC-7193800, HC-1722038 |
| Bad-day diagnosis, troubleshooting Search and visual campaigns, attribution reports, post-launch control days and change rules, pre-launch checklist | `google-ads-audit` | HC-13020501, HC-10370710, HC-3123169, HC-7476585, POL-143465, HC-1722023, HC-9162992 |
| Live data via the official Google Ads MCP server (read-only) | `google-ads-audit` | DEV-MCP |
| Gated launch pipeline, campaign type choice (incl. DSA migration), brand campaign, geo, budgets, bid strategies and the Smart Bidding ladder, experiments, scaling and plateau, ROI math and media plan, launch plan, cold audiences | `google-campaign-builder` | HC-2567043, HC-17051545, HC-7065882, HC-6167148, HC-6268632, HC-13020501, HC-1722038, HC-1722078, HC-13695777, HC-6318747, HC-6261395, HC-2471185, HC-9066029, HC-16399666 |
| Keyword research, core high-intent keywords, match types, negatives, search-terms review, brand vs non-brand, AI Overviews | `google-keywords` | HC-7478529, HC-2453972, HC-11396330, HC-2453983, HC-6372658, HC-6167118, HC-13721847 |
| Performance Max and AI Max for B2B leads: prerequisites, asset groups, signals, negatives, brand exclusions, reports | `google-pmax` | HC-10724817, HC-14587068, HC-15726455, HC-16127398, HC-16451273, HC-16279166, HC-16327396, HC-14005157, HC-17091269, HC-15910187, HC-15909989, HC-14505308 |
| Primary conversion, Google tag and GTM, enhanced conversions, offline import, consent mode, calls, GA4 link, key events, UTM, tracking gate | `google-tracking-ga4` | HC-11461796, HC-4677036, HC-9143218, HC-3438531, HC-3123169, HC-6259715, HC-16782203, HC-15081888, HC-10029210, HC-7548399, GTM-6105160, HC-13802165, HC-7519537, HC-2375435, GA4-13965727, GA4-7667196, HC-10518330, HC-15479791, GA4-12195621 |
| Audience strategy, RLSA, visual and YouTube remarketing, Demand Gen audiences, Customer Match, Health sensitive-category limits | `google-remarketing` | HC-7365594, HC-6379332, POL-6299717, HC-7476585, HC-13541369, HC-16902001, GA4-12800258, POL-16701855, POL-143465, HC-14509385 |
| RSA and assets, display / Demand Gen creatives, video scripts, policy check (healthcare, unreliable claims), multi-language copy | `google-ads-copy` | HC-7684791, HC-9921843, HC-12073962, HC-2375416, HC-6079510, HC-6280012, HC-6340491, POL-176031, POL-15595718, POL-16257516, POL-15936857 |
| Lead form assets and webhooks | `google-tracking-ga4` (data path) · `google-campaign-builder` (whether to use them) | HC-9423234, HC-16729613, HC-17051188 |
| Entry, routing and the step-by-step launch | `google-start` | — |
