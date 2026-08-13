import csv, re
from collections import Counter

rows=[]
with open(r"C:\Users\User\Desktop\Fayzur\BRRR_Arka_Workspace\02_Scripts\filtered_candidates.csv",encoding='utf-8') as f:
    rows=list(csv.DictReader(f))

def num(x):
    try: return float(x)
    except: return None

# Build direct listing URLs
def direct(r):
    u=(r['URL'] or '').strip().lower()
    m=re.search(r'outbound/(rightmove|zoopla|otm)/(\d+)', u)
    if not m: return None, None
    plat,pid=m.group(1),m.group(2)
    if plat=='rightmove': return 'rightmove', f"https://www.rightmove.co.uk/properties/{pid}.html"
    if plat=='zoopla':    return 'zoopla',    f"https://www.zoopla.co.uk/for-sale/details/{pid}"
    if plat=='otm':       return 'otm',       f"https://www.onthemarket.com/details/{pid}"
    return None,None

# Profit scoring:
# Max Offer (mortgage basis, BRRR): 
#   DUV = refurbished value (use Avg price as proxy for refurbished ARV; conservative: if no avg, skip)
#   Finance = BTL purchase mortgage 75% LTV @5.59% IO, ~£1.5k arrangement
# But for a clean rank we use the File-1 formula style: MAX OFFER = DUV - (BC + UC + EC + BM)
# Where:
#   BC = Buying costs: SDLT(additional) + conveyancing(£1500) + surveys(£500) + searches(£350) + broker(£500) + LR(£270)
#   UC = Uplift cost = Refurb (estimate)
#   EC = Exit costs: agent 1.5% + legals £1200  (for the refinance/exit we consider selling)
#   BM = Business Margin 5% of DUV
# Refurb estimate: tiered by £/sqm & type. We'll estimate per-property from £/sqm and condition=unmodernised.
#   Light/medium: use £/sqm * area? We don't have area. Use price->size proxy: size = price / (avg £/sqm) if present.
#   Simpler: refurb = function of bedrooms & type as per File2 tiers but Liverpool-2026:
#     Light: £6k; Medium: £15k; Full: £30k. We'll pick Medium default for "unmodernised" (needs medium), add 15% contingency.
# Actually unmodernised usually = medium-full. We use Medium £15k +15% = £17.25k baseline, scale by beds.

def sdlt(p):
    if p<=125000: return p*0.05
    if p<=250000: return 125000*0.05+(p-125000)*0.07
    return 125000*0.05+125000*0.07+(p-250000)*0.10

scored=[]
for r in rows:
    price=num(r['Price']); avg=num(r['Avg price']); rent=num(r['Avg rent (pm)'])
    beds=int(num(r['Bedrooms']) or 0); sqm=num(r['Avg £/sqm'])
    if not price: continue
    if not avg: continue  # need ARV proxy to compute Max Offer
    # estimate area
    area = price/sqm if (sqm and sqm>0) else None
    # refurb estimate (medium for unmodernised, Liverpool 2026)
    refurb = {2:13000,3:17000,4:21000,5:25000}.get(beds, 17000)
    refurb *= 1.15  # contingency
    # buying costs
    bc = sdlt(price) + 1500 + 500 + 350 + 500 + 270
    uc = refurb
    ec = avg*0.015 + 1200
    bm = avg*0.05
    maxoffer = avg - (bc+uc+ec+bm)
    # margin over asking
    room_above = maxoffer - price
    # yield from rent & price
    yld = (rent*12/price*100) if rent else None
    plat,dl = direct(r)
    scored.append({
        'pc':r['Postcode'],'town':r['Town'],'addr':r['Address'],'type':r['Type'],
        'beds':beds,'price':price,'avg':avg,'rent':rent,'yld':yld,'sqm':sqm,
        'area':round(area) if area else None,'maxoffer':round(maxoffer),
        'room_above':round(room_above),'refurb':round(refurb),'sdlt':round(sdlt(price)),
        'plat':plat,'url':dl,'days':r['Days']
    })

# Rank: prefer positive room_above, decent yield, price<=128k
scored=[s for s in scored if s['room_above']>0]
scored.sort(key=lambda s:(-s['room_above'], -(s['yld'] or 0), s['price']))
print("Candidates with positive room_above (MaxOffer>price):", len(scored))
print("\nTOP 25 by room_above:")
print(f"{'PC':<8}{'Type':<18}{'B':<2}{'Price':>8}{'ARV':>8}{'MaxOff':>8}{'Room+':>8}{'Yld':>6}{'Rent':>6}{'Plat':<10}")
for s in scored[:25]:
    print(f"{s['pc']:<8}{s['type'][:16]:<18}{s['beds']:<2}{s['price']:>8.0f}{s['avg']:>8.0f}{s['maxoffer']:>8.0f}{s['room_above']:>8.0f}{(s['yld'] or 0):>6.1f}{s['rent']:>6.0f}{s['plat']:<10}")
