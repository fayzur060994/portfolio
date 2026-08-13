# Research Methodology — UK Property

How UK property research is actually run: sourcing → screening → due diligence → BRRR → bid recommendation.

---

## The Pipeline

```
3,589 raw listings (PropertyData exports + Rightmove + auction portals)
    ↓ deduplication
    2,386 unique postcodes
    ↓ buy-box screening (tenure, type, price band, postcode)
     87 active analyses
    ↓ deep analysis (DUV, costs, refurb, refi exit)
    31 positive leads · 11 negotiation targets · 8 watchlist · 3 rejects
    ↓ auction subset
    30 auction candidates → 12 biddable / 18 rejected on guide price
```

## Data Sources

| Source | Used for |
|--------|----------|
| Rightmove | Active listings, sold house prices (comps) |
| Auction portals | Guide prices, legal packs, auction dates |
| HM Land Registry | Title, tenure, ownership history |
| PropertyData | Screening only — never proof (haircut 10-15% if inflated). Exports: 2,504 unmodernised (Jun) + 350 auction (Jun) + 735 unmodernised (Aug) = 3,589 listings |
| gov.uk | SDLT rates (additional property, post-Apr 2025) |
| RICS / Homeward Legal / Checkatrade | Survey, legal, refurb cost evidence |

## Valuation (DUV/ARV) — 3 levels

1. **Conservative DUV** — cash buyer post-refurb, safe
2. **Base DUV** — used in all calcs, sold-evidence supported
3. **Stretch DUV** — best case, never relied on

**Evidence hierarchy:** same-street solds > nearby solds (0.5mi, 12-18mo) > done-up sold evidence > PropertyData average > asking comparables.

## Underwriting Rules (non-negotiable)

- **Max Offer = DUV − Refurb − Buying Costs**, capped at asking price
- Never bid above asking — undervalued = investigate why
- **ICR ≥ 125%** (annual rent ÷ annual mortgage interest)
- **Stress test:** refi at current BTL rate + 200bps — cashflow must survive
- **6-month ownership rule:** bridge covers purchase → refurb → 6 months → revaluation → offer
- Every cost line carries a proven source link

## Financial Models

- SDLT: HMRC additional-property rates (5% from 1 Apr 2025 in £40k-£125k band)
- Bridge: 50% bridge / 50% cash (standard) or 75% LTV stress at 15% annual
- Refi: 75% LTV BTL interest-only ~5.5%
- BRRR reverse-engineering from ARV → Max Purchase Price
- Bid logic: Guide → Max Offer → Logical Bid (max − £3k buffer) → Target Bid → Ceiling

## Output Format

Excel per property batch: Active Properties | Biddable Auctions | Rejected | Buying Costs | Analysis | Calc Reference | Bid Logic | Market Notes — with color coding (green = proceed, yellow = investigate, red = reject).
