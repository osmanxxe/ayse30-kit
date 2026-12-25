# 3. GÜN (16. bölüm) — Üçüncü not: "Hayır diyemezsin" (çilek kokulu). Görev: hayır diyebilmek. Asya ödev yaptırmak ister. Son: dolapta dördüncü not (döngü).
IK = "ayse"
DAY = 3
ASY = lambda p="scheme", x=520, s=0.95: ("asya", x, s, p, True)
MSG = ("Üçüncü not", "Hayır", "diyemezsin")
VOTE = ("EVET, DERİM", "ZOR OLUR")
HL = {"DONDUM", "DONUP", "HAYIR", "DİYEMEZSİN", "ÇİLEK", "HAYIR", "DİYEBİLMEK", "ASYA", "ÖDEVİNİ", "EVET", "NEFES", "BİRLİKTE", "GÜLÜMSEDİ", "BALON", "YORUMLARA", "TAKİP", "DÖRDÜNCÜ", "DONDURDU"}
PLAN = [
    S("pinkroom", [me("shock", 360, 1.0)], (1.5, 520), None, {"msgcard", "flash", "shake"}),                           # 0 HOOK
    S("pinkroom", [me("eek", 360, 1.0)], (1.3, 560), ("HAYIR DİYEMEZSİN", "🍓"), {"msgcard", "dimbg"}),                # 1 not
    S("room", [me("point", 360, 1.0)], (1.1, 600), ("BUGÜN: HAYIR DE", "🙅‍♀️"), {"flash"}),                            # 2 görev
    S("pinkroom", [me("eek", 250, 0.95), ASY("scheme", 500, 0.95)], (1.2, 580), ("ASYA ÖDEV İSTİYOR", "📚"), {"flash", "shake"}),  # 3 Asya
    S("room", [me("sad", 360, 1.0)], (1.4, 540), ("HEP EVET DERDİM", "😬"), {"shake"}),                                # 4 kalp
    S("room", [me("arms", 360, 1.0)], (1.5, 520), ("DERİN NEFES", "🌬️"), {"sparkle"}),                                 # 5 nefes
    S("pinkroom", [me("fists", 360, 1.0)], (1.4, 560), ("HAYIR!", "✋"), {"flash", "shake"}),                           # 6 hayır
    S("pinkroom", [ASY("scheme", 360, 1.0)], (1.3, 540), ("ASYA ŞOK", "😲"), {"eyes"}),                                # 7 Asya şaşırır
    S("room", [me("happy", 360, 1.0)], (1.2, 590), ("DÜNYA YIKILMADI", "🌍"), {"sparkle"}),                            # 8 yıkılmadı
    S("room", [me("jump", 360, 1.0)], (1.3, 560), ("BALON GİBİ HAFİF", "🎈"), {"sparkle", "flash"}),                   # 9 hafif
    S("pinkroom", [me("point", 360, 1.0)], (1.0, 640), None, {"vote"}),                                                 # 10 soru
    S("pinkroom", [me("talk", 360, 1.0)], (1.0, 640), None, {"vote", "yaz"}),                                           # 11 oylama
    S("pinkroom", [me("shock", 360, 1.0)], (1.5, 520), None, {"follow", "flash", "shake"}),                            # 12 döngü
]
