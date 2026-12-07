# Performance Max build: settings, asset groups, signals, negatives, lead quality

Google facts checked 2026-12-06 (`[GOOGLE:…]`, tag → URL in `../../google-ads-audit/references/google-source-map.md`). `[RULE]` = this plugin's practitioner heuristic. Numeric thresholds are practitioner heuristics, not Google benchmarks; amounts in USD. Only for a gate 🟢 (`google-pmax-gate.md` §2).

## 1. Campaign settings

| Setting | Value | Google / reason | Source |
|---|---|---|---|
| Goal | campaign-specific goal = the qualified-lead import action only | account defaults apply unless campaign-specific goals are set [GOOGLE:HC-4677036] [GOOGLE:HC-9143218]; secondary actions do not bid [GOOGLE:HC-11461796] | [RULE] |
| Bid strategy | Maximize conversions → Target CPA | gate §4 | [GOOGLE:HC-7065882] [RULE] |
| New customer acquisition | off in the first test | gate §4 | [GOOGLE:HC-14005157] [RULE] |
| Locations | the one market of this launch; "Presence" | default is "Presence or interest"; Presence suits when you want people physically there [GOOGLE:HC-1722038] | [RULE] |
| Language | ad and landing page in the market language | from September 2026 the language setting is removed for the Search part of PMax; ads match on the ad language [GOOGLE:HC-1722078] | [RULE] |
| Final URL expansion | off: untick at creation (Campaign settings → Asset optimization); only the final URLs of the asset groups and the page feed | on by default in PMax; with it off, traffic goes only to asset-group URLs and the page feed; URL exclusions (list or rules) exist; review or delete found pages in the "Expanded Final URL assets" tab [GOOGLE:HC-14337539]. For Search / AI Max, pinned RSA assets are not honoured when it applies [GOOGLE:HC-15910187] | [RULE] |
| Brand exclusions | own brand list attached | §6 | [GOOGLE:HC-14505308] |
| Channel priority | Google Display Network and search partners: Low, budget share 0–10 % (when the setting appears in the account) | §6 | [GOOGLE:HC-18385152] [RULE] |
| Placement exclusions | account-level list applied; content-keyword exclusions set | §6 | [GOOGLE:HC-14587068] [RULE] |
| Devices, age | cut devices and younger age bands the buyer does not use (gender is beta; check in the account) | available in PMax since 2025-08-07 [GOOGLE:HC-16451273] | [RULE] |
| Campaign negatives | shared PMax list attached | §6 | [GOOGLE:HC-15726455] |
| Lead form asset | off | §7 | [GOOGLE:HC-9423234] [RULE] |
| Automatic assets | off, each by name: Text customization, Final URL expansion, Landing page images, Image enhancements, auto-generated videos (for lead gen: upload your own or ask the account manager to opt out), Brand guidelines set deliberately | protects claims and brand wording [GOOGLE:HC-10724817] [GOOGLE:HC-16127398] [GOOGLE:HC-13775965]; check each toggle in the account | [RULE] |
| Auto-apply recommendations | off | optional feature [GOOGLE:HC-10279006] | [RULE] |
| Status | paused until the owner approves activation | | [RULE] |

## 2. Asset groups

- One asset group = one product × one market × one language, with its own final URL (a landing page in that language that sells the next step: quote, demo, consultation) [RULE]. Google defines the asset group as assets around one theme or audience [GOOGLE:HC-10724817].
- Start with 1 asset group per campaign; a second only for a clearly different buyer (e.g. clinics vs hotels) with a different landing page [RULE]. More groups split the little conversion volume a B2B account has.
- Name: `PMAX_<product>_<market>_<lang>` / `AG_<buyer>`; no health or condition words in names or URLs [RULE].
- Landing page for cold inventory: a page built for a first touch (clear offer, proof, short qualifying form), not the deep technical page used for Search [RULE]. Cold Display/YouTube viewers did not search; they need a reason to leave details.

## 3. Assets

Minimums to publish without a Merchant Center feed [GOOGLE:HC-17091269]:

| Asset | Google spec | Our target [RULE] |
|---|---|---|
| Headlines | min 3, max 15, 30 chars | 10–15, at least 3 that name the buyer type (clinic, spa, gym, hotel) |
| Long headlines | min 1, max 5, 90 chars | 5 |
| Descriptions | min 2, max 5, 90 chars | 5; one states "for businesses" / price on request |
| Images | landscape 1.91:1 and square 1:1 (min 600×314, 300×300); up to 20 | ≥ 4 landscape + ≥ 4 square, real product in a business setting |
| Logos | square (min 128×128); up to 5 | square + landscape |
| Video | optional; up to 15 per asset group; orientations horizontal 16:9, square 1:1, vertical 9:16; for "Excellent" ad strength your own videos in all three orientations, each ≥ 10 s | a real 10–30 s product video in the market language, cut in all three orientations |

- Without a video PMax creates one automatically when possible [GOOGLE:HC-17091269]; auto-made video on YouTube is a typical cheap-traffic source — supply a real one or accept that risk explicitly [RULE].
- Copy that filters: say who it is for and that it is professional equipment; a B2C reader should self-select out. Filtering words cost a little CTR and save a lot of junk leads [RULE].
- No health, cure, weight-loss or result claims; testimonials with specific results need a "results vary" disclaimer [GOOGLE:POL-176031] [GOOGLE:POL-15936857]. Text and images come from `google-ads-copy` after its policy check [RULE].
- For asset groups Google advises "Good" or "Excellent" asset strength and cites about +6 % conversions [GOOGLE:HC-16279166]; the rating rewards variety, not lead quality, so never add weak assets only to raise it [RULE].

## 4. Audience signals

Signals are suggestions; ads may serve outside them [GOOGLE:HC-14587068]. Use them to point learning at business buyers, in this order [RULE]:

1. **Custom segment from search terms**: the exact and phrase keywords that bring qualified leads in Search (from `google-keywords` search-terms review), 10–30 terms. Not for Health-category products (see below).
2. **Custom segment from sites/apps**: trade associations, industry publications, supplier directories of the buyer's industry (no competitor brand names unless the owner decided so).
3. **Your data**: qualified-lead and customer lists, site converters — only where allowed. Advertiser-curated audiences (Customer Match, your data segments, lookalikes) are not allowed for ads in the "Health" sensitive category; predefined Google audiences are [GOOGLE:POL-16701855] [GOOGLE:POL-143465]. Customer Match targeting has its own eligibility rules [GOOGLE:POL-6299717] — lists come from `google-remarketing`.
4. **Predefined interests / in-market**: business-related ones only; skip broad consumer interests.

- Health category: custom segments are formally allowed, but with sensitive creative or landing pages they serve only in Display and other campaigns carrying them "won't be eligible to serve" [GOOGLE:POL-16701855]. If the product may fall under Health, skip custom segments and use predefined in-market and affinity audiences only, after the policy check [RULE].
- A CRM customer list in PMax is a signal (the system looks for people like them), not remarketing. In a trained campaign do not swap the list for a new one; append new won deals to the same list [GOOGLE:HC-14587068] [RULE].
- Never add "all website visitors" as a signal on a site that also gets cheap traffic: it teaches the system the cheap visitor [RULE].
- Keep PMax visitors in their own remarketing segment, separate from Search visitors, so cheap clicks do not dilute Search remarketing lists [RULE] → `google-remarketing`.

## 5. Search themes

- Up to 50 search themes per asset group (raised from 25) [GOOGLE:HC-16451273] [GOOGLE:HC-14767319]. A theme identical to a query shares priority with phrase/broad Search keywords; an identical exact keyword still wins [GOOGLE:HC-7478529].
- Use 10–25 themes per asset group: proven non-brand queries that Search does not fully cover (budget, new variants), in the market language [RULE].
- Never add brand terms or the top exact keywords of the Search campaign as themes; let Search keep them [RULE].
- No health or condition words as themes [RULE].

## 6. Negatives and brand exclusions

| Control | Google mechanics | Use [RULE] |
|---|---|---|
| Campaign-level negatives | exist in PMax; cap 10,000 per campaign; apply to Search and Shopping inventory only; no close variants [GOOGLE:HC-15726455] [GOOGLE:HC-14587068] | the same not-offered, wrong-buyer, jobs, B2C-procedure and DIY lists as Search (`google-keywords`), every word form listed |
| Shared negative lists for PMax | negative keyword lists for PMax announced 2025-08-07 [GOOGLE:HC-16451273]; list limit raised to 10,000 [GOOGLE:HC-16127398] | one shared list `NEG_PMAX_<market>`; reuse, do not copy |
| Account-level negatives | apply to Search and Shopping inventory in Search, PMax and other types; cap 1,000; no close variants [GOOGLE:HC-11396330] | universal junk only; never a word that appears in a brand, product or positive keyword |
| Brand exclusions | Search and PMax (PMax: Search, Shopping and YouTube search inventory) [GOOGLE:HC-14505308]; lists are built from Google's brand library, so misspellings and other scripts are caught automatically; Google calls them often the better option than negatives for brand traffic [GOOGLE:HC-14587068] [GOOGLE:HC-13721847] | always exclude own brand from PMax; brand stays in the Search brand campaign. A small brand may be missing from the library: request it, and until it is accepted exclude every brand form as campaign negatives [RULE] |
| Placement exclusions | PMax respects account-level and MCC placement exclusions [GOOGLE:HC-14587068]; account-level exclusions (Content suitability → Excluded placements) cover the whole account including PMax; a client account can also hold up to 20 placement exclusion lists applied to chosen campaigns, an MCC up to 3 lists applied to chosen accounts [GOOGLE:HC-7331110] [GOOGLE:HC-9162992] | apply the account list; review the placements report weekly and add junk sites and apps [RULE] |
| Content suitability | for Display and video inventory: excluded content keywords and content categories [GOOGLE:HC-14587068] | exclude B2C / DIY / free-tool topics the buyer would never read [RULE] |
| Channel priority | from 2026-10-15, gradual rollout: Google Display Network and search partners are each High or Low; budget share 0 % = no spend. YouTube, Discover, Gmail, Maps and Search are one "Google channels" group, not set separately [GOOGLE:HC-18385152] | when the setting is in the account: GDN and search partners Low, budget share 0–10 % in the first test; check in the account [RULE] |

- Negatives do not touch Display, Gmail or Discover inventory; they apply to Search and Shopping inventory [GOOGLE:HC-15726455]. There the defences are placement exclusions, content suitability, channel priority (Display and partners only; YouTube cannot be switched off alone), the conversion definition and the copy (§7) [RULE].
- Every negative passes the three tests of `google-keywords` before it goes live [RULE].

## 7. Lead-quality traps and defences [RULE]

| Trap | What happens | Defence |
|---|---|---|
| Junk-prone primary | raw form submit as primary → PMax buys cheap form fills on Display/YouTube | gate G1: only qualified-lead import is primary |
| Bots and spam forms | automated or fake submissions look like conversions | spam protection on the form (honeypot, server-side validation, rate limit), CRM spam status, never imported as qualified |
| Lead form asset | in-platform form, no site validation, mis-taps on mobile | off; if the owner wants it: qualifying fields, webhook into CRM, dedupe by lead ID [GOOGLE:HC-16729613] |
| Cheap inventory | budget drifts to the cheapest placements and auto-made video | real video and filtering copy; placement exclusions, content suitability and channel priority (§6); read the channel and placements reports weekly (reports §2) |
| Brand cannibalisation | PMax takes credit for brand searches | brand exclusions + Search brand campaign (§6) |
| Search cannibalisation | PMax wins non-brand queries Search used to get | exact copies, Search not budget-limited [GOOGLE:HC-7478529]; reports §5 |
| Remarketing pool pollution | cheap PMax visitors enter shared lists | separate PMax visitor segment (§4) |

Source marking: add a `src` parameter per campaign in the final URL suffix so the CRM can split leads by campaign; asset groups have their own tracking template, final URL suffix and custom parameters, so `src` can also be set per asset group [GOOGLE:HC-16176749]. What `{network}` returns for PMax traffic: check in the account before relying on it; spec in `google-tracking-ga4` [RULE]. With Final URL expansion or AI Max, a non-standard tracking template without `{lpurl}` can give 404 on dynamic landing pages [GOOGLE:HC-15910187].

## 8. Paused build checklist

- [ ] Gate 🟢 recorded with date and evidence (gate §2).
- [ ] Campaign-specific goal = qualified-lead import only.
- [ ] Bid strategy Maximize conversions; budget per gate G6; PMax ≤ 30 % of Google spend.
- [ ] One market, Presence; ads and landing page in the market language.
- [ ] Final URL expansion off (on by default, unticked at creation); each automatic asset toggle from §1 checked off by name; lead form asset off; auto-apply off.
- [ ] Account placement exclusions applied; content-keyword exclusions set; channel priority for GDN and partners set where available.
- [ ] Brand exclusion list and `NEG_PMAX_<market>` attached; account-level list checked against brand words.
- [ ] Asset group(s) named per §2 with assets per §3 from `google-ads-copy` (policy-checked).
- [ ] Signals per §4 (health category checked); 10–25 search themes per §5.
- [ ] `src` parameter set; CRM shows the source on a test lead.
- [ ] Baseline and test plan written (gate §5); stop rules copied into the plan (gate §6).
- [ ] Everything paused; owner approves activation separately from the plan.
