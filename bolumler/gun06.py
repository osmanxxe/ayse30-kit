# 6. GÜN — Kamera kaydı: serumu çantaya Lara koymuş. Müdür, Lara kekeler, kapıda Lara'nın annesi (kurul üyesi). Oylama: ÖZÜR / CEZA.
IK = "zey3"
VOTE = ("ÖZÜR", "CEZA")
HL = {"LARA", "LARA'NIN", "KAMERA", "SERUMU", "BEMBEYAZ", "MÜDÜR", "ŞAKA", "ANNESİ", "ÖZÜR", "CEZA", "HAKLIYDINIZ,"}
PLAN = [
    S("zroom", [me("wave")], (1.15, 600), fx={"daytag"}),                                                                   # 0 Altıncı gün.
    S("zroom", [me("happy", 360, 1.0)], (1.4, 540), ("LARA DEDİNİZ", "🎯"), {"sparkle"}),                                    # 1 haklıydınız
    S("corridor", [MUD("talk", 480), me("idle", 250, 0.95)], (1.0, 640), ("KAMERA KAYDI", "📹")),                            # 2 kayıtları açtık
    S("corridor", [LAR("scheme", 360, 1.0)], (1.6, 500), ("EKRANDA LARA", "👀"), {"flash", "freeze"}),                       # 3 Ekranda Lara göründü
    S("canteen", [LAR("point", 360, 1.0)], (1.4, 540), ("SERUMU O KOYDU", "😱"), {"shake"}),                                 # 4 çantama koyuyordu
    S("canteen", [LAR("shock", 360, 1.0)], (1.9, 470), ("LARA BEMBEYAZ", "😳"), {"freeze"}),                                 # 5 yüzü bembeyaz
    S("canteen", [me("happy", 360, 1.0)], (1.4, 540), ("ŞİMDİ SIRA ONDA", "😏"), {"sparkle"}),                                  # 6b hırsız dediği kişinin yerinde
    S("corridor", [MUD("talk", 480), LAR("shock", 250)], (1.0, 640), None, {"dimbg"}, bubble=("Lara, bu ne?", 330, 250)),    # 6 Müdür: Lara, bu ne?
    S("corridor", [LAR("sad", 360, 1.0)], (1.5, 520), None, {"shake"}, bubble=("Şaka yapmak istedim.", 330, 250)),         # 7 Lara kekeledi
    S("corridor", [me("happy", 250, 0.95), MER("talk", 480)], (1.0, 640), ("AKLANDIM", "✅"), {"sparkle"}),                          # 7b Mert gülümsedi
    S("corridor", [MUD("idle", 360, 1.0)], (1.3, 560), ("KAPI AÇILDI", "🚪"), {"flash"}),                                    # 8 kapı açıldı
    S("corridor", [LAR("shock", 360, 1.0)], (1.5, 520), ("LARA'NIN ANNESİ", "😨"), {"freeze"}),                                  # 9 annesi
    S("corridor", [me("sad", 360, 1.0)], (1.6, 500), ("YÖNETİM KURULU ÜYESİ", "💼"), {"flash"}),                            # 10 yönetim kurulu
    S("zroom", [me("idle")], (1.5, 520), ("LARA'YA NE OLMALI?", "🤔")),                                                       # 11
    S("zroom", [me("arms")], (1.0, 640), None, {"vote"}),                                                                    # 12 Özür mü
    S("zroom", [me("arms")], (1.0, 640), None, {"vote"}),                                                                    # 13 ceza mı
    S("zroom", [me("arms")], (1.0, 640), None, {"vote", "yaz"}),                                                             # 14 Yorumlara yaz
]
