"""HİSSE serisi, küp kafalı oyuncak dünya + 8 sahnelik hikâye (kullanıcı promptları, 2 Ocak 2027).
GUN=NN STILL=1 python3 make_hisse_kup.py -> chk/kup_NN.jpg (8 sahnenin kareleri) ; GUN=NN python3 make_hisse_kup.py -> video/Hisse_GunNN.mp4
Gerekenler: ses/hisse_gunNN.mp3 ve bolumler/kup_gunNN.py (kup_ornek1/2/3.py'den kopyala): CFG, S (10 cümle), sahneler()"""
import os, subprocess
from pathlib import Path
from align2 import align2
from r3d.render import render
ROOT = Path(__file__).resolve().parent; GUN = os.environ.get("GUN", "01")
AUDIO = os.environ.get("AUDIO", str(ROOT / "ses" / f"hisse_gun{GUN}.mp3"))
PLAN = os.environ.get("PLAN", str(ROOT / "bolumler" / f"kup_gun{GUN}.py")); OUT = os.environ.get("OUT", str(ROOT / "video" / f"Hisse_Gun{GUN}.mp4"))
def C(h=2.1, d=9.4, x=0, d2=None, x2=None, h2=None):
    """kamera: h bakış yüksekliği, d uzaklık, x yatay; ikinci değerlere doğru yaklaşır"""
    d2 = d - .9 if d2 is None else d2; x2 = x if x2 is None else x2; h2 = h if h2 is None else h2
    return dict(p=[x, h + .4, d], l=[x, h, 0], p2=[x2, h2 + .3, d2], l2=[x2, h2, 0], fov=38)
def A(who, mood="idle", pose="down", x=0, z=0, ry=0, gel=None, sure=1.0, konus=False, **k):
    a = dict(who=who, id=who, mood=mood, pose=pose, x=x, z=z, ry=ry, _k=konus, **k)
    if gel: a["from"] = list(gel); a["dur"] = sure
    return a
def TV(x=.95, y=2.75, z=-1.6, s=.85): return dict(kind="tv", x=x, y=y, z=z, s=s)
ns = dict(C=C, A=A, TV=TV); exec(open(PLAN, encoding="utf-8").read(), ns)
CFG, S = ns["CFG"], ns["S"]; assert len(S) == 10, "10 cümle olmalı (5. sahne ve 8. sahne ikişer cümle)"
T, W, DUR = align2(S, AUDIO, db=-37, d=.09); DUR += .7
for k_, v_ in ns.get("BASLAR", {}).items(): T[k_ - 1] = (T[k_ - 1][0], v_); T[k_] = (v_, T[k_][1])   # elle cümle başlangıcı: {cümle no (0'dan): saniye}
GR = [(0,0),(1,1),(2,2),(3,3),(4,5),(6,6),(7,7),(8,9)]; SC = [(T[a][0], DUR if b == 9 else T[b][1]) for a, b in GR]
def title(t, y=290, at=0, color="#ffd400"): return dict(type="title", text=t, y=y, size=104, at=at, color=color)
BEY = "#ffffff"; shots = []
for i, sc in enumerate(ns["sahneler"]()):
    assert len(sc["yazi"].split()) <= 6, sc["yazi"]
    a, b = SC[i]; cuts = sc["cekim"]; n = len(cuts)
    edges = [a] + [a + (b - a) * c.get("bas", k / n) for k, c in enumerate(cuts) if k] + [b]
    if i == 4 and n == 2: edges[1] = T[5][0]
    if i == 7 and n > 1: edges[-2] = T[9][0]
    for k, c in enumerate(cuts):
        t0, t1 = edges[k], edges[k + 1]; ov = [dict(type="disc")]; late = 0 if k == 0 else -1
        if i == 4:
            if k == 0: ov.append(dict(type="ticker", ticker=CFG["ticker"], **{"from": CFG["once"]}, to=CFG["sonra"], pct="+%" + CFG["yuzde"], note=CFG["donem"]))
            else: ov += [dict(type="warn", a=f"BU {CFG['seans']} FİYATI", b="SATIŞ FİYATI DEĞİL")]
        elif i == 7 and k == n - 1 and n > 1: ov.append(title("SIRADAKİ HİSSEYİ YORUMA YAZ"))
        else: ov.append(title(c.get("yazi", sc["yazi"]), at=0 if "yazi" in c else late))
        if i == 5 and k == n - 1: ov.append(dict(type="cta"))
        acts = [dict(x) for x in c["kisi"]]
        for x in acts:
            if x.pop("_k"): x["talk"] = [[t0, t1 - .12]]
        d = dict(t0=t0, t1=t1, set=sc["yer"], cam=c["kam"], actors=acts, props=c.get("esya", []), ov=ov, sign="-" if c.get("esya") else sc.get("tabela"), night=c.get("gece", False), shake=c.get("sars", 0), flash=c.get("flas", 0))
        if any(p["kind"] == "tv" for p in d["props"]) or sc["yer"] == "desk":
            d["chart"] = dict(ticker=CFG["ticker"], hidden=i < 4, draw=1.3 if i == 2 else 0, **{"from": CFG["f0"], "to": CFG["f1"]})
        shots.append(d)
TL = dict(dur=DUR, shots=shots, captions=[])
if os.environ.get("STILL"):
    render(TL, None, ROOT / "chk" / f"kup_{GUN}.jpg", stills=[s["t0"] + min(1.5, (s["t1"] - s["t0"]) * .75) for s in shots]); print("sahneler:", [round(a, 1) for a, _ in SC], round(DUR, 1)); raise SystemExit
# müzik (finalden önce susar) + efektler
inp = ["-i", AUDIO]; fl = ["[0:a]apad[v]"]; lab = ["[v]"]
def add(src, at, vol, post=""):
    n = len(lab); inp.extend(["-f", "lavfi", "-i", src]); ms = int(max(0, at) * 1000); fl.append(f"[{n}:a]{post}adelay={ms}|{ms},volume={vol}[a{n}]"); lab.append(f"[a{n}]")
NOT = ns.get("MUZIK", [196, 262, 220, 294]); BEAT = ns.get("TEMPO", .45); stop = SC[7][0] - .25; t = 0.0; k = 0
while t < stop - .2: add(f"sine=f={NOT[k % len(NOT)]}:d=0.16", t, .22, "afade=t=out:st=0.03:d=0.13,"); t += BEAT; k += 1
for i in (0, 2, 4, 7): add("sine=f=70:d=0.4", SC[i][0], 1.4, "afade=t=out:st=0.05:d=0.35,")
for s in shots[1:]: add("anoisesrc=d=0.22:c=pink:a=0.5", s["t0"] - .08, .3, "highpass=f=1500,afade=t=in:d=0.1,afade=t=out:st=0.1:d=0.12,")
mix = str(ROOT / "chk" / f"kup_{GUN}.wav"); os.makedirs(ROOT / "chk", exist_ok=True)
subprocess.run(["ffmpeg", "-v", "error", "-y", *inp, "-filter_complex", ";".join(fl) + ";" + "".join(lab) + f"amix=inputs={len(lab)}:normalize=0:duration=first,alimiter=limit=0.9[o]", "-map", "[o]", "-ar", "48000", "-t", f"{DUR:.2f}", mix], check=True)
render(TL, mix, OUT)
