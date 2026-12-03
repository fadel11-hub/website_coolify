"""Data dummy Google Ads. Jalankan: python generate.py"""
import csv, json, random
from datetime import date, timedelta
from pathlib import Path

random.seed(7)
ROOT = Path(__file__).parent
START = date(2026, 6, 1)
DAYS = [START + timedelta(i) for i in range(183)]  # s.d. 30 Nov 2026

# (campaign, type, ad_group, keyword, match, impr/hari, CTR, CPC, CVR, nilai konversi, quality score)
E = []
def add(c, t, g, kws, impr, ctr, cpc, cvr, aov):
    for kw, match in kws:
        k = random.uniform(.6, 1.4)
        E.append((c, t, g, kw, match, impr*k, ctr*random.uniform(.8,1.2), cpc*random.uniform(.8,1.25),
                  cvr*random.uniform(.6,1.4), aov, random.randint(5,10) if kw else None))
add("Search - Brand","Search","Nama Brand",[("tokokita","Exact"),("tokokita official","Phrase"),("promo tokokita","Phrase")],700,.12,900,.07,260000)
add("Search - Generic","Search","Sepatu",[("sepatu sneakers pria","Phrase"),("sepatu lari murah","Broad"),("beli sepatu online","Broad"),("sepatu wanita terbaru","Phrase")],1500,.04,2600,.028,320000)
add("Search - Generic","Search","Tas",[("tas ransel laptop","Phrase"),("tas selempang pria","Exact"),("tas kerja wanita","Broad")],1100,.038,2100,.025,240000)
add("Search - Competitor","Search","Kompetitor",[("toko sepatu terdekat","Broad"),("marketplace fashion","Broad")],800,.022,3400,.012,230000)
add("Performance Max","Performance Max","Semua Produk",[("","")],32000,.014,1500,.024,290000)
add("Display - Remarketing","Display","Pengunjung 30 Hari",[("","")],45000,.005,900,.015,250000)
add("YouTube - Awareness","Video","Minat Fashion",[("","")],38000,.004,1300,.004,220000)

DEV = {"Mobile":(.68,1.0,.85), "Desktop":(.27,1.08,1.35), "Tablet":(.05,.9,.8)}  # porsi, CPC, CVR
def count(x): return int(x) + (random.random() < x - int(x))  # pembulatan acak
rows = []
for i, d in enumerate(DAYS):
    season = (1 + .25*i/len(DAYS)) * (.85 if d.weekday() >= 5 else 1)
    promo = 1.7 if (d.month, d.day) in {(9,9),(10,10),(11,11)} else 1
    for n, (c,t,g,kw,m,impr,ctr,cpc,cvr,aov,qs) in enumerate(E):
        for dev,(share,cm,vm) in DEV.items():
            im = count(impr*share*season*(1.3 if promo>1 else 1)*random.uniform(.75,1.25))
            cl = count(im*ctr*random.uniform(.8,1.2))
            cost = round(cl*cpc*cm*random.uniform(.85,1.15))
            cv = min(cl, count(cl*cvr*vm*promo*random.uniform(.6,1.4)))
            val = round(cv*aov*random.uniform(.85,1.15))
            rows.append([i, n, dev, im, cl, cost, cv, val])

ents = [dict(campaign=e[0], type=e[1], adGroup=e[2], keyword=e[3], match=e[4], qs=e[10]) for e in E]
(ROOT/"public/data.js").write_text("window.ADS=" + json.dumps(
    dict(dates=[d.isoformat() for d in DAYS], entities=ents, rows=rows), separators=(",",":")) + ";")
with open(ROOT/"google_ads_daily.csv","w",newline="") as f:
    w = csv.writer(f)
    w.writerow("date campaign campaign_type ad_group keyword match_type quality_score device impressions clicks cost conversions conversion_value".split())
    for i,n,dev,*v in rows:
        e = ents[n]
        w.writerow([DAYS[i], e["campaign"], e["type"], e["adGroup"], e["keyword"], e["match"], e["qs"], dev, *v])
print(len(rows), "baris")
