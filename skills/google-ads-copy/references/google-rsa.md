# Responsive search ads: specs, pinning, qualifying copy, languages

Google facts checked 2026-12-06 (`[GOOGLE:…]`, tag → URL in `../../google-ads-audit/references/google-source-map.md`). `[RULE]` = this plugin's practitioner heuristic. Numeric thresholds are practitioner heuristics, not Google benchmarks; amounts in USD.

## 1. Specs (Google)

| Field | Count | Length | Source |
|---|---|---|---|
| Headlines | 3–15 | 30 characters | [GOOGLE:HC-7684791] |
| Descriptions | 2–4 | 90 characters | [GOOGLE:HC-7684791] |
| Display path | 2 fields | 15 characters each | [GOOGLE:HC-7684791] |

- Double-width characters count as 2 [GOOGLE:HC-7684791].
- Text that must appear in every ad has to be pinned to headline 1, headline 2 or description 1 [GOOGLE:HC-7684791].
- Google: pinning "isn't recommended for most advertisers" and can affect Ad Strength [GOOGLE:HC-7684791].
- Up to 3 headlines show in the main position. Headline 1 and description 1 usually show; headline 2, headline 3 and description 2 "aren't guaranteed": on the Display Network headline 2 may be dropped, and description 2 may be cut when an image shows [GOOGLE:HC-7684791] [GOOGLE:HC-9566341]. Write so that any headline 1 + headline 2 (+ headline 3) and any description 1 + description 2 read as one message, and put the filter in headline 2 or description 1 and a call to action also in description 1.
- Enhanced flexibility: unused headlines and descriptions can show as links in place of sitelinks; sensitive verticals are excluded from asset sharing [GOOGLE:HC-7684791]. Every pool line must also read well as a stand-alone link.
- Fill all 15 headlines and 4 descriptions: the pinned pools need them [RULE].

## 2. How many RSAs per ad group

- Google recommends 2 RSAs with Good or Excellent Ad Strength per ad group [GOOGLE:HC-9921843].
- This skill: **one RSA per ad group at launch** [RULE]. B2B ad groups get few clicks; two ads halve the data each one gets. Add a second RSA only as a deliberate test (one changed role, e.g. a different headline-2 qualifier) once the group brings qualified leads every week. Changing ads does not start a Smart Bidding "Learning" status [GOOGLE:HC-13020501], but it resets your own read of the ad.

## 3. Pinning by role [RULE]

Pin pools, not single lines: each position gets 4–5 interchangeable candidates, so Google still rotates inside a role but never puts a call to action where the answer to the search should be. Google itself suggests pinning 2–3 unique assets to one position rather than one [GOOGLE:HC-7684791]; lines in one pool must be really different, because near-identical lines on one position cost Ad Strength [GOOGLE:HC-9921843] (5 variants of the same keyword phrase count as one).

Caveats: the roles headline 3 (next step) and description 2 (proof + call to action) may not show, so never leave the only call to action there. Pins are not respected when Final URL expansion is on [GOOGLE:HC-15910187]: the scheme works only with it off (§7).

| Position | Role | Pool | Content |
|---|---|---|---|
| Headline 1 | Answer the search | 5 | the ad group's keyword theme; keyword + buyer type; keyword + "commercial" / "for business" |
| Headline 2 | Qualify or main advantage | 5 | who it is for; price floor or "price on request, business only"; capacity or spec; one documented proof number |
| Headline 3 | Next step | 5 | the real first step (demo, quote, needs call); risk reversal that exists (warranty, trial); plain call to action |
| Description 1 | Offer + qualifier | 2 | what is sold, to whom, the filter, the first step |
| Description 2 | Proof + call to action | 2 | documented facts (installs, service area, training), one call to action |

Departure from Google: Google prefers unpinned assets and pinning can lower Ad Strength [GOOGLE:HC-7684791] [GOOGLE:HC-9921843]; this skill accepts that (§6).

## 4. Writing rules [RULE]

- Put the ad group's keyword theme into at least 3 of the 5 headline-1 candidates. Ad relevance is one of the three Quality Score components [GOOGLE:HC-6167118]; Quality Score is a diagnostic, "not an input in the ad auction" — the reason is matching the searcher's words, not chasing the score.
- Final URL = the page that keeps the ad's promise (ad offers a demo → demo or product page with the demo form, never the home page), in the same language as the ad.
- Display path: product and buyer words, ≤ 15 each, no health words.
- Descriptions add what headlines do not say; no repeats.
- Every number, certification, warranty, delivery time or client count comes from the owner; unknown → `{placeholder}` and a question.
- No emoji, no all caps, no "!!!", no "best / #1 / leading" without a documented source.
- No "cheap", "discount", "free" — except a free first step that really exists.
- Keyword insertion: off at launch; search queries that are not added as negatives can end up in the ad text, including awkward or health-related ones [GOOGLE:HC-10279006]. Countdown: only with a real end date and a calendar note to remove it. Location insertion: only if the business serves that place. (Mechanics of countdown and location insertion: not verified in Google docs.)
- Editorial: no phone number in the ad text; avoid repeating the same words or phrases within one asset or across assets of a group [GOOGLE:POL-6021546]. If a disapproval cites repetition, vary the pool wording before anything else; check the current text of the policy in the account.
- Price and offer lines ("from 5,000 € net", "free demo") must match the landing page exactly [GOOGLE:POL-6020955].

## 5. Qualifying copy for high-ticket B2B [RULE]

**Goal:** stop the wrong buyer before the click. Fewer, pricier clicks with a higher click → qualified-lead rate beat many cheap clicks from consumers, students and job seekers.

**Use the qualifying mode when** any holds: the buyer is a business; price is far above the consumer alternative; keywords overlap with consumer intent; many clicks but few qualified leads; limited capacity (installation slots, territories).

**Filter types** (at least 2 of the 5 headline-2 candidates, at least one description):

| Filter | Pattern (adapt to the market language) |
|---|---|
| Audience | "For studios, clinics and gyms" |
| Price floor | "From {price} · business buyers" / "B2B pricing on request" |
| Scale | "Commercial-grade, all-day use" |
| Exclusion | "Not a home device" |
| Process | "Quote after a short needs call" |

- Expect CTR to fall and the "expected CTR" component of Quality Score to drop; Quality Score is "not a key performance indicator and should not be optimized" [GOOGLE:HC-6167118].
- Judge the change on cost per qualified lead over at least one full lead → qualified delay plus 4 weeks, never on CTR. Do not roll back qualifiers because CTR fell.
- Do not use fake scarcity, invented statistics or "not for everyone" tricks without a verifiable fact behind them.
- An account whose ads have low CTR and low Quality Score may be filtering on purpose; check qualified leads before calling it a fault (relevant for `google-ads-audit`).

## 6. Ad Strength is a non-goal

- **Google's definition:** a feedback tool for the diversity of your assets; it "isn't used to calculate Ad Rank, Quality Score, or auction wins" and does not decide whether the ad can serve. Google reports that going from Poor to Excellent brings about 15 % more conversions on average for RSAs and sitelinks [GOOGLE:HC-9921843]. The number of sitelinks (6+, dynamic sitelinks included) is a key factor, and there is an "Incomplete" rating; with dynamic sitelinks off and fewer than 6 own sitelinks, Ad Strength falls — accept that as the price of control [GOOGLE:HC-9921843].
- **Rule:** role-pinned, qualifying RSAs often show Poor or Average. Accept it; never add generic headlines, unpin, or drop qualifiers to move the meter. The measure is cost per qualified lead [RULE].
- "Improve your ad strength" and "add headlines" recommendations: review by hand, never auto-apply; auto-apply is optional [GOOGLE:HC-10279006]; optimization score is a setup estimate, not a performance KPI [GOOGLE:HC-9061546].

## 7. AI Max and generated text

- AI Max asset optimization = text customization + Final URL expansion, on by default once AI Max is on, each can be switched off; URL expansion requires text customization; controls include messaging restrictions and term exclusions for generated text and URL exclusions [GOOGLE:HC-15910187]. New Search campaigns can start with AI Max on: untick it at creation.
- **Pinning and Final URL expansion:** with Final URL expansion on, pinning of RSA assets is not respected, so a pinned disclaimer or qualifier may not show [GOOGLE:HC-15910187]. From September 2026 campaigns with text customization (formerly automatically created assets) are moved to AI Max automatically [GOOGLE:HC-11259373]: in every campaign check whether AI Max or text customization is on, switch off what the owner did not approve, and record the date of the check. With dynamic business information on, AI Max can take or generate a logo [GOOGLE:HC-15910187].
- If text customization is ever allowed: text guidelines and asset previews show generated lines before they run [GOOGLE:HC-11259373].
- Rule: AI Max stays off at launch (`google-campaign-builder`). If the owner turns it on (`google-pmax`): text customization off for health-adjacent products; otherwise add messaging restrictions built from the profile's `## Compliance` restricted wording and §3 of [google-policy-check](google-policy-check.md), plus URL exclusions for every page that carries health claims [RULE].

## 8. Multi-language copy

- From September 2026 the campaign language setting is removed for Search and the Search part of Performance Max; ads match on the ad's language [GOOGLE:HC-1722078]. So ad language = keyword language = landing-page language, one ad group (or campaign) per language [RULE].
- Write per market, do not translate line by line [RULE]: start from the owner-language brief (roles, filters, facts), then a native speaker writes the copy in the market language — local trade terms, formality (Sie / du, vous / tu), currency and number format, units, local proof (service in that country).
- Re-check every length per language: German compounds and French articles blow 30 characters; double-width characters count 2 [GOOGLE:HC-7684791].
- Machine translation = draft only; native review is mandatory for health-adjacent copy [RULE]. Health claims tolerated in one country may not be in another; Google may defer to local regulators [GOOGLE:POL-15936857].
- Hand-over table carries an owner-language gloss next to each line so the owner can approve what they cannot read [RULE].

## 9. Per-RSA checklist

- [ ] 15 headlines (5 / 5 / 5 pinned by role), 4 descriptions (2 / 2), 2 paths, character count shown per line
- [ ] Keyword theme in ≥ 3 headline-1 candidates; ≥ 2 qualifiers in headline 2 (qualifying mode)
- [ ] Every combination reads as one message; no repeats between headlines and descriptions
- [ ] Every fact traced to the owner; placeholders listed as questions
- [ ] Final URL keeps the promise; same language; page checked for health claims
- [ ] Policy check passed ([google-policy-check](google-policy-check.md) §5)
- [ ] Owner-language gloss present; owner approval recorded
