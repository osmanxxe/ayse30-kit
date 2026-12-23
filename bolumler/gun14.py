# 1. GÜN (14. bölüm) — Ayşe'nin defterine imzasız not: "30. güne varamayacaksın". Görev: telefonsuz sabah. Asya alay eder. Son: defterde yeni not (döngü).
IK = "ayse"
DAY = 1
ASY = lambda p="scheme", x=520, s=0.95: ("asya", x, s, p, True)
MSG = ("Defterindeki not", "30. güne", "varamayacaksın")
VOTE = ("EVET, YAPARIM", "ZOR OLUR")
HL = {"DONDURDU", "NOT", "VARAMAYACAKSIN", "YENİ", "TELEFONSUZ", "SABAH", "GÖMDÜM", "ASYA", "DAYANAMAZSIN", "HAFİFTİ", "KALIR", "YORUMLARA", "TAKİP", "YİNE"}
PLAN = [
    S("pinkroom", [me("shock", 360, 1.0)], (1.5, 520), None, {"msgcard", "flash", "shake"}),   # 0 HOOK
    S("pinkroom", [me("eek", 360, 1.0)], (1.3, 560), ("30. GÜNE VARAMAZSIN", "👀"), {"msgcard", "dimbg"}),             # 1 not
    S("room", [me("fists", 360, 1.0)], (1.2, 590), None, {"flash", "sparkle"}),                                         # 2 karar
    S("room", [me("point", 360, 1.0)], (1.1, 600), ("BUGÜN: TELEFONSUZ SABAH", "📵"), {"flash"}),                      # 3 görev
    S("room", [me("phone", 360, 1.0)], (1.4, 540), ("ELİM TELEFONA GİTTİ", "📱"), {"shake"}),                          # 4 alarm
    S("room", [me("hold", 360, 1.0)], (1.5, 520), ("ÇEKMECEYE GÖMDÜM!", "🗄️"), {"flash", "shake"}),                    # 5 gömdü
    S("pinkroom", [me("eek", 250, 0.95), ASY("scheme", 500, 0.95)], (1.2, 580), ("ASYA ALAY EDİYOR", "😒"), {"flash"}),     # 6 Asya
    S("pinkroom", [ASY("scheme", 360, 1.0)], (1.4, 540), ("DAYANAMAZSIN!", "😏"), {"eyes"}),                           # 7 meydan okuma
    S("room", [me("happy", 360, 1.0)], (1.2, 590), None, {"sparkle"}),                                                # 8 kahvaltı/gün doğumu
    S("pinkroom", [me("arms", 360, 1.0)], (1.3, 560), ("İÇİM HAFİFLEDİ", "✨"), {"sparkle", "flash"}),                    # 9 hafif
    S("pinkroom", [me("point", 360, 1.0)], (1.0, 640), None, {"vote"}),                                                 # 10 soru
    S("pinkroom", [me("talk", 360, 1.0)], (1.0, 640), None, {"vote", "yaz"}),                                           # 11 oylama
    S("pinkroom", [me("shock", 360, 1.0)], (1.5, 520), None, {"follow", "flash", "shake"}),  # 12 döngü
]
