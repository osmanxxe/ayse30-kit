# 5. GÜN — Cilt bakımı + entrika: Lara'nın serumu Zeynep'in çantasından çıkar, "hırsız!", müdür, Mert "kameralara bakalım".
IK = "zey3"
VOTE = ("LARA", "BAŞKASI")
HL = {"CİLT", "SERUMUNU", "SERUMU", "LARA", "LARA'NIN", "HIRSIZ!", "HIRSIZ", "MÜDÜR", "MERT", "KAMERALARA", "KİM", "PIRIL", "BEMBEYAZ"}
PLAN = [
    S("zroom", [me("wave")], (1.15, 600), fx={"daytag"}),                                                                  # 0 Beşinci gün.
    S("zroom", [me("point")], (1.4, 540), ("CİLT BAKIMI", "✨")),                                                           # 1 Cilt bakımı dediniz.
    S("canteen", [LAR("scheme", 470), me("sad", 260, 0.95)], (1.0, 640), ("3.000 TL SERUM", "💸"), {"sparkle"}),          # 2 Lara serumunu gösterdi
    S("zroom", [me("sad", 360, 1.0)], (1.6, 500), ("KAVANOZ BOŞ", "🫙")),                                                  # 3 kavanozumda o kadar para yoktu
    S("zroom", [me("dreamy", 260, 0.95), ANN("talk", 500)], (1.2, 580), ("YOĞURT · BAL · SALATALIK", "🥒")),              # 4 annem maske
    S("zroom", [me("happy", 360, 1.0)], (1.8, 470), ("PIRIL PIRIL", "✨"), {"sparkle"}),                                   # 5 yüzüm pırıl pırıl
    S("corridor", [me("walk", 360, 1.0), ("asya", 120, 0.66, "shock", False), ("kaan", 600, 0.66, "shock", True)], (1.0, 640), ("HERKES BAKTI", "👀"), {"eyes"}),  # 6
    S("canteen", [LAR("shock", 360, 1.0)], (1.9, 470), ("LARA ŞOK", "😳"), {"freeze"}),                                    # 7 bembeyaz
    S("canteen", [me("hold", 360, 1.0)], (1.4, 540), ("ÇANTAMI AÇTIM", "🎒")),                                             # 8
    S("canteen", [me("shock", 360, 1.0)], (1.8, 470), ("SERUM ÇANTAMDAN ÇIKTI", "😱"), {"flash", "shake"}),               # 9
    S("canteen", [me("eek", 360, 0.95), ("asya", 120, 0.66, "shock", False), ("kaan", 600, 0.66, "shock", True)], (1.0, 640), None, {"eyes", "dimbg"}),  # 10 sınıf bana döndü
    S("canteen", [LAR("point", 360, 1.0)], (1.3, 560), ("HIRSIZ!", "🚨"), {"shake"}, bubble=("Hırsız!", 330, 250)),         # 11
    S("corridor", [MUD("idle", 360, 1.0)], (1.4, 540), ("MÜDÜR GELDİ", "😨"), {"freeze"}),                                 # 12
    S("corridor", [me("sad", 260, 0.95), MER("talk", 470)], (1.0, 640), None, {"flash"}, bubble=("Kameralara bakalım.", 330, 250)),  # 13 Mert
    S("zroom", [me("idle")], (1.5, 520), ("SERUMU KİM KOYDU?", "🤔")),                                                    # 14
    S("zroom", [me("arms")], (1.0, 640), None, {"vote"}),                                                                  # 15 Lara mı?
    S("zroom", [me("arms")], (1.0, 640), None, {"vote"}),                                                                  # 16 Yoksa başkası mı?
    S("zroom", [me("arms")], (1.0, 640), None, {"vote", "yaz"}),                                                           # 17 Yorumlara yaz.
]
