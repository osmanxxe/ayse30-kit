# 12. GÜN — Mert'in telefonuna bilinmeyen numaradan mesaj: "o mesajı Hatice'nin telefonuna ben yazdım". Lara uzakta gülüyor. Yeni mesaj: "bu akşam kütüphanede, yalnız gel". Oylama: MERT YALANCI / LARA'NIN OYUNU. Keşfet modu: 13 cümle, döngülü son.
IK = "zey3"
MSG = ("Bilinmeyen numara", "Zeynep'e söyleme,", "o mesajı ben yazdım")
VOTE = ("MERT YALANCI", "LARA'NIN OYUNU")
HL = {"TİTREDİ", "EKRANDA", "NE", "BEYAZ", "BEN", "YAZDIM", "LARA", "GÜLÜYORDU", "YALAN", "OYUNU", "TAHMİNİNİ", "TAKİP", "KÜTÜPHANEDE", "YALNIZ"}
PLAN = [
    S("corridor", [MER("shock", 250, 1.0), me("shock", 500, 0.95)], (1.3, 560), ("MESAJDA NE VAR?!", "😱"), {"flash", "shake"}),   # 0 HOOK
    S("zroom", [me("fists")], (1.2, 590), fx={"flash"}),                                                                              # 1 On ikinci gün
    S("corridor", [MER("shock", 360, 1.0)], (1.5, 520), None, {"msgcard", "flash"}),                                                  # 2 yüzü bembeyaz
    S("canteen", [HAT("phone", 360, 1.0)], (1.3, 560), ("SESLİ OKUDU!", "📱"), {"eyes"}),                                            # 3 Hatice okudu
    S("corridor", [HAT("hand", 250, 0.95), me("shock", 490, 0.95)], (1.2, 580), ("BEN YAZDIM!", "😳"), {"msgcard", "shake"}),         # 4 mesajın içeriği
    S("canteen", [LAR("scheme", 360, 1.0)], (1.4, 540), ("LARA GÜLÜYOR", "😏"), {"eyes"}),                                           # 5 Lara
    S("corridor", [DEF("shock", 250, 0.95), HAT("sad", 490, 0.95)], (1.15, 600), None, {"flash"}),                                    # 6 Defne nefes
    S("zroom", [MER("sad", 360, 1.0)], (1.5, 520), ("YEMİN EDERİM!", "🥺"), {"shake"}),                                              # 7 yemin
    S("corridor", [MER("shock", 360, 1.0)], (1.0, 640), ("TELEFON YİNE!", "📳"), {"flash", "shake"}),                                # 8 yine titredi
    S("zroom", [me("shock", 360, 1.0)], (1.6, 500), ("YALNIZ GEL!", "📚"), {"flash", "shake"}),                                    # 9 kütüphane
    S("zroom", [MER("sad", 360, 1.0)], (1.0, 640), None, {"vote"}),                                                                   # 10 Mert yalan mı
    S("zroom", [LAR("scheme", 360, 1.0)], (1.0, 640), None, {"vote"}),                                                                # 11 Lara oyunu
    S("zroom", [me("point", 360, 1.0)], (1.2, 580), None, {"follow", "sparkle"}),                                                     # 12 takip + döngü
]
