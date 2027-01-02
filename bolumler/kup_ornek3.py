# Kıskançlık: gece gece kime bakıyorsun. Final: roller değişir.
CFG = dict(ticker="VIVK", once="0,56 $", sonra="0,97 $", f0=.559, f1=.973, yuzde="74", seans="SEANS", donem="31 Aralık seansı, önceki kapanıştan")
S = ["Sevgilim telefonumu eline aldı!", "Gece gece kime bakıyorsun, dedi.", "Hisseye! Elli altı sentti, otuz bir Aralık seansında doksan yedi sent oldu!", "İnanmadı: Adı ne onun?",
     "Ve İ Ve Ke, yaklaşık yüzde yetmiş dört hareket.", "Bu seans fiyatı, satış fiyatı değil.", "Biyografideki kanalı gösterdim: Analizler orada paylaşılıyor.",
     "Kanalı açtı, bir saat hiç konuşmadı.", "Şimdi ben soruyorum: Gece gece kime bakıyorsun?", "Sıradaki hisseyi yorumlara yaz."]
K, E = "kuppembe", "kupsevgili"; MUZIK = [262, 330, 294, 349]; TEMPO = .46
def sahneler():
    s = dict(yer="salon")
    return [
     dict(s, yazi="TELEFONUMU ELİNE ALDI!", cekim=[dict(kam=C(2.1, 9.4, d2=7.9), sars=1, kisi=[A(K, "shock", "cheeks", x=-.75, z=.3), A(E, "sly", "tel", item="phone", x=.75, ry=-.2)])]),
     dict(s, yazi="KİME BAKIYORSUN SEN?", cekim=[dict(kam=C(2.4, 6.8, d2=5.8), kisi=[A(E, "angry", "tel", item="phone", ry=-.15, konus=True)])]),
     dict(s, yazi="0,56 $ OLDU 0,97 $!", cekim=[dict(kam=C(2.2, 7.0, d2=6.4), bas=0, kisi=[A(K, "shock", "shrug", konus=True)]), dict(kam=C(2.3, 9.2), bas=.25, flas=1, esya=[TV(.6, 2.8, -.9)], kisi=[A(K, "happy", "point", x=-.95, z=.3, ry=.4, konus=True)])]),
     dict(s, yazi="ADI NE ONUN?", cekim=[dict(kam=C(2.1, 9.0, d2=7.8), kisi=[A(E, "angry", "hips", x=.75, ry=-.5, konus=True), A(K, "flat", "down", x=-.75, ry=.5)])]),
     dict(s, yazi="VIVK", cekim=[dict(kam=C(2.45, 9.8, d2=9.4), flas=1, sars=1, kisi=[A(K, "happy", "arms", x=-.8), A(E, "shock", "cheeks", x=.8)]), dict(kam=C(2.3, 9.4), kisi=[A(K, "idle", "point", konus=True)])]),
     dict(s, yazi="KANAL BİYOGRAFİDE", cekim=[dict(kam=C(2.1, 9.2, d2=8.4), kisi=[A(K, "happy", "tel", item="phone", x=-.75, ry=.3, konus=True), A(E, "idle", "think", x=.75, ry=-.5)])]),
     dict(s, yazi="BİR SAAT HİÇ KONUŞMADI", cekim=[dict(kam=C(2.4, 6.8, d2=6.0), kisi=[A(E, "happy", "tel", item="phone")]), dict(kam=C(2.1, 9.6, d2=9.0), kisi=[A(E, "happy", "tel", item="phone", x=.7), A(K, "flat", "hips", x=-.8, ry=.5)])]),
     dict(s, yazi="ŞİMDİ BEN SORUYORUM!", cekim=[dict(kam=C(2.2, 8.2, d2=6.8), sars=1, kisi=[A(K, "angry", "hips", x=-.65, z=.3, ry=.4, konus=True), A(E, "shock", "tel", item="phone", x=.8, ry=-.3)]), dict(kam=C(2.1, 9.8), kisi=[A(K, "sly", "point", x=-.75, konus=True), A(E, "sad", "shrug", x=.8)])]),
    ]
