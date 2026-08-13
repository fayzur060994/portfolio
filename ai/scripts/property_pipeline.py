#!/usr/bin/env python
"""
SCALE PIPELINE — BRRR Property Research Agent
Reads CSV with property links, scrapes each via Chrome CDP (bypasses bot-block),
extracts data, computes mortgage-based Max Offer, writes batched Excel + progress log.

Usage:
  python property_pipeline.py --csv input.csv --out 04_Deliverables/ --batch 50 --start 0

CSV format expected: at least one column containing a URL (rightmove/zoopla/onthemarket)
Optional columns: address, postcode, asking (if known) — otherwise scraped.
"""
import os, sys, csv, json, time, re, argparse, subprocess
from urllib.parse import urlparse

BASE = r"C:\Users\User\Desktop\Fayzur\BRRR_Arka_Workspace"
SCRIPTS = os.path.join(BASE, "02_Scripts")
DELIV = os.path.join(BASE, "04_Deliverables")
WORKLOG = os.path.join(BASE, "05_Worklog")

def find_url_col(header):
    for i, h in enumerate(header):
        if h and any(k in h.lower() for k in ["url", "link", "rightmove", "web", "listing"]):
            return i
    # fallback: first column that looks like a URL in row 1
    return None

def scrape(url, wait=4):
    """Use cdp_helper.py to open URL in live Chrome and dump text."""
    py = os.path.join(SCRIPTS, "cdp_helper.py")
    try:
        out = subprocess.run([sys.executable, py, "scrape", url, str(wait)],
                             capture_output=True, text=True, timeout=60)
        return out.stdout
    except Exception as e:
        return f"ERR {e}"

def extract_price(text):
    # Rightmove shows "£110,000" or "£110k"
    m = re.findall(r"£\s?([\d,]+)", text)
    for s in m:
        n = int(s.replace(",", ""))
        if 20000 <= n <= 2000000:
            return n
    return None

def extract_beds(text):
    # Try "X BEDROOMS" or "X Bed" or "X-bed"
    m = re.search(r"(\d)\s*[- ]?\s*bedroom", text, re.I)
    if m: return int(m.group(1))
    m = re.search(r"(\d)\s*[- ]?\s*bed\b", text, re.I)
    if m: return int(m.group(1))
    # Rightmove: "BEDROOMS" heading then later "4 BEDROOMS"
    m = re.search(r"(\d)\s*bedrooms", text, re.I)
    if m: return int(m.group(1))
    return None

def extract_postcode(text):
    # With or without space
    m = re.search(r"\b([A-Z]{1,2}\d{1,2}[A-Z]?\s?\d[A-Z]{2})\b", text)
    if m: return m.group(1).upper().replace(" ", "")
    return None

def sdlt(purchase, additional=True):
    # UK 2026 additional-property bands
    if purchase <= 125000:
        return purchase * 0.05
    elif purchase <= 250000:
        return 125000*0.05 + (purchase-125000)*0.07
    else:
        return 125000*0.05 + 125000*0.07 + (purchase-250000)*0.10

def max_offer_mortgage(duv, asking, refurb, sdlt_v,
                       sol=2492, surv=704, arr=1500, refi_pct=0.01, exit=1500, bm_pct=0.10):
    """Default BTL purchase MORTGAGE model (no bridge)."""
    refurb_total = refurb * 1.15  # +15% contingency
    bm = duv * bm_pct
    refi = duv * refi_pct
    mo = duv - sdlt_v - sol - surv - arr - refurb_total - refi - exit - bm
    return round(mo), round(bm), round(refi)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--csv", required=True)
    ap.add_argument("--out", default=DELIV)
    ap.add_argument("--batch", type=int, default=50)
    ap.add_argument("--start", type=int, default=0)
    ap.add_argument("--limit", type=int, default=0)
    args = ap.parse_args()

    with open(args.csv, encoding="utf-8", errors="ignore") as f:
        reader = csv.reader(f)
        rows = list(reader)
    header = rows[0]
    data = rows[1:]
    uci = find_url_col(header)
    if uci is None:
        # assume last col or col 0
        uci = len(header)-1
    print(f"CSV: {len(data)} rows, URL col = {uci} ({header[uci] if uci < len(header) else '?'})")

    end = args.start + args.batch
    if args.limit: end = min(end, args.start+args.limit)
    slice_rows = data[args.start:end]
    print(f"Processing rows {args.start}..{end-1}")

    results = []
    for i, row in enumerate(slice_rows):
        idx = args.start + i
        if uci >= len(row): continue
        url = row[uci].strip()
        if not url or not url.startswith("http"):
            results.append({"idx": idx, "url": url, "error": "no_url"})
            continue
        print(f"  [{idx}] {url[:80]}...")
        txt = scrape(url)
        if txt.startswith("ERR"):
            results.append({"idx": idx, "url": url, "error": txt})
            time.sleep(2)
            continue
        price = extract_price(txt)
        beds = extract_beds(txt)
        pc = extract_postcode(txt)
        # DUV = price * uplift factor (conservative 1.25 if not known)
        duv = int(price * 1.25) if price else None
        refurb = 15000 if beds and beds >= 3 else 7000
        sdlt_v = sdlt(price) if price else None
        mo, bm, refi = (None, None, None)
        if duv and sdlt_v is not None:
            mo, bm, refi = max_offer_mortgage(duv, price, refurb, sdlt_v)
        results.append({
            "idx": idx, "url": url, "price": price, "beds": beds,
            "postcode": pc, "duv": duv, "refurb": refurb,
            "sdlt": round(sdlt_v) if sdlt_v else None,
            "max_offer": mo, "bm": bm, "refi": refi,
        })
        time.sleep(1.5)  # politeness

    # Write batch Excel
    import openpyxl
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = "Batch"
    cols = ["idx","url","price","beds","postcode","duv","refurb","sdlt","max_offer","bm","refi"]
    ws.append(cols)
    for r in results:
        ws.append([r.get(c) for c in cols])
    outname = f"pipeline_batch_{args.start}_{end-1}.xlsx"
    outpath = os.path.join(args.out, outname)
    wb.save(outpath)
    # Progress log
    logpath = os.path.join(WORKLOG, "pipeline_progress.json")
    prog = {}
    if os.path.exists(logpath):
        prog = json.load(open(logpath))
    prog[str(args.start)] = {"end": end, "out": outname, "n": len(results),
                             "errors": sum(1 for r in results if "error" in r)}
    json.dump(prog, open(logpath, "w"), indent=2)
    print(f"WROTE {outpath} | {len(results)} rows | errors {prog[str(args.start)]['errors']}")

if __name__ == "__main__":
    main()
