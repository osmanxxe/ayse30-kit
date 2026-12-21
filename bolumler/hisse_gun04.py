# Hisse Gün 4 (nötr anlatım) — 12 cümle = 12 sahne. Uyarı: yalnızca "satış fiyatı değil" + bitiş kartı/alt yazı.
VOTE = None
HL = {"GRAFİĞE", "CSBR", "KAPANIŞ", "SEANS", "YÜZDE", "SATIŞ", "FİYATI", "EĞİTİM"}
D = {"disc"}
PLAN = [
    S("desk", [EMR("wave", 190)], (1.0, 640), fx={"daytag"}, chart=(0.0, 0.0, False, False, False)),                                   # 0 Dördüncü gün.
    S("desk", [EMR("shock", 190)], (1.0, 640), ("BU GRAFİĞE BAK", "📈"), {"flash"}, chart=(0.0, 0.0, False, False, False)),           # 1 grafiğe bak
    S("desk", [EMR("talk", 190)], (1.0, 640), ("CSBR", "📊"), chart=(0.0, 0.0, False, False, False)),                                # 2 öne çıkan hisse
    S("desk", [EMR("happy", 190)], (1.0, 640), ("KAPANIŞ: 6,75 $", "📍"), D, chart=(0.0, 0.0, True, False, False)),                  # 3 önceki kapanış
    S("desk", [EMR("shock", 190)], (1.0, 640), ("SEANS: 14,72 $", "🚀"), {"sparkle", "disc"}, chart=(0.0, 1.0, True, True, False)),  # 4 seans fiyatı
    S("desk", [EMR("shock", 190)], (1.0, 640), None, {"ticker", "dimbg", "disc"}, chart=(1.0, 1.0, True, True, False)),               # 5 yüzde 118
    S("desk", [EMR("point", 190)], (1.0, 640), None, {"warn", "dimbg", "disc"}, chart=(1.0, 1.0, True, True, False)),                 # 6 satış fiyatı değil
    S("city", [EMR("happy", 360, 1.0)], (1.2, 560), ("BU GÜN 4, YARIN GÜN 5", "▶️"), {"sparkle", "disc"}),                          # 7
    S("city", [EMR("talk", 360, 1.0)], (1.2, 560), None, {"endcard"}),                                                              # 8 profilimdeki bağlantı
    S("city", [EMR("blink", 360, 1.0)], (1.2, 560), ("YARIN HANGİ HİSSE?", "🤔"), D),                                            # 9 Yarın hangi hisseyi analiz edelim?
    S("city", [EMR("arms", 360, 1.0)], (1.0, 640), None, {"yaz", "disc"}),                                                          # 10 Yorumlara yaz.
]
