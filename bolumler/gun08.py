# 8. GÜN — SIR seçildi: Mert'in gizli şarkı sırrı, Lara'nın tehdidi. Oylama: YARDIM / PLAN. Sonda takip çağrısı.
IK = "zey3"
VOTE = ("YARDIM", "PLAN")
HL = {"SIR", "MESAJ", "LARA'DAN", "ŞARKI", "TEHDİT", "YALNIZ", "SON", "ŞANSIN", "YARDIM", "PLAN", "TAKİP"}
PLAN = [
    S("corridor", [MER("shock", 250, 0.95), me("shock", 480, 0.95)], (1.0, 640), None, {"flash", "shake"}, bubble=("Sırrını söylerim!", 330, 250)),   # 0 HOOK
    S("zroom", [me("wave")], (1.15, 600), fx={"daytag"}),                                                                       # 1 Sekizinci gün
    S("zroom", [me("happy", 360, 1.0)], (1.4, 540), ("SIR DEDİNİZ", "🤫"), {"sparkle"}),                                         # 2 sır geldi
    S("corridor", [LAR("scheme", 360, 1.0)], (1.5, 520), ("MESAJ LARA'DAN", "📱"), {"flash"}),                                  # 3 mesaj Lara'dan
    S("corridor", [MER("sad", 360, 1.0)], (1.6, 520), ("MERT YUTKUNDU", "😰")),                                                  # 4 yutkundu
    S("pinkroom", [MER("dreamy", 360, 1.0)], (1.4, 540), ("GİZLİ ŞARKILAR", "🎵"), {"sparkle"}),                                 # 5 şarkı
    S("corridor", [LAR("scheme", 360, 1.0)], (1.4, 540), ("LARA KAYDETTİ", "📹"), {"flash"}),                                    # 6 kaydetmiş
    S("corridor", [LAR("scheme", 360, 1.0)], (1.8, 490), ("TEHDİT!", "😈"), {"eyes"}),                                          # 7 tehdit
    S("corridor", [MER("sad", 360, 1.0)], (1.5, 520), None),                                                                     # 8 cesaret edemedim
    S("corridor", [MER("sad", 360, 1.0)], (1.9, 480), ("GÖZLERİ DOLDU", "😢"), {"freeze"}),                                      # 9 gözleri doldu
    S("corridor", [me("happy", 250, 0.95), MER("sad", 480, 0.95)], (1.1, 620), ("YALNIZ DEĞİLSİN", "🤗"), {"sparkle"}),          # 10 sarıldım
    S("corridor", [MER("shock", 360, 1.0)], (1.4, 540), ("İKİNCİ MESAJ", "📱"), {"flash"}),                                      # 11 ikinci mesaj
    S("corridor", [MER("shock", 360, 1.0)], (1.8, 490), ("SON ŞANSIN!", "⏰"), {"shake"}),                                        # 12 son şansın
    S("zroom", [me("idle")], (1.5, 520), ("NE YAPMALIYIZ?", "🤔")),                                                              # 13 sence
    S("zroom", [me("arms")], (1.0, 640), None, {"vote"}),                                                                        # 14 yardım mı
    S("zroom", [me("arms")], (1.0, 640), None, {"vote", "yaz"}),                                                                 # 15 plan mı
    S("zroom", [me("point", 360, 1.0)], (1.2, 580), None, {"follow", "sparkle"}),                                                # 16 yorum yaz + takip
]
