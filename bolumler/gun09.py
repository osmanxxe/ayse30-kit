# 9. GÜN — YARDIM seçildi: Mert sırrını kendisi söylüyor (şarkı), sınıf alkışlıyor, yetenek yarışması. Oylama: KATIL / VAZGEÇ. Sonda takip çağrısı.
IK = "zey3"
VOTE = ("KATIL", "VAZGEÇ")
HL = {"GİTAR", "YARDIM", "ŞARKI", "ALKIŞ", "SIR", "YETENEK", "YARIŞMASI", "KATIL", "VAZGEÇ", "TAKİP"}
PLAN = [
    S("corridor", [MER("happy", 250, 0.95), me("happy", 480, 0.95)], (1.0, 640), None, {"flash", "sparkle"}, bubble=("Hazırım!", 170, 250)),     # 0 HOOK
    S("zroom", [me("wave")], (1.15, 600), fx={"daytag"}),                                                                       # 1 Dokuzuncu gün
    S("zroom", [me("happy", 360, 1.0)], (1.4, 540), ("YARDIM DEDİNİZ", "🤝"), {"sparkle"}),                                      # 2
    S("zroom", [me("talk", 360, 1.0)], (1.4, 540), ("GECE FİKRİ", "💡"), {"flash"}),                                             # 3
    S("pinkroom", [me("point", 250, 0.95), MER("sad", 480, 0.95)], (1.1, 620), ("KENDİN SÖYLE", "🎤"), {"sparkle"}),             # 4
    S("corridor", [MER("shock", 360, 1.0)], (1.6, 520), ("ÖNCE KORKTU", "😰")),                                                  # 5
    S("canteen", [LAR("scheme", 360, 1.0)], (1.5, 520), ("LARA SIRITTI", "😏"), {"eyes"}),                                       # 6
    S("canteen", [MER("happy", 360, 1.0)], (1.5, 520), ("ŞARKI BAŞLADI", "🎸"), {"sparkle", "flash"}),                           # 7
    S("canteen", [me("shock", 250, 0.95), LAR("shock", 480, 0.95)], (1.0, 640), ("HERKES SUSTU", "🤫"), {"freeze"}),             # 8
    S("canteen", [MER("happy", 360, 1.0)], (1.3, 560), ("ALKIŞLAR!", "👏"), {"confetti"}),                                       # 9
    S("canteen", [LAR("shock", 360, 1.0)], (1.7, 500), ("ARTIK SIR DEĞİL", "😮"), {"freeze"}),                                   # 10
    S("canteen", [LAR("sad", 360, 1.0)], (1.5, 520), None, {"shake"}),                                                            # 11 Lara fırladı
    S("corridor", [MUD("point", 360, 1.0)], (1.4, 540), ("YETENEK YARIŞMASI", "🏆"), {"flash"}),                                 # 12 müdür
    S("zroom", [me("idle")], (1.5, 520), ("MERT KATILMALI MI?", "🤔")),                                                          # 13
    S("zroom", [me("arms")], (1.0, 640), None, {"vote"}),                                                                        # 14 katılsın mı
    S("zroom", [me("arms")], (1.0, 640), None, {"vote", "yaz"}),                                                                 # 15 vazgeçsin mi
    S("zroom", [me("point", 360, 1.0)], (1.2, 580), None, {"follow", "sparkle"}),                                                # 16 takip
]
