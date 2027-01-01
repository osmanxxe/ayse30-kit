# Merak şablonu (1 Ocak 2027: kanca fiyat hikâyesi) — 9 cümle = 9 sahne. Hisse adı 4. sahneden sonra söylenir ("gizli": grafikte ad yerine ????).
# Kopyalarken HL içindeki TICKER'ı değiştir. Haber doğrulanmadıysa "news" sahnesini ve cümlesini çıkar.
VOTE = None
HL = {"İKİ", "KATINDAN", "TICKER", "HANGİ", "YÜZDE", "HABERDE", "SATIŞ", "KANALA", "YORUMLARA"}
D = {"disc"}
G = {"disc", "gizli"}
PLAN = [
    S("desk", [EMR("shock", 190)], (1.0, 640), None, {"hook", "shake"} | G, chart=(1.0, 1.0, False, False, False)),                  # 0 kanca
    S("desk", [EMR("shock", 190)], (1.15, 560), ("KAPANIŞ: ? $", "🚀"), {"sparkle"} | G, chart=(0.0, 1.0, True, True, False)),     # 1 fiyat (etiketi güncelle)
    S("desk", [EMR("talk", 190)], (1.0, 640), None, {"news", "dimbg"} | G, chart=(1.0, 1.0, True, True, False)),                  # 2 haber
    S("desk", [EMR("point", 190)], (1.1, 600), ("HANGİ HİSSE?", "🤔"), G, chart=(1.0, 1.0, True, True, False)),                    # 3 merak
    S("desk", [EMR("shock", 190)], (1.0, 640), None, {"ticker", "dimbg", "shake", "flash", "disc"}, chart=(1.0, 1.0, True, True, False)),  # 4 cevap
    S("desk", [EMR("point", 190)], (1.0, 640), None, {"warn", "dimbg", "disc"}, chart=(1.0, 1.0, True, True, False)),               # 5 uyarı
    S("city", [EMR("point", 360, 1.0)], (1.2, 560), None, {"cta", "sparkle", "endcard"}),                                           # 6 kanal
    S("city", [EMR("talk", 360, 1.0)], (1.2, 560), ("YARIN HANGİ HİSSE?", "🤔"), {"cta", "disc"}),                                  # 7
    S("city", [EMR("arms", 360, 1.0)], (1.0, 640), None, {"yaz", "cta", "disc"}),                                                   # 8
]
