"""GitHub Actions'ta calisir: piyasa oncesi / seans / piyasa sonrasi yukselenleri veri/yukselenler.json'a yazar.
Kaynak 1: stockanalysis.com. Kaynak 2: Yahoo chart API (onceki kapanis + son fiyat)."""
import datetime as dt, html, json, re, urllib.request
UA = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) Chrome/130 Safari/537.36"}
def al(u): return urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=30).read().decode("utf-8", "replace")
def temiz(s): return html.unescape(re.sub(r"<[^>]+>", "", s)).strip()
def yahoo(t):
    try:
        r = json.loads(al(f"https://query1.finance.yahoo.com/v8/finance/chart/{t}?range=1d&interval=5m&includePrePost=true"))["chart"]["result"][0]
        m = r["meta"]; kapanislar = [x for x in r["indicators"]["quote"][0].get("close", []) if x is not None]
        return {"onceki_kapanis": m.get("chartPreviousClose"), "seans_fiyati": m.get("regularMarketPrice"),
                "son_fiyat": kapanislar[-1] if kapanislar else None, "seans_zamani_utc": dt.datetime.fromtimestamp(m["regularMarketTime"], dt.timezone.utc).isoformat()}
    except Exception as e:
        return {"hata": str(e)[:120]}
sonuc = {"alindi_utc": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds"), "listeler": {}}
for ad, yol in [("piyasa_oncesi", "premarket/"), ("seans", "gainers/"), ("piyasa_sonrasi", "afterhours/"), ("hafta", "gainers/week/")]:
    try:
        s = al("https://stockanalysis.com/markets/" + yol)
        tarih = re.findall(r"\b(?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec) \d{1,2}, \d{4}[^<]{0,30}", temiz(s))
        tablo = re.search(r"<table.*?</table>", s, re.S).group(0)
        satirlar = [[temiz(c) for c in re.findall(r"<t[hd][^>]*>(.*?)</t[hd]>", tr, re.S)] for tr in re.findall(r"<tr[^>]*>(.*?)</tr>", tablo, re.S)]
        rows = [dict(zip(satirlar[0], r)) for r in satirlar[1:21]]
        for r in rows: r["yahoo"] = yahoo(r.get("Symbol", ""))
        sonuc["listeler"][ad] = {"sayfa_tarihi": tarih[0] if tarih else None, "hisseler": rows}
    except Exception as e:
        sonuc["listeler"][ad] = {"hata": str(e)[:200]}
# Tum seanslarin birlesik listesi: onceki kapanisa gore en cok yukselen en ustte
def sayi(v):
    try: return float(str(v).replace(",", "").replace("$", ""))
    except Exception: return None
adaylar = {}
for ad in ("piyasa_oncesi", "seans", "piyasa_sonrasi"):
    for r in sonuc["listeler"].get(ad, {}).get("hisseler", []):
        y = r.get("yahoo", {}); once = y.get("onceki_kapanis")
        fiyatlar = [f for f in (y.get("son_fiyat"), y.get("seans_fiyati")) if f]
        if not once or not fiyatlar: continue
        sa = [sayi(v) for k, v in r.items() if "Price" in k and sayi(v)]
        uyusan = [f for f in fiyatlar if any(abs(f - x) / x <= 0.10 for x in sa)]
        guncel = fiyatlar[0]
        a = adaylar.setdefault(r.get("Symbol"), {"ticker": r.get("Symbol"), "onceki_kapanis": round(once, 4), "son_fiyat": round(guncel, 4), "yuzde": round((guncel / once - 1) * 100), "iki_kaynak_uyumlu": False, "listeler": []})
        a["listeler"].append(ad); a["iki_kaynak_uyumlu"] = a["iki_kaynak_uyumlu"] or bool(uyusan)
sonuc = {"alindi_utc": sonuc["alindi_utc"], "en_yukselenler": sorted([a for a in adaylar.values() if a["yuzde"] >= 40], key=lambda a: -a["yuzde"]), "listeler": sonuc["listeler"]}
import os; os.makedirs("veri", exist_ok=True)
open("veri/yukselenler.json", "w", encoding="utf-8").write(json.dumps(sonuc, ensure_ascii=False, indent=1))
