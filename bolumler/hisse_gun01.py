# Hisse Gün 1 (BB) — 16 cümle = 16 sahne
VOTE = ("TEKNOLOJİ", "ENERJİ")
HL = {"GRAFİĞE", "BB", "KAPANIŞ", "ÖĞLE", "YÜZDE", "SATIŞ", "KÂR", "RİSK", "FİYAT", "TAVSİYESİ", "EĞİTİM", "REKOR", "QNX"}
D = {"disc"}
PLAN = [
    S("desk", [EMR("wave", 190)], (1.0, 640), fx={"daytag"}, chart=(0.0, 0.0, False, False, False)),                                   # 0 Birinci gün.
    S("desk", [EMR("shock", 190)], (1.0, 640), ("BU GRAFİĞE BAK", "📈"), {"flash"}, chart=(0.0, 0.0, False, False, False)),           # 1 grafiğe bak
    S("desk", [EMR("talk", 190)], (1.0, 640), ("BB", "📊"), chart=(0.0, 0.0, False, False, False)),                                  # 2 öne çıkan hisse BB
    S("desk", [EMR("happy", 190)], (1.0, 640), ("KAPANIŞ: 11,71 $", "📍"), D, chart=(0.0, 0.0, True, False, False)),                 # 3 dünkü kapanış
    S("desk", [EMR("shock", 190)], (1.0, 640), ("ÖĞLE: 13,40 $", "🚀"), {"sparkle", "disc"}, chart=(0.0, 1.0, True, True, False)),    # 4 öğle fiyatı
    S("desk", [EMR("shock", 190)], (1.0, 640), None, {"ticker", "dimbg", "disc"}, chart=(1.0, 1.0, True, True, False)),               # 5 yüzde 14,4
    S("desk", [EMR("talk", 190)], (1.0, 640), ("REKOR QNX SATIŞI", "📰"), D, chart=(1.0, 1.0, True, True, False)),                    # 6 haber
    S("desk", [EMR("point", 190)], (1.0, 640), None, {"warn", "dimbg", "disc"}, chart=(1.0, 1.0, True, True, False)),                 # 7 satış fiyatı değil
    S("desk", [EMR("talk", 190)], (1.0, 640), ("KÂR DEĞİL, FİYAT HAREKETİ", "📊"), D, chart=(1.0, 1.0, True, True, False)),           # 8
    S("city", [EMR("blink", 360, 1.0)], (1.8, 470), ("RİSK HER ZAMAN VAR", "⚠️"), D),                                               # 9
    S("city", [EMR("talk", 360, 1.0)], (1.2, 560), ("YATIRIM TAVSİYESİ DEĞİL", "⚠️"), D),                                           # 10
    S("city", [EMR("happy", 360, 1.0)], (1.2, 560), ("BU GÜN 1, YARIN GÜN 2", "▶️"), {"sparkle", "disc"}),                          # 11
    S("city", [EMR("talk", 360, 1.0)], (1.2, 560), None, {"endcard"}),                                                              # 12 profil bağlantısı
    S("city", [EMR("blink", 360, 1.0)], (1.2, 560), ("YARIN HANGİ SEKTÖR?", "🤔"), D),                                              # 13
    S("city", [EMR("arms", 360, 1.0)], (1.0, 640), None, {"vote", "disc"}),                                                         # 14 Teknoloji mi, enerji mi?
    S("city", [EMR("arms", 360, 1.0)], (1.0, 640), None, {"vote", "yaz", "disc"}),                                                  # 15 Yorumlara yaz.
]
