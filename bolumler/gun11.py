# 11. GÜN — Hatice'nin telefonunda Mert'in "şarkı senin için" mesajı; notu Defne yazmış, listeyi Hatice değiştirmiş (Lara istemiş). Mert mesajı inkar ediyor. Oylama: MERT YALANCI / LARA'NIN OYUNU. Döngülü son.
IK = "zey3"
MSG = ("Hatice'nin telefonu", "Mert: Şarkı", "senin için")
VOTE = ("MERT YALANCI", "LARA'NIN OYUNU")
HL = {"MERT'İN", "MESAJINI", "ŞARKI", "SENİN", "NOTU", "BEN", "HATİCE'YDİ,", "LARA", "YALAN", "OYUNU", "TAHMİNİNİ", "TAKİP"}
PLAN = [
    S("corridor", [me("shock", 250, 1.0), HAT("phone", 500, 0.95)], (1.3, 560), ("MERT'TEN ONA MESAJ?!", "😱"), {"flash", "shake"}),   # 0 HOOK
    S("zroom", [me("fists")], (1.2, 590), fx={"flash"}),                                                                              # 1 On birinci gün
    S("corridor", [HAT("dreamy", 360, 1.0)], (1.5, 520), None, {"msgcard", "flash"}),                                                 # 2 mesaj
    S("zroom", [MER("happy", 360, 1.0)], (1.4, 540), ("DÜN BANA DA!", "💔"), {"hearts", "shake"}),                                    # 3 aynı söz
    S("corridor", [DEF("sad", 250, 0.95), me("shock", 480, 0.95)], (1.15, 600), ("NOTU BEN YAZDIM", "📝"), {"flash"}),                # 4 Defne
    S("corridor", [DEF("talk", 170, 0.85), HAT("scheme", 450, 1.0)], (1.2, 580), ("LİSTEYİ O SİLDİ", "😳"), {"eyes"}),       # 5 Hatice'ydi
    S("canteen", [HAT("cry", 250, 0.95), LAR("scheme", 500, 0.95)], (1.1, 620), ("LARA İSTEDİ", "😢"), {"rain"}),                     # 6 ağlıyor
    S("canteen", [MER("walk_in", 360, 1.0)], (1.0, 640), ("MERT!", "🚪"), {"flash", "shake"}),                                        # 7 kapıda
    S("canteen", [HAT("hand", 240, 0.95), MER("shock", 490, 0.95)], (1.2, 580), ("HADİ SÖYLE!", "📱"), {"eyes"}),                     # 8 telefonu uzattı
    S("canteen", [MER("shock", 360, 1.0)], (1.6, 500), ("BEN ATMADIM!", "😨"), {"shake"}),  # 9 inkar
    S("zroom", [MER("sad", 360, 1.0)], (1.0, 640), None, {"vote"}),                                                                   # 10 Mert yalan mı
    S("zroom", [LAR("scheme", 360, 1.0)], (1.0, 640), None, {"vote"}),                                                                # 11 Lara oyunu
    S("zroom", [me("point", 360, 1.0)], (1.2, 580), None, {"follow", "sparkle"}),                                                     # 12 takip + döngü
]
