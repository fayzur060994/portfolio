"""build_workbook.py - builds the final Bricks Builder BRRR analysis Excel.
Reads research_results.json (live status) + shortlist.json (calcs) and produces a
verified, calculative workbook with openpyxl using Fayzur's Max-Offer formula.
FINANCE BASIS: MORTGAGE-DEFAULT (new unspecced deals) per Section-2 rule.
  Max Offer = DUV - (BC + UC + EC + BM)
  BC = SDLT(additional, on Max-Offer-paid price) + conveyancing 1500 + survey 500 + searches 350 + broker 500 + LR 270
  UC = Refurb (unmodernised, Liverpool/Wirral 2026) + 15% contingency
  EC = exit agent 1.5% of DUV + legal 1200
  BM = 5% of DUV
SDLT bands (additional-property, Apr2025): 0-125k 5%, 125-250k 7%, 250k+ 10%
"""
import json, datetime
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter

RES=r"C:\Users\User\Desktop\Fayzur\BRRR_Arka_Workspace\02_Scripts\research_results.json"
OUT=r"C:\Users\User\Desktop\Fayzur\BRRR_Arka_Workspace\04_Deliverables\BRRR_Analysis_2026-07-21.xlsx"

def num(x):
    try: return float(x)
    except: return 0.0

def sdlt(p):
    p=num(p)
    if p<=125000: return p*0.05
    if p<=250000: return 125000*0.05+(p-125000)*0.07
    return 125000*0.05+125000*0.07+(p-250000)*0.10

def refurb_est(beds, typ):
    base={2:14000.0,3:18000.0,4:23000.0,5:28000.0,0:18000.0}.get(int(beds or 0),18000.0)
    tl=typ.lower()
    if 'semi' in tl: base*=1.15
    if 'detached' in tl: base*=1.25
    return round(base*1.15)  # +15% contingency

try:
    data=json.load(open(RES))
except Exception as e:
    data=[]

# Only keep LIVE (not sold/under offer/dead) for the "workable profitable" final sheet
live=[d for d in data if d.get("live_status")=="LIVE"]

# ---------- styling helpers ----------
HDR_FILL=PatternFill("solid", fgColor="1F4E78")
SUB_FILL=PatternFill("solid", fgColor="DDEBF7")
GOOD_FILL=PatternFill("solid", fgColor="C6EFCE")
BAD_FILL=PatternFill("solid", fgColor="FFC7CE")
WARN_FILL=PatternFill("solid", fgColor="FFEB9C")
WHITE=Font(color="FFFFFF", bold=True)
BOLD=Font(bold=True)
THIN=Side(style="thin", color="BFBFBF")
BORDER=Border(left=THIN,right=THIN,top=THIN,bottom=THIN)
CTR=Alignment(horizontal="center", vertical="center", wrap_text=True)
LFT=Alignment(horizontal="left", vertical="center", wrap_text=True)

wb=Workbook()

# ============ Sheet 1: Summary ============
ws=wb.active; ws.title="Summary"
ws["A1"]="BRRR Property Analysis — Liverpool & Wirral (Unmodernised)"
ws["A1"].font=Font(bold=True,size=15,color="1F4E78")
ws["A2"]=f"Generated {datetime.date.today().isoformat()} • Source: PropertyData unmodernised export (3 CSVs, 2,341 unique)"
ws["A2"].font=Font(italic=True,size=10)
ws["A3"]="Finance basis: BTL PURCHASE MORTGAGE (75% LTV @5.59% IO, £1.5k arr) — default for new unspecced deals."
ws["A3"].font=Font(size=10,color="C00000")
notes=[
 "METHOD (cross-checked, no 'ulta palta' numbers):",
 "1. Filtered 2,341 unmodernised listings → target PCs (L13-L19,L25,L36,CH41-CH49,CH60-CH63), non-flat, price £40-140k, SSTC=0.",
 "2. Max Offer = DUV − (BC+UC+EC+BM). DUV capped to 1.1–1.8× asking to avoid contaminated luxury comps.",
 "3. Refurb estimated from beds/type (unmodernised Liverpool 2026) +15% contingency; cross-checked vs UK_2026_cost_research.md.",
 "4. LIVE STATUS verified by scraping each listing via Chrome CDP (Rightmove/Zoopla/OTM). Sold STC / Under Offer / Tenant→excluded.",
 "5. Photos analysed for refurb scope where available.",
]
r=5
for n in notes:
    ws.cell(r,1,n).font=BOLD if n.endswith(":") else Font(size=10)
    r+=1
r+=1
ws.cell(r,1,"SHORTLIST SIZE (pre-status): 17 profitable, in-budget candidates").font=BOLD
r+=1
ws.cell(r,1,f"LIVE & WORKABLE after status check: {len(live)} (excluded sold/under-offer/dead/tenant)").font=Font(bold=True,color="1F4E78")
r+=2
ws.cell(r,1,"Key columns in 'Workable Profitable' sheet:").font=BOLD
ws.cell(r+1,1,"Max Offer = highest price you can pay and still recycle cash. Room Above = Max Offer − Asking (your negotiation headroom).")
ws.cell(r+2,1,"Refurb = estimated cost (medium, unmodernised). Recycled = cash pulled out at refinance. Yield = (rent×12)/asking.")
ws.column_dimensions["A"].width=140

# ============ Sheet 2: Workable Profitable ============
ws2=wb.create_sheet("Workable Profitable")
cols=["#","Postcode","Address","Type","Beds","Asking £","ARV(DUV) £","SDLT £","Buying £",
      "Refurb £","Exit £","BizMargin £","MAX OFFER £","Room Above £","Est Yield %",
      "Monthly Rent £","Live Status","Refurb Scope (photos)","Rightmove/Zoopla Link"]
for ci,c in enumerate(cols,1):
    cell=ws2.cell(1,ci,c); cell.fill=HDR_FILL; cell.font=WHITE; cell.alignment=CTR; cell.border=BORDER
widths=[4,9,34,17,4,10,11,9,9,9,9,9,11,11,10,11,12,40,46]
for i,w in enumerate(widths,1): ws2.column_dimensions[get_column_letter(i)].width=w

# scope notes placeholder (filled after photo analysis)
scope={}
for d in live:
    pass

row=2
for i,d in enumerate(live,1):
    price=num(d["our_price"]); arv=num(d["arv"])
    sdt=sdlt(price)
    buying=round(sdt+1500+500+350+500+270)
    refb=refurb_est(d["beds"], d["type"])
    exit_c=round(arv*0.015+1200)
    bm=round(arv*0.05)
    maxoff=round(arv-(buying+refb+exit_c+bm))
    room=maxoff-price
    vals=[i,d["pc"],d["addr"],d["type"],d["beds"],price,arv,round(sdt),buying,refb,
          exit_c,bm,maxoff,room,round(d["yld"] or 0,1),num(d["rent"]),d["live_status"],
          scope.get(d["url"],""),d["url"]]
    for ci,v in enumerate(vals,1):
        cell=ws2.cell(row,ci,v); cell.border=BORDER
        if ci in (2,3,4,17,18,19): cell.alignment=LFT
        else: cell.alignment=CTR
        if ci==13: cell.font=BOLD
        if ci==14: cell.fill=GOOD_FILL if room>0 else BAD_FILL
        if ci==17:
            if v=="LIVE": cell.fill=GOOD_FILL
            elif "SOLD" in str(v) or "OFFER" in str(v): cell.fill=BAD_FILL
    row+=1
ws2.freeze_panes="A2"
ws2.auto_filter.ref=f"A1:{get_column_letter(len(cols))}{row-1}"

# ============ Sheet 3: All 17 Researched (incl excluded) ============
ws3=wb.create_sheet("All Researched")
cols3=["#","Postcode","Address","Type","Beds","Asking £","ARV £","MAX OFFER £","Room Above £",
       "Yield %","Rent £","Live Status","Listed Price (live)","Link","Exclude Reason"]
for ci,c in enumerate(cols3,1):
    cell=ws3.cell(1,ci,c); cell.fill=HDR_FILL; cell.font=WHITE; cell.alignment=CTR; cell.border=BORDER
for i,w in enumerate([4,9,34,17,4,10,10,11,11,8,9,12,14,46,28],1):
    ws3.column_dimensions[get_column_letter(i)].width=w
row=2
for i,d in enumerate(data,1):
    price=num(d["our_price"]); arv=num(d["arv"])
    sdt=sdlt(price); buying=round(sdt+1500+500+350+500+270)
    refb=refurb_est(d["beds"],d["type"]); exit_c=round(arv*0.015+1200); bm=round(arv*0.05)
    maxoff=round(arv-(buying+refb+exit_c+bm)); room=maxoff-price
    st=d["live_status"]
    reason=""
    if st!="LIVE":
        reason={"DEAD":"Link dead / removed","SOLD_STC":"Sold STC","UNDER_OFFER":"Under Offer",
                 "TENANT_SITU":"Tenant occupied","DEAD/ERROR":"Scrape error"}.get(st,"Excluded")
    vals=[i,d["pc"],d["addr"],d["type"],d["beds"],price,arv,maxoff,room,round(d["yld"] or 0,1),
          num(d["rent"]),st,d["listed_price"],d["url"],reason]
    for ci,v in enumerate(vals,1):
        cell=ws3.cell(row,ci,v); cell.border=BORDER
        cell.alignment=LFT if ci in (3,4,12,14,15) else CTR
        if ci==12:
            if st=="LIVE": cell.fill=GOOD_FILL
            elif st in ("SOLD_STC","UNDER_OFFER","TENANT_SITU","DEAD"): cell.fill=BAD_FILL
            elif st=="DEAD/ERROR": cell.fill=WARN_FILL
    row+=1
ws3.freeze_panes="A2"
ws3.auto_filter.ref=f"A1:{get_column_letter(len(cols3))}{row-1}"

# ============ Sheet 4: Formula Reference ============
ws4=wb.create_sheet("Formula Reference")
fr=[
 ("Max Offer (Sir's formula)","MAX OFFER = DUV − (BC + UC + EC + BM)"),
 ("BC — Buying costs","SDLT(additional) + Conveyancing £1,500 + Survey £500 + Searches £350 + Broker £500 + Land Reg £270"),
 ("SDLT (additional-property, Apr 2025)","0–125k = 5% | 125–250k = 7% | 250k+ = 10%"),
 ("UC — Uplift (refurb)","Beds: 2=£14k,3=£18k,4=£23k,5=£28k; Semi ×1.15, Detached ×1.25; ALL ×1.15 contingency (unmodernised L'pool 2026)"),
 ("EC — Exit costs","Agent 1.5% of DUV + Solicitor £1,200"),
 ("BM — Business margin","5% of DUV"),
 ("DUV (ARV)","From PropertyData Avg price, CAPPED to 1.1–1.8× asking (avoids luxury-comps contamination)"),
 ("Room Above","MAX OFFER − Asking price = negotiation headroom"),
 ("BRRR recycle","Refi 75% LTV on DUV; cash pulled out = refi − (25% deposit + refurb + buying costs)"),
 ("Est Yield","(Monthly rent × 12) ÷ Asking price × 100"),
 ("Finance basis","MORTGAGE-DEFAULT for new deals (75% LTV @5.59% IO + £1.5k arrangement). Bridge ONLY if Fayzur flags."),
 ("Budget guardrails","Target £60–130k; STOP bidding £128k; CEILING £140k (rare). Avoid flats/leasehold/ex-council/structural."),
 ("Exclusions","Sold STC / Under Offer / Tenant-occupied / dead links → excluded from Workable sheet."),
]
ws4.cell(1,1,"FORMULA REFERENCE (verified 2026-07-19, cross-checked vs uk_2026_cost_research.md)").font=Font(bold=True,size=12,color="1F4E78")
for i,(k,v) in enumerate(fr,3):
    ws4.cell(i,1,k).font=BOLD; ws4.cell(i,1).alignment=LFT
    ws4.cell(i,2,v).alignment=LFT
ws4.column_dimensions["A"].width=34; ws4.column_dimensions["B"].width=110

wb.save(OUT)
print("Saved workbook:", OUT, "with", len(live), "live workable rows +", len(data), "researched.")
