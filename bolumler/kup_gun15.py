# Pazar: pazarcı domates fırlattı. Final: domatesler çürümüş.
CFG = dict(ticker="COPR", once="0,61 $", sonra="1,55 $", f0=.612, f1=1.55, yuzde="153", seans="SEANS", donem="31 Aralık seansı, önceki kapanıştan")
S = ["Pazarcı bana domates fırlattı!", "Telefonda altmış bir sentlik bir hisse vardı.", "Otuz bir Aralık seansında bir dolar elli beş sent oldu!", "Pazarcı eğilip sordu: Bu hangi hisse?",
     "Ce O Pe Re, yaklaşık yüzde yüz elli üç hareket.", "Bu seans fiyatı, satış fiyatı değil.", "Pazarcı telefonunu kaldırdı: Ben analizleri biyografideki kanaldan okuyorum!",
     "Arkama döndüm, bütün pazar aynı kanaldaymış.", "Pazarcı fısıldadı: Sabahtan beri ekrandaydım, domatesler çürüdü!", "Sıradaki hisseyi yorumlara yaz."]
B, D = "kupmavi", "kupdede"; MUZIK = [220, 262, 294, 262]; TEMPO = .44
def sahneler():
    o = dict(yer="market", tabela="PAZAR")
    return [
     dict(o, yazi="DOMATES UÇTU!", cekim=[dict(kam=C(2.1, 9.6, d2=8.2), sars=1, kisi=[A(B, "shock", "cheeks", x=-.55, z=.7), A(D, "angry", "hips", x=.85, z=-.3, ry=-.3, gel=(3.2, -.5), sure=.8)]), dict(kam=C(2.2, 5.6, d2=4.8), bas=.5, kisi=[A(B, "shock", "cheeks", konus=True)])]),
     dict(o, yazi="TELEFONDA 0,61 $ VARDI", cekim=[dict(kam=C(2.2, 9.0), esya=[TV(.6)], kisi=[A(B, "sly", "point", x=-.95, z=.2, ry=.4, konus=True)])]),
     dict(o, yazi="BİR SEANSTA 1,55 $!", cekim=[dict(kam=C(2.3, 9.0), flas=1, esya=[TV(.6)], kisi=[A(B, "shock", "up", x=-.95, z=.2, ry=.3)]), dict(kam=C(2.2, 6.2, d2=5.4), sars=1, esya=[TV(1.6)], kisi=[A(B, "shock", "cheeks", konus=True)])]),
     dict(o, yazi="BU HANGİ HİSSE?", cekim=[dict(kam=C(2.3, 7.4, d2=6.2), esya=[TV()], kisi=[A(D, "sly", "think", x=.5, z=.3, ry=-.3, konus=True), A(B, "shock", "down", x=-.75, z=.1, ry=.5)])]),
     dict(o, yazi="COPR", cekim=[dict(kam=C(2.45, 9.8, d2=9.4), flas=1, sars=1, kisi=[A(B, "happy", "arms", x=-.8), A(D, "shock", "cheeks", x=.8)]), dict(kam=C(2.3, 9.4), kisi=[A(B, "idle", "point", x=0, konus=True)])]),
     dict(o, yazi="KANAL BİYOGRAFİDE", cekim=[dict(kam=C(2.3, 7.2, d2=6.6), kisi=[A(D, "sly", "tel", item="phone", x=-.1, ry=-.2, konus=True)]), dict(kam=C(2.1, 9.4), kisi=[A(D, "happy", "tel", item="phone", x=.75, ry=-.3, konus=True), A(B, "shock", "down", x=-.75, ry=.4)])]),
     dict(o, yazi="BÜTÜN PAZAR ORADAYMIŞ!", cekim=[dict(kam=C(2.1, 7.0, d2=6.4), bas=0, kisi=[A(B, "shock", "down", ry=-.9, konus=True)]), dict(kam=C(1.9, 11.4, d2=10.4), bas=.38, sars=1, kisi=[A("kupanne", "happy", "tel", item="phone", x=-1.35, z=.1), A("kupark", "happy", "tel", item="phone", x=-.05, z=-.5), A("kupsevgili", "happy", "tel", item="phone", x=1.3, z=.1)])]),
     dict(o, yazi="DOMATESLER ÇÜRÜMÜŞ!", cekim=[dict(kam=C(2.3, 6.4, d2=4.9), kisi=[A(D, "flat", "down", konus=True)]), dict(kam=C(2.1, 9.8), kisi=[A(D, "sad", "shrug", x=.7, konus=True), A(B, "happy", "wave", x=-.85, z=-.2)])]),
    ]
BASLAR = {1: 2.25, 2: 5.15, 3: 8.65, 4: 11.4, 5: 14.5, 6: 16.9, 7: 21.3, 8: 24.4, 9: 28.8}
