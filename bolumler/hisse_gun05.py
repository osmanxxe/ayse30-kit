# Viral şablon (kanala üye odaklı) — 10 cümle = 10 sahne. İlk kare: dev yüzde. Kapanışta kanal çağrısı.
VOTE = None
HL = {"İKİ", "KATINDAN", "HTCR", "YÜZDE", "HABERDE", "ANLAŞMASI", "SATIŞ", "KANALA", "YORUMLARA"}
D = {"disc"}
PLAN = [
    S("desk", [EMR("shock", 190)], (1.0, 640), None, {"hook", "shake", "disc"}, chart=(1.0, 1.0, False, False, False)),        # 0 iki katından fazla
    S("desk", [EMR("point", 190)], (1.1, 600), ("HTCR", "👀"), {"flash", "disc"}, chart=(0.0, 0.0, False, False, False)),               # 1 hisse
    S("desk", [EMR("talk", 190)], (1.0, 640), ("ÖNCE: 1,10 $", "📍"), D, chart=(0.0, 0.0, True, False, False)),                        # 2
    S("desk", [EMR("shock", 190)], (1.15, 560), ("KAPANIŞ: 2,66 $", "🚀"), {"sparkle", "disc"}, chart=(0.0, 1.0, True, True, False)),  # 3
    S("desk", [EMR("shock", 190)], (1.0, 640), None, {"ticker", "dimbg", "shake", "disc"}, chart=(1.0, 1.0, True, True, False)),       # 4
    S("desk", [EMR("talk", 190)], (1.0, 640), None, {"news", "dimbg", "disc"}, chart=(1.0, 1.0, True, True, False)),                   # 5 haber
    S("desk", [EMR("point", 190)], (1.0, 640), None, {"warn", "dimbg", "disc"}, chart=(1.0, 1.0, True, True, False)),                  # 6 uyarı
    S("city", [EMR("point", 360, 1.0)], (1.2, 560), None, {"cta", "sparkle", "endcard"}),                                              # 7 kanal
    S("city", [EMR("talk", 360, 1.0)], (1.2, 560), ("YARIN HANGİ HİSSE?", "🤔"), {"cta", "disc"}),                                     # 8
    S("city", [EMR("arms", 360, 1.0)], (1.0, 640), None, {"yaz", "cta", "disc"}),                                                      # 9
]
