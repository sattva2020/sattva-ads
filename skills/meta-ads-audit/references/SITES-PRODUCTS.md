# Sites and products — what a site card holds

Every campaign sends people to a site, and the audit, tracking, lead-gen and creative skills all need the same facts about that site. They live in one place: the client profile `~/.claude/sattva-ads/profile.md`, section `## Sites`, one `### <domain>` block per site (template: `profiles/example.md` in the plugin repo). This file explains the fields, how skills use them and how to judge claim risk. It holds no client data.

## 1. How skills read it

1. Open the client profile; under `## Sites` find the `###` block whose domain matches the ad's destination URL.
2. No profile, no matching block, or a field marked `?` → ask the user for that field and mark every check that depends on it "not assessable". Never fill a field from guesswork.
3. A field seen only from outside (raw page HTML, no login) is marked "seen from outside — verify". Tags loaded through a tag manager or after a consent banner are invisible in raw HTML, so "no pixel seen" means "not in the HTML", not "absent".
4. Decisions about a site recorded in `## Owner decisions` / `## Owner rules` (e.g. "no ads to site X", "only market Y") override the plugin defaults.
5. Out-of-scope sites (not part of the advertised range) are listed in the profile with a note; skills never plan ads for them.

## 2. Fields of a site card

| Field | What to write | Used for |
|---|---|---|
| Product | What is sold on this site; one main product per site where possible | campaign type choice, creative brief |
| Buyer | Who buys (B2C or B2B segment) | audience, lead qualification |
| Price band | Own price or "on request"; mark a market range copied from the page as such, with currency | campaign type (low vs high ticket), CPL targets |
| Markets / languages | Countries and languages, with the URL scheme per language (`/de/`, subdomain…) | one ad set per market, per-language destination URL |
| Lead capture | Form plugin and form IDs, quote/contact pages, phones, chat, messaging links | conversion event choice, lead-gen setup |
| Form success signal | Thank-you URL, JS event or same-page message | how the Lead event fires |
| Hidden click-ID fields | Which of `fbc`, `fbclid`, `gclid`, `gbraid`, `wbraid`, `event_id` the forms carry | CRM loop, offline conversions, dedup |
| Consent tool | Banner plugin; whether the pixel loads only after marketing consent | tracking audit, EU compliance |
| Health/claim risk | low / medium / high + the phrases that set the level (§3) | data source category, ad review, age targeting |
| Meta dataset | Dataset (pixel) ID, `000…` placeholder until confirmed | tracking audit, custom audiences |
| Tag manager / analytics | GTM container, GA4 / Google tag IDs | where events are wired |
| Tracking status | Missing · Partial · Unknown · Verified · Restricted, with the check date | whether conversion campaigns are allowed yet |
| Social profiles | Facebook Page, Instagram account linked to the site | ad identity, engagement audiences |

Account-level IDs (ad accounts, portfolio, pages, app) sit in `## Meta`, not in the site card.

## 3. Claim risk — how to judge it

The ad review covers the destination page, not only the ad [META:HC-204798856225114], and wording in URLs, page titles and event names feeds the dataset's data source category [META:HC-511197658391698]. So judge the copy of the page the ad links to, title and URL included. Detailed claim rules: [`../../meta-creative/references/CREATIVE-SPECS-POLICY.md`](../../meta-creative/references/CREATIVE-SPECS-POLICY.md) §4.

| Level | Typical copy on the page | What follows |
|---|---|---|
| **low** | Features, specs, use cases, business benefits (throughput, ROI, comfort, design); no body or health outcomes | Normal setup; still no personal-attribute wording in ads [META:TC-personal-attributes] |
| **medium** | Soft wellness wording: "relaxation", "recovery", "skin looks smoother", "detox" as a programme name; testimonials about feeling better | Keep that wording out of ads, URLs and event names; check the dataset category before relying on conversion optimisation [RULE] |
| **high** | Weight-loss or slimming, fat burning, cellulite "treatment", named diseases or conditions, "heals", "anti-inflammatory", before/after body results | Weight-loss and cosmetic-procedure framing → 18+ targeting and stricter review [META:TC-health-2026-07]; condition lists on a landing page are the strongest data-restriction risk [META:HC-361948878201809]. Prefer a clean landing page before ads; flag it as a site-side finding [RULE] |

How to set the level [RULE]:
1. Read the title, URL slug, headline, feature tiles and meta description of the destination page in every language that will be advertised.
2. The highest-risk phrase decides the level; a disclaimer elsewhere on the page does not lower it.
3. Record the deciding phrases in the card next to the level, so the creative and tracking skills can avoid repeating them.
4. Re-judge after any site copy change; date the entry.

## 4. Example card (fictional)

```
### northwind-rollers.example
- Product: RollPro massage roller for studios (B2B)
- Buyer: massage and fitness studio owners, physiotherapy practices
- Price band: 5,000–10,000 EUR (own price list, on request per configuration)
- Markets / languages: de, fr, pl — URL prefixes /de/, /fr/, /pl/
- Lead capture: Contact Form 7, form ID 12 ("Request a quote"); phone; no chat
- Form success signal: thank-you page /<lang>/thanks/
- Hidden click-ID fields: fbc, gclid, event_id (no gbraid/wbraid)
- Consent tool: Complianz; pixel only after marketing consent: yes
- Health/claim risk: medium — "supports recovery after training", "lymph flow" tile on /de/
- Meta dataset: 000000000000000
- GTM: GTM-XXXXXXX · GA4: G-XXXXXXXXXX
- Tracking status: Partial (2026-11-20) — Lead fires on /de/ only
- Social: Facebook Page "Northwind Rollers", Instagram @northwind.rollers
```

## Live data (optional)

With the official Meta Ads MCP connected, confirm the account-level fields read-only: `ads_get_ad_accounts`, `ads_get_user_pages`, `ads_get_datasets`, `ads_get_dataset_details` [META:DEV-ads-mcp-tools-ad-creation] [META:DEV-ads-mcp-tools-signals]. Write what you confirm back into the profile only with the user's agreement. Setup and safety rules: [`../SKILL.md`](../SKILL.md) → "Live data (optional)".
