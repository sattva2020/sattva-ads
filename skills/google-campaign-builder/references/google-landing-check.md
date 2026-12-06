# Landing-page check (before any spend)

Own heuristics, all `[RULE]`: the plugin's method, not Google statements, and no numeric benchmarks. Pipeline step 4, after the tracking gate and before keywords and budget: a weak page burns the budget before any campaign setting matters, and landing conversion is an input of the unit-economics gate ([google-unit-economics](google-unit-economics.md) §1, §7). Also run it when leads come but sales do not.

## 1. Method: walk it as the buyer

1. Take the real keyword of the ad group and the ad text planned for it (ad copy may still be a draft: use the promise it will make).
2. Open the final URL in the market language, on a phone first, then desktop; no cached login, no ad blocker.
3. Follow the chain **business promise → ad promise → page promise → what the person gets after the form**. The first break in the chain is the first fix. Start from the business and the page, not from the ad settings [RULE].
4. Write down what a stranger understands in the first screen without scrolling; compare with what the owner says the product is.

## 2. Checklist

Each row: pass means the sentence is true. Mark ✅ / ⚠️ / ❌ and name the fix.

| # | Area | Pass when |
|---|---|---|
| 1 | First screen | says what the product is, for whom, and the main benefit, in the ad language, without scrolling |
| 2 | Message match | the headline echoes the keyword cluster and the ad promise; a different offer than the ad says = ❌ |
| 3 | One main action | one primary button or form, same wording everywhere; secondary links do not compete with it |
| 4 | Form | every field has a reason: it either lets sales contact the lead or filters out the wrong buyer. For high-ticket B2B a few qualifying fields (business type, country, quantity, timeline) are justified, because the unit that matters is cost per qualified lead, not per lead; fields that serve nobody are cut |
| 5 | Offer and price | what the person gets (quote, demo, price list, call) and whether the price is shown or on request are stated and match the plan (D#) |
| 6 | Trust | real photos of the product in use, named company details, clients or logos only with permission, certificates, reviews that can be checked, a named contact |
| 7 | Consistency | tone, price level and design do not contradict each other (premium positioning beside a discount pop-up) |
| 8 | Market fit | language, units, currency, phone format, company entity and delivery area are those of the market in the plan |
| 9 | Phone and speed | readable and usable on a phone; no layout jumps; nothing covers the first screen on load |
| 10 | After the form | the thank-you page says what happens next and how fast sales answers (reply speed is the cheapest lever, unit-economics §7) |
| 11 | Plumbing | the form submits and reaches the CRM with the click ID; the conversion event fires once on the thank-you step: hand any doubt to `google-tracking-ga4` (gate), do not fix it here |
| 12 | Claims and words | no health or condition promises, no claims the owner cannot prove; wording and page agree with the ad (policy check → `google-ads-copy`) |

## 3. Output

- A ranked list of **5–7 fixes** by expected effect on cost per qualified lead; do not polish to perfection, ship the top fixes and re-check at day 14–30 against real landing conversion.
- Verdict: `Landing check: 🟢 spend | 🟡 spend with the listed fixes, owner's yes | 🔴 no spend until fixed`. 🔴 only for blocking defects: form broken or not reaching the CRM, page in the wrong language, no recognisable offer, the ad promise absent on the page. Everything else is 🟡.
- Mark each row's status in the launch plan ([google-launch-plan-template](google-launch-plan-template.md), Landing check) and record the date.
- Unknown (page not reachable, no access to the form) → ⏸️ not assessable, never 🟢.
