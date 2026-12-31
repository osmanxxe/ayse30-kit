"""HİSSE serisi (ayse30_gun hesabı, akşam videosu) — bir günün videosunu üretir.
Kullanım: GUN=01 python3 make_hisse.py   (ses/hisse_gunNN.mp3 + .txt + bolumler/hisse_gunNN.py + hisse_cfg/gunNN.json gerekir)
Kullanım:  EP=4 python3 make_zeynep.py            -> video/Zeynep_Gun04.mp4
Kontrol:   EP=4 STILL=1,5,10 python3 make_zeynep.py -> chk/kontrol_zey4.jpg (o saniyelerin kareleri)
Parça:     EP=4 START=0 END=15 python3 make_zeynep.py ... sonra birlestir.py  (süre sınırı olan ortamlar için)
Gerekenler: ses/zeynep_gunNN.mp3 + (ses/zeynep_gunNN.txt  veya  ses/zeynep_gunNN_w.json) + bolumler/gunNN.py"""
import json, math, os
from pathlib import Path
from engine import *
from rig import figure

ROOT = Path(__file__).resolve().parent
GUN = os.environ.get("GUN", "01"); CFG = json.load(open(ROOT / "hisse_cfg" / f"gun{GUN}.json", encoding="utf-8")); EP = int(GUN)
AUDIO = os.environ.get("AUDIO", str(ROOT / "ses" / f"hisse_gun{GUN}.mp3")); WJ = str(ROOT / "ses" / f"hisse_gun{GUN}_w.json")
HANDLE = os.environ.get("HANDLE", "@hesap_adi")
OUT = os.environ.get("OUT", str(ROOT / "video" / f"Hisse_Gun{GUN}.mp4"))
TXT = ROOT / "ses" / f"hisse_gun{GUN}.txt"
if os.path.exists(WJ):      # hazır kelime zamanları varsa (bu pakette 1-13. günler için var)
    RAW = json.load(open(WJ, encoding="utf-8")); SENTS, cur = [], []
    for s_, e_, w in RAW:
        cur.append(w)
        if w[-1] in ".?!": SENTS.append(" ".join(cur)); cur = []
    if cur: SENTS.append(" ".join(cur))
    TIMES, WORDS, DUR = timings(SENTS, AUDIO, WJ)
else:                       # yeni bölüm: metin dosyası + sessizlik/hece hizalaması (Whisper gerekmez)
    import re as _re
    SENTS = [x.strip() for x in _re.findall(r"[^.?!]+[.?!]+", TXT.read_text(encoding="utf-8").replace("\n", " ")) if x.strip()]
    TIMES, WORDS, DUR = timings(SENTS, AUDIO, None)
def wt(i, sub):
    for (si, w, a, b) in WORDS:
        if si == i and w.replace("İ", "i").lower().startswith(sub): return a
    return TIMES[i][0]

IK = "zey2"          # Zeynep'in o günkü hali (bölüm dosyasında değiştirilebilir)
Z3 = "zey3"          # dalgalı saçlı yeni hali (3. günden sonra varsayılan)
def S(bg, cast, camz=(1.0, 640), tag=None, fx=(), emoji=None, bubble=None, chart=None):
    return dict(bg=bg, cast=cast, cam=camz, tag=tag, fx=set(fx), emoji=emoji, bubble=bubble, chart=chart)
def me(p="idle", x=360, s=1.0, ch=None): return (ch or IK, x, s, p, False)
HAT = lambda p="idle", x=520, s=0.92: ("hatice", x, s, p, True)
DEF = lambda p="idle", x=520, s=0.92: ("defne_z", x, s, p, True)
LAR = lambda p="scheme", x=520, s=0.95: ("lara", x, s, p, True)
MER = lambda p="idle", x=520, s=0.95: ("mert", x, s, p, True)
EMR = lambda p="idle", x=190, s=0.95: ("ela", x, s, p, False)
ANN = lambda p="idle", x=520, s=0.92: ("anne_z", x, s, p, True)
BAB = lambda p="idle", x=520, s=0.95: ("baba", x, s, p, True)
MUD = lambda p="idle", x=520, s=0.95: ("mudur", x, s, p, True)
LAN = lambda p="idle", x=520, s=0.95: ("lara_anne", x, s, p, True)
VOTE = None; HL = set(); PLAN = []; ENDCARD = ("ABD BORSASI | ANALİZLER | EĞİTİM", "Yatırımlar risk içerir.", "Geçmiş performans gelecekteki getirileri garanti etmez.")
MSG = ("Sınıf Grubu", "Yeni mesaj", "")          # "msgcard" efektinin yazıları (emoji koyma, kutu çıkar)
CAL = "1"                                       # "calendar" efektindeki sayı
CHECK = []                                      # "checklist" efektinin maddeleri
# Bölümün çekim planı: bolumler/gunNN.py  (VOTE, HL, PLAN, istenirse IK burada tanımlanır)
exec(open(ROOT / "bolumler" / f"hisse_gun{GUN}.py", encoding="utf-8").read())
GROUPS = caption_groups(WORDS, HL)
SH = PLAN

assert len(SH) == len(SENTS), (len(SH), len(SENTS))

# ---------------------------------------------------------------- pozlar
def pose(p, t, st, dur):
    bl = lambda e: blink_expr(t, e)
    talk = "talk1" if int(t * 7) % 2 else "talk0"
    if p == "idle": return idle(t, expr=bl("normal"))
    if p == "talk": return idle(t, expr=talk, aR=(40, -30))
    if p in ("happy", "sad", "shock", "eek", "blink", "cry", "scheme"): return idle(t, expr=bl(p) if p in ("happy", "sad") else p)
    if p == "laugh": return idle(t, expr="happy", ty=-6 * abs(math.sin(t * 10)), aL=(-40, 60), aR=(40, -60))
    if p == "dreamy": return idle(t, expr="happy", head=8 * math.sin(t * 2), tr=3 * math.sin(t * 2))
    if p == "wave": return wave(t, expr=bl("happy"))
    if p == "walk": return walk(t, expr=bl("happy"))
    if p == "walk_in": return walk(t, expr=bl("normal"))
    if p == "jump": return arms_up_jump(t, expr="happy")
    if p == "arms": return idle(t, expr="happy", aL=(-160, 10), aR=(160, -10))
    if p == "point": return point_viewer(t, expr=bl("happy"))
    if p == "phone": return film(t, expr="shock")
    if p == "sway": return idle(t, expr="eek", tr=9 * math.sin(t * 5), aL=(-110, 30), aR=(110, -30))
    if p == "fall": return trip_fall(t, st + 0.5, dur=1.0, side=1) if t > st + 0.5 else idle(t, expr="eek", tr=12 * math.sin(t * 8))
    if p == "spin": return idle(t, expr="happy", tr=6 * math.sin(t * 6), aL=(-140, 40), aR=(140, -40), head=6 * math.sin(t * 6))
    if p == "kneel": return idle(t, expr="normal", ty=60, aR=(60, -40), head=-6)
    if p == "fists": return idle(t, expr="scheme", aL=(-70, 110), aR=(70, -110), hL="fist", hR="fist")
    if p == "hands_up": return idle(t, expr="happy", aL=(-150, 40), aR=(150, -40), hL="open", hR="open")
    if p == "hold": return idle(t, expr=bl("happy"), aR=(110, -70), hR="fist")
    if p == "hand": return idle(t, expr=bl("happy"), aR=(80, -95), hR="open")
    if p == "lean": return idle(t, expr="happy", tr=-8, head=-10)
    return idle(t, expr=bl("normal"))

# ---------------------------------------------------------------- objeler
def draw_pen(img, x, y, s=1.0, ang=-30):
    if s < 0.35: return
    im = Image.new("RGBA", (int(300 * s), int(50 * s))); d = ImageDraw.Draw(im)
    d.rounded_rectangle((40 * s, 10 * s, 290 * s, 40 * s), int(10 * s), fill=(60, 120, 220), outline=BLACK, width=4)
    d.polygon([(40 * s, 10 * s), (40 * s, 40 * s), (6 * s, 25 * s)], fill=(240, 220, 180), outline=BLACK)
    d.polygon([(16 * s, 20 * s), (16 * s, 30 * s), (6 * s, 25 * s)], fill=(30, 60, 150))
    for k in range(4): d.arc((262 * s + k * 5 * s, 8 * s, 290 * s, 42 * s), 260, 300, fill=(200, 200, 210), width=3)
    im = im.rotate(ang, expand=True, resample=Image.BICUBIC); img.alpha_composite(im, (int(x - im.width / 2), int(y - im.height / 2)))
def draw_book(img, x, y, s=1.0, col=(200, 40, 60), title="LİSE 2015"):
    im = Image.new("RGBA", (int(240 * s), int(300 * s))); d = ImageDraw.Draw(im)
    d.rounded_rectangle((8, 8, 232 * s, 292 * s), 14, fill=col, outline=BLACK, width=6)
    d.rectangle((24 * s, 8, 40 * s, 292 * s), fill=tuple(max(0, c - 40) for c in col))
    d.text((136 * s, 120 * s), "YILLIK", font=anton(int(44 * s)), fill=(255, 220, 120), anchor="mm")
    d.text((136 * s, 180 * s), title, font=anton(int(28 * s)), fill=WHITE, anchor="mm")
    img.alpha_composite(im, (int(x - im.width / 2), int(y - im.height / 2)))
def note_card(img, t, st):
    a = back_out((t - st) / 0.35)
    if a <= 0.02: return
    w, h = 520, 330
    im = Image.new("RGBA", (w + 16, h + 16)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((8, 8, w + 8, h + 8), 18, fill=(0, 0, 0, 90)); d.rounded_rectangle((0, 0, w, h), 18, fill=(255, 250, 236), outline=BLACK, width=6)
    for k in range(6): d.line((30, 70 + k * 44, w - 30, 70 + k * 44), fill=(200, 215, 235), width=2)
    d.line((70, 20, 70, h - 20), fill=(240, 150, 150), width=3)
    f = ImageFont.truetype(str(Path(__file__).resolve().parent / "fonts" / "Anton.ttf"), 40)
    try: f = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSerif-Italic.ttf", 34)
    except Exception: pass
    for k, ln in enumerate(("Gülüşün çok güzel,", "keşke daha çok", "gülsen.")): d.text((92, 58 + k * 50), ln, font=f, fill=(30, 50, 140))
    d.text((w - 40, h - 40), "— ?", font=f, fill=(120, 120, 140), anchor="rm")
    im = im.resize((max(1, int(im.width * a)), max(1, int(im.height * a))))
    img.alpha_composite(im, (int(360 - im.width / 2), int(450 - im.height / 2)))
def nails(img, x, y, kind, t):
    d = ImageDraw.Draw(img)
    d.rounded_rectangle((x - 80, y - 20, x + 80, y + 120), 40, fill=(239, 193, 159), outline=BLACK, width=5)
    for k in range(4):
        fx = x - 66 + k * 40; L = 150 if kind == "nail_long" else 50
        d.rounded_rectangle((fx, y - L, fx + 30, y + 10), 15, fill=(239, 193, 159), outline=BLACK, width=4)
        if kind == "nail_long": d.rounded_rectangle((fx + 2, y - L - 60, fx + 28, y - L + 30), 12, fill=(220, 40, 90), outline=BLACK, width=3)
        elif kind == "nail_pink": d.rounded_rectangle((fx + 5, y - L + 2, fx + 25, y - L + 26), 9, fill=(255, 182, 206), outline=BLACK, width=3)
        else: d.rectangle((fx + 6, y - L + 4, fx + 24, y - L + 12), fill=(210, 150, 130))
def cat(img, x, y, mode, t):
    if mode == "sleep":
        emo(img, "🐈", x, y, 110); emo(img, "💤", x + 60, y - 70 - 10 * math.sin(t * 3), 60)
    elif mode == "top":
        d = ImageDraw.Draw(img); d.rectangle((40, 360, 250, 980), fill=(196, 150, 104), outline=BLACK, width=6)
        emo(img, "🙀", 145, 300 + 6 * math.sin(t * 20), 120)
    else: emo(img, "🐈", x, y, 110)


PRICE = [CFG["onceki"], CFG["simdi"]]   # yalnızca doğrulanmış iki fiyat; aradaki çizgi düz (ara hareket UYDURULMAZ)
PK = 1
def tr(v): return f"{v:.2f}".replace(".", ",")
def draw_chart(sc, prog, entry=False, peak=False, now=False, t=0.0, gizli=False):
    """Monitör ekranı. Eksen rakamı yok; yalnızca ticker, önceki kapanış ve (varsa) şimdiki fiyat etiketleri."""
    d = ImageDraw.Draw(sc, "RGBA"); X0, Y0, X1, Y1 = 316, 306, 694, 638
    def P2(x, y): return (int(x * 2), int(y * 2))
    d.rounded_rectangle((P2(X0, Y0), P2(X1, Y1)), 14, fill=(11, 18, 32, 255))
    d.text(P2(X0 + 16, Y0 + 24), "? ? ? ?" if gizli else CFG["ticker"], font=anton(54), fill=(255, 255, 255), anchor="lm")
    d.text(P2(X1 - 16, Y0 + 24), "ABD BORSASI", font=anton(26), fill=(140, 160, 200), anchor="rm")
    gx0, gx1, gy0, gy1 = X0 + 22, X1 - 22, Y1 - 28, Y0 + 90
    for k in range(4): d.line((P2(gx0, gy1 + k * (gy0 - gy1) / 3), P2(gx1, gy1 + k * (gy0 - gy1) / 3)), fill=(40, 55, 85, 255), width=2)
    n = 1; lo, hi = PRICE[0] - (PRICE[1] - PRICE[0]) * 0.35, PRICE[1] + (PRICE[1] - PRICE[0]) * 0.25
    pts = [(gx0 + (gx1 - gx0) * i / n, gy0 - (gy0 - gy1) * (v - lo) / (hi - lo)) for i, v in enumerate(PRICE)]
    a, b = pts[0], pts[1]; cut = [a, (a[0] + (b[0] - a[0]) * prog, a[1] + (b[1] - a[1]) * prog)]
    col = (60, 230, 140, 255)
    if prog > 0.01:
        d.polygon([P2(*p) for p in cut] + [P2(cut[-1][0], gy0), P2(cut[0][0], gy0)], fill=(col[0], col[1], col[2], 55))
        d.line([P2(*p) for p in cut], fill=col, width=9, joint="curve")
        ex, ey = cut[-1]; d.ellipse((P2(ex - 8, ey - 8), P2(ex + 8, ey + 8)), fill=(255, 255, 255, 255), outline=col, width=4)
    if entry:
        ex, ey = pts[0]; d.ellipse((P2(ex - 9, ey - 9), P2(ex + 9, ey + 9)), fill=(255, 212, 0, 255), outline=(0, 0, 0, 255), width=3)
        d.rounded_rectangle((P2(ex + 4, ey - 52), P2(ex + 190, ey - 20)), 10, fill=(255, 212, 0, 255)); d.text(P2(ex + 97, ey - 36), "KAPANIŞ " + tr(PRICE[0]) + " $", font=anton(26), fill=(0, 0, 0), anchor="mm")
    if peak and prog >= 0.99:
        ex, ey = pts[1]; d.ellipse((P2(ex - 9, ey - 9), P2(ex + 9, ey + 9)), fill=(255, 255, 255, 255), outline=(60, 230, 140, 255), width=4)
        _w = 15 * len(CFG.get("seans","ÖĞLE") + " " + tr(PRICE[1]) + " $") + 30; d.rounded_rectangle((P2(ex - _w, ey + 10), P2(ex - 10, ey + 42)), 10, fill=(60, 230, 140, 255)); d.text(P2(ex - 10 - (_w - 10) / 2, ey + 26), CFG.get("seans","ÖĞLE") + " " + tr(PRICE[1]) + " $", font=anton(26), fill=(0, 0, 0), anchor="mm")

# ---------------------------------------------------------------- KARE
def frame(t):
    i = next((j for j, (a, b) in enumerate(TIMES) if t < b), len(TIMES) - 1)
    sc_ = SH[i]; st, en = TIMES[i]; f = (t - st) / max(0.3, en - st); dur = en - st
    sc = stage(sc_["bg"]); fx = sc_["fx"]
    ch_ = sc_.get("chart")
    if ch_:
        p0, p1, ent, pk, nw = ch_; draw_chart(sc, p0 + (p1 - p0) * ease(min(1, f * 1.3)), ent, pk, nw, t, "gizli" in fx)
    if "stage" in fx:
        d = ImageDraw.Draw(sc); d.rectangle((0, 1940, 1440, 2560), fill=(80, 46, 90)); d.rectangle((0, 1940, 1440, 1972), fill=(240, 200, 90))
    if "spot" in fx:
        g = Image.new("RGBA", sc.size, (0, 0, 0, 0)); dg = ImageDraw.Draw(g); dg.polygon([(620, 0), (820, 0), (1120, 2400), (320, 2400)], fill=(255, 245, 200, 50)); sc.alpha_composite(g)
    if "cat_top" in fx: pass
    for (ch, x, s, p, flp) in sc_["cast"]:
        if s <= 0: continue
        if "transform" in fx and ch == IK and t >= st + dur * 0.5: ch = Z3
        xx = x
        if p == "walk": xx = x - 120 + 240 * ease(f) if "walkpair" not in fx else x - 60 + 120 * f
        if p == "walk_in": xx = -60 + 420 * ease(min(1, f * 1.4))
        put(sc, figure(pose(p, t, st, dur), ch), xx + (fall_dx(t, st + 0.5, 1.0) if p == "fall" and t > st + 0.5 else 0), 1180 if s >= 0.9 else 1100, s, flip=flp)
    shake = 12 * max(0, 1 - (t - st) / 0.4) if "shake" in fx else 0
    z, cy = sc_["cam"]
    img = cam(sc, push(z, f, 0.06), 360, cy, shake, t)
    if "freeze" in fx:
        g = Image.new("RGBA", img.size, (170, 220, 255, 70)); img.alpha_composite(g); emo(img, "🧊", 580, 300, 100)
    if "rain" in fx:
        d = ImageDraw.Draw(img)
        for k in range(70):
            x = (k * 97 + t * 900 * (1 + k % 3) * 0.3) % 760 - 20; y = (k * 211 + t * 1400) % 1300 - 20
            d.line((x, y, x - 8, y + 34), fill=(200, 220, 255, 170), width=3)
    if "umbrella" in fx:
        d = ImageDraw.Draw(img); cx0, cy0 = 385, 210
        d.pieslice((cx0 - 260, cy0 - 120, cx0 + 260, cy0 + 150), 180, 360, fill=(220, 60, 80), outline=BLACK, width=7)
        for k in range(1, 4): d.line((cx0, cy0 - 120, cx0 - 260 + k * 130, cy0 + 15), fill=(160, 30, 50), width=4)
        d.line((cx0, cy0 + 15, cx0, cy0 + 300), fill=BLACK, width=8)
    if "hearts" in fx: hearts(img, t, 170, 3)
    if "confetti" in fx: confetti(img, t, 28)
    if "flash" in fx: flash(img, max(0, 0.9 - (t - st) * 3))
    if "sparkle" in fx:
        for k in range(8): a = t * 1.5 + k * 0.8; emo(img, "✨", 360 + 260 * math.cos(a), 520 + 300 * math.sin(a), 50)
    if "music" in fx:
        for k in range(5): ph = (t * 0.6 + k / 5) % 1; emo(img, "🎵", 80 + k * 140, 820 - 500 * ph, 54)
    if "laughs" in fx:
        for k in range(6): ph = (t * 0.9 + k / 6) % 1; emo(img, "😂", 60 + k * 120, 900 - 500 * ph, 60)
    if "snip" in fx:
        for k in range(3): emo(img, "✂️", 330 + 40 * math.sin(t * 9 + k), 330 + k * 40, 70)
    if "transform" in fx:
        tw = st + dur * 0.5
        if t >= tw: flash(img, max(0, 0.9 - (t - tw) * 3)); confetti(img, t, 25)
    if "mirror" in fx:
        ov = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(ov); cx0, cy0, rx, ry = 360, 470, 270, 360
        d.rectangle((0, 0, W, H), fill=(190, 170, 176, 255)); d.ellipse((cx0 - rx, cy0 - ry, cx0 + rx, cy0 + ry), fill=(0, 0, 0, 0))
        d.ellipse((cx0 - rx - 26, cy0 - ry - 26, cx0 + rx + 26, cy0 + ry + 26), outline=(176, 124, 70, 255), width=36)
        d.ellipse((cx0 - rx - 26, cy0 - ry - 26, cx0 + rx + 26, cy0 + ry + 26), outline=BLACK, width=6); img.alpha_composite(ov)
    if "lunch" in fx:
        d = ImageDraw.Draw(img); d.rounded_rectangle((150, 760, 570, 820), 12, fill=(196, 150, 104), outline=BLACK, width=5)
        emo(img, "🍱", 260, 740, 70); emo(img, "🥪", 460, 740, 70)
    if "dimbg" in fx: dim(img, 0.25)
    if "eyes" in fx:
        for k in range(6): emo(img, "👀", 70 + k * 116, 330 + 30 * math.sin(t * 4 + k), 56)
    if "note" in fx: note_card(img, t, st + 0.1)
    if "paper" in fx:
        d = ImageDraw.Draw(img); d.rounded_rectangle((470, 520, 600, 690), 8, fill=WHITE, outline=BLACK, width=4)
        for k in range(5): d.line((486, 550 + k * 26, 584, 550 + k * 26), fill=(150, 150, 170), width=3)
    if "cat_sit" in fx: cat(img, 140, 880, "sit", t)
    if "cat_sleep" in fx: cat(img, 140, 880, "sleep", t)
    if "cat_top" in fx: cat(img, 0, 0, "top", t)
    if "calendar" in fx:
        d = ImageDraw.Draw(img); d.rounded_rectangle((470, 300, 680, 520), 16, fill=WHITE, outline=BLACK, width=6)
        d.rectangle((470, 300, 680, 360), fill=(220, 60, 80), outline=BLACK, width=6); d.text((575, 440), CAL, font=anton(110), fill=BLACK, anchor="mm")
    if "checklist" in fx:
        d = ImageDraw.Draw(img); d.rounded_rectangle((120, 140, 600, 560), 22, fill=WHITE, outline=BLACK, width=6)
        items = CHECK
        for k, it in enumerate(items):
            tt = st + 0.4 + k * dur * 0.16
            if t >= tt: d.text((170, 190 + k * 74), it, font=anton(38), fill=(40, 40, 40), anchor="lm"); emo(img, "✅", 555, 192 + k * 74, 44)
    if "msgcard" in fx:
        d = ImageDraw.Draw(img); a = back_out((t - st) / 0.3)
        if a > 0.05:
            d.rounded_rectangle((90, 200, 630, 470), 30, fill=(28, 26, 36), outline=BLACK, width=6)
            d.text((360, 240), MSG[0], font=anton(34), fill=WHITE, anchor="mm")
            d.rounded_rectangle((120, 290, 600, 440), 22, fill=(255, 95, 162))
            d.text((140, 330), MSG[1], font=anton(36), fill=WHITE, anchor="lm"); d.text((140, 390), MSG[2], font=anton(36), fill=WHITE, anchor="lm")
    if "callscreen" in fx:
        d = ImageDraw.Draw(img); d.rounded_rectangle((430, 300, 650, 700), 30, fill=(28, 26, 36), outline=BLACK, width=6)
        d.rounded_rectangle((446, 330, 634, 680), 18, fill=(60, 180, 110)); d.text((540, 420), "GELEN ARAMA", font=anton(26), fill=WHITE, anchor="mm")
        d.text((540, 500), "????", font=anton(40), fill=WHITE, anchor="mm"); emo(img, "📞", 540, 600, 70)
    if "ticker" in fx:
        a = back_out((t - st) / 0.35)
        if a > 0.05:
            d = ImageDraw.Draw(img); d.rounded_rectangle((60, 260, 660, 700), 30, fill=(11, 18, 32), outline=BLACK, width=6)
            d.text((360, 320), CFG["ticker"], font=anton(84), fill=WHITE, anchor="mm"); d.text((190, 420), tr(PRICE[0]) + " $", font=anton(64), fill=(255, 212, 0), anchor="mm"); d.text((530, 420), tr(PRICE[1]) + " $", font=anton(64), fill=(255, 212, 0), anchor="mm")
            d.line((300, 420, 400, 420), fill=(255, 212, 0), width=10); d.polygon([(420, 420), (390, 395), (390, 445)], fill=(255, 212, 0))
            d.text((360, 540), "+%" + CFG["yuzde"], font=anton(120), fill=(60, 230, 140), anchor="mm")
            d.text((360, 640), "ÖNCEKİ KAPANIŞTAN " + CFG.get("seans","ÖĞLE") + " FİYATINA HAREKET", font=anton(26 if len(CFG.get("seans","ÖĞLE")) < 7 else 21), fill=(170, 185, 215), anchor="mm")
    if "warn" in fx:
        a = back_out((t - st) / 0.35)
        if a > 0.05:
            d = ImageDraw.Draw(img); d.rounded_rectangle((50, 300, 670, 560), 28, fill=(255, 212, 0), outline=BLACK, width=6)
            d.text((360, 385), CFG.get("seans","ÖĞLE") + " FİYATI", font=anton(80 if len(CFG.get("seans","ÖĞLE")) <= 6 else 50), fill=BLACK, anchor="mm"); d.text((360, 470), "SATIŞ FİYATI DEĞİL", font=anton(64), fill=(200, 30, 30), anchor="mm")
    if "endcard" in fx:
        a = back_out((t - st) / 0.35)
        if a > 0.05:
            d = ImageDraw.Draw(img); d.rounded_rectangle((30, 150, 690, 250), 22, fill=(11, 18, 32), outline=YEL, width=5)
            d.text((360, 200), ENDCARD[0], font=anton(40), fill=YEL, anchor="mm")
            d.rounded_rectangle((30, 1100, 690, 1200), 16, fill=(0, 0, 0, 190))
            d.text((360, 1130), ENDCARD[1], font=anton(30), fill=WHITE, anchor="mm"); d.text((360, 1170), ENDCARD[2], font=anton(30), fill=WHITE, anchor="mm")
    if "hook" in fx:    # kart üstte: ilk karede yüz görünsün (31 Aralık 2026)
        a = back_out((t - st + 0.25) / 0.3)
        d = ImageDraw.Draw(img); d.rounded_rectangle((40, 108, 680, 368), 30, fill=(11, 18, 32), outline=YEL, width=8)
        outlined(img, (360, 146), CFG.get("donem", "1 GÜNDE"), anton(46), WHITE, 5)
        outlined(img, (360, 240), "+%" + CFG["yuzde"], anton(int(124 * max(0.6, min(1.08, a)))), (60, 230, 140), 8)
        outlined(img, (360, 334), "BU HİSSE HANGİSİ?", anton(44), YEL, 5)
    if "news" in fx:
        a = back_out((t - st) / 0.3)
        if a > 0.05:
            d = ImageDraw.Draw(img); d.rounded_rectangle((50, 300, 670, 580), 28, fill=WHITE, outline=BLACK, width=6)
            d.rounded_rectangle((80, 330, 320, 400), 14, fill=(200, 30, 30)); d.text((200, 365), "HABER", font=anton(46), fill=WHITE, anchor="mm")
            d.text((360, 490), CFG.get("haber", ""), font=anton(48), fill=BLACK, anchor="mm")
    if "cta" in fx:     # yüzü kapatmaması için gövde hizasında
        k = 1 + 0.05 * math.sin(t * 8)
        d = ImageDraw.Draw(img); d.rounded_rectangle((360 - 310 * k, 800, 360 + 310 * k, 920), 40, fill=(38, 160, 230), outline=WHITE, width=6)
        d.text((360, 860), "KANAL LİNKİ BİYODA", font=anton(int(58 * k)), fill=WHITE, anchor="mm")
    em = sc_.get("emoji")
    if em:
        kind, tin = em; tt = st + tin
        if t >= tt:
            a = back_out((t - tt) / 0.35)
            if kind == "pen": draw_pen(img, 560, 760, 0.8 * min(1, a), -25 + 6 * math.sin(t * 3))
            elif kind == "pen_big": draw_pen(img, 360, 820, 1.4 * min(1, a), -10)
            elif kind == "box":
                d = ImageDraw.Draw(img); d.rectangle((420, 700, 660, 900), fill=(196, 150, 104), outline=BLACK, width=6); d.polygon([(420, 700), (460, 640), (700, 640), (660, 700)], fill=(170, 125, 84), outline=BLACK)
            elif kind == "yearbook": draw_book(img, 540, 560, 0.8 * min(1, a))
            elif kind in ("nail_bad", "nail_long", "nail_pink"): nails(img, 540, 780, kind, t)
            elif kind == "giftbox": emo(img, "🎁", 380, 640, int(110 * min(1, a)))
            elif kind == "pearls": emo(img, "🤍", 230, 640, int(80 * min(1, a))); emo(img, "🤍", 490, 640, int(80 * min(1, a)))
    tg = sc_.get("tag")
    if tg: tag(img, tg[0], 360, 200, st + 0.15, t, size=54 if len(tg[0]) < 14 else 44, emoji=tg[1], bg_col=YEL, fg=BLACK)
    bb = sc_.get("bubble")
    if bb: bubble(img, bb[0], bb[1], bb[2], st + 0.1, t, w=min(400, 60 + 22 * len(bb[0])))
    if "vote" in fx and VOTE:
        dim(img, 0.4); outlined(img, (360, 170), "YARIN NEYE BAKALIM?", anton(56), YEL, 8)
        v0 = next(k for k, s in enumerate(SH) if "vote" in s["fx"])
        tag(img, VOTE[0], 200, 330, TIMES[v0][0], t, bg_col=(60, 170, 160), fg=WHITE, size=44, rot=-5)
        tag(img, VOTE[1], 500, 430, TIMES[v0][0] + 0.4, t, bg_col=(255, 77, 141), fg=WHITE, size=44, rot=5)
        if "yaz" in fx: outlined(img, (360, 560), "YORUMLARA YAZ", anton(56), WHITE, 7)
    if "yaz" in fx and not VOTE:
        outlined(img, (360, 180), "YORUMLARA YAZ", anton(64), YEL, 8)
    if "follow" in fx:
        outlined(img, (360, 200), "TAKİP ET", anton(84), YEL, 8); outlined(img, (360, 290), HANDLE, anton(52), WHITE, 6)
        outlined(img, (360, 360), "YARIN DEVAM", anton(40), WHITE, 5)
    if "disc" in fx:
        d = ImageDraw.Draw(img); d.rounded_rectangle((30, 1100, 690, 1200), 16, fill=(0, 0, 0, 190))
        d.text((360, 1130), ENDCARD[1], font=anton(30), fill=WHITE, anchor="mm"); d.text((360, 1170), ENDCARD[2], font=anton(30), fill=WHITE, anchor="mm")
    if "vote" not in fx:
        for a, b, g in GROUPS:
            if a <= t < b: caption(img, g, t, y=1010); break

    tag(img, "GÜN " + str(EP), 95, 70, 0, t, size=34, rot=-3)
    ImageDraw.Draw(img).rounded_rectangle((20, 1252, 20 + 680 * t / DUR, 1260), 4, fill=YEL)
    return img


if __name__ == "__main__":
    still = [float(x) for x in os.environ["STILL"].split(",")] if os.environ.get("STILL") else None
    os.makedirs(os.path.dirname(OUT), exist_ok=True); os.makedirs(ROOT / "chk", exist_ok=True)
    render(frame, DUR, OUT, AUDIO, still, str(ROOT / "chk" / f"kontrol_hisse{GUN}.jpg"))
