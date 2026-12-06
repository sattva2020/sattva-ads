# Tracking gate, diagnosis, brief template

Google facts checked 2026-12-06 (`[GOOGLE:…]`, tag → URL in `../../google-ads-audit/references/google-source-map.md`). `[RULE]` = practitioner heuristic; numeric thresholds are practitioner heuristics, not Google benchmarks. Every status needs evidence (what was seen, where, date) and a note "from outside" or "with access".

## 1. Gate checks (per site + account)

**Blockers (B)** — any ❌ → 🔴, no spend [RULE].

| # | Check | Pass when | Ref |
|---|---|---|---|
| B1 | Primary conversion chosen and recorded | one primary action named in the profile `## Google` / owner decisions; others secondary | [google-conversion-choice.md](google-conversion-choice.md) §2–4 [GOOGLE:HC-11461796] |
| B2 | Google tag on every landing page | one GTM container, Google tag fires on all pages of every language version; old duplicate tags removed | [google-tag-setup.md](google-tag-setup.md) §1, §4 [GOOGLE:HC-7548399] |
| B3 | Web-lead tag fires once per real test submission | tested in each language version; no fire on reload; conversion action status not inactive/misconfigured (status may need up to 48 h) | tag-setup §2–3 [GOOGLE:GTM-6105160] |
| B4 | Counting and roles | lead actions count One (except GBRAID/WBRAID imports = Every); only the intended primary in the goal used by the campaign; "Calls from ads" is not silently primary (call reporting adds it to Conversions) | choice §4–5 [GOOGLE:HC-3438531] [GOOGLE:HC-6095882] |
| B5 | Click IDs reach the CRM | auto-tagging on; a test lead from a URL with a test `gclid` shows it in the CRM record; redirects keep the parameter | [google-offline-import.md](google-offline-import.md) §2 [GOOGLE:HC-2375435] |
| B6 | Offline import path defined | import action exists; route (new build = Data Manager, not Google Ads API), cadence and owner of the job named; export spec (incl. consent column) accepted by the CRM owner; first real upload scheduled within 7 days of launch | offline-import §3–5 [GOOGLE:HC-15081888] [GOOGLE:DEV-ADS-OFFLINE] |
| B7 | Consent (only if EEA/UK/CH traffic) | consent tool live, default denied for the banner regions, `ad_user_data` / `ad_personalization` sent, mode (basic / advanced) recorded; check passes in a private window | tag-setup §6 [GOOGLE:HC-13802165] [GOOGLE:HC-10000067] |

**Warnings (W)** — ⚠️ → 🟡, launch allowed with the owner's yes and a fix date [RULE].

| # | Check | Pass when | Ref |
|---|---|---|---|
| W1 | Enhanced conversions | setting on; email/phone readable on the form; for leads: terms accepted, all conversions of the event uploaded | tag-setup §5 [GOOGLE:HC-16782203] |
| W2 | GA4 | linked to the right Ads account; one lead key event (no auto-marked `session_start` / `view_item`); retention 14 months; form-interaction auto-tracking off | [google-ga4.md](google-ga4.md) §1–3 [GOOGLE:HC-7519537] [GOOGLE:GA4-7667196] |
| W3 | Base audiences collecting | GA4 / Ads lists exist | ga4 §5 [GOOGLE:GA4-12800258] |
| W4 | Calls | call tracking live, or a documented decision that calls are not material | tag-setup §7 |
| W5 | Qualification SLA | sales qualifies within 24 h; disqualify reasons recorded | offline-import §3 |
| W6 | Data handling | no raw CRM export in campaign folders | offline-import §6 |
| W7 | Health category | if the ads fall under "Health" personalised-advertising rules, no plan relies on remarketing/Customer Match | ga4 §5 [GOOGLE:POL-16701855] |

Verdict: 🟢 all B ✅ and all W ✅ · 🟡 all B ✅, some W ⚠️ · 🔴 any B ❌ or ⏸️ not assessable. Not assessable is never counted as pass [RULE].

## 2. How to collect evidence without account access

- From outside: page source and a tag-inspection extension on the homepage **and** the form page of each language (GTM container ID, Google tag ID, consent banner behaviour before/after accepting) — label "from outside — verify" [RULE].
- With access: screenshots or read-only exports of Goals → conversion actions (role, source, counting, window, status), enhanced-conversions diagnostics, upload history, GA4 link and key events [RULE]; optional read-only GAQL via the official MCP server [GOOGLE:DEV-MCP].
- Never submit fake leads on a live site without telling sales; mark test leads so they are never uploaded [RULE].

## 3. Diagnosis: "conversions look wrong"

First: date range, which column (Conversions vs All conversions), which actions are primary, and the change history around the date the numbers moved [RULE].

| Symptom | Likely causes | Check / fix |
|---|---|---|
| Zero conversions, CRM has leads | GTM version not published; trigger broke after a site/plugin update; language version missing; action secondary or not in the campaign's goal; calls not tracked | Tag Assistant on a test submit; goal setup [GOOGLE:HC-11461796]; tag-setup §2–3, §7 |
| Ads conversions ≫ CRM leads | counting Every; tag fires on reload; old duplicate tags; GA4 import **and** Ads tag both primary; automatic form tracking counting empty submits | B3–B4; ga4 §2, §4; tag-setup §4 |
| Ads conversions ≪ CRM leads from paid clicks | consent denied share; blockers; `gclid` lost in redirects or not stored; enhanced conversions off; conversion delay not yet reported | B5, W1; [GOOGLE:HC-13802165] [GOOGLE:HC-2375435] |
| Offline upload rejected / unmatched | click older than 90 days (63 for enhanced-conversions-for-leads actions); conversion earlier than the click; missing timezone or wrong time; action name mismatch; GBRAID/WBRAID on an action counting One; auto-tagging off; row duplicated; Gmail address not normalised; consent unset; action in a child account while uploading at manager level | offline-import §1, §4–5; compare "All conv. (by conv. time)" [GOOGLE:HC-15081888] [GOOGLE:HC-10029210] [GOOGLE:DEV-ADS-UPLOAD-ERRORS] |
| Status "misconfigured" / "inactive" on an action | Google usually names the cause — fix it, do not ignore it | the action's diagnostics [GOOGLE:HC-7548399] |
| Qualified leads rise, deals don't | qualification too loose; one campaign/market drives junk that sales still marks qualified | qualified → won per campaign; tighten definition with sales (choice §3) |
| Performance swing right after a goal change | learning after a significant goal or action change (≤ 7 days status; judge after 1–2 conversion cycles) | [GOOGLE:HC-13020501] — wait, don't stack changes |
| Tracking outage for some days | broken tag or upload gap | data exclusions are for tracking problems: exclude ≥ 90% of affected clicks, accounting for conversion delay; avoid frequent or long use [GOOGLE:HC-10370710] — owner's yes required |
| GA4 ≠ Google Ads ≠ CRM | different attribution, counting, time zones, consent effects | normal within reason; CRM is the truth, Ads trains bids, GA4 explains behaviour [RULE] |

## 4. Setup brief and acceptance checklist (template)

Write it in the owner's language; IDs as placeholders filled from the profile. Include only tasks that apply [RULE].

1. **About the business** (3–5 lines: what is sold, to whom, markets, why qualified leads matter).
2. **Conversion table:** `Action | Role | Category | Counting | Window | Value | Trigger / source`.
3. **Tasks** (each: what to do, constraints): GTM + Google tag (Conversion Linker only if the Google tag is not on every page) · web-lead tag and triggers per language · enhanced conversions · click-ID capture and hidden fields · CRM fields (handed to the CRM owner) · import route and job · consent mode (if EEA/UK/CH) · call tracking (if decided) · GA4 link, settings, key event, audiences · old-tag clean-up.
4. **Acceptance** — checkable by a non-technical owner:
   - admin access to the GTM container handed over and its ID written down;
   - every action from the table visible in Google Ads with the agreed role, counting and window, status active;
   - enhanced conversions setting on;
   - a test lead from a URL with a test `gclid` shows that value in the CRM, in every language version;
   - first offline upload accepted, with matched/rejected counts reported;
   - (EEA/UK/CH) banner appears in a private window with Accept / Reject / Settings;
   - (calls) the site shows a tracking number when visited from an ad;
   - list of every ID created (container, tags, conversion actions) delivered in one document.
