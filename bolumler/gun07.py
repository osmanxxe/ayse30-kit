# 7. GÜN — Ceza seçildi: kantin temizliği + sınıf önünde özür. Lara fısıldar, Mert'e gizemli mesaj. Oylama: İNTİKAM / SIR.
IK = "zey3"
VOTE = ("İNTİKAM", "SIR")
HL = {"CEZA", "LARA'NIN", "ANNESİ", "KAMERA", "KANTİN", "ÖZÜR", "İNTİKAM", "SIR", "MESAJ", "BİTMEDİ."}
PLAN = [
    S("corridor", [LAR("scheme", 250, 0.95), me("shock", 480, 0.95)], (1.0, 640), None, {"flash", "shake"}, bubble=("Bu iş burada bitmedi!", 330, 250)),  # 0 HOOK
    S("zroom", [me("wave")], (1.15, 600), fx={"daytag"}),                                                                    # 0 Yedinci gün.
    S("zroom", [me("happy", 360, 1.0)], (1.4, 540), ("CEZA DEDİNİZ", "⚖️"), {"sparkle"}),                                     # 1 ceza geldi
    S("corridor", [LAR("sad", 250, 0.95), MUD("idle", 480)], (1.0, 640), ("KIZIM HATA YAPMAZ!", "😤"), {"shake"}),         # 2 anne bağırdı
    S("corridor", [MUD("point", 360, 1.0)], (1.4, 540), ("KAMERA KAYDI MASADA", "📹"), {"flash"}),                           # 3 kamera kaydı
    S("corridor", [LAR("shock", 360, 1.0)], (1.7, 500), ("ANNESİ SUSTU", "🤐"), {"freeze"}),                                  # 4 annesi sustu
    S("corridor", [LAR("sad", 360, 1.0)], (1.5, 520), None),                                                                  # 5 başını eğdi
    S("corridor", [MUD("talk", 360, 1.0)], (1.3, 560), ("CEZA LİSTESİ", "📋"), {"dimbg"}),                                   # 6 ceza okundu
    S("canteen", [LAR("sad", 360, 1.0)], (1.6, 520), ("1 HAFTA KANTİN TEMİZLİĞİ", "🧽")),                                    # 7 gözleri doldu
    S("corridor", [LAR("scheme", 360, 1.0)], (1.7, 500), None, {"eyes"}),                                                     # 8 göz ucuyla baktı
    S("corridor", [me("shock", 360, 1.0)], (1.6, 520), ("O FISILTIYI UNUTAMIYORUM", "👂"), {"freeze"}),
    S("corridor", [MER("talk", 360, 1.0)], (1.4, 540), ("MERT'E MESAJ GELDİ", "📱"), {"flash"}),                             # 10 mesaj
    S("corridor", [MER("shock", 360, 1.0)], (1.8, 490), ("MERT DONUP KALDI", "😨"), {"freeze"}),                              # 11 donup kaldı
    S("zroom", [me("idle")], (1.5, 520), ("MESAJDA NE YAZIYORDU?", "🤔")),                                                    # 12 sence
    S("zroom", [me("arms")], (1.0, 640), None, {"vote"}),                                                                    # 13 intikam mı
    S("zroom", [me("arms")], (1.0, 640), None, {"vote"}),                                                                    # 14 sır mı
    S("zroom", [me("arms")], (1.0, 640), None, {"vote", "yaz"}),                                                             # 15 yorumlara yaz
]
