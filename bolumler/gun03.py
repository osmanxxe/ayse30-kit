# 3. GÜN — Sıra saçımda (kuaför Hatice abla, Defne, Lara "Peruk mu bu canım?")
# Kural: PLAN'daki her S(...) satırı metindeki BİR cümleye karşılık gelir, sıra ve sayı aynı olmalı.
IK = "zey2"                                   # bu bölüm örgülü halle başlıyor, "transform" ile zey3'e geçiyor
VOTE = ("CEVAP VER", "GÖRMEZDEN GEL")         # son sahnedeki oylama etiketleri
HL = {"SAÇIMDA.", "HATİCE", "DEFNE", "LARA", "BENDİM.", "PERUK"}   # altyazıda sarı yanacak kelimeler (BÜYÜK harf)
PLAN = [

      S("zroom", [me("wave")], (1.15, 600), fx={"daytag"}),
      S("zroom", [me("sad")], (2.0, 470), ("SIRA: SAÇ", "💇")),
      S("kuafor", [me("walk", 300, 0.95), HAT("happy", 540)], (1.0, 640), ("HATİCE ABLA", "✂️")),
      S("kuafor", [me("blink", 300, 0.95), HAT("shock", 520)], (1.0, 640), ("ÖRGÜ ÇÖZÜLDÜ", "🪢")),
      S("kuafor", [me("sad", 300, 0.95), HAT("talk", 520)], (1.0, 640), None, bubble=("Bu saç neden saklandı?", 300, 250)),
      S("kuafor", [me("blink", 300, 0.95), HAT("happy", 520)], (1.0, 640), ("DOĞAL DALGALAR", "✨"), {"snip", "transform"}),
      S("zroom", [me("shock", ch=Z3)], (1.8, 470), None, {"mirror"}),
      S("zroom", [me("happy", ch=Z3)], (2.2, 460), ("BENDİM", "💛"), {"mirror"}),
      S("zroom", [me("happy", ch=Z3)], (1.6, 500), ("İLK KEZ SAKLANMIYOR", "💛"), {"sparkle"}),
      S("corridor", [("asya", 120, 0.66, "shock", False), ("kaan", 600, 0.66, "shock", True), me("walk", ch=Z3)], (1.0, 640), ("DÖNÜP BAKTILAR", "👀")),
      S("canteen", [me("idle", 260, 0.95, Z3), DEF("walk", 560)], (1.0, 640), ("DEFNE", "🎒")),
      S("canteen", [me("shock", 260, 0.95, Z3), DEF("happy", 500)], (1.0, 640), None, bubble=("Burası boş mu?", 330, 250)),
      S("canteen", [me("happy", 260, 0.95, Z3), DEF("happy", 500)], (1.3, 560), ("BOŞTU", "😊"), {"hearts"}),
      S("canteen", [me("talk", 260, 0.95, Z3), DEF("talk", 500)], (1.0, 640), ("İLK KEZ BİRİYLE", "🍱"), {"lunch"}),
      S("canteen", [DEF("happy", 360, 1.0)], (1.8, 470), ("O DA BURSLU", "🤝")),
      S("canteen", [DEF("blink", 360, 1.0)], (1.8, 470), ("SIR", "🤫")),
      S("canteen", [me("shock", 220, 0.92, Z3), DEF("shock", 380, 0.85), LAR("walk", 600)], (1.0, 640), ("LARA", "😈")),
      S("canteen", [me("shock", 260, 0.95, Z3), LAR("scheme", 450)], (1.3, 560), ("SAÇINA DOKUNDU", "✋"), {"shake"}),
      S("canteen", [me("sad", 260, 0.95, Z3), LAR("talk", 470)], (1.0, 640), None, bubble=("Peruk mu bu canım?", 290, 240)),
      S("canteen", [me("eek", 260, 0.95, Z3), LAR("scheme", 470)], (1.0, 640), ("HERKES BAKTI", "👀"), {"eyes", "dimbg"}),
      S("zroom", [me("sad", ch=Z3)], (1.5, 520), ("SENCE?", "🤔")),
      S("zroom", [me("arms", ch=Z3)], (1.0, 640), None, {"vote"}),
      S("zroom", [me("arms", ch=Z3)], (1.0, 640), None, {"vote"}),
      S("zroom", [me("arms", ch=Z3)], (1.0, 640), None, {"vote", "yaz"})
]
