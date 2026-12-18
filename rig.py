"""2D parçalı kukla (rig). Ayşe/İkra ile AYNI matematik; tek fark: karakter klasörü parametre.
Bütün koordinatlar 720x1280 uzayında; çizim 2x tuvalde (1440x2560) yapılır.

Poz sözlüğü (REST'e bakın):
  tx, ty : gövdenin kayması (px)          tr   : gövde eğimi (derece, + = saat yönü tersine)
  head   : kafa açısı (gövdeye göre)       hair : arka saçın ek açısı (savrulma)
  expr   : yüz ifadesi (rg_head_<expr>.png)
  aL/aR  : (üst kol açısı, dirsek bükümü)  0 = aşağı sarkık; + = karakterin solundan dışa
  hL/hR  : el tipi: open | point | fist | phone
  lL/lR  : (uyluk açısı, diz bükümü)
  ikL/ikR: ((x,y), bükülme yönü ±1) verilirse kol o noktaya uzanır (IK)
"""
import math
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parent
FOLDERS = {}   # karakter adı -> klasör; yoksa "art_"+ad kullanılır
_p = {}

def part(char, name, pivot):
    k = (char, name, pivot)
    if k not in _p:
        im = Image.open(ROOT / FOLDERS.get(char, f"art_{char}") / f"{name}.png").convert("RGBA")
        bb = im.getbbox(); im = im.crop(bb)
        _p[k] = (im, (pivot[0] * 2 - bb[0], pivot[1] * 2 - bb[1]))
    return _p[k]

_rc = {}
def place(canvas, char, name, pivot, ang, target):
    """Parçayı kendi ekleminden (pivot) ang derece döndürüp target noktasına oturtur. Döndürülmüş hali önbelleğe alınır."""
    im, (px, py) = part(char, name, pivot)
    a = round(ang * 2) / 2
    key = (char, name, pivot, a)
    if key not in _rc:
        r = int(math.ceil(max(math.hypot(px, py), math.hypot(im.width - px, py), math.hypot(px, im.height - py),
                              math.hypot(im.width - px, im.height - py)))) + 2
        pad = Image.new("RGBA", (2 * r, 2 * r), (0, 0, 0, 0))
        pad.paste(im, (int(r - px), int(r - py)))
        if a: pad = pad.rotate(a, resample=Image.BICUBIC)
        bb = pad.getbbox()
        if len(_rc) > 4000: _rc.clear()
        _rc[key] = (pad.crop(bb), (r - bb[0], r - bb[1]))
    im2, (cx, cy) = _rc[key]
    canvas.alpha_composite(im2, (int(target[0] * 2 - cx), int(target[1] * 2 - cy)))

def rot(p, c, deg):
    a = math.radians(-deg)
    x, y = p[0] - c[0], p[1] - c[1]
    return (c[0] + x * math.cos(a) - y * math.sin(a), c[1] + x * math.sin(a) + y * math.cos(a))

def endp(p, ang, L):
    a = math.radians(ang)
    return (p[0] + L * math.sin(a), p[1] + L * math.cos(a))

UP, FORE, HANDC = 125, 110, 140
THIGH, SHIN = 170, 175
HIP = (360, 790); NECK = (360, 560)
SH = {"L": (272, 606), "R": (448, 606)}
HP = {"L": (318, 800), "R": (402, 800)}

def ik(S, Tt, L1, L2, bend):
    dx, dy = Tt[0] - S[0], Tt[1] - S[1]
    d = max(1e-3, min(L1 + L2 - 1e-3, math.hypot(dx, dy)))
    base = math.degrees(math.atan2(dx, dy))
    cosA = (L1 * L1 + d * d - L2 * L2) / (2 * L1 * d)
    A = math.degrees(math.acos(max(-1, min(1, cosA))))
    up = base + bend * A
    e = endp(S, up, L1)
    fa = math.degrees(math.atan2(Tt[0] - e[0], Tt[1] - e[1]))
    return up, fa - up

REST = dict(tx=0, ty=0, tr=0, head=0, hair=0, expr="normal",
            aL=(-8, 4), aR=(8, -4), hL="open", hR="open",
            lL=(-3, 0), lR=(3, 0), ikL=None, ikR=None)

def lerp_pose(p, q, a):
    """İki poz arasında yumuşak geçiş (a: 0..1). Açılar doğrusal, ifade/el yarıda değişir."""
    o = dict(p)
    for k in ("tx", "ty", "tr", "head", "hair"):
        o[k] = p.get(k, 0) + (q.get(k, 0) - p.get(k, 0)) * a
    for k in ("aL", "aR", "lL", "lR"):
        o[k] = (p[k][0] + (q[k][0] - p[k][0]) * a, p[k][1] + (q[k][1] - p[k][1]) * a)
    for k in ("expr", "hL", "hR", "ikL", "ikR"):
        o[k] = q[k] if a >= 0.5 else p[k]
    return o

def figure(pose, char="zey3", back=False):
    """Pozdan 1440x2560 şeffaf karakter katmanı üretir. Çizim sırası: arka saç, bacaklar, gövde, kafa, kollar."""
    P = dict(REST); P.update(pose)
    cv = Image.new("RGBA", (1440, 2560), (0, 0, 0, 0))
    ox, oy, tr = P["tx"], P["ty"], P["tr"]
    hipc = (HIP[0] + ox, HIP[1] + oy)
    def T(p): return rot((p[0] + ox, p[1] + oy), hipc, tr)
    neck = T(NECK); ha = tr + P["head"]
    if not back: place(cv, char, "rg_hairback", NECK, ha, neck)
    for s in ("L", "R"):
        h = T(HP[s]); th, sh = P["l" + s]
        th += tr
        place(cv, char, "rg_thigh", (360, 300), th, h)
        k = endp(h, th, THIGH)
        place(cv, char, f"rg_shin_{s}", (360, 300), th + sh, k)
    place(cv, char, "rg_torso", HIP, tr, hipc)
    arms = []
    for s in ("L", "R"):
        S = T(SH[s])
        if P["ik" + s] is not None:
            tgt, bend = P["ik" + s]; u, f = ik(S, tgt, UP, HANDC, bend)
        else:
            u, f = P["a" + s]; u += tr
        arms.append((s, S, u, f))
    place(cv, char, "rg_head_back" if back else f"rg_head_{P['expr']}", NECK, ha, neck)
    for s, S, u, f in arms:
        place(cv, char, "rg_upper", (360, 300), u, S)
        place(cv, char, f"rg_fore_{P['h'+s]}", (360, 300), u + f, endp(S, u, UP))
    return cv
