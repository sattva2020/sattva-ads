# GA4 for a lead-gen advertiser

Google facts checked 2026-12-06 (`[GOOGLE:…]`, tag → URL in `../../google-ads-audit/references/google-source-map.md`). `[RULE]` = practitioner heuristic; numeric thresholds are practitioner heuristics, not Google benchmarks. Menu names change often — describe the setting, then find it in the current UI. Property and stream IDs come from the client profile `## Google` / `## Sites`.

**Role of GA4 here:** behaviour, traffic quality, landing pages and audiences. Bidding signals come from Google Ads conversions (tag + CRM import); deals come from the CRM [RULE].

## 1. Link GA4 and Google Ads

- Linking needs administrative access in Google Ads and Edit permission (Editor role) on the GA4 property; linking can enable auto-tagging (GCLID); linking a manager account enables it on directly linked accounts [GOOGLE:HC-7519537] [GOOGLE:GA4-9379420].
- With personalised advertising on, the link can mark events such as `session_start` and `view_item` as key events by itself; open the key-event list after linking and un-mark what §3 forbids [GOOGLE:GA4-9379420] [RULE].
- Check the link status from the Google Ads side and that the right Ads account is linked (not an old test account) [RULE].
- One site ↔ one Google Ads account is the simplest model; one property may link to several accounts if the business really runs several [RULE].
- Grant people the lowest role that does the job; agencies reviewing an account get read access only [RULE].

## 2. Property settings (once per property)

- Data retention: standard properties offer 2 or 14 months (26/38/50 months only in GA4 360); set **14 months** so year-on-year comparisons work in explorations and funnel reports (standard aggregated reports are not affected) [GOOGLE:GA4-7667196].
- Reporting time zone = the main market's time zone, currency = the account currency [RULE].
- Turn off automatic **form interaction** tracking in enhanced measurement if it fires on empty or failed submissions — track the lead from GTM instead ([google-tag-setup.md](google-tag-setup.md) §2) [RULE].
- Define internal traffic (office IPs) and make sure the internal-traffic data filter is active: the rule only sets `traffic_type`; the filter runs as Testing / Active / Inactive, and Active cannot be undone, so test first [GOOGLE:GA4-10104470] [RULE].
- Several domains for one site (language domains, booking tools): list them in the tag's domain configuration; add external tools that sit between the ad and the lead (schedulers, payment pages) to unwanted referrals so they don't become the "source" [RULE].
- Engaged sessions: a session counts as engaged when it lasts longer than 10 seconds, has a key event or 2+ page views; the 10-second timer can be changed in the Google tag settings of the web stream ("Adjust timer for engaged sessions") [GOOGLE:GA4-12195621] [GOOGLE:GTM-12131703]. For a lead-gen site with long pages consider raising it (e.g. to 30 s) so "engaged" means someone read the page; change it once, note the date (engagement rate before and after is not comparable), and remember that GA4 audiences built on engagement change with it [RULE].
- One property per site; language folders of one site stay in one property; separate properties only for separate domains or separate businesses [RULE].

## 3. Key events

- GA4 "conversions" are now **key events**; "conversion" means the Google Ads context only. Renaming a key event removes its key-event status [GOOGLE:GA4-10085872].
- Mark exactly one lead event as a key event (e.g. `generate_lead` or the site's `web_lead`), fired from GTM on a successful submit; event names in Latin, lower case, underscores [RULE].
- Never mark `page_view`, `scroll`, `click`, `form_start`, `file_download`, `session_start` as key events [RULE].
- Verify: GTM preview shows the tag fired → GA4 DebugView shows the event received [RULE].

## 4. Importing GA4 key events into Google Ads

- Requirements: event marked as key event, link active, auto-tagging on, Marketer role in GA4 and admin in Ads; data can take up to 24 hours; actions created from the GA interface are **secondary by default**; GCLID must not be dropped by redirects [GOOGLE:HC-2375435].
- For a long-cycle B2B account keep imported GA4 actions **secondary** — the primary is the CRM-qualified lead [RULE] ([google-conversion-choice.md](google-conversion-choice.md) §3).
- Do not count the same lead twice as primary (Ads tag **and** GA4 import) [RULE].
- Under denied `ad_user_data`, bidding on GA4 conversions is limited [GOOGLE:HC-13802165].

## 5. Audiences

- GA4 audiences reach Google Ads through the link when personalised advertising is on; usable as remarketing lists or in combined segments [GOOGLE:GA4-12800258].
- Start collecting early, before remarketing is planned (a new audience collects from the day it exists; the Google Ads list linked to it is prepopulated with up to 30 days of data when available, and new users join within 24–48 h) [GOOGLE:GA4-9267572] [RULE]. Base set:
  - all visitors (longest membership the UI allows — 540 days at most; a standard property holds up to 100 audiences) [GOOGLE:GA4-9267572];
  - leads (key event);
  - visitors without a lead (all visitors excluding the lead event);
  - visitors of high-intent pages (pricing request, product detail, quote page) without a lead;
  - visitors in a window equal to the typical decision cycle;
  - the same split by market (country) where markets are run separately — countries combined with OR, never AND [RULE].
- Complex include/exclude sequences are built in GA4, simple lists can live in Google Ads [RULE].
- **Health limit:** ads about products or procedures to treat or manage chronic health conditions may not use advertiser-curated audiences (remarketing, Customer Match, lookalikes, custom segments with sensitive assets) [GOOGLE:POL-16701855] [GOOGLE:POL-143465]. Building lists is fine; whether they may be used is decided in `google-remarketing`.

## 6. UTM and traffic sources

- Google Ads traffic is identified by auto-tagging; do not add manual UTM that conflicts with it [RULE].
- Everything else gets UTM: email, LinkedIn and other social, distributors' and partners' links, sales reps' links, QR codes on print and trade-show material [RULE].
- Convention: `utm_source` = the specific source (newsletter name, partner), `utm_medium` = channel type in GA4's usual values (`email`, `social`, `referral`, `cpc`, `qr`), `utm_campaign` = campaign or send; lower case, no spaces [RULE].
- QR codes: use a generator that encodes the URL directly (no third-party redirect) and test the printed code with a phone [RULE].
- Health check: the share of `(direct) / (none)` in session source/medium; a large or growing share means untagged links [RULE].

## 7. Reports worth reading (lead-gen)

- **Traffic acquisition** with session source / medium: leads and engagement per source [RULE].
- **Landing page** + session key-event rate, with **hostname** as second dimension when language versions or products sit on different hosts [RULE].
- Language and country reports: where traffic comes without leads → check that language version, form and offer [RULE].
- Device and browser: a lead-rate drop on one device/browser → test the form there [RULE].
- Decisions on bids, keywords and budgets use Google Ads data; GA4 answers "what did these visitors do" [RULE].
