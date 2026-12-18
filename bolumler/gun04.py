# 4. GÜN — Lara babasının pazar fotoğrafını gruba atar, Zeynep ayağa kalkıp sahip çıkar.
IK = "zey3"
VOTE = ("CİLT BAKIMI", "KIYAFETLER")
HL = {"LARA", "İNTİKAM", "BABAM.", "BABAM", "GURUR", "MERT", "DEFNE,", "SARILDI."}
MSG = ("11-B SINIF GRUBU", "Lara: Fotoğraf", "Bursluların sponsoru hahaha")
PLAN = [
    S("zroom", [me("wave")], (1.15, 600), fx={"daytag"}),                                            # 0 Dördüncü gün.
    S("zroom", [me("point")], (1.4, 540), ("CEVAP VER", "💬")),                                       # 1 Cevap ver dediniz.
    S("canteen", [me("happy", 260, 0.95), LAR("shock", 470)], (1.0, 640), None, bubble=("Hayır, benim saçım.", 300, 250)),   # 2
    S("canteen", [me("talk", 260, 0.95), LAR("eek", 470)], (1.0, 640), None, bubble=("Seninkini de çok beğendim!", 300, 250)),  # 3
    S("canteen", [("asya", 120, 0.66, "laugh", False), ("kaan", 600, 0.66, "laugh", True), LAR("eek", 360, 0.9)], (1.0, 640), ("SINIF GÜLDÜ", "😂"), {"laughs"}),  # 4
    S("corridor", [LAR("scheme", 360, 1.0)], (1.8, 470), ("İNTİKAM", "😈")),                          # 5 Bugün Lara intikam aldı.
    S("corridor", [me("phone", 360, 1.0)], (1.0, 640), None, {"msgcard"}),                          # 6 Sınıf grubuna bir fotoğraf düştü.
    S("pazar", [BAB("happy", 360, 1.0)], (1.6, 500), ("BABAM", "👨")),                                 # 7 Babam.
    S("pazar", [BAB("idle", 360, 1.0)], (1.0, 640), ("PAZAR TEZGAHI", "🍅")),                          # 8
    S("pazar", [BAB("blink", 360, 1.0)], (1.8, 470)),                                               # 9 Önlüğüyle.
    S("corridor", [me("shock", 360, 1.0)], (1.0, 640), None, {"msgcard", "shake"}),                 # 10 sponsoru yazıyordu.
    S("corridor", [me("sad", 360, 1.0)], (2.0, 470), ("ELLERİM TİTREDİ", "😣")),                       # 11
    S("canteen", [me("fists", 360, 1.0)], (1.2, 580), None, {"flash"}),                             # 12 Sonra ayağa kalktım.
    S("canteen", [me("hands_up", 360, 1.0)], (1.4, 540), ("BU BENİM BABAM", "❤️")),                    # 13
    S("pazar", [BAB("happy", 360, 1.0)], (1.0, 640), None, emoji=None, fx={"sparkle"}),             # 14 domatesleri o taşıyor
    S("canteen", [me("happy", 360, 1.0)], (2.0, 470), ("GURUR DUYUYORUM", "💛"), {"sparkle"}),        # 15
    S("canteen", [("asya", 160, 0.7, "shock", False), ("kaan", 560, 0.7, "shock", True)], (1.0, 640), None, {"freeze"}),  # 16 Kimse ses çıkarmadı.
    S("canteen", [MER("happy", 360, 1.0)], (1.4, 540), ("MERT ALKIŞLADI", "👏")),                      # 17
    S("canteen", [me("cry", 220, 0.9), DEF("happy", 380, 0.85), MER("happy", 560, 0.85)], (1.0, 640), ("YARIM SINIF", "👏"), {"confetti"}),  # 18
    S("zroom", [me("talk", 260, 0.95), BAB("idle", 500)], (1.0, 640), ("AKŞAM", "🌙")),                # 19
    S("zroom", [me("idle", 260, 0.95), BAB("blink", 500)], (1.0, 640)),                             # 20 Bir şey demedi.
    S("zroom", [me("cry", 300, 0.95), BAB("happy", 420)], (1.4, 540), ("SADECE SARILDI", "🤍"), {"hearts"}),  # 21
    S("zroom", [me("idle")], (1.5, 520), ("SIRADA NE OLSUN?", "🤔")),                                 # 22
    S("zroom", [me("arms")], (1.0, 640), None, {"vote"}),                                           # 23
    S("zroom", [me("arms")], (1.0, 640), None, {"vote"}),                                           # 24
    S("zroom", [me("arms")], (1.0, 640), None, {"vote", "yaz"}),                                    # 25
]
