"""ZEYNEP serisi – karakter parçaları (rig) ve arka planlar. Hepsi SVG ile çizilir, PNG'ye çevrilir.

Çalıştır:  python3 zeynep_art.py            -> tüm karakter klasörleri (art_*) + art_bg
           python3 zeynep_art.py mert baba  -> sadece bu karakterler (+ arka planlar)

YENİ KARAKTER: aşağıya _girl("isim", ...) satırı ekle, sonra python3 zeynep_art.py isim
  hairstyle: long / tidy (dalgalı açık) / short (erkek) / bun (topuz) / ponytail / braids (+braid_one=True tek örgü) / curly / curtain / cap
  outfit: hoodie / sweater / cardigan / blazer / jacket / dress (+skirt renkleri, collar=True yaka)
  ekler: glasses="rect"/"thin"/"thick", socks="#fff" (diz çorabı), makeup=True, freckles=True, earrings=True, lash=0 (erkek) .. 4
KURALLAR (bozma): tüm karakterler aynı iskelet koordinatlarını kullanır (rig.py ile aynı).
"""
import math, random, sys
from svgkit import render, K, SW, W, H

# ----------------------------------------------------------------------------------------------
# KARAKTER TANIMLARI: yeni karakter = yeni sözlük. Motor değişmez.
# ----------------------------------------------------------------------------------------------
CHARS = {
    "lara": dict(folder="art_lara", skin="#f6d0b4", skin_d="#e2b192", iris="#3d86c9", brow="#a8743a",
                 hair="#f2c95a", hair_l="#fbe7a1", hair_d="#c99b2e", hairstyle="long", acne=False, bags=False,
                 outfit="jacket", top="#ff5fa2", top_d="#d83d80", top_l="#ff9cc6", inner="#ffffff",
                 pants="skin", pants_d="#1d1b25", pants_l="#3a3646", shoe="#ffffff", shoe_d="#d8d2de", lash=4),
}
# ---------------------------------------------------------------- ZEYNEP SERİSİ KARAKTERLERİ
def _girl(name, **kw):
    base = dict(folder=f"art_{name}", skin="#f1c6a6", skin_d="#d9a888", iris="#5a3a24", brow="#3b231b", hair="#3a2a22", hair_l="#6a4a3a", hair_d="#24170f",
                hairstyle="long", acne=False, bags=False, outfit="hoodie", top="#8d939c", top_d="#6f747c", top_l="#b0b5bc", inner="#ffffff",
                pants="#34406a", pants_d="#26304f", pants_l="#56638f", shoe="#ffffff", shoe_d="#d6d6de", lash=3, patch=False, boots=False)
    base.update(kw); CHARS[name] = base
# ADA
# ELİF
# NEHİR
# SELİN
_girl("asya", hair="#2a1e1a", hair_l="#5a4440", hair_d="#120c0a", hairstyle="long", outfit="jacket", top="#4fc3a1", top_d="#2f9a7c", top_l="#8ae0c6",
      pants="skin", pants_d="#1d1b25", pants_l="#3a3646", boots=True, lash=4, iris="#5a3a24")
_girl("kaan", hair="#8a5a3a", hair_l="#b07a5a", hair_d="#5a3a22", hairstyle="short", outfit="hoodie", top="#d94b4b", top_d="#ad3333", top_l="#ec8a8a", lash=0, skin="#e9b58f", skin_d="#cf9772")
_girl("anne", hair="#6b4a3a", hair_l="#9a7a6a", hair_d="#3e2a1e", hairstyle="bun", outfit="sweater", top="#c97a5a", top_d="#a05a3e", top_l="#e2a488",
      inner="#f4ead8", pants="#3b3346", pants_d="#29232f", shoe="#7a5a3a", shoe_d="#5b4128", lash=2, iris="#4f8a3a", skin="#ecc3a4")
_girl("mert", hair="#2a1e18", hair_l="#5a443a", hair_d="#120c0a", hairstyle="short", outfit="blazer", top="#2c3a5a", top_d="#1e2840", top_l="#4a5a80",
      inner="#ffffff", pants="#4a4f5a", pants_d="#353a44", shoe="#2a2428", shoe_d="#171315", lash=0, iris="#3b2a20", skin="#e6b28c", skin_d="#cc9470")
_girl("baba", hair="#3a3430", hair_l="#6a625c", hair_d="#1e1a18", hairstyle="short", outfit="sweater", top="#5f7a4a", top_d="#465c36", top_l="#89a372",
      inner="#e9e2d0", pants="#4a4038", pants_d="#342c26", shoe="#5b4128", shoe_d="#3a2a1a", lash=0, iris="#3b2a20", skin="#d9a27a", skin_d="#bd865f")
_girl("anne_z", hair="#4a3024", hair_l="#7a5444", hair_d="#2a1a12", hairstyle="bun", outfit="cardigan", top="#9a6a8a", top_d="#7a4e6c", top_l="#bf93b0",
      inner="#f4ead8", pants="#4a4458", pants_d="#342f40", shoe="#5b4128", shoe_d="#3a2a1a", lash=2, skin="#ebbd9a", skin_d="#d19f7c")
_girl("mudur", hair="#8a8a90", hair_l="#b8b8be", hair_d="#5a5a60", hairstyle="short", glasses="thin", outfit="blazer", top="#3a3a44", top_d="#26262e", top_l="#5a5a66",
      inner="#ffffff", pants="#3a3a44", pants_d="#26262e", shoe="#1b1620", shoe_d="#0c0a0e", lash=0, skin="#e2ad88", skin_d="#c8936e")
_girl("lara_anne", hair="#e8c060", hair_l="#f8e2a0", hair_d="#b8902e", hairstyle="bun", outfit="blazer", top="#f2f0f4", top_d="#cfcbd6", top_l="#ffffff",
      inner="#d83d80", pants="#2a2830", pants_d="#1b1a20", shoe="#d83d80", shoe_d="#a82a60", lash=4, makeup=True, earrings=True, iris="#3d86c9", skin="#f2cbb0", skin_d="#ddb092")
_girl("zey2", skin="#f0c7a8", skin_d="#d8a988", hair="#5a3a28", hair_l="#8a5c44", hair_d="#3a2418", hairstyle="braids", braid_one=True, glasses="rect",
      outfit="dress", collar=True, top="#e2d3b5", top_d="#bfae8e", top_l="#f0e6d2", skirt="#8a8f99", skirt_d="#6a6f79", pants="skin", socks="#ffffff",
      shoe="#2a2428", shoe_d="#171315", lash=2, iris="#5a3a24", brow="#3a2418")
_girl("zey3", **{**CHARS["zey2"], "folder": "art_zey3", "hairstyle": "tidy", "braid_one": False, "lash": 3})
_girl("zey_balo", **{**CHARS["zey3"], "folder": "art_zey_balo", "collar": False, "top": "#25386e", "top_d": "#18264f", "top_l": "#3e559a",
      "skirt": "#25386e", "skirt_d": "#18264f", "socks": None, "earrings": True, "makeup": True, "lash": 4,
      "shoe": "#e8e2f0", "shoe_d": "#b8b0c8", "heel": True})   # 16-19. gün balo elbisesi (gece mavisi)
_girl("hatice", hair="#3a1f1a", hair_l="#6a3f3a", hair_d="#1f100c", hairstyle="bun", outfit="sweater", top="#d9546f", top_d="#b03a55", top_l="#ec8aa0",
      inner="#ffffff", pants="#3b3346", pants_d="#29232f", shoe="#5b4128", shoe_d="#3a2a1a", lash=3, makeup=True, skin="#e8b893")
_girl("defne_z", **{**CHARS["zey2"], "folder": "art_defne_z", "hairstyle": "long", "braid_one": False, "glasses": None, "hair": "#1f1a1c", "hair_l": "#4a4044",
      "hair_d": "#0c0a0b", "skin": "#e2b08c", "skin_d": "#c8936e", "iris": "#3a2a20", "lash": 3})
_girl("ayse", hair="#4a2618", hair_l="#8a4e30", hair_d="#28140c", hairstyle="ponytail", outfit="hoodie", top="#a98be0", top_d="#8766c4", top_l="#c9b2f0",
      lash=4, iris="#3f7a52", earrings=True, freckles=True, skin="#f3c9a8", skin_d="#daa987")   # yeni seri: 30 Günde Yeni Ben
EXPRS = ["normal", "blink", "happy", "sad", "shock", "eek", "scheme", "tired", "cry", "talk0", "talk1", "talk2"]


def blob(cx, cy, rx, ry, lobes, amp, seed, a0=0.0, a1=2 * math.pi, n=90):
    """Kabarık / dalgalı kenarlı kapalı şekil (kıvırcık saç kütlesi için)."""
    rnd = random.Random(seed)
    ph = [rnd.random() * 6.28 for _ in range(3)]
    pts = []
    for i in range(n + 1):
        a = a0 + (a1 - a0) * i / n
        r = 1 + amp * math.sin(lobes * a + ph[0]) + amp * 0.5 * math.sin(lobes * 2.1 * a + ph[1])
        pts.append((cx + rx * r * math.cos(a), cy + ry * r * math.sin(a)))
    d = f"M{pts[0][0]:.1f} {pts[0][1]:.1f} "
    for i in range(1, len(pts) - 1, 2):
        d += f"Q{pts[i][0]:.1f} {pts[i][1]:.1f} {pts[i+1][0]:.1f} {pts[i+1][1]:.1f} "
    return d + "Z"


# ----------------------------------------------------------------------------------------------
# SAÇ: (arka, ön) iki katman. Arka = rg_hairback (kafanın ARKASINDA, kafayla döner), ön = kafa parçasına gömülü.
# ----------------------------------------------------------------------------------------------
def hair_layers(c):
    h, hl, hd = c["hair"], c["hair_l"], c["hair_d"]
    st = c["hairstyle"]
    curly = st == "curly"
    if curly: st = "tidy"
    if st == "frizz":   # taranmamış, kabarık, uçları dışarı fırlamış
        back = (f'<path d="{blob(360, 420, 190, 200, 9, 0.07, 3)}" fill="{h}" stroke="{K}" stroke-width="{SW}" stroke-linejoin="round"/>'
                f'<path d="{blob(360, 430, 150, 160, 11, 0.06, 5)}" fill="{hd}" opacity="0.35"/>')
        for a, L in ((200, 60), (235, 70), (300, 66), (330, 58), (20, 55), (150, 50)):   # fırlamış teller
            r = math.radians(a); x0, y0 = 360 + 180 * math.cos(r), 420 + 190 * math.sin(r)
            x1, y1 = 360 + (180 + L) * math.cos(r), 420 + (190 + L) * math.sin(r)
            back += f'<path d="M{x0:.0f} {y0:.0f} Q{(x0+x1)/2+12:.0f} {(y0+y1)/2-10:.0f} {x1:.0f} {y1:.0f}" stroke="{K}" stroke-width="4" fill="none" stroke-linecap="round"/>'
        front = (f'<path d="M246 410 Q238 300 360 286 Q482 300 474 410 L456 392 L440 346 L418 380 L398 330 L372 372 L350 326 L326 378 L300 336 L284 388 L262 360 Z" '
                 f'fill="{h}" stroke="{K}" stroke-width="{SW}" stroke-linejoin="round"/>'
                 f'<path d="M282 318 q30 -18 60 -12 M372 306 q40 -6 66 16" stroke="{hl}" stroke-width="7" fill="none" stroke-linecap="round"/>'
                 f'<path d="M300 300 q-20 -40 6 -62 M392 296 q14 -44 -8 -64 M340 292 q-4 -30 22 -40" stroke="{K}" stroke-width="4" fill="none" stroke-linecap="round"/>'
                 f'<path d="M248 404 Q226 470 240 540 L262 520 Q252 470 266 420 Z M472 404 Q494 470 480 540 L458 520 Q468 470 454 420 Z" fill="{h}" stroke="{K}" stroke-width="5" stroke-linejoin="round"/>')
    elif st == "long":  # Lara: uzun, düz, parlak
        back = (f'<path d="M238 430 C228 300 290 250 360 248 C430 250 492 300 482 430 C488 560 494 700 486 780 L452 760 L430 790 L404 768 L380 792 L360 770 L338 792 L314 768 L288 790 L266 760 L234 780 C226 700 232 560 238 430 Z" '
                f'fill="{h}" stroke="{K}" stroke-width="{SW}" stroke-linejoin="round"/>'
                f'<path d="M300 300 C280 440 278 600 290 760 M420 300 C440 440 442 600 430 760" stroke="{hd}" stroke-width="4" fill="none"/>')
        front = (f'<path d="M246 430 Q236 300 360 290 Q480 300 474 430 Q440 350 380 338 Q330 372 268 380 Q252 400 246 430 Z" fill="{h}" stroke="{K}" stroke-width="{SW}" stroke-linejoin="round"/>'
                 f'<path d="M250 420 Q236 540 262 650 L286 640 Q266 540 276 430 Z M470 420 Q484 540 458 650 L434 640 Q454 540 444 430 Z" fill="{h}" stroke="{K}" stroke-width="5" stroke-linejoin="round"/>'
                 f'<path d="M290 316 Q340 296 400 304" stroke="{hl}" stroke-width="9" fill="none" stroke-linecap="round"/>'
                 f'<path d="M262 470 Q256 560 272 630" stroke="{hl}" stroke-width="4" fill="none"/>')
    elif st == "tidy":  # omuzların önüne dökülen dolgun, dalgalı, parlak uzun saç
        def lock(side):
            # side=-1 sol, +1 sağ. Dış kenar yüzün dışından, iç kenar yüzü kapatmadan çeneden sonra göğse döner.
            m = lambda x: 360 + side * (x - 360) if side == 1 else 720 - x if False else (720 - x if side == 1 else x)
            o = [(236, 410), (230, 470), (238, 530), (228, 590), (236, 650), (226, 700)]
            ii = [(296, 716), (300, 660), (292, 610), (276, 560), (260, 510), (256, 440)]
            if side == 1: o = [(720 - x, y) for x, y in o]; ii = [(720 - x, y) for x, y in ii]
            d = f"M{o[0][0]} {o[0][1]} "
            for k in range(1, len(o)): d += f"Q{(o[k-1][0] + o[k][0]) / 2 + side * -8:.0f} {(o[k-1][1] + o[k][1]) / 2:.0f} {o[k][0]} {o[k][1]} "
            d += f"Q{(o[-1][0] + ii[0][0]) / 2:.0f} 748 {ii[0][0]} {ii[0][1]} "
            for k in range(1, len(ii)): d += f"Q{(ii[k-1][0] + ii[k][0]) / 2 + side * 8:.0f} {(ii[k-1][1] + ii[k][1]) / 2:.0f} {ii[k][0]} {ii[k][1]} "
            return d + "Z"
        back = (f'<path d="M232 420 C220 290 288 246 360 246 C432 246 500 290 488 420 C496 520 506 620 496 700 Q470 728 446 700 Q420 730 392 704 L328 704 Q300 730 274 700 Q250 728 224 700 C214 620 224 520 232 420 Z" '
                f'fill="{h}" stroke="{K}" stroke-width="{SW}" stroke-linejoin="round"/>'
                f'<path d="M258 470 Q244 580 262 690 M462 470 Q476 580 458 690" stroke="{hd}" stroke-width="5" fill="none" opacity="0.6"/>')
        L, R = lock(-1), lock(1)
        front = (f'<path d="{L}" fill="{h}" stroke="{K}" stroke-width="5" stroke-linejoin="round"/>'
                 f'<path d="{R}" fill="{h}" stroke="{K}" stroke-width="5" stroke-linejoin="round"/>'
                 f'<path d="M246 460 Q238 580 256 700 M272 560 Q284 630 276 700 M474 460 Q482 580 464 700 M448 560 Q436 630 444 700" stroke="{hd}" stroke-width="3.5" fill="none" opacity="0.8"/>'
                 f'<path d="M256 470 Q248 540 258 600 M464 470 Q472 540 462 600" stroke="{hl}" stroke-width="6" fill="none" stroke-linecap="round" opacity="0.9"/>'
                 f'<path d="M244 440 Q226 300 332 278 Q436 266 476 340 Q490 390 478 444 Q468 398 446 374 L440 394 Q420 358 386 350 L380 372 Q356 348 322 358 L318 380 Q292 374 272 400 Q256 414 244 440 Z" '
                 f'fill="{h}" stroke="{K}" stroke-width="{SW}" stroke-linejoin="round"/>'
                 f'<path d="M300 300 Q352 284 410 292" stroke="{hl}" stroke-width="10" fill="none" stroke-linecap="round"/>'
                 f'<path d="M332 282 Q346 320 338 356 M372 278 Q410 300 432 360 M290 306 Q270 340 268 392" stroke="{hd}" stroke-width="4" fill="none" stroke-linecap="round"/>')
    elif st == "ponytail":  # sımsıkı geriye taranmış saç + arkada at kuyruğu
        back = (f'<path d="M440 318 Q520 330 512 450 Q506 560 470 640 Q452 600 462 520 Q470 430 420 360 Z" fill="{h}" stroke="{K}" stroke-width="{SW}" stroke-linejoin="round"/>'
                f'<path d="M470 400 Q486 480 474 580" stroke="{hd}" stroke-width="4" fill="none"/>'
                f'<ellipse cx="436" cy="330" rx="22" ry="16" fill="{c.get("scrunchie", "#e66a5a")}" stroke="{K}" stroke-width="4"/>'
                f'<path d="M250 430 Q240 300 360 290 Q480 300 470 430 L462 470 L258 470 Z" fill="{h}" stroke="{K}" stroke-width="{SW}" stroke-linejoin="round"/>')
        front = (f'<path d="M250 430 Q236 298 360 290 Q484 298 470 430 Q462 360 360 330 Q258 360 250 430 Z" fill="{h}" stroke="{K}" stroke-width="{SW}" stroke-linejoin="round"/>'
                 f'<path d="M290 330 Q360 300 430 330 M276 360 Q360 318 446 360" stroke="{hd}" stroke-width="3.5" fill="none"/>'
                 f'<path d="M300 306 Q360 292 410 300" stroke="{hl}" stroke-width="7" fill="none" stroke-linecap="round"/>')
    elif st == "cap":   # ters kep: kubbe şapka + önde ayar kayışı, altından kısa saç
        cc = c.get("cap_col", "#3b6fb6")
        back = (f'<path d="M244 452 Q236 520 268 560 L300 540 Q280 500 284 450 Z M476 452 Q484 520 452 560 L420 540 Q440 500 436 450 Z" fill="{h}" stroke="{K}" stroke-width="5" stroke-linejoin="round"/>'
                f'<path d="M200 330 Q230 300 300 318 L292 344 Q240 336 206 352 Z" fill="{cc}" stroke="{K}" stroke-width="5" stroke-linejoin="round"/>')
        front = (f'<path d="M248 430 Q250 380 268 400 Q258 440 262 470 L248 470 Z M472 430 Q470 380 452 400 Q462 440 458 470 L472 470 Z" fill="{h}" stroke="{K}" stroke-width="4" stroke-linejoin="round"/>'
                 f'<path d="M242 402 Q236 280 360 268 Q484 280 478 402 Q420 384 360 384 Q300 384 242 402 Z" fill="{cc}" stroke="{K}" stroke-width="{SW}" stroke-linejoin="round"/>'
                 f'<path d="M360 270 L360 384 M300 278 Q290 330 296 386 M420 278 Q430 330 424 386" stroke="{K}" stroke-width="3" fill="none" opacity="0.5"/>'
                 f'<path d="M322 384 Q360 352 398 384" stroke="{K}" stroke-width="5" fill="#ffffff"/>'
                 f'<circle cx="360" cy="272" r="9" fill="{cc}" stroke="{K}" stroke-width="3"/>')
    elif st == "curtain":   # yüzü kapatan uzun kâkül, gözler görünmez
        back = (f'<path d="M236 430 C226 300 290 250 360 250 C430 250 494 300 484 430 C490 560 496 690 488 760 L452 744 L424 770 L396 748 L360 772 L324 748 L296 770 L268 744 L232 760 C224 690 230 560 236 430 Z" '
                f'fill="{h}" stroke="{K}" stroke-width="{SW}" stroke-linejoin="round"/>')
        front = (f'<path d="M242 470 Q226 290 360 280 Q494 290 478 470 L462 456 L452 484 L432 458 L416 490 L396 462 L380 494 L360 466 L340 494 L324 462 L304 490 L288 458 L268 484 L258 456 Z" '
                 f'fill="{h}" stroke="{K}" stroke-width="{SW}" stroke-linejoin="round"/>'
                 f'<path d="M246 440 Q232 560 256 680 L282 668 Q262 560 268 470 Z M474 440 Q488 560 464 680 L438 668 Q458 560 452 470 Z" fill="{h}" stroke="{K}" stroke-width="5" stroke-linejoin="round"/>'
                 f'<path d="M300 310 Q330 380 318 450 M360 296 Q366 380 360 460 M420 310 Q400 380 404 450" stroke="{hl}" stroke-width="4" fill="none" opacity="0.6"/>')
    elif st == "braids":    # ortadan ayrılmış saç + omuzlardan dökülen iki kalın örgü
        back = f'<path d="M244 430 Q238 300 360 288 Q482 300 476 430 L470 500 L250 500 Z" fill="{h}" stroke="{K}" stroke-width="{SW}" stroke-linejoin="round"/>'
        braid = ""
        for bx in ((458,) if c.get("braid_one") else (262, 458)):
            for k in range(9):
                y = 470 + k * 34; w_ = 30 - k * 1.2
                braid += f'<ellipse cx="{bx + (6 if k % 2 else -6) * (1 if bx < 360 else -1)}" cy="{y}" rx="{w_:.0f}" ry="22" fill="{h}" stroke="{K}" stroke-width="4"/>'
            braid += f'<rect x="{bx-14}" y="{470+9*34-6}" width="28" height="14" rx="5" fill="#e66a5a" stroke="{K}" stroke-width="3"/>'
            braid += f'<path d="M{bx-10} {470+9*34+8} L{bx} {470+9*34+40} L{bx+10} {470+9*34+8} Z" fill="{h}" stroke="{K}" stroke-width="3"/>'
        front = (braid +
                 f'<path d="M248 440 Q236 296 360 288 Q484 296 472 440 Q456 360 368 336 L360 300 L352 336 Q264 360 248 440 Z" fill="{h}" stroke="{K}" stroke-width="{SW}" stroke-linejoin="round"/>'
                 f'<path d="M300 318 Q330 306 352 310 M368 310 Q396 306 424 318" stroke="{hl}" stroke-width="6" fill="none" stroke-linecap="round"/>')
    elif st == "bun":   # Sevim abla: tepede topuz, düzgün taranmış
        back = (f'<circle cx="360" cy="262" r="62" fill="{h}" stroke="{K}" stroke-width="{SW}"/>'
                f'<path d="M318 250 Q360 220 402 250 M322 280 Q360 300 398 280" stroke="{hd}" stroke-width="4" fill="none"/>'
                f'<path d="M248 430 Q240 310 360 296 Q480 310 472 430 L466 470 L254 470 Z" fill="{h}" stroke="{K}" stroke-width="{SW}" stroke-linejoin="round"/>')
        front = (f'<path d="M250 428 Q238 306 360 298 Q482 306 470 428 Q452 352 368 340 L360 312 L352 340 Q268 352 250 428 Z" fill="{h}" stroke="{K}" stroke-width="{SW}" stroke-linejoin="round"/>'
                 f'<path d="M300 322 Q330 312 352 316 M368 316 Q396 312 424 324" stroke="{hl}" stroke-width="6" fill="none" stroke-linecap="round"/>'
                 f'<rect x="398" y="292" width="44" height="12" rx="6" fill="#ffd66b" stroke="{K}" stroke-width="3" transform="rotate(-20 420 298)"/>')
    else:               # Aras: kısa, önde kabarık perçem
        back = f'<path d="M250 420 Q246 300 360 290 Q474 300 470 420 L462 470 L258 470 Z" fill="{h}" stroke="{K}" stroke-width="{SW}" stroke-linejoin="round"/>'
        front = (f'<path d="M250 418 Q236 300 330 282 Q356 250 400 262 Q470 270 472 360 L470 418 L452 372 Q430 330 380 334 Q342 350 300 344 Q262 360 250 418 Z" '
                 f'fill="{h}" stroke="{K}" stroke-width="{SW}" stroke-linejoin="round"/>'
                 f'<path d="M320 290 Q360 268 410 278" stroke="{hl}" stroke-width="7" fill="none" stroke-linecap="round"/>')
    if curly:   # İkra: omuzlardan dökülen spiral bukleler
        sp = ""
        for (x, y, r) in ((236, 480, 13), (230, 540, 14), (238, 600, 14), (232, 660, 13), (262, 700, 12), (484, 480, 13), (490, 540, 14), (482, 600, 14), (488, 660, 13), (458, 700, 12),
                          (262, 520, 10), (268, 590, 10), (458, 520, 10), (452, 590, 10)):
            sp += f'<path d="M{x-r} {y} a{r} {r} 0 1 1 {r} {r} a{r*0.7:.0f} {r*0.7:.0f} 0 1 1 {-r*0.7:.0f} {-r*0.7:.0f}" stroke="{hl}" stroke-width="4" fill="none" stroke-linecap="round"/>'
        front = front + sp
        back = back + "".join(f'<path d="M{x-12} {y} a12 12 0 1 1 12 12" stroke="{hd}" stroke-width="4" fill="none"/>' for x, y in ((236, 700), (276, 716), (444, 716), (484, 700)))
    return back, front


# ----------------------------------------------------------------------------------------------
# YÜZ: göz, kaş, ağız ifadeye göre değişir. Göz = beyaz + renkli iris + bebek + 2 parlama + kalın üst kapak + kirpik.
# ----------------------------------------------------------------------------------------------
def eye(c, x, y, e, side):
    out = []
    s = -1 if side == "L" else 1
    if e in ("blink", "happy", "cry", "eek"):
        if e == "happy":
            out.append(f'<path d="M{x-22} {y+6} Q{x} {y-20} {x+22} {y+6}" stroke="{K}" stroke-width="6" fill="none" stroke-linecap="round"/>')
        elif e == "eek":
            out.append(f'<path d="M{x-18*s} {y-14} L{x+16*s} {y} L{x-18*s} {y+14}" stroke="{K}" stroke-width="6" fill="none" stroke-linecap="round" stroke-linejoin="round"/>')
        else:
            out.append(f'<path d="M{x-24} {y} Q{x} {y+14} {x+24} {y}" stroke="{K}" stroke-width="6" fill="none" stroke-linecap="round"/>')
        for k in range(c["lash"] // 2 + 1):
            out.append(f'<path d="M{x+s*(18+k*3)} {y+2-k*4} l{s*12} {-4-k*3}" stroke="{K}" stroke-width="4" stroke-linecap="round"/>')
        return "".join(out)
    rx, ry, ir = (28, 31, 10) if e == "shock" else (24, 27, 16)
    out.append(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="#ffffff" stroke="{K}" stroke-width="4"/>')
    px = x + (2 * s if e != "scheme" else 6 * s)
    out.append(f'<circle cx="{px}" cy="{y+4}" r="{ir}" fill="{c["iris"]}" stroke="{K}" stroke-width="3"/>')
    out.append(f'<circle cx="{px}" cy="{y+4}" r="{ir*0.45:.1f}" fill="{K}"/>')
    out.append(f'<circle cx="{px+5}" cy="{y-3}" r="{max(3, ir*0.32):.1f}" fill="#fff"/><circle cx="{px-5}" cy="{y+10}" r="2.5" fill="#fff" opacity="0.9"/>')
    if e in ("scheme", "tired"):   # yarı kapalı kapak: üst yarıyı ten rengiyle ört
        lid = y - 4 if e == "scheme" else y + 2
        out.append(f'<path d="M{x-rx-2} {lid} Q{x} {y-ry-10} {x+rx+2} {lid} Z" fill="{c["skin"]}" />')
        out.append(f'<path d="M{x-rx-2} {lid} Q{x} {lid-6} {x+rx+2} {lid}" stroke="{K}" stroke-width="6" fill="none" stroke-linecap="round"/>')
    else:
        out.append(f'<path d="M{x-rx-2} {y-2} Q{x} {y-ry-12} {x+rx+2} {y-4}" stroke="{K}" stroke-width="6" fill="none" stroke-linecap="round"/>')
    for k in range(c["lash"] // 2 + 1):
        out.append(f'<path d="M{x+s*(rx-2+k*2)} {y-ry+6+k*6} l{s*12} {-6+k*2}" stroke="{K}" stroke-width="4" stroke-linecap="round"/>')
    if c["bags"]:
        out.append(f'<path d="M{x-18} {y+ry+4} q18 10 36 0" stroke="#b07fa0" stroke-width="4" fill="none" opacity="0.8"/>')
    return "".join(out)


def brows(c, e):
    col = c["brow"]
    if e in ("sad", "cry", "tired"):
        d = "M296 398 L344 386 M424 398 L376 386"
    elif e in ("scheme", "eek"):
        d = "M296 384 L344 400 M424 384 L376 400"
    elif e == "shock":
        d = "M296 376 q24 -14 48 -2 M376 374 q24 -12 48 2"
    else:
        d = "M296 392 q24 -12 48 -2 M376 390 q24 -10 48 4"
    w = c.get("brow_w", 11 if c["hairstyle"] == "frizz" else 8)
    out = f'<path d="{d}" stroke="{col}" stroke-width="{w}" fill="none" stroke-linecap="round"/>'
    if c.get("unibrow"):
        out += f'<path d="M338 388 Q360 380 382 388" stroke="{col}" stroke-width="{w}" fill="none" stroke-linecap="round"/>'
    return out


def mouth(e):
    y = 504
    if e in ("happy",):
        return (f'<path d="M326 {y-6} Q360 {y+44} 394 {y-6} Z" fill="#7a2733" stroke="{K}" stroke-width="5" stroke-linejoin="round"/>'
                f'<path d="M332 {y-4} L388 {y-4} L384 {y+6} L336 {y+6} Z" fill="#fff"/>'
                f'<path d="M344 {y+24} Q360 {y+14} 376 {y+24} Q360 {y+34} 344 {y+24} Z" fill="#ff7d8e"/>')
    if e in ("sad", "cry"):
        return f'<path d="M334 {y+14} Q360 {y-8} 386 {y+14}" stroke="{K}" stroke-width="6" fill="none" stroke-linecap="round"/>'
    if e == "shock":
        return f'<ellipse cx="360" cy="{y+10}" rx="18" ry="24" fill="#7a2733" stroke="{K}" stroke-width="5"/><ellipse cx="360" cy="{y+22}" rx="10" ry="7" fill="#ff7d8e"/>'
    if e == "eek":
        return (f'<rect x="326" y="{y-6}" width="68" height="28" rx="12" fill="#fff" stroke="{K}" stroke-width="5"/>'
                f'<path d="M326 {y+8} L394 {y+8} M343 {y-6} L343 {y+22} M360 {y-6} L360 {y+22} M377 {y-6} L377 {y+22}" stroke="{K}" stroke-width="3"/>')
    if e == "scheme":
        return f'<path d="M332 {y+4} Q366 {y+22} 394 {y-6}" stroke="{K}" stroke-width="6" fill="none" stroke-linecap="round"/>'
    if e == "tired":
        return f'<path d="M340 {y+8} L380 {y+6}" stroke="{K}" stroke-width="6" stroke-linecap="round"/>'
    if e == "talk1":
        return f'<path d="M340 {y} Q360 {y+20} 380 {y} Z" fill="#7a2733" stroke="{K}" stroke-width="5" stroke-linejoin="round"/>'
    if e == "talk2":
        return f'<path d="M334 {y-4} Q360 {y+36} 386 {y-4} Z" fill="#7a2733" stroke="{K}" stroke-width="5" stroke-linejoin="round"/><path d="M346 {y+18} Q360 {y+10} 374 {y+18}" stroke="#ff7d8e" stroke-width="6" fill="none"/>'
    return f'<path d="M338 {y+4} Q360 {y+16} 382 {y+2}" stroke="{K}" stroke-width="6" fill="none" stroke-linecap="round"/>'   # normal/talk0/blink


def head(c, e, front_hair):
    b = [f'<path d="M336 515 L384 515 L386 578 L334 578 Z" fill="{c["skin_d"]}" stroke="{K}" stroke-width="5"/>',          # boyun
         f'<ellipse cx="250" cy="444" rx="16" ry="25" fill="{c["skin"]}" stroke="{K}" stroke-width="5"/>'
         f'<ellipse cx="470" cy="444" rx="16" ry="25" fill="{c["skin"]}" stroke="{K}" stroke-width="5"/>',
         # yüz: çene hafif sivri, elmacık dolgun (yumurta + sivri çene)
         f'<path d="M252 420 C250 340 300 304 360 304 C420 304 470 340 468 420 C468 488 430 552 360 558 C290 552 252 488 252 420 Z" fill="{c["skin"]}" stroke="{K}" stroke-width="{SW}"/>',
         f'<path d="M262 470 C272 520 310 548 360 552 C330 540 290 516 276 470 Z" fill="{c["skin_d"]}" opacity="0.45"/>']         # çene gölgesi
    b.append(eye(c, 320, 434, e, "L")); b.append(eye(c, 400, 434, e, "R"))
    b.append(brows(c, e))
    if c.get("glasses") == "thick":
        b.append(f'<rect x="278" y="400" width="84" height="70" rx="18" fill="#cfe8ff" fill-opacity="0.25" stroke="#1b1620" stroke-width="11"/>'
                 f'<rect x="358" y="400" width="84" height="70" rx="18" fill="#cfe8ff" fill-opacity="0.25" stroke="#1b1620" stroke-width="11"/>'
                 f'<path d="M352 426 L368 426" stroke="#1b1620" stroke-width="9"/><path d="M278 420 L254 412 M442 420 L466 412" stroke="#1b1620" stroke-width="8"/>'
                 f'<path d="M292 414 l22 -6 M372 414 l22 -6" stroke="#ffffff" stroke-width="6" stroke-linecap="round" opacity="0.9"/>')
    elif c.get("glasses") == "rect":
        b.append(f'<rect x="282" y="406" width="76" height="58" rx="10" fill="#cfe8ff" fill-opacity="0.18" stroke="#1b1620" stroke-width="6"/>'
                 f'<rect x="362" y="406" width="76" height="58" rx="10" fill="#cfe8ff" fill-opacity="0.18" stroke="#1b1620" stroke-width="6"/>'
                 f'<path d="M356 428 L364 428 M282 422 L256 414 M438 422 L464 414" stroke="#1b1620" stroke-width="5"/>')
    elif c.get("glasses") == "thin":
        b.append(f'<circle cx="320" cy="434" r="36" fill="none" stroke="#b88a3a" stroke-width="4.5"/><circle cx="400" cy="434" r="36" fill="none" stroke="#b88a3a" stroke-width="4.5"/>'
                 f'<path d="M356 430 Q360 424 364 430 M284 428 L256 420 M436 428 L464 420" stroke="#b88a3a" stroke-width="4" fill="none"/>')
    b.append(f'<path d="M360 452 q-10 24 -2 30 q8 4 14 -2" stroke="{K}" stroke-width="4" fill="{c["skin_d"]}" stroke-linecap="round"/>')   # burun
    b.append(f'<ellipse cx="292" cy="488" rx="19" ry="10" fill="#ff8f9e" opacity="0.45"/><ellipse cx="428" cy="488" rx="19" ry="10" fill="#ff8f9e" opacity="0.45"/>')
    if c.get("makeup"):
        sh = c.get("shadow", "#c98fb0")
        b.append(f'<ellipse cx="320" cy="414" rx="30" ry="14" fill="{sh}" opacity="0.35"/><ellipse cx="400" cy="414" rx="30" ry="14" fill="{sh}" opacity="0.35"/>'
                 f'<ellipse cx="292" cy="488" rx="22" ry="12" fill="#ff7f92" opacity="0.45"/><ellipse cx="428" cy="488" rx="22" ry="12" fill="#ff7f92" opacity="0.45"/>')
    if c["acne"] == "few":
        for (x, y, r) in ((288, 478, 4), (428, 500, 3.5), (392, 340, 3)):
            b.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#e98a92" opacity="0.8"/>')
    elif c["acne"]:
        for (x, y, r) in ((284, 470, 6), (300, 500, 5), (432, 468, 6), (420, 506, 5), (392, 530, 4), (338, 330, 5), (392, 344, 4), (262, 452, 4)):
            b.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#e0505f" stroke="{K}" stroke-width="1.5"/><circle cx="{x-1.5}" cy="{y-1.5}" r="{r*0.35:.1f}" fill="#ffd0d0"/>')
    b.append(mouth(e))
    if c.get("freckles"):
        for (x, y) in ((284, 470), (296, 462), (290, 480), (306, 474), (414, 474), (426, 462), (432, 480), (440, 468), (350, 458), (370, 458)):
            b.append(f'<circle cx="{x}" cy="{y}" r="3.2" fill="#b0683e" opacity="0.75"/>')
    if c.get("earrings"):
        b.append('<circle cx="250" cy="476" r="9" fill="#fffaf0" stroke="#1b1620" stroke-width="3"/><circle cx="470" cy="476" r="9" fill="#fffaf0" stroke="#1b1620" stroke-width="3"/>'
                 '<circle cx="247" cy="473" r="3" fill="#ffffff"/><circle cx="467" cy="473" r="3" fill="#ffffff"/>')
    if c.get("braces") and e in ("happy", "eek", "talk2"):
        yb = 503 if e == "happy" else (508 if e == "eek" else 512)
        b.append(f'<path d="M332 {yb} L388 {yb}" stroke="{c.get("brace_col", "#8a93a6")}" stroke-width="4"/>'
                 + "".join(f'<rect x="{x}" y="{yb-4}" width="7" height="8" rx="1.5" fill="#b8c0cf" stroke="#5a6070" stroke-width="1.5"/>' for x in (336, 350, 364, 378)))
    if c.get("makeup") and e in ("normal", "talk0", "blink", "scheme"):
        b.append(f'<path d="M338 506 Q360 518 382 504" stroke="#d9546f" stroke-width="7" fill="none" stroke-linecap="round"/>')
    if c.get("mess"):   # göz kalemi faciası: bir göz dev, yüze bulaşmış siyahlar
        b.append(f'<ellipse cx="400" cy="434" rx="52" ry="50" fill="none" stroke="#1b1620" stroke-width="16" opacity="0.85"/>'
                 f'<ellipse cx="320" cy="434" rx="30" ry="30" fill="none" stroke="#1b1620" stroke-width="7" opacity="0.8"/>'
                 f'<path d="M270 470 q20 30 60 24 q-10 26 -50 10 Z M410 492 q40 8 52 -14 q6 40 -46 40 Z M330 360 q30 -16 70 -4 q-36 14 -70 4 Z" fill="#3a3340" opacity="0.55"/>'
                 f'<path d="M290 520 l28 26 M440 520 l-20 34" stroke="#3a3340" stroke-width="9" stroke-linecap="round" opacity="0.5"/>')
    if e == "cry":
        b.append(f'<path d="M306 444 Q298 520 310 600 L326 600 Q318 520 320 444 Z M400 444 Q392 520 404 600 L420 600 Q412 520 414 444 Z" fill="#7fd0ff" stroke="{K}" stroke-width="3"/>')
    if e in ("shock", "eek", "sad"):
        b.append(f'<path d="M476 372 q-12 22 0 30 q12 -8 0 -30 Z" fill="#8fd8ff" stroke="{K}" stroke-width="3"/>')         # ter damlası
    b.append(front_hair)
    if c.get("kerchief"):
        col = c["kerchief"]
        b.append(f'<path d="M244 380 Q246 300 360 286 Q474 300 476 380 Q420 340 360 338 Q300 340 244 380 Z" fill="{col}" stroke="{K}" stroke-width="5" stroke-linejoin="round"/>'
                 + "".join(f'<circle cx="{x}" cy="{y}" r="6" fill="#ffffff" opacity="0.85"/>' for x, y in ((290, 330), (330, 310), (372, 306), (414, 314), (452, 336), (352, 326), (396, 330)))
                 + f'<path d="M470 372 Q498 392 490 426 L476 410 Q486 396 466 384 Z" fill="{col}" stroke="{K}" stroke-width="4"/>')
    return "".join(b)


# ----------------------------------------------------------------------------------------------
# GÖVDE, KOLLAR, BACAKLAR
# ----------------------------------------------------------------------------------------------
def torso(c):
    t, td, tl, inner = c["top"], c["top_d"], c["top_l"], c["inner"]
    b = []
    # kalça bloğu (bacak üstlerini örter): pantolon ya da etek
    if c["outfit"] == "dress":
        sk = c.get("skirt", c["top"]); skd = c.get("skirt_d", c["top_d"])
        b.append(f'<path d="M262 760 L458 760 L512 960 Q360 990 208 960 Z" fill="{sk}" stroke="{K}" stroke-width="{SW}" stroke-linejoin="round"/>'
                 f'<path d="M300 780 L270 958 M360 782 L360 974 M420 780 L450 958" stroke="{skd}" stroke-width="4" opacity="0.6"/>')
    elif c["pants"] == "skin":   # Lara: siyah mini etek
        b.append(f'<path d="M256 756 L464 756 L492 880 Q360 900 228 880 Z" fill="{c["pants_d"]}" stroke="{K}" stroke-width="{SW}" stroke-linejoin="round"/>'
                 f'<path d="M300 770 L284 878 M360 772 L360 890 M420 770 L436 878" stroke="{c["pants_l"]}" stroke-width="4"/>')
    else:
        b.append(f'<path d="M256 760 L464 760 L472 872 Q420 894 360 880 Q300 894 248 872 Z" fill="{c["pants"]}" stroke="{K}" stroke-width="{SW}" stroke-linejoin="round"/>'
                 f'<path d="M360 790 L360 850" stroke="{c["pants_d"]}" stroke-width="5"/>')
    if c["outfit"] == "cardigan":      # bol hırka + yamalar + iç gömlek
        b.append(f'<path d="M258 598 Q256 566 300 558 L420 558 Q464 566 462 598 L476 832 L244 832 Z" fill="{inner}" stroke="{K}" stroke-width="{SW}" stroke-linejoin="round"/>')
        for x in range(282, 444, 26):
            b.append(f'<path d="M{x} 580 L{x} 826" stroke="#5c6e44" stroke-width="3"/>')
        b.append(f'<path d="M252 600 Q250 568 296 560 L336 560 L346 836 L232 840 Z" fill="{t}" stroke="{K}" stroke-width="{SW}" stroke-linejoin="round"/>'
                 f'<path d="M468 600 Q470 568 424 560 L384 560 L374 836 L488 840 Z" fill="{t}" stroke="{K}" stroke-width="{SW}" stroke-linejoin="round"/>')
        for y in range(600, 830, 22):
            b.append(f'<path d="M248 {y} q30 6 90 0 M382 {y} q60 6 96 0" stroke="{tl}" stroke-width="3" fill="none"/>')
        for y in (620, 690, 760):
            b.append(f'<circle cx="352" cy="{y}" r="9" fill="#7b4a22" stroke="{K}" stroke-width="3"/><circle cx="349" cy="{y-3}" r="2.5" fill="#c58b53"/>')
        if c.get("patch", True): b.append(f'<rect x="262" y="700" width="46" height="40" rx="8" fill="{td}" stroke="{K}" stroke-width="3" stroke-dasharray="6 4"/>'
                 f'<path d="M318 560 L360 604 L402 560" stroke="{K}" stroke-width="5" fill="{c["skin"]}"/>')
    elif c["outfit"] == "jacket":      # Lara: kısa pembe ceket + beyaz üst
        b.append(f'<path d="M262 600 Q262 568 300 560 L420 560 Q458 568 458 600 L462 772 L258 772 Z" fill="{inner}" stroke="{K}" stroke-width="{SW}" stroke-linejoin="round"/>'
                 f'<path d="M256 600 Q254 566 300 558 L338 558 L350 700 L326 724 L250 724 Z" fill="{t}" stroke="{K}" stroke-width="{SW}" stroke-linejoin="round"/>'
                 f'<path d="M464 600 Q466 566 420 558 L382 558 L370 700 L394 724 L470 724 Z" fill="{t}" stroke="{K}" stroke-width="{SW}" stroke-linejoin="round"/>'
                 f'<path d="M300 560 L338 640 M420 560 L382 640" stroke="{td}" stroke-width="6"/>'
                 f'<path d="M326 566 Q360 616 394 566" stroke="#e8c26a" stroke-width="3" fill="none"/><circle cx="360" cy="594" r="7" fill="#fff" stroke="#e8c26a" stroke-width="3"/>'
                 f'<path d="M318 560 L360 600 L402 560" stroke="{K}" stroke-width="5" fill="{c["skin"]}"/>')
    elif c["outfit"] == "dress":
        b.append(f'<path d="M264 600 Q262 566 300 558 L420 558 Q458 566 456 600 L452 772 L268 772 Z" fill="{t}" stroke="{K}" stroke-width="{SW}" stroke-linejoin="round"/>'
                 f'<path d="M262 760 L458 760" stroke="{td}" stroke-width="16"/>')
        if c.get("collar"):
            b.append(f'<path d="M318 560 L360 610 L334 628 L304 576 Z M402 560 L360 610 L386 628 L416 576 Z" fill="#ffffff" stroke="{K}" stroke-width="4" stroke-linejoin="round"/>'
                     + "".join(f'<circle cx="360" cy="{y}" r="5" fill="{td}"/>' for y in (640, 680, 720)))
        else:
            b.append(f'<path d="M316 560 Q360 616 404 560" stroke="{K}" stroke-width="5" fill="{c["skin"]}"/>'
                     f'<path d="M292 620 Q360 600 428 620" stroke="{tl}" stroke-width="5" fill="none" opacity="0.7"/>')
    elif c["outfit"] == "blazer":      # beyaz üst + açık ceket
        b.append(f'<path d="M264 600 Q262 568 300 560 L420 560 Q458 568 456 600 L462 800 L258 800 Z" fill="{inner}" stroke="{K}" stroke-width="{SW}" stroke-linejoin="round"/>'
                 f'<path d="M318 562 Q360 596 402 562" stroke="#d8d4de" stroke-width="4" fill="none"/>'
                 f'<path d="M254 600 Q252 566 298 558 L334 558 L346 704 L336 812 L244 812 Z" fill="{t}" stroke="{K}" stroke-width="{SW}" stroke-linejoin="round"/>'
                 f'<path d="M466 600 Q468 566 422 558 L386 558 L374 704 L384 812 L476 812 Z" fill="{t}" stroke="{K}" stroke-width="{SW}" stroke-linejoin="round"/>'
                 f'<path d="M298 560 L340 650 L314 672 M422 560 L380 650 L406 672" stroke="{K}" stroke-width="5" fill="{td}" stroke-linejoin="round"/>'
                 f'<path d="M270 740 L318 740 M402 740 L450 740" stroke="{td}" stroke-width="5"/>'
                 f'<circle cx="340" cy="740" r="6" fill="{td}" stroke="{K}" stroke-width="2"/>'
                 f'<path d="M262 620 Q266 700 260 790" stroke="{tl}" stroke-width="5" fill="none"/>'
                 f'<path d="M318 560 L360 598 L402 560" stroke="{K}" stroke-width="5" fill="{c["skin"]}"/>')
    elif c["outfit"] == "sweater":     # Sevim abla: uzun hırka + krem bluz
        b.append(f'<path d="M260 600 Q258 566 300 558 L420 558 Q462 566 460 600 L470 840 L250 840 Z" fill="{inner}" stroke="{K}" stroke-width="{SW}" stroke-linejoin="round"/>'
                 f'<path d="M252 600 Q250 568 296 560 L334 560 L342 860 L236 860 Z" fill="{t}" stroke="{K}" stroke-width="{SW}" stroke-linejoin="round"/>'
                 f'<path d="M468 600 Q470 568 424 560 L386 560 L378 860 L484 860 Z" fill="{t}" stroke="{K}" stroke-width="{SW}" stroke-linejoin="round"/>'
                 + "".join(f'<path d="M{x} 600 L{x+2} 850" stroke="{tl}" stroke-width="3"/>' for x in (262, 286, 310, 410, 434, 458))
                 + f'<path d="M322 562 Q360 610 398 562" stroke="{K}" stroke-width="4" fill="{c["skin"]}"/>'
                 f'<circle cx="360" cy="626" r="10" fill="#ffd66b" stroke="{K}" stroke-width="3"/>')
    else:                               # Aras: kapüşonlu
        b.append(f'<path d="M260 600 Q258 566 300 558 L420 558 Q462 566 460 600 L470 800 L250 800 Z" fill="{t}" stroke="{K}" stroke-width="{SW}" stroke-linejoin="round"/>'
                 f'<path d="M296 560 Q360 640 424 560" fill="{td}" stroke="{K}" stroke-width="5"/>'
                 f'<path d="M346 600 L342 660 M374 600 L378 660" stroke="{inner}" stroke-width="5" stroke-linecap="round"/>'
                 f'<path d="M292 700 L428 700 L420 770 L300 770 Z" fill="{td}" stroke="{K}" stroke-width="4"/>'
                 f'<rect x="248" y="786" width="224" height="22" rx="8" fill="{td}" stroke="{K}" stroke-width="4"/>')
    return "".join(b)


def upper(c):
    t, td = c["top"], c["top_d"]
    w = 28 if c["outfit"] == "cardigan" else 23       # hırkanın kolları bol
    s = (f'<path d="M{360-w} 296 Q{356-w} 360 {362-w} 432 L{358+w} 432 Q{364+w} 360 {360+w} 296 Q360 278 {360-w} 296 Z" '
         f'fill="{t}" stroke="{K}" stroke-width="{SW}" stroke-linejoin="round"/>')
    if c["outfit"] == "cardigan" and c.get("patch", True):
        s += f'<ellipse cx="360" cy="400" rx="16" ry="20" fill="{td}" stroke="{K}" stroke-width="3" stroke-dasharray="5 4"/>'   # dirsek yaması
    return s


def hand(c, kind):
    sk = c["skin"]
    if kind == "point":
        return (f'<ellipse cx="361" cy="440" rx="24" ry="22" fill="{sk}" stroke="{K}" stroke-width="{SW}"/>'
                f'<path d="M348 456 q5 8 10 0 M359 456 q5 8 10 0" stroke="{K}" stroke-width="3" fill="none"/>'
                f'<rect x="364" y="446" width="12" height="42" rx="6" fill="{sk}" stroke="{K}" stroke-width="3.5"/>')
    if kind == "fist":
        return (f'<ellipse cx="361" cy="442" rx="26" ry="24" fill="{sk}" stroke="{K}" stroke-width="{SW}"/>'
                f'<path d="M343 446 q6 8 12 0 M355 446 q6 8 12 0 M367 446 q6 8 12 0" stroke="{K}" stroke-width="3" fill="none"/>')
    if kind == "phone":
        return (f'<g transform="translate(320,404)"><rect x="0" y="0" width="84" height="150" rx="16" fill="#2b2635" stroke="{K}" stroke-width="5"/>'
                f'<rect x="8" y="12" width="68" height="120" rx="8" fill="#9fd8ff"/><circle cx="20" cy="22" r="6" fill="#ff4d6d"/></g>'
                f'<ellipse cx="361" cy="420" rx="22" ry="18" fill="{sk}" stroke="{K}" stroke-width="{SW}"/>'
                + "".join(f'<rect x="{326+k*13}" y="410" width="11" height="22" rx="5" fill="{sk}" stroke="{K}" stroke-width="3"/>' for k in range(4)))
    # open
    s = f'<ellipse cx="361" cy="442" rx="24" ry="24" fill="{sk}" stroke="{K}" stroke-width="{SW}"/>'
    for k in range(4):
        fx = 345 + k * 10.5
        s += f'<rect x="{fx-4.5:.1f}" y="452" width="10" height="26" rx="5" fill="{sk}" stroke="{K}" stroke-width="3"/>'
    s += f'<path d="M338 432 q-14 10 -10 26" stroke="{K}" stroke-width="4" fill="{sk}"/>'
    return s


def fore(c, kind):
    t, td = c["top"], c["top_d"]
    w = 26 if c["outfit"] == "cardigan" else 21
    cuff_y = 414 if c["outfit"] == "cardigan" else 402      # hırka kolu eline taşıyor
    s = hand(c, kind)
    s = (f'<path d="M{360-w} 296 Q{358-w} 350 {362-w} {cuff_y} L{358+w} {cuff_y} Q{362+w} 350 {360+w} 296 Q360 286 {360-w} 296 Z" '
         f'fill="{t}" stroke="{K}" stroke-width="{SW}" stroke-linejoin="round"/>') + s
    s += f'<rect x="{360-w-2}" y="{cuff_y-14}" width="{2*w+4}" height="20" rx="8" fill="{td}" stroke="{K}" stroke-width="4"/>'
    return s


def thigh(c):
    if c["pants"] == "skin":
        return f'<path d="M324 290 L396 290 L390 470 L332 470 Z" fill="{c["skin"]}" stroke="{K}" stroke-width="{SW}" stroke-linejoin="round"/>'
    w = 44 if c["outfit"] == "cardigan" else 38
    s = f'<path d="M{360-w} 290 L{360+w} 290 L{356+w} 472 L{364-w} 472 Z" fill="{c["pants"]}" stroke="{K}" stroke-width="{SW}" stroke-linejoin="round"/>'
    if c.get("salvar"):
        s = f'<path d="M306 290 L414 290 L420 472 L300 472 Z" fill="{c["pants"]}" stroke="{K}" stroke-width="{SW}" stroke-linejoin="round"/>'
        s += "".join(f'<circle cx="{x}" cy="{y}" r="5" fill="{c["pants_l"]}"/>' for x in range(318, 410, 22) for y in range(310, 470, 30))
    if c.get("stripe"):
        s += f'<path d="M{360+34} 294 L{360+32} 470" stroke="#ffffff" stroke-width="7"/>'
    if c["outfit"] == "cardigan" and c.get("patch", True):     # kadife çizgileri
        s += "".join(f'<path d="M{x} 300 L{x} 466" stroke="{c["pants_l"]}" stroke-width="3"/>' for x in range(330, 396, 12))
    return s


def shin(c, side):
    d = 1 if side == "R" else -1
    x0 = 360
    if c["pants"] == "skin" and not c.get("boots", True):
        s = f'<path d="M334 296 L388 296 L384 482 L338 482 Z" fill="{c["skin"]}" stroke="{K}" stroke-width="{SW}" stroke-linejoin="round"/>'
        if c.get("socks"):
            s += f'<path d="M335 330 L387 330 L384 482 L338 482 Z" fill="{c["socks"]}" stroke="{K}" stroke-width="{SW}" stroke-linejoin="round"/><path d="M336 344 L386 344" stroke="#d6d6de" stroke-width="4"/>'
    elif c["pants"] == "skin":   # Lara: çıplak bacak + beyaz bot
        s = (f'<path d="M332 296 L390 296 L386 470 L336 470 Z" fill="{c["skin"]}" stroke="{K}" stroke-width="{SW}" stroke-linejoin="round"/>'
             f'<path d="M330 380 L392 380 L394 486 L328 486 Z" fill="{c["shoe"]}" stroke="{K}" stroke-width="{SW}" stroke-linejoin="round"/>')
    else:
        w = 42 if c["outfit"] == "cardigan" else 34
        s = (f'<path d="M{360-w} 296 L{360+w} 296 L{358+w} 484 L{362-w} 484 Z" fill="{c["pants"]}" stroke="{K}" stroke-width="{SW}" stroke-linejoin="round"/>'
             f'<ellipse cx="360" cy="300" rx="{w}" ry="12" fill="{c["pants"]}"/>')
        if c["outfit"] == "cardigan" and c.get("patch", True):
            s += "".join(f'<path d="M{x} 306 L{x} 478" stroke="{c["pants_l"]}" stroke-width="3"/>' for x in range(330, 396, 12))
        if c.get("salvar"):
            s = (f'<path d="M306 296 L414 296 Q430 420 404 476 L316 476 Q290 420 306 296 Z" fill="{c["pants"]}" stroke="{K}" stroke-width="{SW}" stroke-linejoin="round"/>'
                 + "".join(f'<circle cx="{x}" cy="{y}" r="5" fill="{c["pants_l"]}"/>' for x in range(318, 410, 22) for y in range(316, 470, 30))
                 + f'<path d="M318 470 Q360 486 402 470" stroke="{K}" stroke-width="4" fill="none"/>')
        if c.get("stripe"):
            s += f'<path d="M394 300 L392 480" stroke="#ffffff" stroke-width="7"/>'
    s += (f'<path d="M{x0-36*d} 524 Q{x0-36*d} 488 {x0-6*d} 486 L{x0+22*d} 486 Q{x0+54*d} 492 {x0+58*d} 516 L{x0+58*d} 530 L{x0-36*d} 530 Z" '
          f'fill="{c["shoe"]}" stroke="{K}" stroke-width="{SW}" stroke-linejoin="round"/>'
          f'<path d="M{x0-32*d} 520 L{x0+54*d} 520" stroke="{c["shoe_d"]}" stroke-width="5"/>')
    if c.get("heel"):
        s += f'<path d="M{x0-36*d} 528 L{x0-36*d} 560 L{x0-20*d} 560 L{x0-18*d} 528 Z" fill="{c["shoe_d"]}" stroke="{K}" stroke-width="4"/>'
    if c.get("mud"):
        s += f'<path d="M{x0-30*d} 512 q12 -14 26 -2 q10 10 -4 16 Z M{x0+20*d} 506 q10 -10 20 0 q4 12 -10 12 Z" fill="#6b4a2a" opacity="0.85"/>'
    return s


def build_character(name):
    c = CHARS[name]; f = c["folder"]
    back, front = hair_layers(c)
    render(f, "rg_hairback", back)
    render(f, "rg_torso", torso(c))
    for e in EXPRS:
        render(f, f"rg_head_{e}", head(c, e, front))
    render(f, "rg_head_back", f'<path d="M336 515 L384 515 L386 578 L334 578 Z" fill="{c["skin_d"]}" stroke="{K}" stroke-width="5"/>' + back)
    render(f, "rg_upper", upper(c))
    for k in ("open", "point", "fist", "phone"):
        render(f, f"rg_fore_{k}", fore(c, k))
    render(f, "rg_thigh", thigh(c))
    render(f, "rg_shin_L", shin(c, "L")); render(f, "rg_shin_R", shin(c, "R"))


# ----------------------------------------------------------------------------------------------
# ARKA PLANLAR (720x1280). Zemin çizgisi y=980 -> karakterin ayakları burada durur.
# ----------------------------------------------------------------------------------------------
def bg_corridor():
    b = ['<defs><linearGradient id="w" x2="0" y2="1"><stop offset="0" stop-color="#cfe3f2"/><stop offset="1" stop-color="#b6cfe4"/></linearGradient></defs>',
         '<rect width="720" height="1280" fill="url(#w)"/>',
         f'<rect x="0" y="120" width="720" height="40" fill="#8fb3d1" stroke="{K}" stroke-width="4"/>']
    for i, x in enumerate(range(-20, 740, 96)):           # dolaplar
        col = "#4f8fc9" if i % 3 else "#e66a5a"
        b.append(f'<rect x="{x}" y="420" width="92" height="560" fill="{col}" stroke="{K}" stroke-width="{SW}"/>')
        for y in (450, 466, 482): b.append(f'<rect x="{x+20}" y="{y}" width="52" height="6" rx="3" fill="#1b1620" opacity="0.5"/>')
        b.append(f'<rect x="{x+70}" y="680" width="8" height="40" rx="4" fill="#d9dde5" stroke="{K}" stroke-width="3"/>')
    b.append(f'<rect x="200" y="200" width="320" height="190" fill="#c79a63" stroke="{K}" stroke-width="{SW}"/>')     # pano
    for (x, y, col, r) in ((230, 220, "#fff3a3", -4), (330, 230, "#ffd1e1", 3), (420, 216, "#c9f1ff", -2), (260, 300, "#ffffff", 2), (380, 300, "#fff3a3", -3)):
        b.append(f'<rect x="{x}" y="{y}" width="80" height="70" fill="{col}" stroke="{K}" stroke-width="3" transform="rotate({r} {x+40} {y+35})"/><circle cx="{x+40}" cy="{y+6}" r="5" fill="#e8262a"/>')
    b.append('<rect x="0" y="980" width="720" height="300" fill="#d9cbb5"/>')
    for x in range(-200, 900, 90):
        b.append(f'<path d="M{x} 980 L{(x-360)*1.9+360:.0f} 1280" stroke="#c4b49b" stroke-width="3"/>')
    for y in (1030, 1100, 1190): b.append(f'<path d="M0 {y} L720 {y}" stroke="#c4b49b" stroke-width="3"/>')
    b.append(f'<line x1="0" y1="980" x2="720" y2="980" stroke="{K}" stroke-width="{SW}"/>')
    return "".join(b)


def bg_canteen():
    b = ['<rect width="720" height="1280" fill="#fbe3c4"/>']
    for x in range(0, 720, 60):
        b.append(f'<rect x="{x}" y="0" width="30" height="620" fill="#f6d3a8" opacity="0.7"/>')
    b.append(f'<rect x="40" y="110" width="640" height="150" rx="14" fill="#2e3b33" stroke="{K}" stroke-width="{SW}"/>')
    b.append('<text x="360" y="170" font-family="DejaVu Sans" font-weight="bold" font-size="40" fill="#ffffff" text-anchor="middle">KANTİN</text>')
    b.append('<text x="360" y="225" font-family="DejaVu Sans" font-size="26" fill="#ffe27a" text-anchor="middle">TOST · AYRAN · SİMİT · ÇAY</text>')
    b.append(f'<rect x="0" y="560" width="720" height="120" fill="#c7d6d0" stroke="{K}" stroke-width="{SW}"/>')   # tezgâh
    for x in (60, 190, 320, 450, 580):
        b.append(f'<rect x="{x}" y="520" width="90" height="44" rx="8" fill="#ffb347" stroke="{K}" stroke-width="4"/>')
    b.append('<rect x="0" y="680" width="720" height="300" fill="#f3c995"/>')
    b.append('<rect x="0" y="980" width="720" height="300" fill="#e7d9c2"/>')
    for x in range(0, 720, 80):
        for y in range(980, 1280, 80):
            if (x // 80 + y // 80) % 2: b.append(f'<rect x="{x}" y="{y}" width="80" height="80" fill="#d6c6aa"/>')
    b.append(f'<line x1="0" y1="980" x2="720" y2="980" stroke="{K}" stroke-width="{SW}"/>')
    return "".join(b)


def bg_canteen_front():
    """Önde masa: karakterin ÖNÜNE konur (derinlik hissi)."""
    return (f'<rect x="-10" y="1040" width="300" height="40" rx="10" fill="#b5835c" stroke="{K}" stroke-width="{SW}"/>'
            f'<rect x="20" y="1078" width="22" height="210" fill="#7a5638" stroke="{K}" stroke-width="4"/><rect x="230" y="1078" width="22" height="210" fill="#7a5638" stroke="{K}" stroke-width="4"/>'
            f'<rect x="60" y="1010" width="70" height="34" rx="6" fill="#ffffff" stroke="{K}" stroke-width="4"/><rect x="150" y="1000" width="34" height="44" rx="6" fill="#ffe27a" stroke="{K}" stroke-width="4"/>')


def bg_room(w1="#cbbbe8", w2="#b3a1d8"):
    b = [f'<defs><linearGradient id="w" x2="0" y2="1"><stop offset="0" stop-color="{w1}"/><stop offset="1" stop-color="{w2}"/></linearGradient></defs>',
         '<rect width="720" height="1280" fill="url(#w)"/>']
    for x in range(0, 720, 54):
        for y in range(40, 980, 54):
            b.append(f'<path d="M{x+(27 if (y//54)%2 else 0)} {y} l6 6 l-6 6 l-6 -6 Z" fill="#ffffff" opacity="0.25"/>')
    b.append(f'<rect x="470" y="150" width="210" height="280" rx="6" fill="#28305e" stroke="{K}" stroke-width="{SW}"/>')   # gece penceresi
    b.append('<circle cx="610" cy="220" r="30" fill="#fff4b8"/><circle cx="600" cy="214" r="30" fill="#28305e"/>')
    for (x, y) in ((510, 200), (540, 300), (640, 340), (500, 380)): b.append(f'<circle cx="{x}" cy="{y}" r="3" fill="#fff"/>')
    b.append(f'<path d="M575 150 L575 430 M470 290 L680 290" stroke="{K}" stroke-width="5"/>')
    b.append(f'<rect x="40" y="200" width="150" height="190" fill="#ffffff" stroke="{K}" stroke-width="{SW}" transform="rotate(-4 115 295)"/>')  # poster
    b.append('<g transform="rotate(-4 115 295)"><rect x="54" y="214" width="122" height="130" fill="#8fd0c0"/><path d="M60 330 L100 270 L130 310 L150 285 L176 330 Z" fill="#4f8c6e"/><circle cx="150" cy="240" r="14" fill="#ffe27a"/></g>')
    b.append(f'<rect x="420" y="740" width="320" height="240" rx="20" fill="#f6a6c1" stroke="{K}" stroke-width="{SW}"/>')    # yatak
    b.append(f'<rect x="440" y="706" width="150" height="70" rx="30" fill="#ffffff" stroke="{K}" stroke-width="5"/>')
    b.append(f'<path d="M430 800 Q520 770 600 812 Q660 790 740 820 L740 980 L430 980 Z" fill="#ff8fb3" stroke="{K}" stroke-width="5"/>')
    random.seed(11)
    for _ in range(9):                                     # yerde dağınık kıyafet
        x, y = random.randint(30, 660), random.randint(1010, 1230)
        col = random.choice(["#c9993b", "#6f8455", "#8a6a4f", "#e66a5a", "#ffffff"])
        b.append(f'<path d="M{x} {y} q30 -20 60 0 q10 20 -10 30 q-30 10 -50 -30 Z" fill="{col}" stroke="{K}" stroke-width="4"/>')
    b.append(f'<rect x="20" y="760" width="170" height="220" fill="#e9d2b0" stroke="{K}" stroke-width="{SW}"/>')    # komodin + lamba
    b.append(f'<rect x="80" y="690" width="12" height="70" fill="#5b4b45"/><path d="M48 640 L124 640 L140 700 L32 700 Z" fill="#ffd66b" stroke="{K}" stroke-width="5"/>')
    b.append('<rect x="0" y="980" width="720" height="300" fill="#a98466"/>')
    for y in (1050, 1140, 1240): b.append(f'<line x1="0" y1="{y}" x2="720" y2="{y}" stroke="#8d6c52" stroke-width="3"/>')
    b.append(f'<line x1="0" y1="980" x2="720" y2="980" stroke="{K}" stroke-width="{SW}"/>')
    return "".join(b)


def bg_party(sign="OKUL PARTİSİ"):
    b = ['<defs><radialGradient id="g" cx="0.5" cy="0.35" r="0.8"><stop offset="0" stop-color="#5b3c8f"/><stop offset="1" stop-color="#1f163a"/></radialGradient></defs>',
         '<rect width="720" height="1280" fill="url(#g)"/>']
    for k, x in enumerate(range(-60, 800, 110)):            # ışık huzmeleri
        col = ["#ff5fa2", "#5fd2ff", "#ffe27a"][k % 3]
        b.append(f'<path d="M360 60 L{x-30} 980 L{x+30} 980 Z" fill="{col}" opacity="0.14"/>')
    b.append('<path d="M0 90 Q180 150 360 90 Q540 150 720 90" stroke="#ffe27a" stroke-width="3" fill="none"/>')
    for i in range(13):
        x = i * 60; y = 90 + 30 * abs(math.sin(i * 0.52)); col = ["#ff5fa2", "#5fd2ff", "#ffe27a"][i % 3]
        b.append(f'<path d="M{x-14} {y} L{x+14} {y} L{x} {y+30} Z" fill="{col}" stroke="{K}" stroke-width="3"/>')
    b.append(f'<rect x="90" y="220" width="540" height="120" rx="20" fill="#ff5fa2" stroke="{K}" stroke-width="{SW}"/>')
    b.append(f'<text x="360" y="300" font-family="DejaVu Sans" font-weight="bold" font-size="56" fill="#ffffff" text-anchor="middle">{sign}</text>')
    b.append(f'<circle cx="360" cy="470" r="70" fill="#d9dde5" stroke="{K}" stroke-width="{SW}"/>')     # disko topu
    for k in range(-60, 70, 20): b.append(f'<path d="M{360+k} 404 L{360+k} 536 M296 {470+k} L424 {470+k}" stroke="#9aa3b5" stroke-width="2"/>')
    b.append('<rect x="0" y="980" width="720" height="300" fill="#2c2250"/>')
    for x in range(0, 720, 90):
        for y in range(980, 1280, 75):
            if (x // 90 + y // 75) % 2: b.append(f'<rect x="{x}" y="{y}" width="90" height="75" fill="#3d3170"/>')
    b.append(f'<line x1="0" y1="980" x2="720" y2="980" stroke="{K}" stroke-width="{SW}"/>')
    return "".join(b)


def bg_shop(sign="2. EL BUTİK", wall="#f7e6d0"):
    b = [f'<rect width="720" height="1280" fill="{wall}"/>']
    for x in range(0, 720, 48): b.append(f'<rect x="{x}" y="0" width="24" height="980" fill="#ffffff" opacity="0.18"/>')
    b.append(f'<rect x="110" y="80" width="500" height="120" rx="18" fill="#3c6e71" stroke="{K}" stroke-width="{SW}"/>')
    b.append(f'<text x="360" y="160" font-family="DejaVu Sans" font-weight="bold" font-size="54" fill="#ffffff" text-anchor="middle">{sign}</text>')
    for rx0 in (20, 400):                                         # askılık + kıyafetler
        b.append(f'<path d="M{rx0} 330 L{rx0+300} 330" stroke="{K}" stroke-width="10" stroke-linecap="round"/>')
        b.append(f'<path d="M{rx0+10} 330 L{rx0+10} 980 M{rx0+290} 330 L{rx0+290} 980" stroke="#6b5a4a" stroke-width="8"/>')
        cols = ["#e66a5a", "#4f8fc9", "#f5d23a", "#8e5aa8", "#6f8455", "#ff8fb3"]
        for k in range(6):
            x = rx0 + 30 + k * 45; col = cols[(k + rx0) % 6]
            b.append(f'<path d="M{x+20} 330 q0 -14 10 -14" stroke="{K}" stroke-width="3" fill="none"/>'
                     f'<path d="M{x} 350 L{x+40} 350 L{x+46} 560 L{x-6} 560 Z" fill="{col}" stroke="{K}" stroke-width="4" stroke-linejoin="round"/>')
    b.append(f'<rect x="270" y="620" width="180" height="40" rx="8" fill="#ffe27a" stroke="{K}" stroke-width="4"/>')
    b.append('<text x="360" y="650" font-family="DejaVu Sans" font-weight="bold" font-size="24" fill="#1b1620" text-anchor="middle">İNDİRİM %50</text>')
    b.append('<rect x="0" y="980" width="720" height="300" fill="#c9a57e"/>')
    for x in range(0, 720, 120): b.append(f'<line x1="{x}" y1="980" x2="{x-60}" y2="1280" stroke="#b08d68" stroke-width="3"/>')
    b.append(f'<line x1="0" y1="980" x2="720" y2="980" stroke="{K}" stroke-width="{SW}"/>')
    return "".join(b)


def bg_street():
    b = ['<defs><linearGradient id="s" x2="0" y2="1"><stop offset="0" stop-color="#2b3560"/><stop offset="1" stop-color="#5a5f8f"/></linearGradient></defs>',
         '<rect width="720" height="1280" fill="url(#s)"/>']
    for k, (x, w, h) in enumerate(((0, 170, 560), (180, 150, 680), (340, 190, 520), (540, 180, 640))):
        b.append(f'<rect x="{x}" y="{980-h}" width="{w}" height="{h}" fill="{["#3b4372", "#464e80", "#3a416e", "#4a5288"][k]}" stroke="{K}" stroke-width="5"/>')
        for wx in range(x + 22, x + w - 30, 42):
            for wy in range(1000 - h, 940, 70):
                lit = (wx * 7 + wy) % 3 != 0
                b.append(f'<rect x="{wx}" y="{wy}" width="22" height="32" fill="{"#ffd97a" if lit else "#2a3058"}"/>')
    b.append(f'<path d="M600 980 L600 560 Q600 520 560 520 L520 520" stroke="{K}" stroke-width="12" fill="none"/>')
    b.append('<ellipse cx="520" cy="532" rx="30" ry="12" fill="#ffe9a8"/><path d="M490 540 L420 980 L620 980 L550 540 Z" fill="#ffe9a8" opacity="0.18"/>')
    b.append(f'<rect x="0" y="980" width="720" height="300" fill="#4a4e5e"/><rect x="0" y="980" width="720" height="40" fill="#6a6e7e" stroke="{K}" stroke-width="5"/>')
    for x in range(30, 720, 140): b.append(f'<ellipse cx="{x}" cy="1120" rx="50" ry="8" fill="#8a90b0" opacity="0.5"/>')
    return "".join(b)


def bg_pazar():
    b = ['<defs><linearGradient id="p" x2="0" y2="1"><stop offset="0" stop-color="#9fd3f0"/><stop offset="1" stop-color="#e8f4fa"/></linearGradient></defs>',
         '<rect width="720" height="1280" fill="url(#p)"/>']
    for k in range(9):   # tente
        b.append(f'<path d="M{k*80} 120 L{k*80+80} 120 L{k*80+80} 300 Q{k*80+40} 340 {k*80} 300 Z" fill="{"#e2453c" if k % 2 == 0 else "#ffffff"}" stroke="{K}" stroke-width="5"/>')
    b.append(f'<rect x="0" y="100" width="720" height="30" fill="#b8342c" stroke="{K}" stroke-width="5"/>')
    b.append(f'<rect x="60" y="300" width="14" height="560" fill="#7a5a3a" stroke="{K}" stroke-width="4"/><rect x="646" y="300" width="14" height="560" fill="#7a5a3a" stroke="{K}" stroke-width="4"/>')
    b.append(f'<rect x="0" y="980" width="720" height="300" fill="#b9b2a4"/><rect x="0" y="980" width="720" height="36" fill="#cfc8ba" stroke="{K}" stroke-width="5"/>')
    b.append(f'<rect x="20" y="690" width="680" height="190" rx="10" fill="#c49668" stroke="{K}" stroke-width="6"/>')
    cols = [("#e2453c", "#b8342c"), ("#f2a33a", "#c97d1e"), ("#6aa84f", "#4a7a36"), ("#e2453c", "#b8342c"), ("#8e5aa8", "#6d3f86")]
    for k, (c1, c2) in enumerate(cols):   # kasalar + sebzeler
        x0 = 40 + k * 132
        b.append(f'<rect x="{x0}" y="640" width="118" height="80" fill="#d8b47e" stroke="{K}" stroke-width="5"/>')
        for r in range(2):
            for q in range(4):
                cx = x0 + 18 + q * 27 + (r % 2) * 12; cy = 640 - r * 22
                b.append(f'<circle cx="{cx}" cy="{cy}" r="17" fill="{c1}" stroke="{K}" stroke-width="3"/><circle cx="{cx-5}" cy="{cy-6}" r="5" fill="#ffffff" opacity="0.5"/>')
    b.append(f'<rect x="250" y="190" width="220" height="70" rx="12" fill="#ffe9a8" stroke="{K}" stroke-width="5"/>')
    b.append('<text x="360" y="238" font-family="Anton, Impact, sans-serif" font-size="40" text-anchor="middle" fill="#3a2a1a">KİLOSU 20 TL</text>')
    return "".join(b)


def bg_gym():
    b = ['<rect width="720" height="1280" fill="#e8edf2"/>', f'<rect x="0" y="0" width="720" height="120" fill="#2f3e6b"/>',
         '<text x="360" y="80" font-family="DejaVu Sans" font-weight="bold" font-size="54" fill="#ffffff" text-anchor="middle">SPOR SALONU</text>']
    for x in (60, 420):
        b.append(f'<rect x="{x}" y="640" width="240" height="40" rx="10" fill="#3a3a44" stroke="{K}" stroke-width="5"/>'
                 f'<path d="M{x+200} 640 L{x+230} 460 L{x+260} 460" stroke="{K}" stroke-width="10" fill="none"/>'
                 f'<rect x="{x+226}" y="430" width="60" height="40" rx="6" fill="#2f9a9a" stroke="{K}" stroke-width="4"/>')
    b.append(f'<rect x="250" y="250" width="220" height="140" fill="#cfe4f6" stroke="{K}" stroke-width="5"/>')
    b.append(f'<rect x="0" y="980" width="720" height="300" fill="#7a8494"/><line x1="0" y1="980" x2="720" y2="980" stroke="{K}" stroke-width="{SW}"/>')
    return "".join(b)


def build_backgrounds():
    render("art_bg", "corridor", bg_corridor())
    render("art_bg", "canteen", bg_canteen())
    render("art_bg", "canteen_front", bg_canteen_front())
    render("art_bg", "room", bg_room())
    render("art_bg", "party", bg_party())
    render("art_bg", "shop", bg_shop())
    render("art_bg", "pinkroom", bg_room("#f6c9d8", "#eeb0c6"))
    render("art_bg", "pazar", bg_pazar())
    render("art_bg", "ball", bg_party("BAHAR BALOSU"))
    render("art_bg", "olimpiyat", bg_party("BİLİM OLİMPİYATI"))
    render("art_bg", "street", bg_street())
    render("art_bg", "gym", bg_gym())
    render("art_bg", "zroom", bg_room("#c7b3b6", "#a8949a"))
    render("art_bg", "kuafor", bg_shop("KUAFÖR HATİCE", "#f4e2ea"))


if __name__ == "__main__":
    build_backgrounds()
    for n in (sys.argv[1:] or CHARS):
        build_character(n)
    print("art ok")
