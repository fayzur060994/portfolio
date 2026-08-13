#!/usr/bin/env python
"""
refurb_check.py — Real-time-refurb-cost cross-check for BRRR deals.
Loads refurb_cost_db.json (UK 2026 trade averages), computes estimate for a
property, and FLAGS if DB is stale (>30 days) so user knows to re-verify live.

Usage:
  python refurb_check.py --category medium --sqft 900 --postcode L13
  python refurb_check.py --check-file2   # cross-check against File 2 assumptions
"""
import json, os, sys, argparse, datetime

HERE = os.path.dirname(os.path.abspath(__file__))
DB = os.path.join(HERE, "refurb_cost_db.json")

def load_db():
    with open(DB) as f:
        return json.load(f)

def days_since(iso):
    d = datetime.date.fromisoformat(iso)
    return (datetime.date.today() - d).days

def estimate(category, sqft=None):
    db = load_db()
    cat = db[f"{category}_refurb_per_property"]
    lo, hi = cat["total_range"]
    mid = (lo+hi)/2
    note = cat["description"]
    # per-sqm cross-check
    if sqft:
        psm = db["per_sqm_baseline"][category]
        psm_mid = (psm["low"]+psm["high"])/2
        psm_total = psm_mid * sqft
        return mid, lo, hi, note, psm_total
    return mid, lo, hi, note, None

def cross_check_file2():
    """File 2 assumes Medium Refurb main contract = £12,000 (B32)."""
    db = load_db()
    med = db["medium_refurb_per_property"]["total_range"]
    file2_assumed = 12000
    db_mid = (med[0]+med[1])/2
    flag = "OK" if med[0] <= file2_assumed <= med[1] else "REVIEW"
    print(f"File 2 Medium Refurb assumption: £{file2_assumed:,}")
    print(f"DB Medium range: £{med[0]:,} – £{med[1]:,} (mid £{db_mid:,.0f})")
    print(f"VERDICT: {flag}")
    if flag == "REVIEW":
        print("  → File 2 £12k is BELOW DB low. May under-budget refurb.")
    # File 1 assumes £60k medium — clearly a London/heavy number
    print(f"\nFile 1 Medium Refurb (London ex): £60,000 — DB mid £{db_mid:,.0f}")
    print("  → File 1 £60k = 3-4x DB. Liverpool/Wirral deals should NOT use File 1 refurb number.")

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--category", choices=["light","medium"])
    ap.add_argument("--sqft", type=int)
    ap.add_argument("--postcode")
    ap.add_argument("--check-file2", action="store_true")
    args = ap.parse_args()

    db = load_db()
    age = days_since(db["meta"]["last_verified"])
    print(f"REFURB DB last verified: {db['meta']['last_verified']} ({age} days ago)")
    if age > 30:
        print("  ⚠️ STALE — re-verify against live tradesmen quote before using in offer")
    else:
        print("  ✓ Fresh (<30 days)")

    if args.check_file2:
        cross_check_file2()
        return

    if not args.category:
        print("Specify --category light|medium or --check-file2")
        return

    mid, lo, hi, note, psm = estimate(args.category, args.sqft)
    print(f"\nCategory: {args.category} ({note})")
    print(f"Estimate: £{lo:,} – £{hi:,} (mid £{mid:,.0f})")
    if psm:
        print(f"Per-sqm cross-check ({args.sqft}sqft): £{psm:,.0f}")
    if args.postcode:
        print(f"Postcode {args.postcode}: apply Liverpool/Wirral -10-15% regional factor if outside London")

if __name__ == "__main__":
    main()
