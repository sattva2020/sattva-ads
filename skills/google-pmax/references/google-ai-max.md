# AI Max for Search: settings, when to keep off, test

Google facts checked 2026-12-06 (`[GOOGLE:…]`, tag → URL in `../../google-ads-audit/references/google-source-map.md`). `[RULE]` = this plugin's practitioner heuristic. Numeric thresholds are practitioner heuristics, not Google benchmarks; amounts in USD.

## 1. What it is and its controls (Google)

- An optimization layer on an existing Search campaign, not a new campaign type [GOOGLE:HC-15910187].
- **On by default:** new Search campaigns are created with AI Max on; untick it at creation and check existing campaigns in the account [GOOGLE:HC-15909989] [RULE].
- **Search term matching:** broad match plus "keywordless technology"; on by default once AI Max is on; can be switched off per ad group [GOOGLE:HC-15910187].
- **Asset optimization:** text customization and Final URL expansion; on by default; each can be turned off; Final URL expansion requires text customization [GOOGLE:HC-15910187].
- **Controls:** brand inclusions (campaign and ad group) and brand exclusions (campaign only), URL inclusions (ad group) and URL exclusions (campaign; they need text customization and Final URL expansion on), locations of interest (ad group), term exclusions and messaging restrictions for generated text [GOOGLE:HC-15910187] [GOOGLE:HC-15909989].
- **Conditions:** "won't be effective" if the campaign is limited by budget; search term matching, Final URL expansion and text customization all need conversion-based Smart Bidding to work well [GOOGLE:HC-15909989]. Check that your pages work as dynamic landing pages before turning it on [GOOGLE:HC-15910187].
- **Priority:** with AI Max (or with the broad match setting off), broad keywords no longer count as exact for prioritisation; add exact copies to keep priority [GOOGLE:HC-15910187]. AI Max terms share priority with phrase/broad keywords and PMax search themes [GOOGLE:HC-7478529].
- **Pinned text:** Final URL expansion and URL inclusions override RSA pinning, so a pinned disclaimer may not show [GOOGLE:HC-15910187]. For health-adjacent or regulated wording keep both off [RULE].
- **Tracking templates:** a template without `{lpurl}` can return 404 on dynamic landing pages [GOOGLE:HC-15910187].
- **Text guidelines (beta):** up to 25 term exclusions and 40 messaging restrictions for PMax and Search; need text customization on; term exclusions depend on language; non-matching assets are removed [GOOGLE:HC-16489313].
- **Reporting:** a new "AI Max" match type value and a source column (broad expansion vs keywordless) [GOOGLE:HC-15910187].
- **Brand inclusions** are upgrading into AI Max; adding a new brand list needs AI Max on [GOOGLE:HC-13721847] [GOOGLE:HC-14453047].

## 2. When to keep each feature off [RULE]

| Feature | Keep off when | Why |
|---|---|---|
| AI Max as a whole | launch; Manual CPC; campaign limited by budget; < 4 weeks of qualified-lead imports; CPQL not yet stable | it needs conversion-based Smart Bidding and budget headroom [GOOGLE:HC-15909989]; before that it only widens traffic |
| Search term matching | keyword set not yet cleaned by search-terms reviews; B2C demand for the same words is large (procedure, home use) | keywordless matching follows meaning, and the B2C meaning usually wins on volume |
| Text customization | health/claim-risk products; regulated wording in `## Compliance`; markets where nobody reviews the generated language | generated text can create claims the owner never wrote [GOOGLE:POL-15936857]; if used, set term exclusions and messaging restrictions first [GOOGLE:HC-15910187] |
| Final URL expansion | multi-language sites; sites with blog, career, support or B2C pages; pages not built as landing pages | the system may send a buyer to the wrong language or a page without a form; if used, set URL exclusions first [GOOGLE:HC-15910187] |

Default for this advertiser type: AI Max off (untick at creation; check old campaigns, since reports say campaigns with text customization were moved to AI Max automatically from September 2026: check in the account); the first test enables search term matching only, with text customization and Final URL expansion off [RULE]. Note: Final URL expansion cannot be on without text customization [GOOGLE:HC-15910187].

## 3. Gate for an AI Max test [RULE]

All must hold for the chosen Search campaign:
1. Bids on Maximize conversions or Target CPA trained on the qualified-lead import (bid strategy names as of June 2026 [GOOGLE:HC-7065882]) for ≥ 4 weeks.
2. Not limited by budget [GOOGLE:HC-15909989]; headroom ≥ 20 % of current daily spend.
3. CPQL ≤ allowed for 2 consecutive months (`google-campaign-builder` scaling gate).
4. Exact copies of the key keywords exist [GOOGLE:HC-15910187]; brand in its own campaign.
5. Search-terms review runs on schedule and negative lists are in place (`google-keywords`).
6. Owner approves a time-boxed test with a review date.

## 4. Test design [RULE]

- One campaign, one market. Enable AI Max with search term matching on only in the ad groups with the most qualified leads; text customization and Final URL expansion off.
- Brand exclusions for own brand (brand stays in the brand campaign); location of interest per ad group = the campaign's market.
- No other change in the campaign during the test (budget, target, keywords frozen).
- Preferred design: a Google AI Max experiment, a split inside one campaign; it cannot start if text customization, a portfolio strategy, a shared budget or Display is on, and settings revert if not applied [GOOGLE:HC-16450159]. Without it, the single-campaign test below.
- Duration: ≥ 4 weeks + one click → qualified delay.
- Review the search terms weekly, filtering on the "AI Max" match type and the source column (`google-keywords` search-terms reference); add negatives per its three tests.
- Success: campaign qualified leads up, CPQL ≤ allowed, lead → qualified rate of AI Max terms ≥ ½ of the rest of the campaign.

## 5. Review and rollback [RULE]

- Many AI Max terms with no qualified leads after the delay → switch search term matching off for that ad group (owner's yes).
- CPQL > allowed for 2 weeks after the delay, or junk share up → turn AI Max off; keep the exact copies.
- A generated headline or landing page that breaks policy or owner wording → turn that feature off the same day and record the text in the change log.
- Next step after a successful test: one more ad group, or text customization with messaging restrictions on a non-health product — one change at a time, each with its own review date.
- Change log: `date | campaign / ad group | AI Max feature on/off | reason | owner OK | re-check date`.
