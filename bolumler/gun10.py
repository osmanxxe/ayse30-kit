# 10. GÜN — KATIL seçildi: Mert yarışmaya yazılmaya gider, listede adı silinmiş, yerine Defne yazılmış. Lara'ya Defne'nin hesabından "plan tamam" mesajı, imzasız not: yanındaki biri ikili oynuyor. Oylama: HATİCE / DEFNE (tahmin). Döngülü son.
IK = "zey3"
MSG = ("", "Yanındaki biri", "ikili oynuyor")
VOTE = ("HATİCE", "DEFNE")
HL = {"LİSTEDE", "YOK!", "SİLİNMİŞ", "DEFNE", "PLAN", "TAMAM", "İKİLİ", "NOT", "HATİCE", "TAHMİNİNİ", "TAKİP"}
PLAN = [
    S("corridor", [MER("shock", 250, 0.95), me("shock", 480, 0.95)], (1.0, 640), ("MERT'İN ADI YOK!", "😱"), {"flash", "shake"}),            # 0 HOOK
    S("zroom", [me("wave")], (1.15, 600), fx={"flash"}),                                                                                         # 1 Onuncu gün
    S("corridor", [MER("happy", 360, 1.0)], (1.4, 540), ("YARIŞMAYA YAZILIYOR", "🎤"), {"sparkle"}),                                              # 2 Mert yazılmaya gitti
    S("corridor", [MUD("point", 360, 1.0)], (1.5, 520), ("ADI SİLİNMİŞ", "😳"), {"freeze"}),                                                      # 3 liste
    S("corridor", [DEF("shock", 250, 0.95), MER("sad", 480, 0.95)], (1.0, 640), ("BEN YAZMADIM!", "😰"), {"shake"}),                              # 4 Defne
    S("canteen", [LAR("scheme", 360, 1.0)], (1.6, 500), ("PLAN TAMAM", "📱"), {"flash", "eyes"}),                                                 # 5 Lara'nın telefonu
    S("canteen", [DEF("shock", 250, 0.95), me("shock", 480, 0.95)], (1.0, 640), ("DEFNE YANIMDAYDI", "🤯"), {"freeze"}),                          # 6 Defne yanımda
    S("zroom", [me("shock", 360, 1.0)], (1.5, 520), ("İMZASIZ NOT", "📝"), {"msgcard", "flash"}),                                                    # 7 not
    S("zroom", [HAT("idle", 250, 0.95), DEF("idle", 480, 0.95)], (1.0, 640), ("İKİ KİŞİ", "👀"), {"eyes"}),                                      # 8 iki kişi
    S("zroom", [me("idle")], (1.5, 520), ("KİM YAZDI?", "🤔")),                                                                                   # 9 sence
    S("zroom", [HAT("talk", 360, 1.0)], (1.0, 640), None, {"vote"}),                                                                              # 10 Hatice mi
    S("zroom", [DEF("talk", 360, 1.0)], (1.0, 640), None, {"vote"}),                                                                              # 11 Defne mi
    S("zroom", [me("point", 360, 1.0)], (1.2, 580), None, {"follow", "sparkle"}),                                                         # 12 takip + loop
]
