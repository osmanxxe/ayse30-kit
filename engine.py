"""Bölüm motoru: kamera, altyazı, etiket, efektler, hareket pozları, zamanlama, render.
Ayşe/İkra motorunun kendi kendine yeten sürümü (dış dosyaya bağımlılık yok)."""
from ff import FFMPEG, duration as _ffdur
import json, math, os, subprocess
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
import rig
from rig import REST, figure, lerp_pose

ROOT = Path(__file__).resolve().parent
W, H, FPS = 720, 1280, 30
YEL = (255, 212, 0); WHITE = (255, 255, 255); BLACK = (0, 0, 0)
FLOOR = 980                                    # arka planlardaki zemin çizgisi

def _font_path():
    for p in (ROOT / "fonts" / "Anton.ttf", Path("/usr/share/fonts/truetype/google-fonts/Anton-Regular.ttf")):
        if p.exists(): return str(p)
    return "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"   # son çare (Anton'u fonts/ içine koy!)
ANTON = _font_path()
_fc = {}
def anton(sz):
    sz = max(8, int(sz))
    if sz not in _fc: _fc[sz] = ImageFont.truetype(ANTON, sz)
    return _fc[sz]

def ease(a): a = max(0.0, min(1.0, a)); return a * a * (3 - 2 * a)
def back_out(a):
    a = max(0.0, min(1.0, a)); c = 1.70158
    return 1 + (c + 1) * (a - 1) ** 3 + c * (a - 1) ** 2

_bg = {}
def bg(name):
    if name not in _bg: _bg[name] = Image.open(ROOT / "art_bg" / f"{name}.png").convert("RGBA")
    return _bg[name]

# ---------------------------------------------------------------- emoji (Noto Color Emoji varsa)
_emo = {}
def emoji_img(ch, size):
    key = (ch, size)
    if key in _emo: return _emo[key]
    for p in ("/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf", "/usr/share/fonts/noto/NotoColorEmoji.ttf"):
        if os.path.exists(p):
            f = ImageFont.truetype(p, 109)
            im = Image.new("RGBA", (160, 160)); ImageDraw.Draw(im).text((80, 80), ch, font=f, embedded_color=True, anchor="mm")
            im = im.crop(im.getbbox() or (0, 0, 1, 1)).resize((size, size), Image.LANCZOS)
            _emo[key] = im; return im
    _emo[key] = None; return None

def emo(img, ch, x, y, s=90):
    if s < 2: return
    e = emoji_img(ch, s)
    if e is not None and s > 0: img.alpha_composite(e, (int(x - s / 2), int(y - s / 2)))

# ---------------------------------------------------------------- sahne kurma ve kamera
def stage(room, figs=(), over=()):
    """room: arka plan adı. figs: [(katman, (dx,dy))]. over: karakterin ÖNÜNE gelecek katmanlar (masa vb.)."""
    img = bg(room).copy()
    for f, off in figs:
        img.alpha_composite(f, (int(off[0] * 2), int(off[1] * 2)))
    for o in over:
        img.alpha_composite(bg(o))
    return img

def cam(img2x, z, cx, cy, shake=0.0, t=0.0):
    """2x sahneden (cx,cy) merkezli, z yakınlaştırmalı 720x1280 kare keser. shake: piksel cinsinden sarsıntı."""
    cx += shake * math.sin(t * 91); cy += shake * math.cos(t * 77)
    w, h = W / z, H / z
    x0 = min(max(cx - w / 2, 0), W - w); y0 = min(max(cy - h / 2, 0), H - h)
    box = tuple(int(v * 2) for v in (x0, y0, x0 + w, y0 + h))
    return img2x.crop(box).resize((W, H), Image.LANCZOS)

def push(z0, f, amount=0.06):
    """Çekim boyunca yavaş yakınlaşma: sabit kamera YASAK, her çekim hafifçe nefes alır."""
    return z0 * (1 + amount * ease(f))

# ---------------------------------------------------------------- yazı katmanları
def outlined(img, xy, text, f, fill, stroke=8, anchor="mm"):
    ImageDraw.Draw(img).text(xy, text, font=f, fill=fill, stroke_width=stroke, stroke_fill=BLACK, anchor=anchor)

def caption(img, words, t, y=1010, size=66):
    """words: [(kelime, t0, t1, vurgu)]. Okunan kelime sarı + hafif büyük, okunmamışlar beyaz. Grup ilk geldiğinde 'pop' yapar."""
    t_in = words[0][1]
    a = ease((t - t_in + 0.05) / 0.12)
    sc = 0.78 + 0.22 * a + 0.06 * math.sin(min(1, a) * math.pi)
    f = anton(size * sc); sp = f.getlength(" ")
    ws = [f.getlength(w[0]) for w in words]; tot = sum(ws) + sp * (len(ws) - 1)
    if tot > W - 70:
        k = (W - 70) / tot; f = anton(size * sc * k); sp = f.getlength(" ")
        ws = [f.getlength(w[0]) for w in words]; tot = sum(ws) + sp * (len(ws) - 1)
    x = (W - tot) / 2
    for (w, t0, t1, hl), ww in zip(words, ws):
        on = t0 - 0.03 <= t
        col = YEL if (hl or (t0 - 0.03 <= t < t1 + 0.05)) else WHITE
        outlined(img, (x, y), w, f, col if on else (235, 235, 235), stroke=max(5, int(8 * sc)), anchor="ls")
        x += ww + sp

def tag(img, text, cx, cy, t_in, t, bg_col=YEL, fg=BLACK, size=44, rot=-3, emoji=None):
    """Sarı etiket: kalın siyah kenar + alt gölge, hafif eğik, 'back-out' ile zıplayarak gelir."""
    if t < t_in: return
    a = back_out((t - t_in) / 0.25)
    f = anton(size); tw = f.getlength(text); ew = size + 10 if emoji else 0; pad = 18
    bw, bh = int(tw + ew + pad * 2), int(size * 1.45)
    im = Image.new("RGBA", (bw + 12, bh + 12), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((6, 6, bw + 6, bh + 6), 10, fill=BLACK)
    d.rounded_rectangle((0, 0, bw, bh), 10, fill=bg_col, outline=BLACK, width=4)
    d.text((pad, bh / 2), text, font=f, fill=fg, anchor="lm")
    if emoji:
        e = emoji_img(emoji, size)
        if e is not None: im.alpha_composite(e, (int(pad + tw + 10), int(bh / 2 - size / 2)))
    im = im.rotate(rot, expand=True, resample=Image.BICUBIC)
    s = max(0.05, a)
    im = im.resize((max(1, int(im.width * s)), max(1, int(im.height * s))))
    img.alpha_composite(im, (int(cx - im.width / 2), int(cy - im.height / 2)))

def bubble(img, text, x, y, t_in, t, w=420, size=34):
    """Konuşma / mesaj balonu (beyaz, kuyruklu)."""
    if t < t_in: return
    a = back_out((t - t_in) / 0.25)
    f = anton(size); lines = []; cur = ""
    for word in text.split():
        if f.getlength((cur + " " + word).strip()) > w - 40 and cur: lines.append(cur); cur = word
        else: cur = (cur + " " + word).strip()
    lines.append(cur)
    bh = 30 + len(lines) * (size + 8)
    im = Image.new("RGBA", (w + 10, bh + 40)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, w, bh), 22, fill=WHITE, outline=BLACK, width=5)
    d.polygon([(60, bh - 3), (90, bh - 3), (50, bh + 34)], fill=WHITE, outline=BLACK); d.line([(62, bh - 3), (88, bh - 3)], fill=WHITE, width=6)
    for i, ln in enumerate(lines): d.text((w / 2, 20 + i * (size + 8) + size / 2), ln, font=f, fill=(20, 20, 20), anchor="mm")
    im = im.resize((max(1, int(im.width * a)), max(1, int(im.height * a))))
    img.alpha_composite(im, (int(x), int(y)))

def red_circle(img, cx, cy, rx, ry, prog, width=9):
    if prog <= 0: return
    ImageDraw.Draw(img).arc((cx - rx, cy - ry, cx + rx, cy + ry), -200, -200 + 380 * min(1, prog), fill=(235, 30, 30), width=width)

def dim(img, amt): img.alpha_composite(Image.new("RGBA", img.size, (0, 0, 0, int(255 * amt))))
def flash(img, amt):
    if amt > 0: img.alpha_composite(Image.new("RGBA", img.size, (255, 255, 255, int(255 * min(1, amt)))))

def confetti(img, t, n=46):
    d = ImageDraw.Draw(img); cols = [(255, 45, 111), (255, 212, 0), (127, 211, 255), (199, 125, 255), (255, 255, 255)]
    for k in range(n):
        ph = (t * 0.35 + k * 0.071) % 1; x = (k * 97) % 720 + 20 * math.sin(t * 3 + k); y = -20 + ph * 1320; a = t * 4 + k
        d.polygon([(x + 9 * math.cos(a), y + 5 * math.sin(a)), (x - 9 * math.cos(a), y - 5 * math.sin(a)),
                   (x - 9 * math.cos(a) + 4, y - 5 * math.sin(a) + 8), (x + 9 * math.cos(a) + 4, y + 5 * math.sin(a) + 8)], fill=cols[k % 5])

def puffs(img, cx, cy, t, t0):
    """Düşme anında toz bulutları."""
    a = (t - t0) / 0.6
    if not 0 <= a <= 1: return
    d = ImageDraw.Draw(img)
    for k in range(7):
        ang = math.pi * (0.1 + 0.8 * k / 6); r = 40 + 160 * ease(a); s = 34 * (1 - a) + 10
        x, y = cx + r * math.cos(ang) * (1 if k % 2 else -1), cy - r * 0.35 * math.sin(ang)
        d.ellipse((x - s, y - s, x + s, y + s), fill=(255, 255, 255, int(220 * (1 - a))), outline=(0, 0, 0, int(200 * (1 - a))), width=3)

def hearts(img, t, x0=180, n=4):
    for k in range(n):
        ph = (t * 0.8 + k * 0.25) % 1
        emo(img, "💗", x0 + k * 120, 470 - 240 * ph, int(50 + 20 * math.sin(ph * 3)))

# ---------------------------------------------------------------- HAREKETLER (her biri poz sözlüğü döndürür)
def P(**kw): p = dict(REST); p.update(kw); return p

def idle(t, **kw):
    """Durma pozu bile canlı: nefes (ty), kafa sallantısı, kol sarkması hafif değişir."""
    b = math.sin(t * 2.2)
    p = P(ty=2.5 * b, head=2 * math.sin(t * 1.3), hair=-1.5 * b, aL=(-8 - 2 * b, 6), aR=(8 + 2 * b, -6))
    p.update(kw); return p

def blink_expr(t, expr, period=3.1):
    return "blink" if (t % period) < 0.12 else expr

def walk(t, speed=1.8, **kw):
    """Yürüme döngüsü: bacaklar zıt fazda, kollar bacaklara ters sallanır, gövde her adımda iner-kalkar."""
    w = t * 2 * math.pi * speed; s = math.sin(w)
    p = P(ty=-8 * abs(math.cos(w)), tr=1.5 * s, head=-1.5 * s, hair=-4 * math.cos(w),
          lL=(-2 + 22 * s, 30 * max(0, -math.sin(w + 0.6))), lR=(2 - 22 * s, -30 * max(0, math.sin(w + 0.6))),
          aL=(-10 - 24 * s, 14), aR=(10 - 24 * s, -14))
    p.update(kw); return p

def trip_fall(t, t0, dur=1.1, side=1, **kw):
    """Takılma + düşme. t0: takılma anı. 0-0.25 öne savrulma ve kol çırpma, 0.25-0.7 devrilme, 0.7+ yerde.
    side=+1 sağa, -1 sola devrilir. Gövde kalça etrafında döner, ty ile kalça zemine iner."""
    a = (t - t0) / dur
    if a < 0: return walk(t, **kw)
    if a < 0.25:
        k = ease(a / 0.25)
        p = P(expr="shock", tr=-12 * side * k, ty=-10 * k, lL=(-30 * k, 40 * k), lR=(25 * k, -10),
              aL=(-40 - 120 * k * (0.6 + 0.4 * math.sin(t * 40)), 20), aR=(40 + 120 * k * (0.6 + 0.4 * math.cos(t * 40)), -20))
    elif a < 0.7:
        k = ease((a - 0.25) / 0.45)
        p = P(expr="shock", tr=-12 * side + (-76 * side) * k, ty=-10 + 142 * k, tx=-240 * side * k,
              lL=(-30 + 10 * k, 40), lR=(25, -10 + 30 * k), aL=(-160, 30), aR=(160, -30))
    else:
        k = ease(min(1, (a - 0.7) / 0.3))
        p = P(expr="eek" if a < 1.4 else "cry", tr=-88 * side, ty=132 + 6 * math.sin(k * math.pi), tx=-240 * side,
              lL=(-20, 40), lR=(25, 20), aL=(-150 + 20 * k, 20), aR=(150 - 20 * k, -20))
    p.update(kw); return p

def fall_dx(t, t0, dur=1.1, side=1):
    """trip_fall tuvalde gövdeyi sola kaydırır (kafa kesilmesin diye); sahnede aynı yerde kalsın diye put x'ine eklenir."""
    a = (t - t0) / dur
    return 0 if a < 0.25 else 120 * side * ease(min(1, (a - 0.25) / 0.45))

def wave(t, **kw):
    p = idle(t, aR=(150, -40 + 30 * math.sin(t * 9)), hR="open"); p.update(kw); return p

def arms_up_jump(t, **kw):
    j = abs(math.sin(t * 7))
    p = P(ty=-14 * j, aL=(-160, 10), aR=(160, -10), lL=(-6, 10 * j), lR=(6, -10 * j), head=3 * math.sin(t * 7))
    p.update(kw); return p

def point_viewer(t, **kw):
    p = idle(t, aR=(100, -25), hR="point"); p.update(kw); return p

def film(t, **kw):
    """Telefonla çekim: sağ kol IK ile yüz hizasına."""
    p = idle(t, ikR=((470, 470 + 4 * math.sin(t * 3)), -1), hR="phone", head=-4); p.update(kw); return p

# ---------------------------------------------------------------- ZAMANLAMA
def timings(sentences, audio, words_json=None):
    """(TIMES, WORDS, dur). TIMES[i]=(başla,bitir) cümle penceresi; WORDS=[(i,kelime,t0,t1)].
    1) words_json (Whisper çıktısı) varsa onu cümlelere dağıtır.  2) yoksa align2 ile sessizlik + hece hizalaması."""
    if words_json and os.path.exists(words_json):
        raw = json.load(open(words_json))
        WORDS = []; k = 0
        for i, s in enumerate(sentences):
            for w in s.split():
                if k < len(raw): WORDS.append((i, w, raw[k][0], raw[k][1])); k += 1
        dur = _ffdur(audio)
        st = [min(w[2] for w in WORDS if w[0] == i) for i in range(len(sentences))]
        en = [max(w[3] for w in WORDS if w[0] == i) for i in range(len(sentences))]
        TIMES = [((0 if i == 0 else (en[i - 1] + st[i]) / 2), (dur if i == len(sentences) - 1 else (en[i] + st[i + 1]) / 2)) for i in range(len(sentences))]
        return TIMES, WORDS, dur
    from align2 import align2
    return align2(sentences, audio, db=-37, d=0.09)

def caption_groups(WORDS, hl, n=3):
    """Kelimeleri 2-3'lük gruplara böler; noktalama grubu kapatır. Her grup: (t_başla, t_bitir, [(kelime,t0,t1,vurgu)])."""
    groups, cur = [], []
    for i, (si, w, a, b) in enumerate(WORDS):
        up = w.replace("i", "İ").replace("ı", "I").upper()
        cur.append((up, a, b, up.strip(".,!?…\"'") in hl))
        last_of_sent = i + 1 == len(WORDS) or WORDS[i + 1][0] != si
        if len(cur) == n or w[-1] in ".,!?…" or last_of_sent:
            groups.append(cur); cur = []
    out = []
    for k, g in enumerate(groups):
        end = groups[k + 1][0][1] if k + 1 < len(groups) else g[-1][2] + 0.5
        out.append((g[0][1] - 0.05, end, g))
    return out

# ---------------------------------------------------------------- RENDER
def render(frame_fn, dur, out, audio, still=None, sheet=None):
    if still:
        ims = [frame_fn(x).convert("RGB").resize((270, 480)) for x in still]
        cols = min(6, len(ims)); S = Image.new("RGB", (270 * cols, 480 * math.ceil(len(ims) / cols)), "white")
        for i, im in enumerate(ims): S.paste(im, ((i % cols) * 270, (i // cols) * 480))
        S.save(sheet); print("kontrol:", sheet); return
    if os.environ.get("START") is not None:
        # PARÇA RENDER (süre sınırı olan ortamlar için): START/END saniye aralığını sessiz parça olarak yazar.
        # Örnek: START=0 END=10 python3 make_zeynep.py ; START=10 END=20 ... ; sonra python3 birlestir.py
        a, b = float(os.environ["START"]), min(dur, float(os.environ.get("END", dur)))
        parts = Path(out).parent / "parcalar"; parts.mkdir(parents=True, exist_ok=True)
        po = parts / f"parca_{int(a*1000):07d}.mp4"
        cmd = [FFMPEG, "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
               "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", str(po)]
        p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
        for i in range(int(round(a * FPS)), int(round(b * FPS))):
            p.stdin.write(frame_fn(i / FPS).convert("RGB").tobytes())
        p.stdin.close(); p.wait(); print("parça:", po, f"{a}-{b} sn"); return
    cmd = [FFMPEG, "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
           "-i", audio, "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-preset", "veryfast", "-crf", "18",
           "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", out]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    n = int(math.ceil(dur * FPS))
    for i in range(n):
        p.stdin.write(frame_fn(i / FPS).convert("RGB").tobytes())
        if i % 150 == 0: print(f"kare {i}/{n}", flush=True)
    p.stdin.close(); p.wait(); print("bitti:", out)

FEET = (360, 1180)       # rest pozunda ayakların altı (720-uzayı)
_sc = {}
def put(img2x, layer, x=360, feet_y=1180, s=1.0, flip=False):
    """Karakter katmanını sahneye koyar: ayak noktası (x, feet_y)'ye oturur, s ile ölçeklenir.
    İki karakter yan yana: s=0.8 civarı; arka plandaki karakter: s=0.7 ve feet_y daha yukarı (derinlik)."""
    if flip: layer = layer.transpose(Image.FLIP_LEFT_RIGHT)
    if s != 1.0:
        layer = layer.resize((int(1440 * s), int(2560 * s)), Image.BILINEAR)
    ox = x * 2 - FEET[0] * 2 * s; oy = feet_y * 2 - FEET[1] * 2 * s
    img2x.alpha_composite(layer, (int(ox), int(oy)))
