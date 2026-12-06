# Choosing a campaign type — worked examples

Fictional cases for Northwind Massage Rollers (B2B, RollPro massage roller, price 5,000–10,000 EUR, markets de / fr / pl). Numbers invented for the examples. Table: `references/CAMPAIGN-ENGINES.md` §1.

## Case 1 — opening Poland

**Situation:** the German quote form has produced qualified leads for two months at about €56 per qualified lead. The Polish pages (`/pl/`) went live last week; nothing has been sold in Poland yet. Budget €30/day. The user asks: "Sales campaign to Polish studios?"

**Walk-through**
1. What already converts? The quote-request path converts in Germany; in Poland nothing is proven yet [RULE].
2. Price? 5,000–10,000 EUR is high-ticket → never cold sales campaigns; the next step is an enquiry [RULE].
3. Tracking? Profile tracking status for `/pl/` must be Verified before money goes in; if the Lead event is missing there, fix it first (`meta-tracking`).

**Recommendation**
- **Leads**: campaign `Lead – RollPro quote – pl`, ad set budget, €20–30/day for one ad set, ~6 ads written in Polish, 2 primary texts + 4 headlines, conversion location Website, event Lead; exclude existing leads and customers [RULE] (`references/CAMPAIGN-ENGINES.md` §5).
- Judge cost per lead **and** cost per qualified lead against the €60 target from the profile; no verdict before spend reaches 3× target (€180) [ANALOG:coreyhaines].
- Not **Sales**: high ticket, cold market. Not **Traffic** to the quote page: it brings clickers, not enquiries [RULE].

## Case 2 — boosting Instagram videos inside the lead campaign

**Situation:** studio videos on Instagram get good organic reach; the user wants to add them as €5/day boosts inside the German lead campaign.

**Walk-through**
1. Two purposes are being mixed: collecting quote requests vs widening reach of organic posts [RULE].
2. A video that would make a strong lead ad can still be used — as one of the ~6 ads in a new lead ad set, uploaded as a normal ad with its own texts.

**Recommendation**
- Keep the lead campaign as it is.
- Run the boosts as a separate **Engagement** campaign at ~€5/day, judged by cost per comment / message against what a conversation is worth to the business [RULE] (`references/CAMPAIGN-ENGINES.md` §2, `references/METRICS-THRESHOLDS.md` §4).

## Case 3 — site visitors who never asked for a quote

**Situation:** about 2,400 people visited the German product pages in the last 60 days without sending the form. The user wants to "remind them".

**Walk-through**
1. Size: 2,400 ≥ the 500–1,000 minimum for a retargeting audience; custom audience shows Availability = Ready [RULE] [META:HC-292880337536354].
2. The next step for them is the same quote request → objective of the destination type: Leads (state it as an assumption) [RULE].

**Recommendation**
- **Retargeting**: `Retarget – RollPro quote – site visitors 60d`; audience "only these people" (suggestion box unticked, otherwise Meta widens to cold people) [META:HC-938372127764391]; exclude everyone who already sent the form.
- Budget about €1/day per 1,000 people → €2.40, raised to the €3/day minimum [RULE].
- Creative: objections (installation, training, payback per session), studio testimonials, a concrete offer such as a demo visit; no brand introduction [RULE].
- Check frequency after the first ~24 h: near 10 within 1–2 days → cut budget [RULE] (`references/CAMPAIGN-ENGINES.md` §7).

## Output template

```
Goal: <what the user wants>
Proven? <what converts, with numbers, or "untested">
Campaign type: <name> — why (rule + tag)
Settings: objective / conversion location / event / placements
Audience: <cold interest | broad | warm + exclusions>
Budget: <USD-equivalent start> and test length (≥ 72 h, verdict day 5–7)
Judge by: <metrics + thresholds>
Not this: <rejected types + reason>
```
