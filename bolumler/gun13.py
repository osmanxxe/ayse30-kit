# 13. GÜN — FİNAL. Kütüphanede Hatice itiraf eder, Lara'nın oyunu biter, yeni seri (Ayşe) duyurulur.
IK = "zey3"
HL = {"MERT", "DEĞİLDİ", "HATİCE", "BEN", "YAZDIM", "LARA", "ÇEKİYORDU", "MÜDÜR", "BİTTİ", "YALAN", "BİTİYOR", "AYŞE", "OTUZ", "DEĞİŞTİRECEK"}
PLAN = [
    S("zroom", [me("shock", 360, 1.0)], (1.5, 510), ("MERT DEĞİLDİ!", "😱"), {"flash", "shake", "dimbg"}),
    S("zroom", [HAT("sad", 360, 1.0)], (1.2, 580), None, {"dimbg", "flash"}),
    S("zroom", [HAT("cry", 360, 1.0)], (1.6, 500), ("BEN YAZDIM!", "😭"), {"shake"}),
    S("zroom", [me("shock", 250, 0.95), HAT("sad", 500, 0.95)], (1.2, 580), ("AMA NEDEN?", "💔"), {"flash"}),
    S("zroom", [HAT("cry", 360, 1.0)], (1.3, 540), ("LARA BİLİYOR", "🤫"), {"eyes"}),
    S("corridor", [LAR("phone", 360, 1.0)], (1.4, 540), ("KAYITTA!", "📱"), {"flash", "shake"}),
    S("corridor", [DEF("phone", 250, 0.95), LAR("scheme", 500, 0.95)], (1.15, 600), ("DEFNE DE ÇEKİYOR", "🎥"), {"flash"}),
    S("corridor", [MUD("hand", 360, 1.0)], (1.3, 550), ("HEPSİNİ DUYDU", "👂"), {"shake", "flash"}),
    S("corridor", [LAR("cry", 360, 1.0)], (1.5, 520), ("OYUN BİTTİ", "🔥"), {"sparkle"}),
    S("canteen", [MER("walk_in", 420, 1.0)], (1.1, 600), None, {"music"}),
    S("canteen", [me("happy", 250, 0.95), MER("happy", 500, 0.95)], (1.3, 560), None, {"hearts"}),
    S("zroom", [me("wave", 360, 1.0)], (1.2, 580), ("FİNAL", "🎬"), {"confetti", "flash"}),
    S("pinkroom", [me("point", 360, 1.0, "ayse")], (1.3, 560), ("YENİ SERİ: AYŞE", "✨"), {"flash", "sparkle"}),
    S("pinkroom", [me("arms", 360, 1.0, "ayse")], (1.1, 600), ("BENİMLE BAŞLA!", "💪"), {"sparkle"}),
]
