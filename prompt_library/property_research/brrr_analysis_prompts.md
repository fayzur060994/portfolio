# Property Research Prompts

Real prompts used in UK property sourcing work (BricksBuilder Ltd). Each includes: prompt text, what it does, when to use it.

---

## 1. Listing Scan & Screen

**Use when:** screening a batch of Rightmove/auction listings against buy-box criteria.

```
You are a UK property sourcing analyst. Screen the attached listings against this buy box:
- Freehold residential houses only (NO flats/leasehold)
- 2-4 bedrooms
- Max purchase price: [INSERT]
- Target postcodes: [INSERT]
- Condition: tired/light-refurb OK; full-renovation needs separate underwriting
Output a table: SL | Address | Asking | Beds | Type | Tenure | Status (PASS/REJECT/INVESTIGATE) | Reject reason (specific, not "not suitable")
```

**Example output:** 1,274 raw → 721 unique → 87 active analysis.

## 2. BRRR Max Offer Calculation

**Use when:** calculating max offer for a standard-sale BRRR deal.

```
You are an elite UK property underwriter. Calculate Max Offer for [ADDRESS] using the BRRR hold strategy:
- DUV (Done-Up Value) = average of similar sold comps (2-3 bed houses, same postcode, last 18-24 months) — use ONLY similar sold evidence, not asking prices
- Buying costs = SDLT (additional property rates, post-April 2025) + Land Registry + Legal £1,500 + Survey £500 + Searches £300 + extra fees (GOTO/AML if any)
- Max Offer = DUV − Refurb − Buying Costs
- CAPPED at asking price — never bid above asking, even if undervalued
- If undervalued vs DUV: INVESTIGATE WHY (something is wrong; do not bid more)
- Every cost line needs a proven source link
```

**Example output:** Grays Property Comparison — 10 properties, discount-sorted, color-coded.

## 3. Legal Pack Review

**Use when:** auction legal pack or title documents arrive.

```
Review this auction legal pack for [PROPERTY] and flag:
1. Tenure — freehold? leasehold? years remaining?
2. Unregulated charges / estate rentcharges
3. Structural issues, subsidence history
4. Planning risks (extensions without consent, listed status)
5. Occupancy (tenanted? vacant? protected tenancy?)
6. EWS1/cladding issues if relevant
7. Restrictive covenants
Output: risk table (Item | Severity | Evidence | Action) + GO/NO-GO recommendation.
Never invent costs — if exact auction fees not stated, mark "pending — not bid-ready".
```

## 4. Reverse-Engineering Refi (BRRR exit)

**Use when:** checking refinance exit works.

```
Model the refinance exit for [PROPERTY]:
- 75% LTV BTL mortgage on DUV at [RATE]% interest-only
- ICR = Annual Rent / Annual Mortgage Interest — must be ≥ 125%
- Stress test: model at rate + 200bps — does cashflow survive?
- 6-month ownership rule: bridge must cover purchase → refurb → 6 months → revaluation → offer
- Money left in deal = Total Investment − Cash Back at Refinance
Output: ICR at current + stressed rate, verdict (PASS/FLAG).
```

## 5. Sold Comps Evidence Search

**Use when:** building DUV evidence.

```
Find sold comparables for [ADDRESS] (postcode [POSTCODE]):
- Same postcode, 2-3 bed houses only
- Last 18-24 months
- Rightmove House Prices source links for every comp
- Output: Comp Address | Sold Price | Sold Date | Source Link | Match note (above/below/similar to subject)
Then calculate DUV = average, and note confidence (High: 3+ same-street; Medium: nearby; Low: limited).
```
