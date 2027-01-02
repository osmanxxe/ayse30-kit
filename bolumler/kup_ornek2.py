# Gece mutfak: hırsız sandım, dedem çıktı. Final: nine arkada.
CFG = dict(ticker="APVO", once="1,40 $", sonra="2,73 $", f0=1.395, f1=2.7266, yuzde="95", seans="SEANS", donem="31 Aralık seansı, önceki kapanıştan")
S = ["Gece üçte mutfaktan bir ses geldi!", "Terliği kaptım, karanlıkta bir ekran parlıyordu.", "Bir dolar kırk sentlik hisse, otuz bir Aralık seansında iki dolar yetmiş üç sent olmuş!", "Peki bu hangi hisse?",
     "A Pe Ve O, yaklaşık yüzde doksan beş hareket.", "Bu seans fiyatı, satış fiyatı değil.", "Işığı açtım: Dedem biyografideki kanaldan analiz okuyormuş!",
     "Terliği bıraktım, yanına oturdum.", "Dedem fısıldadı: Sakın ninene söyleme! Ninem tam arkamızdaydı.", "Sıradaki hisseyi yorumlara yaz."]
B, D, N = "kupturuncu", "kupdede", "kupnine"; MUZIK = [110, 117, 110, 131]; TEMPO = .5
def sahneler():
    k = dict(yer="kitchen"); G = dict(kind="glow", x=1.0, y=2.4, z=.8, i=9); O = dict(kind="glow", x=-.6, y=3.2, z=2.6, color="#ffb36b", i=9)
    return [
     dict(k, yazi="GECE 3, MUTFAKTA SES VAR!", cekim=[dict(kam=C(2.1, 9.4, d2=7.6), gece=True, sars=1, esya=[G, O], kisi=[A(B, "shock", "cheeks", x=-.1, z=.3)])]),
     dict(k, yazi="TERLİĞİ KAPTIM", cekim=[dict(kam=C(2.3, 9.0), gece=True, esya=[G, O], kisi=[A(B, "angry", "one", item="slipper", x=-.1, z=.5, konus=True)]), dict(kam=C(2.3, 9.2), gece=True, esya=[TV(.55, 2.6, -.9), G, O], kisi=[A(B, "shock", "one", item="slipper", x=-1.0, z=.7, ry=.6, gel=(-2.8, 1.0), sure=.9)])]),
     dict(k, yazi="1,40 $ OLMUŞ 2,73 $!", cekim=[dict(kam=C(2.4, 8.6, d2=7.6, x2=.25), gece=True, flas=1, esya=[TV(.5, 2.7, -.6), G, O], kisi=[A(B, "shock", "down", x=-1.05, z=.5, ry=.7)]), dict(kam=C(2.2, 6.2, d2=5.2), gece=True, sars=1, esya=[G, O], kisi=[A(B, "shock", "cheeks", konus=True)])]),
     dict(k, yazi="PEKİ HANGİ HİSSE?", cekim=[dict(kam=C(2.3, 6.6, d2=5.8), gece=True, esya=[G, O], kisi=[A(B, "sly", "think", konus=True)])]),
     dict(k, yazi="APVO", cekim=[dict(kam=C(2.45, 9.8, d2=9.4), flas=1, sars=1, gece=True, esya=[G, O], kisi=[A(B, "shock", "arms")]), dict(kam=C(2.3, 9.4), gece=True, esya=[G, O], kisi=[A(B, "idle", "point", konus=True)])]),
     dict(k, yazi="DEDEM KANALI BULMUŞ!", cekim=[dict(kam=C(2.1, 9.4, d2=8.6), bas=0, flas=1, sars=1, kisi=[A(D, "shock", "tel", item="phone", x=.75, ry=-.3), A(B, "shock", "one", item="slipper", x=-.8, ry=.4)]), dict(kam=C(2.2, 7.2, d2=6.4), bas=.4, kisi=[A(D, "happy", "tel", item="phone", ry=-.15)])]),
     dict(k, yazi="TERLİK YERE, BEN YANINA", cekim=[dict(kam=C(2.1, 9.2, d2=8.2), kisi=[A(D, "happy", "tel", item="phone", x=.65, ry=-.35), A(B, "happy", "down", x=-.65, ry=.4, gel=(-2.6, .6), sure=.9)])]),
     dict(k, yazi="SAKIN NİNENE SÖYLEME!", cekim=[dict(kam=C(2.2, 8.0, d2=7.6), bas=0, kisi=[A(D, "sly", "think", x=.6, ry=-.5, konus=True), A(B, "sly", "down", x=-.65, ry=.4)]), dict(bas=.42, yazi="NİNEM ARKAMIZDAYMIŞ!", kam=C(2.25, 10.2, d2=9.4), sars=1, flas=1, kisi=[A(N, "angry", "one", item="slipper", x=.05, z=-.9, y=.35), A(D, "shock", "cheeks", x=1.0, z=.5), A(B, "shock", "cheeks", x=-1.0, z=.5)]), dict(kam=C(2.25, 9.4, d2=9.0), kisi=[A(N, "angry", "one", item="slipper", x=.05, z=-.9, y=.35), A(D, "shock", "cheeks", x=1.0, z=.5), A(B, "shock", "cheeks", x=-1.0, z=.5)])]),
    ]
