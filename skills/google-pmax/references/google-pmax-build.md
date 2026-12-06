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
| Final URL expansion | off; only the final URLs of the asset groups | PMax URL expansion and URL exclusions are not in the docs sheet (not verified in Google docs) | [RULE] |
| Brand exclusions | own brand list attached | §6 | [GOOGLE:HC-14505308] |
| Campaign negatives | shared PMax list attached | §6 | [GOOGLE:HC-15726455] |
| Lead form asset | off | §7 | [GOOGLE:HC-9423234] [RULE] |
| Automatically created / enhanced assets | off where a toggle exists (toggle names not verified in Google docs) | protects claims and brand wording | [RULE] |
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
| Video | optional | a real 10–30 s product video in the market language |

- Without a video PMax may create one from your images (not verified in Google docs); auto-made video on YouTube is a typical cheap-traffic source — supply a real one or accept that risk explicitly [RULE].
- Copy that filters: say who it is for and that it is professional equipment; a B2C reader should self-select out. Filtering words cost a little CTR and save a lot of junk leads [RULE].
- No health, cure, weight-loss or result claims; testimonials with specific results need a "results vary" disclaimer [GOOGLE:POL-176031] [GOOGLE:POL-15936857]. Text and images come from `google-ads-copy` after its policy check [RULE].
- Ad Strength-style feedback rewards variety, not lead quality; Google says Ad Strength for RSAs is not used in Ad Rank [GOOGLE:HC-9921843]. Do not add weak assets to raise a rating [RULE].

## 4. Audience signals

Signals are suggestions; ads may serve outside them [GOOGLE:HC-14587068]. Use them to point learning at business buyers, in this order [RULE]:

1. **Custom segment from search terms**: the exact and phrase keywords that bring qualified leads in Search (from `google-keywords` search-terms review), 10–30 terms.
2. **Custom segment from sites/apps**: trade associations, industry publications, supplier directories of the buyer's industry (no competitor brand names unless the owner decided so).
3. **Your data**: qualified-lead and customer lists, site converters — only where allowed. Advertiser-curated audiences (Customer Match, your data segments, lookalikes) are not allowed for ads in the "Health" sensitive category; predefined Google audiences are [GOOGLE:POL-16701855] [GOOGLE:POL-143465]. Customer Match targeting has its own eligibility rules [GOOGLE:POL-6299717] — lists come from `google-remarketing`.
4. **Predefined interests / in-market**: business-related ones only; skip broad consumer interests.

- Never add "all website visitors" as a signal on a site that also gets cheap traffic: it teaches the system the cheap visitor [RULE].
- Keep PMax visitors in their own remarketing segment, separate from Search visitors, so cheap clicks do not dilute Search remarketing lists [RULE] → `google-remarketing`.

## 5. Search themes

- Up to 50 search themes per asset group (raised from 25) [GOOGLE:HC-16451273]. A theme identical to a query shares priority with phrase/broad Search keywords; an identical exact keyword still wins [GOOGLE:HC-7478529].
- Use 10–25 themes per asset group: proven non-brand queries that Search does not fully cover (budget, new variants), in the market language [RULE].
- Never add brand terms or the top exact keywords of the Search campaign as themes; let Search keep them [RULE].
- No health or condition words as themes [RULE].

## 6. Negatives and brand exclusions

| Control | Google mechanics | Use [RULE] |
|---|---|---|
| Campaign-level negatives | exist in PMax; cap 10,000 per campaign; apply to Search and Shopping inventory only; no close variants [GOOGLE:HC-15726455] [GOOGLE:HC-14587068] | the same not-offered, wrong-buyer, jobs, B2C-procedure and DIY lists as Search (`google-keywords`), every word form listed |
| Shared negative lists for PMax | campaign-level lists shareable across PMax campaigns [GOOGLE:HC-16127398] | one shared list `NEG_PMAX_<market>`; reuse, do not copy |
| Account-level negatives | apply to Search and Shopping inventory in Search, PMax and other types; cap 1,000; no close variants [GOOGLE:HC-11396330] | universal junk only; never a word that appears in a brand, product or positive keyword |
| Brand exclusions | Search and PMax (PMax: Search and Shopping inventory) [GOOGLE:HC-14505308]; Google calls them "often the better option" than negatives for brand traffic — they catch misspellings and other scripts [GOOGLE:HC-15726455] | always exclude own brand from PMax; brand stays in the Search brand campaign |

- Negatives and brand exclusions do not touch Display, YouTube, Gmail or Discover inventory: both apply to Search and Shopping inventory only [GOOGLE:HC-15726455] [GOOGLE:HC-14505308]. Placement-level exclusions for PMax are not in the docs sheet (not verified in Google docs); the defence there is the conversion definition and the copy (§7) [RULE].
- Every negative passes the three tests of `google-keywords` before it goes live [RULE].

## 7. Lead-quality traps and defences [RULE]

| Trap | What happens | Defence |
|---|---|---|
| Junk-prone primary | raw form submit as primary → PMax buys cheap form fills on Display/YouTube | gate G1: only qualified-lead import is primary |
| Bots and spam forms | automated or fake submissions look like conversions | spam protection on the form (honeypot, server-side validation, rate limit), CRM spam status, never imported as qualified |
| Lead form asset | in-platform form, no site validation, mis-taps on mobile | off; if the owner wants it: qualifying fields, webhook into CRM, dedupe by lead ID [GOOGLE:HC-16729613] |
| Cheap inventory | budget drifts to the cheapest placements and auto-made video | real video and filtering copy; read the channel report weekly (reports §2) |
| Brand cannibalisation | PMax takes credit for brand searches | brand exclusions + Search brand campaign (§6) |
| Search cannibalisation | PMax wins non-brand queries Search used to get | exact copies, Search not budget-limited [GOOGLE:HC-7478529]; reports §5 |
| Remarketing pool pollution | cheap PMax visitors enter shared lists | separate PMax visitor segment (§4) |

Source marking: add a `src` parameter per campaign in the final URL suffix so the CRM can split leads by campaign (ValueTrack network values for PMax not verified in Google docs); spec in `google-tracking-ga4` [RULE].

## 8. Paused build checklist

- [ ] Gate 🟢 recorded with date and evidence (gate §2).
- [ ] Campaign-specific goal = qualified-lead import only.
- [ ] Bid strategy Maximize conversions; budget per gate G6; PMax ≤ 30 % of Google spend.
- [ ] One market, Presence; ads and landing page in the market language.
- [ ] Final URL expansion off; lead form asset off; auto-apply off.
- [ ] Brand exclusion list and `NEG_PMAX_<market>` attached; account-level list checked against brand words.
- [ ] Asset group(s) named per §2 with assets per §3 from `google-ads-copy` (policy-checked).
- [ ] Signals per §4 (health category checked); 10–25 search themes per §5.
- [ ] `src` parameter set; CRM shows the source on a test lead.
- [ ] Baseline and test plan written (gate §5); stop rules copied into the plan (gate §6).
- [ ] Everything paused; owner approves activation separately from the plan.
