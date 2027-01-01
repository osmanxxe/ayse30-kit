"""HİSSE videosu, 3D Roblox tarzı. GUN=13 python3 make_hisse3d.py   (STILL=0,2,5 ile kontrol karesi)
Gerekenler: ses/hisse_gunNN.mp3 + .txt + hisse_cfg/gunNN.json. Bölüm dosyası YAZMAK GEREKMEZ: sahneler cümlelerden otomatik kurulur."""
import json, os, re, subprocess, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent; sys.path.insert(0, str(ROOT))
from align2 import align2
from r3d.render import render
GUN = os.environ.get("GUN", "13"); CFG = json.load(open(ROOT / "hisse_cfg" / f"gun{GUN}.json", encoding="utf-8"))
AUDIO = ROOT / "ses" / f"hisse_gun{GUN}.mp3"
TXT = (ROOT / "ses" / f"hisse_gun{GUN}.txt").read_text(encoding="utf-8").replace("\n", " ")
SENTS = [x.strip() for x in re.findall(r"[^.?!]+[.?!]+", TXT) if x.strip()]
TIMES, WORDS, DUR = align2(SENTS, str(AUDIO), db=-37, d=0.09)
T = CFG["ticker"]; SEANS = CFG.get("seans", "SEANS"); PCT = "+%" + CFG["yuzde"]
tr = lambda v: f"{v:.2f}".replace(".", ",") + " $"
def kind(s, i):
    l = s.replace("İ", "i").replace("I", "ı").lower()
    if i == 0: return "hook"
    if "satış fiyatı değil" in l: return "warn"
    if "kanala" in l: return "cta"
    if "hangi hisseyi" in l: return "ask"
    if "yorumlara" in l: return "comment"
    if "hangi hisse" in l: return "mystery"
    if s.startswith(T) or (T in s.split(",")[0]): return "reveal"
    if "haber" in l: return "news"
    return "price"
KINDS = [kind(s, i) for i, s in enumerate(SENTS)]
assert "reveal" in KINDS, "metinde TICKER ile başlayan cevap cümlesi yok"
REV = KINDS.index("reveal")
def A(mood, pose, x=-.55, z=.35, ry=.25, **kw): return dict(who="trader", id="t", x=x, z=z, ry=ry, mood=mood, pose=pose, **kw)
def C(p, l, p2=None, l2=None, fov=38): return dict(p=p, l=l, p2=p2, l2=l2, fov=fov)
shots = []; prev = "down"
for i, (s, k) in enumerate(zip(SENTS, KINDS)):
    t0, t1 = TIMES[i]; hidden = i < REV
    sh = dict(t0=t0, t1=t1, set="desk", ov=[{"type": "badge", "text": f"GÜN {int(GUN)}"}], chart=dict(ticker=T, hidden=hidden, draw=0, **{"from": CFG["onceki"], "to": CFG["simdi"]}))
    talk = [[t0 + .02, t1 - .1]]
    if k == "hook":
        a = A("shock", "cheeks", x=-.35, z=.75, ry=.05); sh["cam"] = C([.2, 2.6, 7.6], [0, 2.4, 0], [-.1, 2.35, 6.0], [-.15, 2.3, 0]); sh["shake"] = 1
        sh["ov"].append({"type": "hook", "top": CFG.get("donem", "1 GÜNDE"), "big": PCT, "bottom": "BU HİSSE HANGİSİ?"})
    elif k == "price":
        a = A("shock" if i < 2 else "happy", "point", x=-.6, z=.15, ry=.4); sh["chart"]["draw"] = max(.6, (t1 - t0) * .8)
        sh["cam"] = C([1.5, 3.0, 7.6], [.2, 2.2, -.8], [.5, 2.85, 6.4], [.35, 2.3, -1.0])
    elif k == "news":
        a = A("sly", "think", x=-.8); sh["cam"] = C([-1.6, 2.5, 7.0], [-.3, 2.15, 0], [-1.0, 2.4, 6.0], [-.5, 2.2, 0]); sh["ov"].append({"type": "card", "text": CFG.get("haber", "")})
    elif k == "mystery":
        a = A("sly", "shrug", x=-.2, z=.8, ry=0); sh["cam"] = C([0, 2.45, 7.0], [-.2, 2.2, .8], [-.15, 2.4, 5.6], [-.2, 2.25, .8])
        sh["ov"].append({"type": "title", "text": "HANGİ HİSSE? 🤫", "y": 360})
    elif k == "reveal":
        a = A("happy", "arms", x=-.1, z=1.0, ry=0); sh["cam"] = C([0, 2.7, 8.4], [0, 2.45, 0], [0, 2.5, 7.0], [0, 2.35, 0]); sh["shake"] = 1; sh["flash"] = 1
        sh["ov"].append({"type": "ticker", "ticker": T, "from": tr(CFG["onceki"]), "to": tr(CFG["simdi"]), "pct": PCT, "note": f"ÖNCEKİ KAPANIŞTAN {SEANS} FİYATINA"})
    elif k == "warn":
        a = A("flat", "one", x=-.5, z=.7, ry=.1); sh["cam"] = C([-.8, 2.5, 7.0], [-.35, 2.15, .6], [-.6, 2.4, 6.1], [-.4, 2.2, .7]); sh["ov"].append({"type": "warn", "a": f"{SEANS} FİYATI", "b": "SATIŞ FİYATI DEĞİL"})
    else:
        sh["set"] = "city"; sh.pop("chart")
        a = A("happy", {"cta": "point", "ask": "think", "comment": "wave"}[k], x=0, z=.6, ry=0)
        sh["cam"] = C([.9, 2.3, 8.0], [0, 1.95, 0], [-.4, 2.2, 6.8], [0, 1.95, 0])
        sh["ov"].append({"type": "cta"})
        if k in ("ask", "comment"): sh["ov"].append({"type": "comment"})
    a["talk"] = talk; a["prev"] = prev; prev = a["pose"]; sh["actors"] = [a]
    if i >= REV: sh["ov"].append({"type": "disc"})
    shots.append(sh)
# altyazı: 1-3 kelimelik gruplar, söylenen kelime vurgulu
caps = []; cur = []
for n, (si, w, a, b) in enumerate(WORDS):
    cur.append([w.replace("i", "İ").replace("ı", "I").upper(), a, b])
    if len(cur) == 3 or w[-1] in ".,!?" or n + 1 == len(WORDS) or WORDS[n + 1][0] != si:
        caps.append(dict(t0=cur[0][1] - .04, t1=b + .35, words=cur, y=1510)); cur = []
for x, y in zip(caps, caps[1:]): x["t1"] = min(x["t1"], y["t0"])
TL = dict(dur=DUR, shots=shots, captions=caps)
if os.environ.get("STILL"):
    render(TL, None, ROOT / "chk" / f"kontrol_hisse{GUN}.jpg", stills=[float(v) for v in os.environ["STILL"].split(",")]); sys.exit()
# ses: seslendirme + gerilim müziği + vuruş efektleri
inp = ["-i", str(AUDIO)]; fl = ["[0:a]volume=1.0[v]"]; lab = ["[v]"]
def add(src, delay, vol, post=""):
    n = len(lab); inp.extend(["-f", "lavfi", "-i", src]); ms = int(delay * 1000)
    fl.append(f"[{n}:a]{post}adelay={ms}|{ms},volume={vol}[a{n}]"); lab.append(f"[a{n}]")
for f in (110, 164.8, 220): add(f"sine=f={f}:d={DUR+1}", 0, .028, "tremolo=f=0.6:d=0.4,")
add(f"sine=f=55:d={DUR+1}", 0, .07, "tremolo=f=2.2:d=0.9,")
for i, k in enumerate(KINDS):
    at = TIMES[i][0]
    if k in ("hook", "reveal"): add("sine=f=65:d=0.6", at, .8, "afade=t=out:st=0.05:d=0.55,"); add("anoisesrc=d=0.5:c=pink:a=0.5", at, .45, "highpass=f=900,afade=t=out:st=0.1:d=0.4,")
    else: add("anoisesrc=d=0.25:c=pink:a=0.5", max(0, at - .08), .22, "highpass=f=1500,afade=t=in:d=0.1,afade=t=out:st=0.1:d=0.15,")
    if k == "reveal": add("sine=f=1320:d=0.7", at + .12, .22, "afade=t=out:st=0.05:d=0.65,")
mix = ROOT / "ses" / f"hisse_gun{GUN}_mix.mp3"
subprocess.run(["ffmpeg", "-v", "error", "-y", *inp, "-filter_complex", ";".join(fl) + ";" + "".join(lab) + f"amix=inputs={len(lab)}:normalize=0:duration=first,alimiter=limit=0.95[o]", "-map", "[o]", "-t", f"{DUR:.2f}", str(mix)], check=True)
render(TL, mix, os.environ.get("OUT", ROOT / "video" / f"Hisse_Gun{GUN}.mp4"))
