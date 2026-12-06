# Example: RSA, assets and policy check for one ad group

**Illustrative.** Fictional advertiser from `profiles/example.md` (Northwind Massage Rollers: RollPro roller sold to massage, physio and beauty studios, 5–10k EUR, markets de / fr / pl, plan language en). Launch = RollPro × Germany, ad language de, landing page `/de/rollpro/`, owner decision D8 "no lead form or call assets" (see `google-campaign-builder/examples/launch-plan-example.md`). Every fact below (prices, warranty, delivery time, service times, models) is invented; in real use each one needs the owner's confirmation. Character counts are for the German text.

## Brief (owner language)

- Ad group: Studio roller · keywords "massagerolle für studio", "massagerolle gewerblich", "professionelle massagerolle".
- Mode: qualifying (business buyer, price 5–10k, consumer overlap on "massagerolle") — [google-rsa](../references/google-rsa.md) §5.
- Filters: studios and practices only · from 5,000 EUR · not a home device.
- First step: free on-site demo (exists). Call to action: request a demo.

## RSA (de) — one per ad group

| Pin | # | Headline | Chars | Role | Gloss (en) |
|---|---|---|---|---|---|
| H1 | 1 | Massagerolle für Studios | 24 | keyword | Massage roller for studios |
| H1 | 2 | Gewerbliche Massagerolle | 24 | keyword + commercial | Commercial massage roller |
| H1 | 3 | Profi-Massagerolle fürs Studio | 30 | keyword + buyer | Pro massage roller for your studio |
| H1 | 4 | RollPro: Profi-Massagerolle | 27 | brand + keyword | RollPro: pro massage roller |
| H1 | 5 | Massagerollen-Gerät für Profis | 30 | keyword + buyer | Massage roller device for professionals |
| H2 | 6 | Nur für Studios und Praxen | 26 | filter: audience | Only for studios and practices |
| H2 | 7 | Ab 5.000 € · nur für Gewerbe | 28 | filter: price floor | From 5,000 € · business only |
| H2 | 8 | Kein Gerät für Zuhause | 22 | filter: exclusion | Not a home device |
| H2 | 9 | Für Physio- & Beautystudios | 27 | filter: audience | For physio and beauty studios |
| H2 | 10 | Für 8 Stunden Dauerbetrieb | 26 | filter: scale | Built for 8 hours of continuous use |
| H3 | 11 | Kostenlose Vorführung vor Ort | 29 | first step | Free on-site demo |
| H3 | 12 | Vorführtermin anfragen | 22 | call to action | Request a demo appointment |
| H3 | 13 | Angebot für Ihr Studio | 22 | call to action | A quote for your studio |
| H3 | 14 | Inkl. Einweisung fürs Team | 26 | risk reversal | Staff training included |
| H3 | 15 | 2 Jahre Garantie inklusive | 26 | risk reversal | 2-year warranty included |

| Pin | # | Description | Chars | Gloss (en) |
|---|---|---|---|---|
| D1 | 1 | Gewerbliche Massagerolle für Massage-, Physio- und Beautystudios. Ab 5.000 € netto. | 83 | Commercial massage roller for massage, physio and beauty studios. From 5,000 € net. |
| D1 | 2 | Kein Heimgerät: RollPro ist für den Studioalltag gebaut. Kostenlose Vorführung vor Ort. | 87 | Not a home device: RollPro is built for daily studio use. Free on-site demo. |
| D2 | 3 | Neue Körperbehandlung für Ihre Preisliste. Einweisung, Service und Ersatzteile in DE. | 85 | A new body treatment for your price list. Training, service and spare parts in Germany. |
| D2 | 4 | Wir zeigen RollPro in Ihrem Studio. Vorführtermin anfragen – Antwort am nächsten Werktag. | 89 | We show RollPro in your studio. Request a demo — reply the next working day. |

Paths: `massagerolle` (12) / `studio` (6) · Final URL: `/de/rollpro/` (demo form on the page).
Expected Ad Strength: Poor or Average (pinned pools, qualifiers) — accepted, [google-rsa](../references/google-rsa.md) §6. Pins hold only with Final URL expansion off: AI Max and text customization checked off 2026-03-03 (illustrative date).

## Assets (de, account level)

| Sitelink | Chars | Description 1 | Description 2 | URL |
|---|---|---|---|---|
| Modelle & Technik | 17 | Alle Modelle im Vergleich | Maße, Strom, Platzbedarf | `/de/rollpro/modelle/` |
| Kostenlose Vorführung | 21 | Wir kommen in Ihr Studio | Gerät im Alltag erleben | `/de/rollpro/vorfuehrung/` |
| Finanzierung & Leasing | 22 | Monatsraten für Gewerbe | Angebot nach Bedarf | `/de/finanzierung/` |
| Service & Garantie | 18 | Ersatzteile ab Lager DE | Techniker in 48 h vor Ort | `/de/service/` |
| Referenzstudios | 15 | So arbeiten Studios damit | Fotos und Stimmen aus DE | `/de/referenzen/` |

Callouts: Kostenlose Vorführung · Einweisung inklusive · Service in Deutschland · 2 Jahre Garantie · Lieferung in 3 Wochen · Für 8 h Dauerbetrieb · Ersatzteile ab Lager · Montage inklusive (all ≤ 22 characters).
Structured snippets: Modelle — RollPro S, RollPro M, RollPro XL, RollPro Duo · Service-Katalog — Vorführung, Lieferung, Montage, Einweisung, Wartung.
Off: lead form and call (D8), message, location, price, promotion, app; account-level automated assets off, automated promotions and location included (UI state recorded 2026-03-03).

## Policy check

| Item | Quote | Verdict | Rule / tag | Fix |
|---|---|---|---|---|
| Owner's draft headline | "Cellulite weg in 4 Wochen" | BLOCK | body result in a time frame [GOOGLE:POL-15936857]; cellulite = flag word | replaced by D2 #3 "Neue Körperbehandlung für Ihre Preisliste" |
| Owner's draft callout | "Entgiftet und strafft die Haut" | FLAG | detox + body claim, [google-policy-check](../references/google-policy-check.md) §3 | removed; no business equivalent needed |
| Owner's draft sitelink | "Lymphdrainage-Effekt" | FLAG | lymphatic drainage = therapy wording | replaced by "Referenzstudios" |
| Owner's draft headline | "Nr. 1 Hersteller in Europa" | FLAG | unverifiable claim, Misrepresentation [GOOGLE:POL-6020955] | removed; no source document |
| Headline 7, description 1 | "Ab 5.000 € · nur für Gewerbe", "Ab 5.000 € netto" | OK on conditions | price must match the page [GOOGLE:POL-6020955] | page `/de/rollpro/` shows "ab 5.000 € netto"; owner confirmed |
| Headline 11 | "Kostenlose Vorführung vor Ort" | OK | the free demo exists and the page says so | — |
| Headline 9 | "Für Physio- & Beautystudios" | OK | names the buyer's business, no treatment claim | — |
| Landing page `/de/rollpro/` | "hilft gegen Cellulite" | PAGE | same claim on the destination | owner asked to change the page before activation |
| Health category | — | OK | after the rewrite no condition or treatment claims; remarketing stays possible [GOOGLE:POL-16701855] | note passed to `google-remarketing` |

Approval: copy approved by the owner 2026-03-03 (illustrative); page fix confirmed 2026-03-04.
