# 2. GÜN (15. bölüm) — Defterde ikinci not: "Odanı toplayamazsın" (çilek kokulu kâğıt). Görev: odanı 10 dakikada topla. Asya alay eder. Son: yastığın altında üçüncü not (döngü).
IK = "ayse"
DAY = 2
ASY = lambda p="scheme", x=520, s=0.95: ("asya", x, s, p, True)
MSG = ("İkinci not", "Odanı", "toplayamazsın")
VOTE = ("EVET, TOPLARIM", "ZOR OLUR")
HL = {"İKİNCİ", "ÇILDIRTTI", "TOPLAYAMAZSIN", "ÇİLEK", "FIRTINA", "ODANI", "ON", "DAKİKADA", "BAŞLA", "ASYA", "PIRIL", "TOPLANMIŞ", "YORUMLARA", "TAKİP", "ÜÇÜNCÜ"}
PLAN = [
    S("pinkroom", [me("shock", 360, 1.0)], (1.5, 520), None, {"msgcard", "flash", "shake"}),                           # 0 HOOK
    S("pinkroom", [me("eek", 360, 1.0)], (1.3, 560), ("ÇİLEK KOKULU NOT", "🍓"), {"msgcard", "dimbg"}),                # 1 not
    S("room", [me("sad", 360, 1.0)], (1.2, 590), ("ODAM FIRTINA GİBİ", "🌪️"), {"shake"}),                              # 2 dağınık
    S("room", [me("point", 360, 1.0)], (1.1, 600), ("BUGÜN: ODAYI 10 DK'DA TOPLA", "🧹"), {"flash"}),                  # 3 görev
    S("room", [me("fists", 360, 1.0)], (1.4, 540), ("10:00 BAŞLA!", "⏱️"), {"flash", "shake"}),                         # 4 sayaç
    S("room", [me("jump", 360, 1.0)], (1.5, 520), ("UÇUYOR!", "👕"), {"shake", "sparkle"}),                             # 5 toplama
    S("pinkroom", [me("eek", 250, 0.95), ASY("scheme", 500, 0.95)], (1.2, 580), ("ASYA GELDİ", "😒"), {"flash"}),      # 6 Asya
    S("pinkroom", [ASY("scheme", 360, 1.0)], (1.4, 540), ("TOPLAYAMAZSIN!", "😏"), {"eyes"}),                          # 7 meydan okuma
    S("room", [me("arms", 360, 1.0)], (1.3, 560), ("PIRIL PIRIL!", "✨"), {"sparkle", "flash"}),                         # 8 bitti
    S("room", [me("happy", 360, 1.0)], (1.2, 590), ("İÇİM DE TOPLANDI", "💜"), {"sparkle"}),                            # 9 hafif
    S("pinkroom", [me("point", 360, 1.0)], (1.0, 640), None, {"vote"}),                                                 # 10 soru
    S("pinkroom", [me("talk", 360, 1.0)], (1.0, 640), None, {"vote", "yaz"}),                                           # 11 oylama
    S("pinkroom", [me("shock", 360, 1.0)], (1.5, 520), None, {"follow", "flash", "shake"}),                            # 12 döngü
]
