# AI Automation Scripts — UK Property Research Stack

Real scripts used to run the BRRR screening pipeline for Bricks Builder Ltd.
Built with Python + Chrome CDP (remote debugging) to bypass bot-blocking on listing portals.

## Pipeline

```
rightmove_scraper.py   → pull active listings (Chrome CDP)
property_pipeline.py   → raw → dedupe → buy-box screen → analyse
rank.py                → rank candidates by BRRR score
refurb_check.py        → refurb tier + cost estimate vs evidence DB
audit_engine.py        → verify every cost line has a proven source
build_workbook.py      → colour-coded Excel per batch (green/yellow/red)
```

## Key Techniques

| Technique | Where |
|-----------|-------|
| Chrome remote debugging (localhost:9222) via `cdp_helper.py` | scrape Rightmove without blocks |
| Cross-check gate (`crosscheck_gate.py`) | methodology vs template consistency |
| `refurb_cost_db.json` | UK 2026 refurb tiers, verified against J Scott |
| Formula verification (`verify_formulas.py`) | SDLT bands, Max Offer = DUV − Refurb − Costs |

## Operating Manual

See `OPERATING_MANUAL.md` for the full workspace procedure:
research → scripts → book library → deliverables → worklog → daily → templates.

> Result: 3,589 listings screened → 2,386 unique postcodes → 12 biddable.
> Time per property screening dropped 165min → 55min (−67%) via prompt + pipeline iteration.
