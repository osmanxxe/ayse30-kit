# Ofis: patrona yakalanma. Final: bir tek ben çalışıyormuşum.
CFG = dict(ticker="COPR", once="0,61 $", sonra="1,45 $", f0=.612, f1=1.45, yuzde="137", seans="SEANS", donem="31 Aralık seansı, önceki kapanıştan")
S = ["Patronum beni ekrana bakarken yakaladı!", "Ekranda altmış bir sentlik bir hisse vardı.", "Otuz bir Aralık seansında bir dolar kırk beş sent oldu!", "Müdür eğildi: Bu hangi hisse?",
     "Ce O Pe Re, yaklaşık yüzde yüz otuz yedi hareket.", "Bu seans fiyatı, satış fiyatı değil.", "Müdür telefonunu çıkardı: Ben analizleri biyografideki kanaldan okuyorum!",
     "Arkama döndüm, bütün ofis aynı kanaldaymış.", "Meğer burada bir tek ben çalışıyormuşum!", "Sıradaki hisseyi yorumlara yaz."]
BASLAR = {1: 2.5, 2: 4.85, 3: 8.0, 5: 13.45, 6: 15.5, 7: 19.6, 8: 22.35, 9: 24.5}
B, M = "kupmavi", "kupmudur"; MUZIK = [196, 233, 262, 233]; TEMPO = .42
def sahneler():
    o = dict(yer="office", tabela="OFİS")
    return [
     dict(o, yazi="PATRONA YAKALANDIM!", cekim=[dict(kam=C(2.1, 9.6, d2=8.2), sars=1, esya=[TV()], kisi=[A(B, "shock", "cheeks", x=-.55, z=.7), A(M, "angry", "hips", x=.85, z=-.3, ry=-.3, gel=(3.2, -.5), sure=.8)])]),
     dict(o, yazi="EKRANDA 0,61 $ VARDI", cekim=[dict(kam=C(2.2, 9.0), esya=[TV(.6)], kisi=[A(B, "sly", "point", x=-.95, z=.2, ry=.4, konus=True)])]),
     dict(o, yazi="BİR SEANSTA 1,45 $!", cekim=[dict(kam=C(2.3, 9.0), flas=1, esya=[TV(.6)], kisi=[A(B, "shock", "up", x=-.95, z=.2, ry=.3)]), dict(kam=C(2.2, 6.2, d2=5.4), sars=1, esya=[TV(1.6)], kisi=[A(B, "shock", "cheeks", konus=True)])]),
     dict(o, yazi="BU HANGİ HİSSE?", cekim=[dict(kam=C(2.3, 7.4, d2=6.2), esya=[TV()], kisi=[A(M, "sly", "think", x=.5, z=.3, ry=-.3, konus=True), A(B, "shock", "down", x=-.75, z=.1, ry=.5)])]),
     dict(o, yazi="COPR", cekim=[dict(kam=C(2.45, 9.8, d2=9.4), flas=1, sars=1, kisi=[A(B, "happy", "arms", x=-.8), A(M, "shock", "cheeks", x=.8)]), dict(kam=C(2.3, 9.4), kisi=[A(B, "idle", "point", x=0, konus=True)])]),
     dict(o, yazi="KANAL BİYOGRAFİDE", cekim=[dict(kam=C(2.3, 7.2, d2=6.6), kisi=[A(M, "sly", "tel", item="phone", x=-.1, ry=-.2, konus=True)]), dict(kam=C(2.1, 9.4), kisi=[A(M, "happy", "tel", item="phone", x=.75, ry=-.3, konus=True), A(B, "shock", "down", x=-.75, ry=.4)])]),
     dict(o, yazi="BÜTÜN OFİS ORADAYMIŞ!", cekim=[dict(kam=C(2.1, 7.0, d2=6.4), bas=0, kisi=[A(B, "shock", "down", ry=-.9, konus=True)]), dict(kam=C(1.9, 11.4, d2=10.4), bas=.38, sars=1, kisi=[A("kupanne", "happy", "tel", item="phone", x=-1.35, z=.1), A("kupark", "happy", "tel", item="phone", x=-.05, z=-.5), A("kupsevgili", "happy", "tel", item="phone", x=1.3, z=.1)])]),
     dict(o, yazi="BİR TEK BEN ÇALIŞIYORMUŞUM!", cekim=[dict(kam=C(2.3, 6.4, d2=4.9), kisi=[A(B, "flat", "down", konus=True)]), dict(kam=C(2.1, 9.8), kisi=[A(B, "sad", "shrug", x=-.7, konus=True), A(M, "happy", "wave", x=.85, z=-.2)])]),
    ]
