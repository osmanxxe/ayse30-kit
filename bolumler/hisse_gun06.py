# Merak şablonu (25 Aralık 2026) — 10 cümle = 10 sahne. Hisse adı 5. sahneden sonra söylenir ("gizli": grafikte ad yerine ????).
# Kopyalarken HL içindeki TICKER'ı değiştir. Haber doğrulanmadıysa 1. sahneyi ve cümlesini çıkar.
VOTE = None
HL = {"İKİ", "KATINDAN", "XIFR", "HANGİ", "YÜZDE", "HABERDE", "SATIŞ", "KANALA", "YORUMLARA"}
D = {"disc"}
G = {"disc", "gizli"}
PLAN = [
    S("desk", [EMR("shock", 190)], (1.0, 640), None, {"hook", "shake"} | G, chart=(1.0, 1.0, False, False, False)),                  # 0 kanca
    S("desk", [EMR("talk", 190)], (1.0, 640), None, {"news", "dimbg"} | G, chart=(0.0, 0.0, False, False, False)),                  # 1 haber
    S("desk", [EMR("talk", 190)], (1.0, 640), ("ÖNCE: 5,51 $", "📍"), G, chart=(0.0, 0.0, True, False, False)),                        # 2 önceki (etiketi güncelle)
    S("desk", [EMR("shock", 190)], (1.15, 560), ("KAPANIŞ: 10,78 $", "🚀"), {"sparkle"} | G, chart=(0.0, 1.0, True, True, False)),     # 3 fiyat (etiketi güncelle)
    S("desk", [EMR("point", 190)], (1.1, 600), ("HANGİ HİSSE?", "🤔"), G, chart=(1.0, 1.0, True, True, False)),                    # 4 merak
    S("desk", [EMR("shock", 190)], (1.0, 640), None, {"ticker", "dimbg", "shake", "flash", "disc"}, chart=(1.0, 1.0, True, True, False)),  # 5 cevap
    S("desk", [EMR("point", 190)], (1.0, 640), None, {"warn", "dimbg", "disc"}, chart=(1.0, 1.0, True, True, False)),               # 6 uyarı
    S("city", [EMR("point", 360, 1.0)], (1.2, 560), None, {"cta", "sparkle", "endcard"}),                                           # 7 kanal
    S("city", [EMR("talk", 360, 1.0)], (1.2, 560), ("YARIN HANGİ HİSSE?", "🤔"), {"cta", "disc"}),                                  # 8
    S("city", [EMR("arms", 360, 1.0)], (1.0, 640), None, {"yaz", "cta", "disc"}),                                                   # 9
]
